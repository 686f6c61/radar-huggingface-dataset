# ctrltokyo/privacy-filter-ane-engram

## Resumen

`privacy-filter-ane-engram` es un conjunto de pesos precompilados para el Apple Neural Engine (ANE) que implementa una cascada rápida de detección y redacción de información personal identificable (PII). Lo desarrolla el usuario `ctrltokyo` y está destilado del modelo `openai/privacy-filter` (1,5B parámetros, arquitectura MoE, licencia Apache 2.0), que actúa como profesor.

El modelo resuelve el problema de filtrar PII en flujos de texto con latencia muy baja en Apple Silicon: las peticiones limpias y la PII de alta confianza se resuelven directamente en el ANE (unos 0,53 ms en HTTP con concurrencia 1), mientras que los fragmentos ambiguos se derivan al modelo profesor de 1,5B con control de recall mediante predicción conforme. La arquitectura es una red de 3 capas ALiBi-CCA con cabecera BIOES de 33 clases más una 34.ª cabecera de "Feeling-of-Knowing" desacoplada, complementada con una tabla de memoria Engram bidireccional de n-gramas.

Es relevante porque demuestra una técnica de destilación orientada a hardware específico (ANE) con un modelo de solo 69,0M parámetros totales (1,90M activos en el backbone FP16) que alcanza un F1 de cascada del 99,961% frente al profesor de 1,5B, con un peso en disco de unos 172 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3 capas ALiBi-CCA (C=256, FF=512, atención de ventana 256 con 4 cabezas) + 2 puertas contextuales FactorEngram/Chorus por base (D_mem=64) + cabecera BIOES de 33 clases + 34.ª cabecera FoK (Feeling-of-Knowing) desacoplada |
| Parametros totales | 69,0M (1,90M activos en backbone ANE FP16 + 67,1M en tabla Engram de n-gramas bidireccional) |
| Parametros activos | No aplica en el sentido MoE; el backbone activo es de 1,90M parámetros |
| Longitud de contexto | Ventana de atención de 256 tokens; el modelo profesor procesa fragmentos de ±256 tokens en la cascada |
| Tipos de cuantizacion | FP16 (backbone y embeddings), INT8 por fila con escala FP16 (tabla Engram, cuantización sin pérdida) |
| Idiomas soportados | Inglés (en), japonés (ja), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlmodelc` (grafos MIL/FP16 para ANE), `pf_screener_emb.f16`, `pf_screener_engram.q8`, `pf_screener_canon.u32`, `pf_screener.json` |

## Arquitectura y entrenamiento

El modelo es una red de clasificación de tokens (token-classification) diseñada para ejecutarse en el Apple Neural Engine mediante `AppleNeuralEngine.framework` (`pf_ane.m`), evitando la sobrecarga del runtime de CoreML. Consta de un backbone de 3 capas ALiBi-CCA con atención de ventana de 256 tokens y 4 cabezas, dos puertas contextuales FactorEngram/Chorus por base con dimensión de memoria 64, una cabecera BIOES de 33 clases que cubre 8 categorías de PII y una 34.ª cabecera desacoplada de tipo Feeling-of-Knowing que decide si el fragmento debe derivarse al profesor. Incluye además un prior de entrada plegado de `[200064, 256]` en FP16 (proyección de embeddings del profesor) y un prior ortográfico de 24 dimensiones (bytes, caracteres, script, entropía) con coste cero en tiempo de ejecución.

El tokenizador es `o200k_base` con compresión canónica NFKC y en minúsculas de 200.064 a 144.158 IDs para el hashing de Engram. El corpus de destilación comprende 45,4M tokens etiquetados por el profesor (Wikipedia EN/JA, FineWeb-Edu, ai4privacy, logs, SQL, código y haystacks) más 24.000 documentos contrafactuales de fronteras duras generados con `ArtDistill`. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Detección y redacción de PII en 8 categorías: `account_number`, `private_address`, `private_date`, `private_email`, `private_person`, `private_phone`, `private_url` y `secret`, con 33 estados BIOES.
- Clasificación de tokens (NER) con etiquetado BIOES exacto.
- Cascada de dos niveles: salida directa en ANE para tráfico limpio y PII de alta confianza, derivación al profesor de 1,5B para fragmentos ambiguos.
- Control de recall mediante predicción conforme con umbrales calibrados (`ultra`, `strict`, `fast`).
- Soporte multilingüe limitado a inglés, japonés y etiqueta multilingüe.
- Ejecución en Apple Silicon mediante Apple Neural Engine y, junto con el motor `pf`, en GPU Metal y CPU SME2.
- Servidor HTTP/1.1 de redacción integrado en la herramienta `pf` (`./pf --serve 8080`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Redacción de PII en pasarelas HTTP de alta concurrencia: el modelo atiende hasta 2.600 req/s con concurrencia 32 en Apple M4 Max, resolviendo en el ANE el tráfico limpio (0,53 ms con concurrencia 1) y derivando solo los fragmentos ambiguos al profesor de 1,5B.
- Anonimización previa al envío de datos a APIs de terceros: el filtro intercepta correos, teléfonos, direcciones y secretos antes de que el texto salga del entorno local, con F1 de cascada del 99,961% frente al profesor.
- Procesamiento de logs y consultas SQL: el corpus de destilación incluye logs, SQL y código, por lo que el modelo está entrenado para detectar PII en esos formatos además de texto natural.
- Cumplimiento normativo en flujos de atención al cliente: la redacción de entidades como `private_person` o `private_email` permite almacenar transcripciones sin datos personales, con umbrales conformes ajustables (`strict`, `fast`).
- Detección de secretos en repositorios y pipelines: la categoría `secret` cubre credenciales y claves, aunque con el F1 más bajo del conjunto (74,55% en modo autónomo).
- Filtrado en dispositivos Apple sin conexión: al ejecutarse en ANE con unos 172 MiB en disco, es viable en portátiles y equipos de sobremesa con Apple Silicon sin GPU dedicada.
- Evaluación de modelos de privacidad: la cascada con cabecera FoK y predicción conforme sirve como referencia para estudiar destilación con control de recall en hardware específico.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test de 8.183 documentos no vistos (21.733 spans, estrictamente reservados), comparada con el profesor congelado `openai/privacy-filter` de 1,5B:

| Modo | F1 de cascada (vs 1,5B) | Recall de spans | FP en limpio (`Clean_ANE`) | PII directa en ANE (`FoK`) | Documentos 100% en ANE |
|---|---:|---:|---:|---:|---:|
| `strict` (por defecto) | 99,961% | 99,931% | 29,94% (72,5%) | 5,7% | 35,6% (al 55% de PII) |
| `fast` | 99,906% | 99,844% | 21,14% (79,8%) | 10,3% | 41,6% (al 55% de PII) |

F1 autónomo del modelo ANE (1,9M + Engram, sin profesor): 89,62% global, con `private_email` 95,97%, `private_phone` 93,28%, `private_date` 93,22%, `private_url` 92,41%, `account_number` 91,84%, `private_address` 87,79%, `private_person` 87,18% y `secret` 74,55%. La cuantización INT8 de la tabla Engram (66 MiB frente a 268 MiB en FP32) tiene un delta de F1 de +0,01%. La paridad PyTorch FP32 frente a CoreML FP16 es de `mean_diff = 0,0016` con 100,000% de acuerdo en el argmax de 33 clases.

Rendimiento en Apple M4 Max (High Power Mode, ejecuciones emparejadas):

| Carga | `pf_orig` (SME2+int8) | `./pf --no-screen` (Metal+SME2) | `./pf` (`strict`) | `./pf --screen-mode fast` |
|---|---:|---:|---:|---:|
| HTTP C=1 limpio | 17,68 ms | 7,49 ms | 0,53 ms (33×) | 0,54 ms (33×) |
| HTTP C=32 limpio | 465 req/s (67,7 ms) | 936 req/s (33,9 ms) | 2.369 req/s (5,8 ms, 5,09×) | 2.600 req/s |

Grafos ANE: `B=1` a 0,30 ms (HTTP C=1) y `B=16` a 4,48 ms (0,91M tok/s brutos en ANE).

## Requisitos de hardware

- Ejecución nativa en Apple Neural Engine (Apple Silicon: se cita Apple M4 Max en los benchmarks). No hay datos de VRAM para GPU convencionales.
- Huella en disco de unos 172 MiB: `pf_screener_emb.f16` (98 MiB), `pf_screener_engram.q8` (66 MiB), `pf_screener_b{1,16}.mlmodelc` (7,6 MiB), `pf_screener_canon.u32` (782 KiB) y `pf_screener.json`.
- Requiere además el checkpoint base de 1,5B de `openai/privacy-filter` y el tokenizador `o200k_base` en `./model` para el modo cascada completo.
- Despliegue mediante la herramienta `pf` (repositorio `alexandernicholson/pf`), con servidor HTTP/1.1 (`./pf --serve 8080`) o CLI (`./pf "texto"`).
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,53 ms en HTTP C=1 limpio y hasta 2.600 req/s en HTTP C=32 limpio en M4 Max.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `privacy-filter-ane-engram` | 69,0M totales (1,90M activos) | Ventana de 256 tokens | F1 de cascada 99,961% vs profesor; F1 autónomo 89,62% | Apache 2.0 | Hugging Face, requiere `pf` y ANE |
| `openai/privacy-filter` (profesor) | 1,5B (MoE) | No disponible | Referencia de la cascada; 33 estados BIOES en 8 categorías | Apache 2.0 | Hugging Face |
| `pf_orig` (motor `pf` sin cribado ANE) | No disponible | No disponible | 17,68 ms HTTP C=1; 465 req/s HTTP C=32 | No disponible | Repositorio `pf` |

No se dispone de datos de otros modelos de detección de PII en la información proporcionada.

## Limitaciones y advertencias

- El F1 autónomo sin profesor es del 89,62%, con `secret` en 74,55% y `private_person` en 87,18%; para producción se recomienda el modo cascada con el profesor de 1,5B.
- La ventana de atención es de 256 tokens; los documentos largos se procesan por fragmentos y los ambiguos se derivan al profesor.
- Los umbrales conformes se calibraron con `calib.bin` reservado; los modos `fast` y `strict` intercambian recall por tasa de falsos positivos (21,14% frente a 29,94% en `Clean_ANE`).
- Cobertura lingüística limitada a inglés y japonés (más etiqueta multilingüe); no hay evaluación publicada en castellano.
- Dependencia de hardware Apple Silicon y del framework `AppleNeuralEngine`; no hay soporte documentado para GPU NVIDIA ni otros aceleradores.
- El modelo está destilado de `openai/privacy-filter`; hereda los sesgos y errores de etiquetado del profesor en las 8 categorías de PII.
- Riesgo de alucinación en la clasificación de entidades ambiguas, mitigado parcialmente por la cabecera FoK y la derivación al profesor, pero no eliminado.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso de licencia; conviene revisar las obligaciones del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente sin validación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/ctrltokyo/privacy-filter-ane-engram
- Modelo base: https://huggingface.co/openai/privacy-filter
- Repositorio de la herramienta `pf`: https://github.com/alexandernicholson/pf
