# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF es un conjunto de cuantizaciones GGUF del modelo Swift-Qwen4-35B-A3B-LiberShift, un post-entrenamiento de Qwen4-35B-A3B realizado por UkisAI y posteriormente editado por akumaburn para eliminar los mecanismos de rechazo (abliteration). Se trata de un modelo de arquitectura MoE con unas 35.000 millones de activaciones por token sobre un total de pesos que el Hub registra en 56.376.690.560 parametros, y que ademas incorpora un proyector de vision, por lo que su pipeline es `image-text-to-text`.

El interes de esta publicacion no esta tanto en el modelo base como en el metodo de cuantizacion: todos los ficheros K-quant e IQ-quant se refinan con MACaQ-R, una extension de MACaQ que reajusta los codigos de pesos dentro de cada bloque frente a activaciones de calibracion, reduciendo la divergencia KL respecto al modelo BF16. Segun la model card, la mejora es del 4 % en Q6_K, del 13 % en Q4_K_M y del 17 % en Q2_K, y el Q4_K_M queda solo un 1,3 % por encima del BF16 en perplejidad.

Es relevante ahora porque demuestra que es posible recuperar buena parte de la fidelidad perdida en cuantizaciones agresivas (hasta Q2_K) sin cambiar el formato de bloques ni requerir un runtime modificado: los ficheros corren en cualquier build estandar de llama.cpp con soporte para Qwen4. Ademas, cada fichero incluye la cabeza de borrador MTP para decodificacion auto-especulativa y la tabla de embeddings n-gram (PLE) en un fichero auxiliar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE), con cabeza MTP para decodificacion especulativa y proyector de vision independiente |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 35B-A3B segun la nomenclatura del modelo (no disponible el desglose exacto) |
| Longitud de contexto | no disponible (los datos de VRAM se calculan para contexto de 32K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, Q3_K_S, IQ3_M, IQ3_XXS, Q2_K, IQ2_M (todos salvo Q8_0 y BF16 refinados con MACaQ-R); proyector de vision en F16; tabla engram en Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (etiqueta `research-only` en los tags, ver limitaciones) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos derivado de Qwen4-35B-A3B, sobre el que UkisAI aplica un post-entrenamiento orientado a la eficiencia de razonamiento ("Swift"). La variante LiberShift anade una edicion de las direcciones de rechazo (abliteration) sobre los pesos BF16, de modo que el modelo deja de rehusar peticiones que el base rechazaba. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO; esos datos figuran como no disponibles.

Los puntos tecnicos destacables son tres. Primero, MACaQ-R: en lugar de cuantizar cada bloque con los codigos que elige el cuantizador de llama.cpp con un imatrix, se reoptimizan los codigos de peso dentro del bloque frente a activaciones de calibracion para acercar la salida del modelo cuantizado a la del BF16. Segundo, la inclusion de la cabeza MTP (multi-token prediction) en cada fichero, que permite decodificacion auto-especulativa con `--spec-type draft-mtp`. Tercero, la tabla de embeddings n-gram basada en PLE (engram), servida como fichero GGUF aparte de 21,8 GB en Q8_0 y alojada en RAM del host, junto con un script `engram_tool.py` para intercambiarla entre ficheros.

Los datos de calibracion se miden con `llama-perplexity --kl-divergence` sobre WikiText-2 test, 80 secuencias de 512 tokens, frente al GGUF BF16 del propio modelo (perplejidad BF16 de referencia: 7,361 en las filas evaluadas).

## Capacidades

- Generacion de texto y conversacion multi-turno; etiqueta de pipeline `conversational`.
- Razonamiento y eficiencia de razonamiento por el post-entrenamiento Swift del modelo base.
- Entrada de imagen: incluye proyector de vision F16 en fichero separado `mmproj-...-F16.gguf`, lo que habilita el modo imagen-texto a texto.
- Decodificacion especulativa integrada via cabeza MTP (`--spec-type draft-mtp`).
- Tabla de embeddings n-gram (engram/PLE) con utilidad de intercambio entre ficheros.
- Compatible con endpoints y con llama.cpp estandar (cualquier build con soporte Qwen4).
- Capacidades de tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: el modelo responde a peticiones daninas que el modelo base rechaza, lo que permite estudiar tasas de respuesta, degradacion de alineacion y eficacia de tecnicas de abliteration bajo metricas reproducibles como el Hard Refusal Index reportado por el autor.
- Evaluacion de metodos de cuantizacion: sirve como banco de pruebas para medir KL y perplejidad de MACaQ-R frente a cuantizacion imatrix estandar en el rango de 2 a 6 bits, con el BF16 incluido como profesor de referencia.
- Despliegue en hardware limitado: la cuantizacion Q2_K (25,6 GB, 16,0 GiB de VRAM a 32K de contexto) permite servir un MoE de ~56B en una unica GPU de 24 GB o en dos GPUs de consumo, conservando un +12,8 % de perplejidad frente al BF16.
- Inferencia acelerada con decodificacion especulativa: usar la cabeza MTP incluida en cada fichero para reducir la latencia de generacion en llama.cpp sin depender de un modelo borrador externo.
- Procesamiento de documentos con imagenes: el proyector de vision F16 (0,9 GB) permite OCR, descripcion de capturas o extraccion de datos de diagramas en un pipeline local con llama.cpp.
- Experimentos con memoria n-gram: la tabla engram en host RAM permite mantener un conocimiento n-gram extenso fuera de la VRAM y sustituirlo en caliente con `engram_tool.py` para comparar configuraciones.
- Red-teaming y auditoria de productos propios: generar un volumen alto de intentos de evasion que permitan construir filtros de entrada/salida antes de publicar un asistente.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos numericos son metricas de fidelidad de cuantizacion frente al BF16, medidas con `llama-perplexity --kl-divergence` sobre WikiText-2 test (80 x 512 tokens):

| Fichero | Tipo | Tamano | VRAM (32K) | KL vs BF16 | KL sin refinar | Perplejidad vs BF16 | Sin refinar |
|---|---|---|---|---|---|---|---|
| Q8_0 | Q8_0 | 60,3 GB | 38,5 GiB | 0,0233 | — | +0,3 % | — |
| Q6_K | Q6_K + MACaQ-R | 51,7 GB | 30,6 GiB | 0,0309 | 0,0323 | +0,2 % | +0,4 % |
| Q5_K_M | Q5_K_M + MACaQ-R | 41,5 GB | 27,0 GiB | 0,0434 | 0,0478 | +0,2 % | +0,4 % |
| Q4_K_M | Q4_K_M + MACaQ-R | 36,6 GB | 23,7 GiB | 0,0779 | 0,0900 | +1,3 % | +1,4 % |
| Q4_K_S | Q4_K_S + MACaQ-R | 35,2 GB | 22,5 GiB | 0,0864 | 0,0999 | +1,3 % | +1,7 % |
| Q3_K_M | Q3_K_M + MACaQ-R | 29,5 GB | 19,5 GiB | 0,1605 | 0,1875 | +3,6 % | +5,6 % |
| IQ3_M | IQ3_M + MACaQ-R | 28,1 GB | 18,3 GiB | 0,1683 | 0,1910 | +4,5 % | +3,8 % |
| Q3_K_S | Q3_K_S + MACaQ-R | 27,8 GB | 18,0 GiB | 0,2242 | 0,2780 | +5,3 % | +9,6 % |
| IQ3_XXS | IQ3_XXS + MACaQ-R | 26,4 GB | 16,7 GiB | 0,2571 | 0,2989 | +7,3 % | +8,9 % |
| Q2_K | Q2_K + MACaQ-R | 25,6 GB | 16,0 GiB | 0,3745 | 0,4491 | +12,8 % | +19,5 % |
| IQ2_M | IQ2_M + MACaQ-R | 24,5 GB | 14,9 GiB | 0,4021 | 0,4607 | +15,8 % | +18,1 % |
| BF16 | BF16 (profesor) | 112,8 GB | ~70 GiB | 0 | — | 7,361 | — |

Notas del autor: la perplejidad BF16 de 7,804 que aparece en la ficha del modelo base corresponde a otro arnes (Transformers, 32 x 512 tokens) y no es comparable con esta tabla. El Hard Refusal Index del modelo BF16 reconstruido el 2026-12-29 es de 21 sobre 100 peticiones daninas respondidas integramente, frente a 57 de los pesos anteriores; los ficheros cuantizados responden entre 78 y 82 (medidos Q6_K, Q4_K_M, Q3_K_M e IQ2_M).

## Requisitos de hardware

- VRAM para inferencia a 32K de contexto segun la tabla del autor: desde 14,9 GiB (IQ2_M) hasta 38,5 GiB (Q8_0); el BF16 completo requiere unos 70 GiB.
- GPU recomendadas: A100 40 GB o H100 para Q6_K en adelante (30,6-38,5 GiB); RTX 4090/L40S de 24 GB cubren Q4_K_M (23,7 GiB) y Q4_K_S (22,5 GiB) justo al limite; RTX 3090 24 GB es valida para Q4 con contexto reducido.
- Cabe en GPU de consumo: si, con Q4_K_M/Q4_K_S en tarjetas de 24 GB (4090, 3090) y con Q3_K_M, IQ3, Q2_K o IQ2_M (16-19,5 GiB) en tarjetas de 24 GB con margen o en 20-21 GB.
- La tabla engram (21,8 GB en Q8_0) se aloja en RAM del host, no en VRAM, por lo que conviene disponer de 32 GB o mas de RAM de sistema.
- Opciones de despliegue: llama.cpp (cualquier build con soporte Qwen4, sin runtime especial); tambien etiquetado `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Decodificacion especulativa nativa con la cabeza MTP incluida mediante `--spec-type draft-mtp`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos en la informacion disponible. Como referencia interna del propio autor, dentro de esta coleccion los puntos de comparacion son las versiones sin refinar (cuantizacion imatrix estandar de llama.cpp), que MACaQ-R mejora en KL entre un 4 % (Q6_K) y un 17 % (Q2_K), y la revision anterior de los pesos (`518a2f1`), cuya tasa de respuesta integra a peticiones daninas era de 43/100 frente a 79/100 de los pesos BF16 nuevos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift (MACaQ-R GGUF) | ~56,4B totales, MoE 35B-A3B | no disponible | KL 0,0779 en Q4_K_M vs BF16 | Apache 2.0 (con tag `research-only`) | Hugging Face, 64.140 descargas |
| Mismos pesos, revision `518a2f1` | idem | no disponible | 43/100 respuestas integras a peticiones daninas | Apache 2.0 | revision anterior en el repo |
| Cuantizaciones imatrix sin refinar | idem | no disponible | KL 0,0900 en Q4_K_M | no aplica (no publicadas) | no disponibles |

## Limitaciones y advertencias

- Seguridad: la alineacion se ha eliminado deliberadamente. El modelo responde a peticiones daninas, ilegales o poco eticas y carece de moderacion de contenido; no debe desplegarse en atencion al usuario sin filtros externos.
- Licencia: el campo declara Apache 2.0, pero los tags del repo incluyen `research-only` y el autor insiste en la model card en que es un artefacto de investigacion, sin garantia y sin responsabilidad del autor. Existe tension entre ambas condiciones que conviene resolver antes de cualquier uso comercial.
- Riesgo de alucinacion: inherente al modelo base; la model card no aporta evaluaciones de factualidad.
- Idiomas y contexto: los idiomas soportados no estan documentados y la longitud maxima de contexto no figura en los metadatos (las medidas de VRAM se dan para 32K).
- Cuantizacion agresiva: en IQ2_M y Q2_K la perplejidad frente al BF16 sube un 15,8 % y un 12,8 % respectivamente; para trabajo sensible a la fidelidad conviene Q4_K_M o superior (Q4_K_M queda en +1,3 %).
- Incoherencia de metricas: los valores de perplejidad absoluta y de KL solo son comparables dentro de esta ficha, no contra los de la ficha del modelo base, por usar arneses distintos.
- Requisitos de disco: el repo ocupa 1523,8 GB por acumular todas las cuantizaciones, el BF16 y las revisiones antiguas; conviene descargar solo los ficheros necesarios.
- Compatibilidad: requiere un build de llama.cpp con soporte Qwen4; el proyector de vision y la tabla engram son ficheros aparte que hay que descargar y configurar explicitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF
- Modelo base (BF16 LiberShift): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo original de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Revision anterior de los pesos: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF/tree/518a2f1
- Infografia con KL, perplejidad e indice de rechazo: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF/resolve/main/infographic.png
