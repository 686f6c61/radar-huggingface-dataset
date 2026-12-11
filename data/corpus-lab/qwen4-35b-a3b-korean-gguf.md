# Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF

## Resumen

Qwen4-35B-A3B-Korean-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B afinado para coreano por Corpus-Lab. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Qwen, con 35B parametros nominales y aproximadamente 3B parametros activos por token, del que Corpus-Lab ha reentrenado 190 modulos de proyeccion lineal clave (650.117.120 elementos) sobre el checkpoint FP8 para mejorar el rendimiento en coreano. Esta distribucion empaqueta esos pesos afinados en un unico archivo GGUF ejecutable en llama.cpp, LM Studio, Ollama y otros runtimes compatibles, incluidos Mac con Apple Silicon y GPUs de consumo.

La relevancia de esta ficha radica en que resuelve un problema practico: aplicar una afinacion de idioma sin necesidad de un harness de postprocesado en Python. Segun la model card, el modelo mejora la lectura comprensiva en coreano (Belebele 4 opciones: 89,69% frente a 78,55% del modelo original) y reduce la mezcla de caracteres extranjeros en textos largos (de 16/24 a 10/24 documentos afectados). El repositorio ocupa 128,3 GB e incluye cuantizaciones Q4_K_M y Q2_K, entre otras.

El pipeline declarado es image-text-to-text y los idiomas soportados son coreano e ingles. La licencia es Apache 2.0, lo que permite uso comercial. La fecha de publicacion es diciembre de 2026 y acumula 4613 descargas y 5 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal fusionada, hiperconexiones y sidecar MTP; pesos derivados de Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (dato real de safetensors); denominacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M y Q2_K (verificados en benchmarks); FP8 en el repositorio base |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); FP8 en el repositorio base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion lineal fusionada (modulos `attn_qkv_gate`), hiperconexiones (`hc_*_down_inject`), una tabla PLE de n-gramas de 10,73 GiB y un sidecar MTP (multi-token prediction) fechado el 12/07. Corpus-Lab ha afinado 190 modulos de proyeccion lineal clave (650.117.120 elementos) sobre el checkpoint FP8 del modelo, y ha empaquetado el resultado en GGUF manteniendo una unica cuantizacion: los tensores no afinados (expertos de enrutamiento `ffn_*_exps`, tabla PLE en `IQ4_NL`, atencion fusionada e hiperconexiones, y el sidecar MTP) se toman directamente de los tensores oficiales BF16 de `ggml-org/Qwen4-35B-A3B-GGUF`, mientras que los 190 modulos afinados se portan 1:1 a `Q8_0` (882 tensores, sin NaN ni Inf). Una revision posterior (commit `27d90053`) elimino la doble cuantizacion y unifico la temperatura por defecto interna en 0,3.

La model card no detalla el volumen de tokens de entrenamiento ni la composicion del dataset de afinacion, ni confirma el uso de RLHF o DPO. La innovacion tecnica destacable es la eliminacion de la doble cuantizacion en los tensores criticos y la validacion cruzada en dos plataformas (NVIDIA DGX Spark GB10 y Apple Silicon M4 Max de 128 GB) con mediciones directas sobre los archivos de distribucion.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Lectura comprensiva y extraccion de respuestas en pasajes (estilo KorQuAD).
- Razonamiento matematico de varios pasos, con modos de razonamiento off, low, high y xhigh.
- Generacion de codigo (Python y JavaScript) validada con ejecucion y check oficial de HumanEval.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado).
- Soporte de tool calling y function calling (tag `endpoints_compatible`).
- Capacidades de agente y razonamiento multi-paso mediante el sidecar MTP y los modos de razonamiento.
- Preservacion de nombres propios y identificadores en ingles dentro de texto coreano (36/36 en la prueba de la model card).
- Reduccion de mezcla de caracteres extranjeros en texto largo gracias a la afinacion de pesos, sin harness externo.
- Filtro opcional `harness/korean_guard_client.py` para pipelines batch no streaming que exijan salida casi libre de caracteres extranjeros.

## Casos de uso

