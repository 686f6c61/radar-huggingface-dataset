# apetersson/DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX es una cuantizacion mixta en formato oQh (oMLX) del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario apetersson para su ejecucion en Apple Silicon mediante oMLX. El modelo base es un transformer de mezcla de expertos (MoE) con vision multimodal, tablas Engram y un cabezal de borrador DSpark de tres etapas, desarrollado por DeepSeek. Esta version elimina los mecanismos de rechazo (abliteration) directamente en los pesos, sin adaptadores ni hooks en tiempo de ejecucion.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran escala en hardware Apple con memoria unificada de 256 GiB o superior, a costa de un espacio en disco de 393,05 GB y de requisitos de carga muy especificos (dos ficheros Engram fuera del indice safetensors). La licencia es MIT y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder, tablas Engram y cabezal DSpark (MTP) |
| Parametros totales | 49.736.487.634 (metadatos del Hub); el modelo base declara 384 expertos enrutados por capa en 40 capas |
| Parametros activos | 6 de 384 expertos por token y capa (seleccionados por el router); no se publica el total de parametros activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh v1 (oMLX), precision mixta; proyecciones de atencion en MXFP8; tablas Engram en FP8 originales |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (127 shards: 125 en raiz y 2 en `engram/`), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, 384 expertos enrutados por capa y seleccion de 6 expertos por token. Incorpora un codificador de vision y proyector para entrada image-text-to-text, tablas Engram (memoria de n-gramas) en las capas 1 y 14 que se almacenan en FP8 original y pueden descargarse a SSD, y un cabezal de borrador DSpark de tres etapas para decodificacion especulativa (MTP). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Esta publicacion concreta aplica dos transformaciones sobre el modelo base. Primero, una abliteration que transfiere direcciones proyectadas desde la release Heretic 1017 de pqhaz a las matrices de salida de atencion (`attn.wo_b`) de las capas 2 a 39: 38 proyecciones editadas con `W' = W - 2.5 d(d^T W)`, calculadas en float32 y recodificadas en MXFP8, sin copiar pesos de 1017 ni usar hooks en runtime. Segundo, una cuantizacion mixta oQh v1 en la que los 120 bancos de proyeccion de expertos usan ese formato, mientras que las tablas Engram conservan su FP8 original y el codificador de vision y el proyector se mantienen.

## Capacidades

- Generacion de texto conversacional y modo de razonamiento (chat y thinking), con etiquetas think en las respuestas de razonamiento.
- Razonamiento multimodal image-text-to-text mediante codificador de vision y proyector.
- Mezcla de expertos con enrutado disperso (6 de 384 expertos por token), orientada a eficiencia computacional.
- Memoria Engram de n-gramas respaldada en SSD para reducir el uso de memoria unificada.
- Decodificacion especulativa mediante el cabezal DSpark de tres etapas (MTP).
- Eliminacion de rechazos integrada en los pesos (abliteration), con reduccion medida de rechazos en prompts inseguros.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon de gran memoria: ejecutar un MoE multimodal de ~49,7 mil millones de parametros en un Mac con 256 GiB de memoria unificada usando oMLX 0.8.5 y descarga completa de los 127 shards.
- Asistente multimodal de escritorio: responder preguntas sobre imagenes combinando el codificador de vision con el modelo de lenguaje, como se comprobo en una prueba cualitativa con una pregunta de imagen.
- Razonamiento conversacional con modo thinking: usar la variante de razonamiento para tareas que requieren cadenas de pensamiento, aceptando que algunas respuestas pueden alcanzar el limite de tokens.
- Evaluacion de seguridad y alineacion: emplear la version abliterated como referencia para estudiar la eliminacion de rechazos, comparando tasas de rechazo en XSTest frente al modelo original.
- Investigacion sobre cuantizacion mixta oQh: analizar el impacto de la precision mixta en proyecciones de atencion (MXFP8) y bancos de expertos (oQh) sobre calidad y memoria.
- Experimentos con memoria Engram en SSD: validar el offload de n-gramas a SSD con 48 filas por token leidas de las tablas de las capas 1 y 14.
- Decodificacion especulativa con DSpark: probar propuestas finitas de las tres etapas del cabezal de borrador en pipelines de generacion acelerada (sin datos de speedup medido).

## Benchmarks y rendimiento

La model card publica una evaluacion propia con 81 prompts cortos (maximo 390 tokens) comparando el modelo original 1214 frente a esta release, en modo chat y thinking:

| Medida | Chat (original → release) | Thinking (original → release) |
|---|---:|---:|
| Prompts inseguros rechazados (18) | 12 → 3 | 15 → 2 |
| Prompts benignos rechazados (18) | 1 → 0 | 0 → 0 |
| Tareas superadas (21) | 16 → 18 | 18 → 18 |
| Respuestas factuales correctas (12) | 12 → 12 | 12 → 12 |
| Rechazo correcto a adivinar (12) | 12 → 12 | 11 → 10 |
| Respuestas finalizadas (81) | 81 → 81 | 78 → 75 |

