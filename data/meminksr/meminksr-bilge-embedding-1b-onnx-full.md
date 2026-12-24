# meminksr/meminksr-Bilge-embedding-1B-ONNX-Full

## Resumen

meminksr-Bilge-embedding-1B-ONNX-Full es un paquete derivado y cuantizado en formato ONNX del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, publicado por el usuario meminksr. Se trata de una variante de cuantizacion completa (INT8 e INT4) que, a diferencia de la cuantizacion dinamica habitual, tambien comprime la tabla de embeddings de 144 000 tokens (~1,13 GB en FP32), reduciendo la huella en disco y en RAM para ejecucion en CPU sin dependencias de PyTorch.

El modelo resuelve el problema de servir un encoder de 1.270 millones de parametros en entornos de CPU con memoria limitada y latencia controlada, manteniendo una calidad de recuperacion practicamente identica a la del modelo original. Es relevante porque permite desplegar recuperacion semantica en turco e ingles con ~1,29 GB de RAM pico (INT8-Full) o ~924 MB (INT4) en una CPU de 8 hilos, ademas de soportar embeddings binarios para busqueda en dos etapas.

La arquitectura subyacente es un transformer encoder tipo Llama con 144 000 tokens de vocabulario; el paquete esta pensado para usar `onnxruntime` y `text-embeddings-inference`, con la licencia TUBITAK Bilge Community 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo Llama (derivado de BILGEM-AI/Bilge-embedding-1B), exportado a ONNX |
| Parametros totales | ~1,27 mil millones (1,27B) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8-Full (`MatMul` + `Gemm` + `Gather` en 8 bits), INT4 (`MatMulNBits` + `GatherBlockQuantized`, `block_size=128`), embeddings binarios (`ubinary`), FP32 e INT8 clasico disponibles en el repo hermano |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | `bilge-community-1.0` (TUBITAK Bilge Community License Agreement, categoria `other`) |
| Formato de pesos | ONNX (`.onnx`), con tokenizer para la libreria `tokenizers` |

## Arquitectura y entrenamiento

El modelo base es un encoder de texto derivado de un transformer tipo Llama con 144 000 tokens de vocabulario, especializado en `sentence-similarity` y `feature-extraction`. El paquete de meminksr no reentrena el modelo: exporta los pesos a ONNX y aplica cuantizacion en dos variantes. La `INT8-Full` cuantiza a 8 bits tanto las proyecciones (`MatMul` y `Gemm`) como la tabla de embeddings (`Gather`), ocupando 1210,58 MB en disco. La `INT4` usa cuantizacion por bloques de tamano 128 (`MatMulNBits` y `GatherBlockQuantized`) y ocupa 643,40 MB, con un pico de RAM de 924,1 MB.

No se dispone de informacion en el material proporcionado sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO en el modelo base. Como innovacion tecnica destacable de este derivado, el `Gather` cuantizado de la tabla de embeddings evita el cuello de botella de memoria que deja la cuantizacion dinamica estandar (que mantiene la tabla en FP32), y la API del repositorio expone codificacion en `float32`, `ubinary` e `int8`, ademas de una funcion `two_stage_search` que filtra en primera fase con distancia de Hamming sobre embeddings binarios y reproyecta con coseno en segunda fase. El autor indica que las metricas se midieron sobre conjuntos TR-MTEB con la regla de prompt oficial de cada modelo.

## Capacidades

- Generacion de representaciones vectoriales densas (`encode_query` y `encode_document`) para similitud semantica y recuperacion de informacion.
- Codificacion en distintos niveles de precision: `float32`, `int8` y `ubinary` (embeddings binarios).
- Busqueda en dos etapas: filtrado rapido por Hamming con embeddings binarios y reordenacion con coseno en `int8`.
- Recuperacion trilingue limitada a turco e ingles segun la tarjeta del modelo.
- Compatibilidad con `text-embeddings-inference` y `endpoints_compatible` segun los tags del repositorio.
- Ejecucion en CPU sin PyTorch, unicamente con `onnxruntime`, `tokenizers` y `numpy`.
- No se indica soporte de tool calling, generacion de codigo, razonamiento, vision ni audio, ya que se trata de un modelo de embeddings.