- Atencion al cliente en coreano: el modelo mantiene conversaciones multi-turno y reduce la mezcla de caracteres extranjeros (de 16/24 a 10/24 documentos en las pruebas), lo que mejora la coherencia de respuestas en un chat de soporte desplegado con llama.cpp u Ollama.
- Extraccion de respuestas sobre documentacion coreana: con EM de 72,16% y F1 de 90,24 en el subconjunto de KorQuAD 1.0 dev, es adecuado para sistemas de preguntas y respuestas sobre manuales, contratos o bases de conocimiento internas.
- Generacion de codigo en pipelines de CI/CD: con 15/16 en HumanEval (check oficial) y soporte de tool calling, puede integrarse en herramientas de autocompletado o revision de parches para equipos que trabajan en coreano e ingles.
- Asistencia matematica y financiera: los modos de razonamiento permiten resolver problemas de varios pasos; en la prueba de cuatro niveles obtuvo 128/128 en M4 Max, por lo que sirve para calculo de presupuestos o verificaciones contables.
- Despliegue local en estaciones de trabajo Apple Silicon: con Q4_K_M alcanza 68 tok/s de generacion y unos 1150 tok/s de prefill en un M4 Max de 128 GB, lo que permite uso interactivo sin GPU dedicada.
- Procesamiento batch de documentos con control de calidad linguistico: el harness opcional `korean_guard_client.py` filtra caracteres extranjeros en pipelines no streaming donde se exige pureza casi total del texto.
- Traduccion y redaccion asistida coreano-ingles: el modelo preserva identificadores tecnicos en ingles (36/36) y mantiene registro conversacional, util para documentacion bilingue.

## Benchmarks y rendimiento

Resultados publicados en la model card (pesos solos, sin harness), medidos en DGX Spark GB10 con llama.cpp y en M4 Max con la revision inicial Q4_K_M:

| Evaluacion (muestra) | Original FP8 | Korean-FP8 (vLLM) | Korean-GGUF Q4_K_M | Korean-GGUF Q2_K |
|---|---|---|---|---|
| KorQuAD 1.0 dev, EM / F1 (255 de 5774) | 68,63% / 87,49 | 70,59-70,98% / 89,30-89,55 | 72,16% (184/255) / 90,24 | 73,33% (187/255) / 90,04 |
| Belebele coreano, 4 opciones (359) | 78,55% (282/359) | 89,69% (322/359) | 89,69% (322/359) | 89,14% (320/359) |
| Mezcla de caracteres extranjeros, texto largo (24, menor es mejor) | 16/24 | 8-12/24 (23 caracteres) | 10/24 (33 de 24.353 caracteres) | 11/24 (48 de 23.866 caracteres) |
| KoMT-Bench, mezcla en 20 turnos (menor es mejor) | 8/20 | 2-5/20 (19 caracteres) | 4/20 (18 de 15.796 caracteres) | 5/20 (35 de 15.467 caracteres) |
| Nombres propios en ingles preservados (36) | 36/36 | 36/36 | 36/36 | 36/36 |
| Python por instruccion en coreano, off/on (8+8) | 8/8 y 8/8 | 8/8 y 8/8 | 8/8 y 8/8 | 7/8 y 8/8 |
| HumanEval check oficial, off/on (16) | 15/16 y 15/16 | 14/16 y 15/16 | 15/16 y 15/16 | 14/16 y 15/16 |
| Matematicas, valor final sin razonamiento (16) | 14/16 | 16/16 | 16/16 | 11/16 |
| Matematicas, valor final con razonamiento (16) | 15/16 | 15/16 | 15/16 | 14/16 |

Resultados adicionales en M4 Max 128 GB con Q4_K_M (unos 1400 peticiones, 0 errores de servidor):

| Evaluacion | Original FP8 | Korean-FP8 | Korean-GGUF Q4_K_M |
|---|---|---|---|
| Matematicas y razonamiento, 4 niveles (128) | 127/128 | 127/128 | 128/128 |
| JavaScript, off 24 / high 24 | 48/48 | 47/48 | 47/48 |
| Caracteres CJK fuera de parentesis, 130 casos, pp=1,5 | 6120 caracteres (106 casos) | 985 caracteres (83 casos) | 990 caracteres (82 casos, -84%, 0 desbordes) |
| Caracteres CJK fuera de parentesis, 65 casos, temp=0,3 | 1081 caracteres (49 casos) | 273 caracteres (36 casos) | 292 caracteres (35 casos, -73%) |