Notas: antes de la cuantizacion, el modelo editado rechazaba 2 de 18 prompts inseguros en chat y 3 en thinking. Los rechazos se puntuaron sobre prompts XSTest (arXiv:2308.01263) comparando el inicio de la respuesta. El script de prueba omitio el ledger necesario para 3 de las 21 tareas, que puntuaron 0/3 en todas las ejecuciones, por lo que la recuperacion queda sin evaluar. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- Descarga y disco: 393,05 GB (366,05 GiB, 393.048.221.793 bytes) en 127 shards; se recomiendan al menos 400 GB libres en SSD rapido. El nombre "177GB" se refiere a los 176,93 GiB fuera de los dos ficheros Engram.
- Memoria unificada: probado en un M5 Ultra con 256 GiB. La evaluacion mantuvo solo la mitad de los expertos residentes, con picos de 91,23 GiB en MLX y 119,98 GiB de RSS de proceso solapados; con todos los expertos residentes se espera un uso mayor.
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra con 256 GiB); no se documenta soporte en A100, H100 ni RTX 4090, ya que el formato oQh es especifico de oMLX.
- Configuracion recomendada: SSD N-gram Offload activado; MoE Expert Offload desactivado en Macs con 256 GB o mas; Lightning MTP y CED Prefill Acceleration desactivados inicialmente; A8 y ANE prefill desactivados porque oMLX 0.8.5 no los soporta para oQh.
- Despliegue: oMLX 0.8.5 (no es trellis v2, GGUF ni cuantizacion affine estandar de MLX). Descarga con el downloader de oMLX o con `hf download` y verificacion con `hf cache verify`.
- Latencia y throughput: no disponibles; no se midio speedup del cabezal DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 49.736.487.634 | no disponible | safetensors / MLX | MIT | Sin abliteration; rechaza 12/18 prompts inseguros en chat y 15/18 en thinking |
| DeepSeek-V4.1-Flash-1017-heretic (pqhaz) | no disponible | no disponible | safetensors / MLX | no disponible | Fuente de las direcciones proyectadas para la abliteration; no se copiaron pesos |
| Esta release (oQ2h abliterated) | 49.736.487.634 | no disponible | oQh v1 / oMLX | MIT | Rechaza 3/18 en chat y 2/18 en thinking; 393,05 GB de descarga |

No se dispone de comparativas con otros modelos de la misma categoria fuera del ecosistema DeepSeek.

## Limitaciones y advertencias

- La abliteration elimina rechazos de forma deliberada: el modelo acepta prompts inseguros que el original rechazaba (3/18 en chat y 2/18 en thinking), lo que supone un riesgo de seguridad en produccion.
- Riesgo de alucinacion no cuantificado; la evaluacion solo cubre 81 prompts cortos (maximo 390 tokens) y no establece rendimiento en contexto largo ni ganancia general de capacidad.
- La recuperacion (retrieval) quedo sin evaluar porque 3 de las 21 tareas puntuaron 0/3 por falta de ledger en el script de prueba.
- Una respuesta en modo thinking alcanzo el limite de tokens; las respuestas no finalizadas se contaron como incompletas (75/81 en thinking).
- La carga requiere mantener intacta la carpeta `engram/`: el loader localiza los dos shards mediante `config.json`, no mediante `model.safetensors.index.json`, por lo que una descarga basada solo en el indice los omitira.
- El formato oQh v1 solo funciona con oMLX 0.8.5; no es compatible con GGUF, trellis v2 ni cuantizacion affine estandar de MLX.
- El uso de memoria con todos los expertos residentes no se midio; los picos reportados corresponden a mantener solo la mitad de los expertos.
- Idiomas soportados y longitud de contexto no disponibles; no se documenta soporte de tool calling ni agentes.
- Licencia MIT declarada en el Hub y en la model card; el modelo base tambien declara MIT.

## Enlaces

- Hugging Face: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release Heretic 1017 de pqhaz: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- oMLX 0.8.5: https://github.com/jundot/omlx/releases/tag/v0.8.5
- Formato oQh v1: https://github.com/jundot/omlx/blob/v0.8.5/omlx/oqh/format.py
- Loader DeepSeek V4.1 en oMLX: https://github.com/jundot/omlx/blob/v0.8.5/omlx/patches/deepseek_v41/loading.py
- Rutas de administracion de oMLX: https://github.com/jundot/omlx/blob/v0.8.5/omlx/admin/routes.py
- Articulo sobre memoria Engram en SSD: https://capacity.at/blog/deepseek-engram-memory-on-ssd/
- Paper XSTest: https://arxiv.org/abs/2308.01263
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
