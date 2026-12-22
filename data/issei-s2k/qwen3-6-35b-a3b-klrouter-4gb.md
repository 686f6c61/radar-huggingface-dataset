# Issei-s2k/Qwen3.6-35B-A3B-KLRouter-4GB

## Resumen

Qwen3.6-35B-A3B-KLRouter-4GB es un parche de delta en FP32 de 83,9 MB publicado por el usuario Issei-s2k que modifica los 40 routers MoE del modelo base Qwen/Qwen3.6-35B-A3B. No es un modelo completo, sino un artefacto de optimizacion que se aplica in-place sobre cualquier GGUF de Qwen3.6-35B-A3B sin incrementar su tamano en disco y sin podar ningun experto. Su objetivo es concentrar las activaciones del router para reducir el trafico de expertos y permitir inferencia con 64K de contexto en equipos con 4 GB de VRAM y menos de 12 GB de RAM total.

El artefacto se entrena mediante destilacion KL forward contra la version FP8 del modelo base congelado, usando exclusivamente el dataset publico llm-jp/llm-jp-4.1-thinking-sft-data, y se distribuye bajo licencia Apache-2.0. Se presenta como parte de un ecosistema de dos piezas junto a Inkling-2-Mini-KLRouter-4GB y el runtime 4gbVramStrata, orientado a portatiles con GPU consumer de gama baja.

La relevancia practica esta en que ofrece un mecanismo de ajuste (con un parametro `--scale` graduable) para priorizar velocidad o fidelidad de calidad en modelos MoE grandes, algo poco habitual en el ecosistema open source. Los datos publicados por el autor muestran mejoras de entre el 11,3% y el 50,4% en tok/s promedio segun configuracion, con un coste de calidad nulo o minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de delta sobre los routers MoE de Qwen3.6-35B-A3B (transformer MoE con MTP integrado en blk.40) |
| Parametros totales | No disponible para el parche; el modelo base es 35B-A3B |
| Parametros activos | No disponible en la informacion proporcionada (el sufijo A3B del base sugiere 3B activos) |
| Longitud de contexto | 64K (contexto de evaluacion del runtime 4gbVramStrata) |
| Tipos de cuantizacion | El parche funciona sobre GGUF del base; probado con UD-IQ2_XXS y compatible con IQ2_M, Q2_K y Q4_K_M |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Delta en NumPy (.npz, FP32) + script Python de aplicacion sobre GGUF |

## Arquitectura y entrenamiento

El parche altera unicamente los tensores `blk.{0..39}.ffn_gate_inp.weight`, es decir, las matrices de los routers de las 40 capas MoE del modelo base, sumando 20,97 millones de parametros en FP32. No se toca ningun experto (los 256 expertos permanecen intactos), ni el modulo MTP embebido en `blk.40`, lo que garantiza compatibilidad zero-shot con cualquier derivado GGUF de Qwen3.6-35B-A3B.

El entrenamiento se realizo mediante destilacion KL forward pura (self-distillation) contra la variante Qwen/Qwen3.6-35B-A3B-FP8 congelada, usando el dataset abierto llm-jp/llm-jp-4.1-thinking-sft-data. El objetivo es que las distribuciones de enrutamiento del modelo cuantizado se aproximen a las del FP8, concentrando la masa de probabilidad en menos expertos y reduciendo el trafico de pesos hacia la memoria. El log de entrenamiento reporta un incremento de `val_hot_hit` del 21,4% al 45,05%. La aplicacion se hace mediante `apply_qwen36_patch.py`, que admite un parametro `--scale` (0,25 para modo estricto, 0,40 para modo turbo) y la opcion `--reuse-out` para reaplicar el parche en unos 7 segundos.

## Capacidades

- Hereda todas las capacidades del modelo base Qwen3.6-35B-A3B: generacion de texto, razonamiento, codigo y matematicas.
- Enrutamiento MoE optimizado para reducir accesos a expertos y mejorar el hit rate en VRAM.
- Compatibilidad zero-shot con cualquier GGUF del base (UD-IQ2_XXS, IQ2_M, Q2_K, Q4_K_M o derivados de la comunidad).
- Ajuste graduable de velocidad frente a calidad mediante el parametro `--scale`.
- Funciona con el runtime 4gbVramStrata para inferencia en 4 GB de VRAM y 64K de contexto.
- Capacidades de tool calling, agentes y modo thinking: no disponibles de forma explicita en la informacion proporcionada; dependen del modelo base.
- Capacidades multilingues limitadas a japones e ingles segun la metadata del repo.

## Casos de uso

- Inferencia local en portatiles con GPU de 4 GB: el parche permite ejecutar un modelo MoE de 35B con 64K de contexto dentro de un presupuesto de 12 GB de RAM total, algo inviable sin la concentracion del router.
- Generacion de texto en japones e ingles en entornos sin conexion: adecuado para asistentes locales que necesitan cobertura de ambos idiomas y no pueden depender de API externas.
- Prototipado de aplicaciones de razonamiento con contexto largo: el soporte de 64K permite introducir documentos extensos o historiales de conversacion largos en equipos de gama baja.
- Evaluacion de tecnicas de optimizacion de MoE: el parche sirve como caso reproducible (con script de Colab L4 incluido en el repositorio GitHub) para investigadores que estudian destilacion KL aplicada a routers.
- Despliegue en pipelines de CI/CD para pruebas de regresion: el re-patch en 7 segundos con `--reuse-out` facilita alternar entre configuraciones estricta y turbo durante validaciones automatizadas.
- Ajuste fino de compromiso velocidad/calidad en produccion: el parametro `--scale` permite elegir entre 7/7 PASS de calidad (estricto) y un modo turbo con un unico fallo de coincidencia estricta en una prueba de aguja de 19,5K.
- Comparativa de rendimiento en hardware consumer: util como referencia para medir el impacto de la optimizacion de routers en GPUs como la RTX 500 Ada de 4 GB.