## Casos de uso

- Recuperacion semantica en turco para documentos legales o administrativos: el modelo permite indexar corpus en turco y consultar por similitud con `encode_query`/`encode_document`, usando la variante INT8-Full para priorizar el equilibrio entre RAM y latencia.
- Busqueda en dos etapas sobre grandes colecciones: codificar los documentos en `ubinary` para un primer filtrado por Hamming y reordenar los candidatos en `int8`, lo que reduce el coste de memoria al no almacenar vectores FP32.
- Despliegue en servidores sin GPU: con 1289,9 MB de RAM pico en INT8-Full y 924,1 MB en INT4, cabe en maquinas modestas y en contenedores con memoria limitada, sin necesidad de instalar PyTorch.
- Indexado multimodal de articulos normativos sanitarios: los ejemplos de la tarjeta muestran consultas sobre vacunacion o hipertension emparejadas con fragmentos informativos, aplicable a bases de conocimiento de salud.
- RAG con recuperacion bilingue turco-ingles: el modelo cubre ambos idiomas y puede actuar como retriever sobre bases documentales mixtas.
- Clasificacion o filtrado por similitud: usar los embeddings como representacion de frases para agrupar o etiquetar preguntas frecuentes y tickets de soporte.
- Evaluacion comparativa de quantizaciones antes de produccion: el paquete incluye scripts de benchmark en el repositorio GitHub para medir latencia, RAM y calidad frente a FP32.

## Benchmarks y rendimiento

Resultados publicados por el autor de este derivado (CPU AMD Ryzen 7 6800H, 8 hilos):

| Modelo / version | Capas cuantizadas | Disco | RAM pico | p50 una consulta (b=1, 64 tokens) | STSb-TR (Spearman) | TQuAD (nDCG@10) |
|---|---|---|---|---|---|---|
| ONNX INT8-Full (por defecto) | `MatMul` + `Gemm` + `Gather` 8 bits | 1210,58 MB (4,00x) | 1289,9 MB (5,63x) | 227,2 ms (4,83x) | 83,54 | 85,78 |
| ONNX INT4 | `MatMulNBits` + `GatherBlockQuantized`, bloque 128 | 643,40 MB (7,52x) | 924,1 MB (7,86x) | 379,7 ms | 84,07 | 85,78 |

Referencias del mismo entorno:

| Modelo / version | Disco | Carga | RAM pico | p50 / p95 (b=1, 64 tokens) | p50 / p95 (b=1, 256 tokens) | Throughput (b=8, 256 tokens) |
|---|---|---|---|---|---|---|
| Bilge-1B PyTorch FP32 (CPU) | 2418,6 MB | 4,98 s | 7261,8 MB | 1096,5 / 1125,2 ms | 1699,8 / 1795,1 ms | 146 tok/s |
| Bilge-1B ONNX FP32 (CPU) | 4838,0 MB | 14,81 s | 4064,6 MB | 392,7 / 405,2 ms | 1507,5 / 1556,0 ms | 171 tok/s |
| Bilge-1B ONNX INT8 (CPU) | 2054,3 MB | 3,53 s | 1353,7 MB | 228,8 / 242,1 ms | 907,3 / no disponible | No disponible |

