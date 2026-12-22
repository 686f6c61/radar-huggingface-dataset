# halt95/ThinkingCap-Qwen4-35B-A3B-W4A16-Merlin

## Resumen

ThinkingCap-Qwen4-35B-A3B-W4A16-Merlin es una cuantizacion INT4 (W4A16) del modelo ThinkingCap-Qwen4-35B-A3B de BottleCap AI, un fine-tune del Qwen4-35B-A3B de Qwen: un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos y capacidad de vision. La cuantizacion la publica el usuario halt95 y esta pensada para ejecutarse con el motor de inferencia Merlin (version 3.0.3.1), tambien de halt95, con un drafter DFlash2 para decodificacion especulativa.

El checkpoint ocupa 42,3 GiB en disco y permite servir el contexto completo de 1.048.576 tokens (1M) sobre dos o cuatro GPU RTX 3090 de 24 GB, lo que lo convierte en una opcion relevante para desplegar modelos MoE de gran contexto en hardware Ampere de consumo o gama profesional asequible. Incluye cuantizacion selectiva: los expertos enrutados van en INT4 g128 simetrico con rotacion Hadamard, la tabla de embeddings n-gram (PLE, 20.000 millones de parametros) en FP8 E4M3 en RAM del host, y el resto de componentes en BF16.

La licencia es Apache-2.0, igual que el modelo base, y el pipeline declarado es image-text-to-text, con soporte de vision. El modelo esta etiquetado unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 30 capas Gated DeltaNet + 10 capas de atencion completa, con torre de vision y cabeza MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 (INT4 g128 simetrico con rotacion Hadamard en expertos enrutados), FP8 E4M3 en tabla PLE, BF16 en el resto; KV cache en FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria vllm, formato compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros totales y 3B activos, con 256 expertos enrutados por capa a lo largo de 40 capas. La arquitectura combina 30 capas de Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de atencion completa, lo que permite sostener ventanas de 1M tokens con un coste de atencion reducido. Ademas incorpora una tabla de embeddings n-gram (PLE) de 20.000 millones de parametros, una torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa.

La cuantizacion W4A16 de Merlin aplica INT4 con grupo de 128 y rotacion Hadamard a los 256 expertos enrutados de las 40 capas; los expertos compartidos, la torre de vision, el `lm_head`, las capas DeltaNet y de atencion completa, y la cabeza MTP se mantienen en BF16. La tabla PLE se guarda en FP8 E4M3 y reside en RAM del host durante el servicio (19 GiB). La KV cache usa FP8 con escalas calibradas sobre ThinkingCap. El checkpoint esta etiquetado con `mtp`, `speculative-decoding` y `fp8-kv`, y el motor Merlin emplea un drafter DFlash2. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think), con niveles de esfuerzo configurables; los benchmarks se reportan con effort high.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision.
- Generacion de codigo y matematicas (capacidad heredada del modelo base Qwen4, aunque sin benchmarks publicados en esta ficha).
- Contexto largo de hasta 1M tokens, habilitado por la mezcla de capas DeltaNet y atencion completa.
- Decodificacion especulativa mediante cabeza MTP y drafter DFlash2 en el motor Merlin.
- Servidor compatible con la API de OpenAI a traves de Merlin.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar hasta 1M tokens en una sola pasada, lo que permite resumir, extraer datos o responder preguntas sobre libros completos, expedientes o bases de codigo sin trocear el contexto.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de facturas, formularios escaneados o capturas de pantalla combinando vision y razonamiento sobre texto largo.
- Asistentes de investigacion con razonamiento extendido: el modo thinking con effort alto permite tareas de analisis multi-paso donde interesa una cadena de razonamiento explicita antes de la respuesta.
- Despliegue en infraestructura de gama Ampere: con 2 o 4 RTX 3090 de 24 GB se obtiene un servidor OpenAI-compatible con 1M de contexto, adecuado para equipos con hardware de consumo o estaciones de trabajo.
- Generacion de codigo asistida en repositorios grandes: el contexto de 1M tokens permite incluir varios ficheros del proyecto en el prompt para tareas de refactorizacion o explicacion de codigo.
- Servicio de inferencia por lotes: con 8 streams concurrentes a 4K de prompt el motor reporta 881 tok/s (2 GPU) y 1.012 tok/s (4 GPU), cifras utiles para pipelines de generacion masiva.
- Prototipado de agentes con vision: la combinacion de torre de vision, contexto largo y API compatible con OpenAI facilita experimentar con agentes que leen pantallas o documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de inferencia del motor Merlin, con thinking on y effort high:

| GPUs | Decode, un stream (4K / 1M) | 8 streams a la vez | Prefill (32K en frio) | Contexto maximo |
|---|---|---|---|---|
| 4x RTX 3090 | 253,4 / 284,9 tok/s | 1.012,2 tok/s | 15.920 tok/s | 1M |
| 2x RTX 3090 | 241,7 / 273,9 tok/s | 881,0 tok/s | 10.309 tok/s | 1M |

Los 8 streams concurrentes corresponden a prompts de 4K tokens. Los layouts empleados son 2x TP2+EP y 4x TP2xPP2+EP.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 42,3 GiB en disco; no cabe en una sola GPU de 24 GB. Se ha probado en 2x RTX 3090 (24 GB) y 4x RTX 3090 (24 GB).
- Pool de KV cache: 1.477.361 tokens con 2x RTX 3090 y 4.644.803 tokens con 4x RTX 3090, ambos con contexto maximo de 1M.
- RAM del host: 69 GiB disponibles, de los cuales 19 GiB corresponden a la tabla n-gram (PLE) que reside en RAM durante el servicio.
- Disco: 42,3 GiB para el checkpoint, mas el motor y las caches.
- Requisito de red: P2P funcional entre GPUs (`nvidia-smi topo -p2p r` debe mostrar `OK`).
- GPU recomendadas: RTX 3090 (Ampere, sm86) en configuracion de 2 o 4 unidades; el autor enlaza una matriz de hardware para otras tarjetas.
- Despliegue: el checkpoint esta disenado para el motor Merlin 3.0.3.1 (repositorio `halt95/merlin-engine`), que expone un servidor compatible con OpenAI en `127.0.0.1:8000`. No se menciona soporte para vLLM estandar, llama.cpp, Ollama ni TGI, aunque la libreria declarada es vllm y el formato es compressed-tensors.
- Latencia y throughput: ver la tabla de benchmarks de inferencia anterior.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros (total / activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-W4A16-Merlin | 35B / 3B (MoE) | 1M | Apache-2.0 | Hugging Face, motor Merlin |
| ThinkingCap-Qwen4-35B-A3B (base) | 35B / 3B (MoE) | no disponible | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (modelo original) | 35B / 3B (MoE) | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada otros modelos comparables de terceros.

## Limitaciones y advertencias

- El modelo esta etiquetado solo en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- No hay benchmarks de calidad publicados para esta cuantizacion ni para el modelo base en la informacion disponible, por lo que no se puede cuantificar la perdida de precision frente a BF16.
- La cuantizacion W4A16 con rotacion Hadamard es especifica del motor Merlin; usarla con otros motores puede no funcionar o degradar el rendimiento.
- Requiere P2P funcional entre GPUs y al menos dos tarjetas de 24 GB; no es desplegable en una sola GPU de consumo.
- La tabla PLE (19 GiB) reside en RAM del host, lo que exige 69 GiB de RAM disponible y anade dependencia de memoria del sistema.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni datos de entrenamiento del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del motor Merlin por separado.
- El modelo tiene solo 56 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/ThinkingCap-Qwen4-35B-A3B-W4A16-Merlin
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.1/benchmarks/2026-12-21/ThinkingCap-Qwen4-35B-A3B-BENCH-CARD.md
- Changelog: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.1/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.3.1/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/ThinkingCap-Qwen4-35B-A3B-W4A16-Merlin/blob/main/LICENSE
