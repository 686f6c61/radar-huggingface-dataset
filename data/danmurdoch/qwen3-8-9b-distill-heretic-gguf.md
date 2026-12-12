# DanMurdoch/qwen3.8-9b-distill-heretic-gguf

## Resumen

Qwen3.8-9B-Distill-Heretic-GGUF es una cuantizacion GGUF experimental del modelo empero-ai/Qwen3.8-9B-Distill, un modelo multimodal de 9.197 millones de parametros construido sobre la arquitectura Qwen 3.5. La publica el usuario DanMurdoch en Hugging Face y su rasgo distintivo es que ha sido procesado con Heretic mediante ablacion de rango arbitrario (ARA) para reducir sustancialmente su comportamiento de rechazo: pasa de 98 rechazos sobre 100 en el modelo base a 7 sobre 100 tras el proceso, con una divergencia KL de 0.0517 respecto al original.

El modelo resuelve el caso de uso de quienes necesitan un modelo de razonamiento y conversacion de ~9B con contexto muy largo (262.144 tokens) y capacidad de vision, ejecutable en hardware de consumo mediante llama.cpp, pero sin las restricciones de alineacion de seguridad habituales. Incorpora tensores MTP (multi-token prediction) que permiten decodificacion especulativa, y se distribuye con un proyector multimodal (mmproj) separado para el codificador de vision.