## Benchmarks y rendimiento

Datos publicados por el autor en RTX 500 Ada 4GB VRAM, contexto 64K y `--kv q8_0`:

| Configuracion | ts | Avg VRAM Hit% | Avg Decode (tok/s) | Peak Task (tok/s) | Peak Strata RSS (+NPU) | Quality Gate |
|---|---:|---:|---:|---:|---:|---:|
| Base UD-IQ2_XXS (scale=0.0) | 0 | 33,8% | 31,0 | 38,3 | 8,07 GB (8,92 GB) | 7/7 PASS |
| Base UD-IQ2_XXS (scale=0.0) | 6 | 40,8% | 39,7 | 49,8 | 10,90 GB (11,75 GB) | 7/7 PASS |
| KLRouter (scale=0.25) estricto | 0 | 43,2% | 41,7 (+34,5%) | 52,2 | 10,90 GB (11,75 GB) | 7/7 PASS |
| KLRouter (scale=0.25) balanceado | 6 | 48,7% | 44,2 (+11,3%) | 49,3 | 10,90 GB (11,75 GB) | 7/7 PASS |
| KLRouter (scale=0.40) turbo | 6 | 56,4% | 59,7 (+50,4%) | 73,5 | 10,91 GB (11,76 GB) | 6/7 PASS |

El unico fallo del modo turbo es una discrepancia estricta en una prueba de aguja de 19,5K (`STRATA-INKling-7429-NPU` frente a `STRATA-INKLING-7429-NPU`), sin bucles de repeticion. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 4 GB es el objetivo declarado del proyecto; el runtime 4gbVramStrata gestiona el intercambio con RAM del sistema.
- RAM total: menos de 12 GB segun el diseno; las mediciones reportan un pico de RSS de 10,90-10,91 GB (11,75-11,76 GB con NPU).
- GPU recomendada para los datos publicados: RTX 500 Ada de 4 GB VRAM.
- Cabe en GPU consumer de gama baja con 4 GB; no se han publicado mediciones en A100, H100, RTX 4090 ni otras GPU de gama alta.
- Opciones de despliegue: runtime 4gbVramStrata (propietario del proyecto) sobre GGUF del base; no se menciona soporte explicito de vLLM, llama.cpp, Ollama ni TGI, aunque el parche actua sobre GGUF y el modelo base es compatible con el ecosistema GGUF.
- Latencia y throughput: 31,0 tok/s de base y hasta 59,7 tok/s promedio (73,5 tok/s de pico) con el parche en modo turbo, medido sobre RTX 500 Ada 4 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-KLRouter-4GB | Parche de router sobre Qwen3.6-35B-A3B | Delta de 20,97M en routers | 64K | 41,7-59,7 tok/s en RTX 500 Ada 4 GB | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3.6-35B-A3B (base) | Modelo MoE completo | 35B-A3B | No disponible en la informacion | 31,0-39,7 tok/s segun configuracion en la misma GPU | No disponible en la informacion | Hugging Face (Qwen) |
| Qwen3.6-35B-A3B-FP8 | Variante cuantizada del base | 35B-A3B en FP8 | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face (Qwen) |
| Inkling-2-Mini-KLRouter-4GB | Parche de router companion | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face (Issei-s2k) |

La comparativa directa con alternativas de la misma categoria (parches de router para modelos MoE) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere descargar Qwen3.6-35B-A3B en formato GGUF y aplicar el parche con `apply_qwen36_patch.py` antes de usarlo.
- El modo turbo (`scale=0.40`) no supera el quality gate completo: 6/7 PASS, con una discrepancia estricta en una prueba de aguja de 19,5K.
- El rendimiento reportado se ha medido unicamente en una RTX 500 Ada de 4 GB; no hay datos en otras GPU, por lo que las cifras no son extrapolables.
- El runtime 4gbVramStrata es un proyecto del propio autor (RandoTeam/4gbVramStrata) y no se detalla su madurez ni su soporte.
- La cobertura linguistica declarada se limita a japones e ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.
- El modelo base Qwen3.6-35B-A3B y su variante FP8 no tienen ficha detallada en la informacion proporcionada; sus sesgos y riesgos de alucinacion no se pueden evaluar aqui.
- El dataset de entrenamiento es llm-jp/llm-jp-4.1-thinking-sft-data, de origen japones; puede introducir sesgos linguisticos y culturales hacia ese idioma.
- La licencia Apache-2.0 permite uso comercial, pero el parche hereda cualquier restriccion adicional del modelo base, que no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/Issei-s2k/Qwen3.6-35B-A3B-KLRouter-4GB
- Repositorio GitHub del proyecto: https://github.com/IsseiMatsuzoe/qwen36-4gb-kl-router
- Runtime 4gbVramStrata: https://github.com/RandoTeam/4gbVramStrata
- Release companion (Part 1): https://huggingface.co/Issei-s2k/Inkling-2-Mini-KLRouter-4GB
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante FP8 del base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- Dataset de entrenamiento: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
