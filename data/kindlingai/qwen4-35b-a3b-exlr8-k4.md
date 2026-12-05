# kindlingai/Qwen4-35B-A3B-exlr8-k4

## Resumen

Qwen4-35B-A3B-exlr8-k4 es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B, publicada por el usuario kindlingai bajo el esquema propietario EXLR8. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, capaz de procesar entradas de imagen y texto.

La contribucion de esta publicacion no es el modelo en si, sino el empaquetado: aplica un esquema de cuantizacion basado en trellis (EXLR8, con anchuras K4 en los 256 expertos enrutados de las capas 0-39) que reduce la huella en VRAM a unos 21,84 GB de pesos residentes en GPU, manteniendo el tronco denso, los expertos compartidos, el vocabulario y la torre de vision en BF16. Incluye ademas una tabla de embeddings por capa (PLE) en FP8 E4M3 de 20,48 GB que se transmite desde el host sin ocupar VRAM.

Es relevante para quienes necesiten desplegar un modelo multimodal de gran tamano en hardware mas modesto que el requerido por el modelo original en BF16, aceptando una perdida de fidelidad medida y documentada por el autor. El repo ocupa 1,2 GB en Hugging Face (pesos parciales), aunque la descarga completa asciende a unos 44,93 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de vision y MTP drafter nativo |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | ~3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de serving con Tessera) |
| Tipos de cuantizacion | EXLR8 K4 (trellis 4 bits) en expertos enrutados; BF16 en tronco denso, expertos compartidos, vocabulario y vision; FP8 E4M3 en tabla PLE |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dense/exlr8-extra-vision.safetensors, dense/exlr8-mtp.safetensors, ple-fp8-00001..00005-of-00005.safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados distribuidos en 40 capas (0-39), segun la descripcion del manifest de cuantizacion. Incorpora una torre de vision para entrada de imagen, expertos compartidos y un drafter MTP (multi-token prediction) nativo para decodificacion especulativa. La publicacion cuantizada conserva el tronco denso, los expertos compartidos, el vocabulario y la torre de vision en BF16, mientras que los expertos enrutados se comprimen a 4 bits mediante trellis con anchura K4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. El autor documenta la verificacion de calidad mediante divergencia KL en FP64 contra el modelo BF16 de referencia sobre el vocabulario completo de 248.320 tokens: KL de 0,061229 con Top-1 del 92,36% y Top-5 del 99,47% en un conjunto multi-dominio de 327.600 tokens; KL de 0,060885 con PLE en BF16; y KL de 0,034835 con Top-1 del 92,56% en WikiText-2. La tabla PLE se sirve en FP8 E4M3 desde el host (20,48 GB) sin consumo de VRAM.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes mediante torre de vision dedicada.
- Razonamiento multi-paso con modo de esfuerzo de razonamiento configurable (default-reasoning-effort high en el ejemplo de serving).
- Decodificacion especulativa mediante drafter MTP nativo.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de servir con multiples slots concurrentes (4 en el ejemplo) y KV cache en FP8.
- Tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede procesar capturas, diagramas o paginas escaneadas junto con texto gracias a su pipeline image-text-to-text, adecuado para extraccion de informacion estructurada.
- Asistencia tecnica multilingue en ingles y chino: conversaciones multi-turno con contexto de hasta 65.536 tokens, util para soporte en productos con base de usuarios en ambos idiomas.
- Despliegue en hardware con VRAM limitada: con ~21,84 GB de pesos residentes en GPU, cabe en una unica GPU de 24 GB o en configuraciones de 48 GB, permitiendo servir un MoE de 35B donde el modelo BF16 no cabria.
- Procesamiento por lotes de imagenes y texto: la decodificacion especulativa via MTP y los 4 slots concurrentes permiten throughput razonable en tareas de clasificacion o resumen de contenido visual.
- Razonamiento con esfuerzo configurable: el parametro de esfuerzo de razonamiento permite ajustar latencia frente a profundidad segun la tarea, util en pipelines donde solo algunas consultas requieren razonamiento profundo.
- Evaluacion de tecnicas de cuantizacion: el paquete incluye metricas KL y checksums SHA256, lo que lo hace util como referencia reproducible para investigacion en compresion de MoE.
- Servicio local con Tessera: el ejemplo de serving con tesserax permite levantar un endpoint compatible en 127.0.0.1:8080 para prototipado sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta metricas de fidelidad de cuantizacion (divergencia KL y Top-1/Top-5) frente al modelo BF16, no rendimiento en tareas estandar como MMLU, HumanEval o GSM8K.

| Metrica de fidelidad | KL | Top-1 | Top-5 |
|---|---|---|---|
| Multi-dominio 80x4096 (FP8 PLE) | 0,061229 | 92,36% | 99,47% |
| Multi-dominio 80x4096 (BF16 PLE) | 0,060885 | 92,42% | 99,46% |
| WikiText-2 64x4096 | 0,034835 | 92,56% | 99,82% |

## Requisitos de hardware

- VRAM estimada para inferencia: ~21,84 GB de pesos residentes en GPU; la tabla PLE (20,48 GB) se transmite desde el host sin ocupar VRAM.
- Descarga total: ~44,93 GB.
- GPU recomendadas: no disponible de forma explicita; por huella, una GPU de 24 GB (RTX 4090, L4) o superior (A100 40/80 GB, H100) es suficiente para los pesos, con margen para KV cache en FP8.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) por capacidad de pesos, sujeto a la memoria adicional para KV cache y contexto.
- Opciones de despliegue: el autor documenta Tessera (tesserax) como runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-exlr8-k4 | 35B totales / ~3B activos | 65.536 | EXLR8 K4 (4 bits) | Apache 2.0 | Hugging Face (este repo) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad respecto al BF16: Top-1 del 92,36% en el conjunto multi-dominio implica que aproximadamente 1 de cada 13 predicciones top-1 difiere del modelo de referencia.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Dependencia de un runtime propietario (Tessera) y de un esquema de cuantizacion no estandar (EXLR8); no hay confirmacion de compatibilidad con vLLM, llama.cpp u otros motores.
- El repo de Hugging Face ocupa 1,2 GB, pero la descarga completa requiere ~44,93 GB, lo que puede sorprender en entornos con cuotas.
- La tabla PLE se transmite desde el host, lo que introduce dependencia de ancho de banda de host a GPU y puede afectar la latencia.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo.
- Uso comercial permitido por Apache 2.0, pero conviene verificar la licencia del modelo base y las condiciones del esquema EXLR8 en el repositorio del autor.
- Modelo publicado en diciembre de 2026 con 0 descargas y 0 likes: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio EXLR8: https://github.com/kindlingai/exlr8