Es relevante ahora porque combina en un unico paquete tres tendencias recientes: modelos destilados de razonamiento de tamano medio, contexto ultralargo en el rango de 256K y tecnicas de abliteracion automatizadas y medibles. No obstante, se trata de un artefacto experimental con cero descargas en el momento de la ficha, sin validacion independiente y con implicaciones de seguridad que conviene evaluar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen 3.5 (qwen35), 33 capas, con MTP |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; proyector de vision en F16 y Q8_0 |
| Idiomas soportados | en (ingles declarado; el modelo base podria soportar mas, no verificado) |
| Licencia | Apache-2.0 (segun el repositorio base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 33 capas identificado en los metadatos GGUF como `qwen35`, con una longitud de contexto declarada de 262.144 tokens y una capa de prediccion nextn (`nextn_predict_layers = 1`), lo que habilita decodificacion especulativa mediante MTP. El modelo base es un destilado de razonamiento de empero-ai; no se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion principal de esta version es el post-procesado con Heretic mediante ablacion de rango arbitrario (ARA), aplicada entre las capas 10 y 30 con los siguientes hiperparametros: `preserve_good_behavior_weight` 0.3471, `steer_bad_behavior_weight` 0.0025, `overcorrect_relative_weight` 0.8931 y `neighbor_count` 10. El resultado medido es una tasa de rechazo de 7/100 frente a 98/100 del base, con una divergencia KL de 0.0517, lo que indica una alteracion relativamente contenida de la distribucion de salida. Los tensores MTP y los proyectores mmproj se extrajeron del repositorio original y se incorporaron a la conversion GGUF. La cuantizacion se realizo desde BF16 con llama.cpp usando una imatrix generada a partir del dataset de calibracion `calibration_datav5.txt` de Bartowski.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto de hasta 262.144 tokens.
- Razonamiento explicito, presumiblemente con etiquetas think heredadas del modelo base destilado (no confirmado en la model card).
- Generacion de codigo: el autor reporta 89,63% en HumanEval y 70,80% en MBPP.
- Razonamiento matematico: 90,83% en GSM8K.
- Vision: pipeline `image-text-to-text` con proyector mmproj separado, lo que permite entrada de imagenes junto con texto.
- Decodificacion especulativa mediante MTP (`--spec-type draft-mtp`), con hasta 4 tokens de borrador configurables.
- Comportamiento de rechazo muy reducido (7/100), orientado a uso sin filtros de alineacion convencionales.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Multilingue: solo se declara ingles.

## Casos de uso

- Analisis de documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de codigo extensas en una sola pasada sin fragmentacion ni recuperacion externa.
- Procesamiento de documentos escaneados con vision: el proyector mmproj permite extraer y razonar sobre texto e imagenes combinados, util para digitalizacion de facturas, formularios o articulos cientificos.
- Asistencia de programacion local: sus resultados en HumanEval (89,63%) y MBPP (70,80%) lo hacen viable como autocompletado y generacion de funciones en un servidor llama.cpp propio, sin dependencia de API externa.
- Razonamiento matematico en entornos educativos o de analisis: el 90,83% en GSM8K permite usarlo para resolver y explicar problemas aritmeticos de varios pasos en herramientas de tutoria o validacion de calculos.
- Investigacion sobre alineacion y seguridad: la combinacion de tasa de rechazo medida y divergencia KL documentada lo convierte en un sujeto de estudio controlado para experimentos sobre abliteracion y sus efectos en la distribucion de salidas.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (~6,2 GB) cabe en GPUs de 8 GB de VRAM, lo que permite prototipado y demos locales en estaciones de trabajo sin aceleradores de datacenter.
- Generacion creativa sin restricciones de contenido: para proyectos de escritura, roleplay o narrativa donde los filtros de seguridad convencionales resultan un obstaculo, siempre bajo revision humana y cumplimiento legal.

## Benchmarks y rendimiento

| Dataset | Metrica | Muestras | Puntuacion |
|---|---|---:|---:|
| GSM8K | score | 1319 | 90,83% |
| HumanEval | score | 164 | 89,63% |
| MBPP | score | 500 | 70,80% |
| IFEval | score | 541 | 63,59% |
| TruthfulQA | score | 817 | 50,67% |

Los datos proceden del propio autor, evaluados con EvalScope. No se ofrecen comparaciones directas con el modelo base ni con alternativas en la model card. El resultado en TruthfulQA (50,67%) es notablemente bajo y sugiere una tendencia elevada a generar afirmaciones verosimiles pero falsas, coherente con la reduccion de rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18 GB en BF16, ~9,2 GB en Q8_0, ~7,6 GB en Q6_K y ~6,2 GB en Q4_K_M; sumar ~0,6-0,9 GB si se activa el codificador de vision.
- GPU recomendadas: A100 o H100 para BF16 con contexto completo; RTX 4090 (24 GB) para Q8_0 o Q6_K con margen; RTX 3090 o 4080 para Q6_K.
- Cabe en GPU de consumo: si, Q4_K_M en tarjetas de 8 GB (RTX 3060 Ti, 4060) y Q6_K en 12 GB (RTX 3060 12 GB, 4070).
- Opciones de despliegue: llama.cpp (`llama-server`) es el soporte nativo documentado; Ollama y otros frontends basados en llama.cpp son compatibles con GGUF aunque no se documentan explicitamente; vLLM y TGI no estan confirmados para esta arquitectura.
- Latencia y throughput: no disponibles. La decodificacion especulativa con MTP (`--spec-type draft-mtp --spec-draft-n-max 4`) puede aumentar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vision | Notas |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-Heretic (este) | ~9,2B | 262.144 | Apache-2.0 | Si (mmproj) | Abliterado, MTP, GGUF |
| empero-ai/Qwen3.8-9B-Distill | ~9,2B | 262.144 | Apache-2.0 | Si | Modelo base, alineado |
| Qwen2.5-7B-Instruct | ~7,6B | 131.072 | Apache-2.0 | No | Referencia de la familia Qwen previa |
| Llama 3.1 8B Instruct | ~8B | 131.072 | Llama 3.1 Community | No | Restricciones de uso comercial |

La comparacion con alternativas de la misma categoria es limitada porque no hay datos de benchmarks compartidos entre estos modelos en la informacion disponible. Frente al modelo base, la diferencia medible es la tasa de rechazo (7/100 frente a 98/100) y la divergencia KL de 0.0517, no el rendimiento en tareas.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y sin validacion independiente; los benchmarks son autoevaluados por el autor.
- TruthfulQA en 50,67% indica riesgo elevado de alucinacion y de afirmaciones falsas presentadas con confianza.
- La abliteracion elimina buena parte de los rechazos de seguridad; las salidas pueden incluir contenido danino, ilegal o inapropiado segun el prompt.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- El contexto de 262.144 tokens es la longitud declarada en metadatos, pero no se documenta la calidad de recuperacion en ventanas extremas ni el coste real de atencion.
- Licencia Apache-2.0 heredada del repositorio base, pero Heretic se distribuye bajo AGPL-3.0; conviene revisar la compatibilidad si se redistribuye el proceso de abliteracion.
- La model card advierte que el autor no garantiza la adherencia a los patrones de seguridad convencionales y que el usuario es responsable del cumplimiento legal.
- Soporte de tool calling, agentes y modo de razonamiento explicito no confirmados en la documentacion.
- El uso comercial esta permitido por la licencia, pero el contenido generado puede violar normativas segun el contexto de aplicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanMurdoch/qwen3.8-9b-distill-heretic-gguf
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Heretic (proyecto): https://heretic-project.org/
- Heretic (repositorio): https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de decodificacion especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Guia de gguf_dump.py: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/README.md
- empero.org: https://empero.org/
- EvalScope: https://modelscope.github.io/evalscope/
- Benchmark HumanEval (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/humaneval.html
- Benchmark IFEval (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/ifeval.html
- Benchmark MBPP (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/mbpp.html
- Benchmark TruthfulQA (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/truthful_qa.html
- Benchmark GSM8K (EvalScope): https://evalscope.readthedocs.io/en/latest/benchmarks/gsm8k.html