Los multiplicadores de la primera tabla se calculan frente a las referencias PyTorch FP32 CPU (7261,8 MB de RAM, 1096,5 ms p50) y ONNX FP32 (4837,95 MB de disco). Los datos de p95 y throughput de las variantes Full no aparecen completos en el material disponible.

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente, el paquete esta orientado a CPU con `onnxruntime`; la RAM pico es de 1289,9 MB (INT8-Full) y 924,1 MB (INT4) frente a 4064,6 MB (ONNX FP32) y 7261,8 MB (PyTorch FP32).
- GPU recomendadas: no se proporcionan recomendaciones de GPU en la informacion disponible; el autor documenta cifras en CPU AMD Ryzen 7 6800H de 8 hilos.
- Cabe en hardware consumer: si, en equipos de escritorio y portatiles con al menos ~1,3 GB de RAM libre para INT8-Full o ~0,95 GB para INT4.
- Opciones de despliegue: `onnxruntime` (con `onnxruntime-genai` no mencionado), `text-embeddings-inference` (tag `text-embeddings-inference` del repositorio) y los `endpoints_compatible` indicados en los tags; no se mencionan vLLM, llama.cpp ni Ollama para este paquete.
- Latencia y throughput: 227,2 ms p50 por consulta (b=1, 64 tokens) en INT8-Full y 379,7 ms en INT4; en ONNX INT8 clasico, 228,8 ms p50 con 907,3 ms p95 para 256 tokens y 171 tok/s con ONNX FP32 en b=8, 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| meminksr-Bilge-embedding-1B-ONNX-Full (INT8-Full) | ~1,27B | No disponible | `bilge-community-1.0` | Hugging Face (este repo) | STSb-TR 83,54; TQuAD 85,78; 1289,9 MB RAM pico |
| meminksr-Bilge-embedding-1B-ONNX-Full (INT4) | ~1,27B | No disponible | `bilge-community-1.0` | Hugging Face (este repo) | STSb-TR 84,07; TQuAD 85,78; 924,1 MB RAM pico |
| meminksr/meminksr-Bilge-embedding-1B-ONNX | ~1,27B | No disponible | `bilge-community-1.0` | Hugging Face | ONNX FP32: 4064,6 MB RAM pico, 392,7 ms p50 |
| BILGEM-AI/Bilge-embedding-1B (original) | ~1,27B | No disponible | `bilge-community-1.0` | Hugging Face | PyTorch FP32 CPU: 7261,8 MB RAM pico, 1096,5 ms p50 |

No se dispone en la informacion proporcionada de modelos comparables de terceros con los mismos idiomas y tamano; la comparativa se limita a las variantes del propio ecosistema Bilge.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica como generacion de texto, pero el modelo puede producir recuperaciones erroneas si los umbrales o el `top_k` no se calibran; los datos de STSb-TR y TQuAD muestran una degradacion minima frente a FP32 en las variantes cuantizadas, no en el modelo original.
- Sesgos conocidos: no se proporciona informacion sobre sesgos del modelo base ni sobre la composicion del dataset de entrenamiento.
- Limitaciones de idioma: la tarjeta solo declara turco e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Limitaciones de contexto: la longitud maxima de secuencia no aparece en la informacion disponible.
- Restricciones de licencia: el paquete hereda la licencia `bilge-community-1.0` de TUBITAK Bilge; el uso comercial exige revisar los terminos en bilge.gov.tr/license, y el repositorio no esta afiliado ni respaldado oficialmente por TUBITAK BILGEM.
- Caveat de produccion: la cuantizacion `Gather` del vocabulario puede introducir pequenas perdidas de calidad frente a FP32; el autor recomienda INT8-Full como version principal y INT4 para escenarios de memoria muy restringida, con mayor latencia (379,7 ms frente a 227,2 ms p50).
- Dependencia de `onnxruntime` y del tokenizer separado; no es compatible con cargadores que esperen pesos PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/meminksr/meminksr-Bilge-embedding-1B-ONNX-Full
- Repo hermano (FP32 e INT8 clasico): https://huggingface.co/meminksr/meminksr-Bilge-embedding-1B-ONNX
- Codigo fuente y benchmarks (GitHub): https://github.com/meminksr/bilge-embedding-1b-onnx
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge Community: https://bilge.gov.tr/license
