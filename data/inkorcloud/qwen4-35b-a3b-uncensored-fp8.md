# inkOrCloud/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Qwen4-35B-A3B-Uncensored-FP8 es una cuantizacion en FP8 del modelo multimodal Qwen4-35B-A3B-Uncensored, una variante "abliterated" (sin el alineamiento de rechazo) del Qwen4-35B-A3B original de Alibaba Qwen. Lo publica el usuario independiente inkOrCloud y sigue exactamente el formato de cuantizacion W8A8 del Qwen4-35B-A3B-FP8 oficial, lo que facilita su integracion en infraestructuras que ya sirven la version oficial cuantizada.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 256 expertos enrutados por capa, disenado para tareas de imagen-a-texto (vision-language) y generacion de texto. El nombre comercial indica 35B parametros totales y 3B activos, aunque el recuento real de safetensors asciende a 56.823.261.843 parametros, probablemente por la inclusion de la torre de vision, la tabla PLE y el modulo MTP.

Es relevante para desarrolladores que necesitan un modelo multimodal de gran contexto con coste de inferencia bajo (3B activos) y sin las restricciones de rechazo del modelo base, desplegable en vLLM con decodificacion especulativa MTP y cuantizacion FP8 para reducir huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision, atencion full/linear, shared experts, PLE y modulo MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun nombre comercial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN W8A8 (weight_block_size [128,128], activacion dinamica); pesos no cuantizados en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16/FP32 mixto) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas en el modelo de lenguaje (indices 0..39 segun los nombres de pesos), 256 expertos enrutados por capa y expertos compartidos (shared experts). Incorpora atencion full y linear, mezcladores de hiper-conexion (hyper-connection mixers), una tabla de lookup PLE (probablemente "parallel lookup embedding" o similar) con 128 shards, y un modulo MTP (multi-token prediction) que permite decodificacion especulativa. Ademas incluye una torre de vision para entrada de imagenes, lo que lo convierte en un modelo image-text-to-text.

La cuantizacion FP8 aplica W8A8 solo a los expertos enrutados del MoE (tanto en el modelo de lenguaje como en el modulo MTP) y a la tabla PLE; el resto de pesos (atencion, expertos compartidos, routers, torre de vision, embeddings y lm_head) se mantienen en BF16/FP32. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo original; la variante "uncensored/abliterated" implica que se ha eliminado la capa de rechazo mediante tecnicas de abliteracion, pero no se detalla el procedimiento.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, VQA, OCR y razonamiento visual.
- Generacion de codigo y matematicas (heredado del modelo base Qwen4).
- Soporte de tool calling / function calling (integrado via reasoning parser `qwen4` en vLLM).
- Razonamiento agéntico y multi-step (modo thinking con etiquetas think, segun el parser de razonamiento).
- Decodificacion especulativa MTP para acelerar inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "uncensored": sin rechazo de contenido, lo que amplia el rango de respuestas pero elimina salvaguardas.

## Casos de uso

- Atencion al cliente multimodal: gestion de conversaciones con imagenes adjuntas (capturas, documentos, productos) gracias a la torre de vision y al contexto multi-turno.
- Analisis de documentos y OCR: extraccion de texto y razonamiento sobre imagenes de facturas, formularios o capturas, con salida estructurada mediante tool calling.
- Generacion de codigo en produccion: integracion en pipelines CI/CD usando el parser de razonamiento `qwen4` y function calling para invocar herramientas de build y test.
- Asistentes agenticos multi-paso: el modulo MTP y el modo thinking permiten planificacion y ejecucion de tareas con varias llamadas a herramientas.
- Investigacion en seguridad y alineamiento: al ser una variante abliterated, sirve para estudiar el comportamiento sin rechazo y comparar con el modelo alineado.
- Despliegue en vLLM con FP8: reduccion de memoria frente a BF16 manteniendo los expertos enrutados en precision baja, adecuado para servir en GPUs con memoria limitada.
- Prototipado de aplicaciones vision-language: el formato image-text-to-text permite construir demos de VQA y captioning sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 60,2 GB; con FP8 en expertos y BF16 en el resto, se estima un minimo de ~64 GB de VRAM para cargar los pesos, mas overhead de KV cache.
- GPU recomendadas: H100 80 GB, A100 80 GB, o multiples GPUs consumer con tensor parallelism.
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB); requeriria varias (por ejemplo, 3-4 RTX 4090 con tensor parallel) o cuantizacion adicional.
- Opciones de despliegue: vLLM (recomendado, con `--trust-remote-code`, `--enable-prefix-caching`, `--reasoning-parser qwen4` y `--speculative-config` para MTP); llama.cpp/Ollama no soportan FP8 nativo de forma directa.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP con 3 tokens deberia mejorar el throughput frente a decodificacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FP8 (este) | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B (nominal) | no disponible | Apache 2.0 | Hugging Face (oficial) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B (nominal) | no disponible | Apache 2.0 | Hugging Face (BF16) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored/abliterated", no aplica rechazo de contenido: puede generar material danino, sesgado o ilegal; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no documentados; el rendimiento multilingue puede diferir del modelo base.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en contextos largos sin verificacion.
- La cuantizacion FP8 solo cubre expertos enrutados y PLE; el resto en BF16/FP32 aumenta el uso de memoria respecto a una cuantizacion completa.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion comunitaria.
- El recuento real de parametros (56,8B) difiere del nominal (35B), lo que puede afectar a estimaciones de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/inkOrCloud/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de cuantizacion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