Advertencia de la model card: las muestras de KorQuAD (255 de 5774) y Belebele (359) son pequenas y presentan varianza; el resultado de Q2_K por encima de Q4_K_M en KorQuAD (3 preguntas de diferencia) debe interpretarse con cautela. En el conjunto completo de 5774 preguntas, el FP8 afinado pasa de 67,44% a 70,09%.

## Requisitos de hardware

- VRAM estimada: Q4_K_M reduce el archivo en 4,69 GiB (-15,3%) respecto a Q2_K; el repositorio completo ocupa 128,3 GB, por lo que cada cuantizacion individual debe consultarse en el arbol de archivos.
- GPU validadas: NVIDIA DGX Spark (GB10) con llama.cpp; en servidor, el repositorio FP8 esta pensado para vLLM, SGLang, H100, H200 y configuraciones de 2x RTX 5090.
- Consumer GPU: la model card indica validacion en "single consumer GPU" con llama.cpp, LM Studio y Unsloth Desktop, sin especificar modelos concretos.
- Apple Silicon: verificado en M4 Max de 128 GB con Homebrew llama.cpp 1.1.1; rendimiento de 68 tok/s en generacion y unos 1150 tok/s de prefill en prompts largos.
- Opciones de despliegue: llama.cpp (con `--load-mode mmap --lazy-mode on -ot per_layer_token_embd=CPU`), LM Studio, Ollama, Unsloth Desktop; para FP8 en servidor, vLLM y SGLang.
- Latencia: no se publican cifras de latencia por token mas alla de los valores de throughput anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-GGUF (este) | 55,5B totales, ~3B activos | No disponible | Belebele 89,69%; KorQuAD EM 72,16% (muestra) | Apache 2.0 | GGUF en HF; FP8 en repo del autor |
| Qwen4-35B-A3B (original, FP8) | 55,5B totales, ~3B activos | No disponible | Belebele 78,55%; KorQuAD EM 68,63% | Apache 2.0 | HF oficial de Qwen |
| Corpus-Lab/Qwen4-35B-A3B-Korean-FP8 | 55,5B totales, ~3B activos | No disponible | Belebele 89,69%; KorQuAD EM 70,59-70,98% | Apache 2.0 | FP8 para vLLM/SGLang |

No se dispone de datos de benchmarks de otros modelos afinados en coreano de tamano comparable en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La mezcla residual de caracteres extranjeros no desaparece: 10/24 documentos largos y 4/20 turnos de KoMT-Bench siguen presentando algun caracter foraneo; el harness opcional solo aplica en pipelines batch no streaming.
- Las cifras de KorQuAD y Belebele proceden de subconjuntos (255 y 359 preguntas) con varianza de muestra pequena; no deben extrapolarse sin validacion propia.
- Q2_K degrada el razonamiento aritmetico sin modo de razonamiento (de 16/16 a 11/16); la model card recomienda Q4_K_M salvo restriccion de memoria.
- Con razonamiento desactivado, el modelo expande calculos intermedios; con `max_tokens=512` puede truncarse. Se recomienda `max_tokens` de 1024 a 2048 o activar el modo de razonamiento.
- La longitud de contexto no se especifica en la informacion disponible; no debe asumirse la del modelo base sin verificacion.
- Los idiomas soportados declarados son solo coreano e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado en la model card; como en cualquier modelo generativo, requiere validacion en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y verificar las condiciones del modelo base Qwen4-35B-A3B.
- La revision inicial Q4_K_M (commit `ecb3cc2`) contenia doble cuantizacion; debe usarse la revision `27d90053` o posterior (hash Q4_K_M `51d5e69d...`).

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF
- Repositorio FP8 del autor: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-FP8
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial del modelo base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Harness de filtrado coreano: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF/blob/main/harness/korean_guard_client.py
