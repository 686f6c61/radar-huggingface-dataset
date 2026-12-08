# LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15-ninfer-FP8

## Resumen

Este repositorio contiene un paquete de inferencia en formato nativo `ninfer` del modelo `Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15`, publicado por LTM-Lab. Se trata de una cuantización en FP8 (con escalado por filas) del modelo base del mismo autor, que a su vez deriva del modelo de DavidAU `Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored`, al que se le añade la denominada memoria episódica V15, una técnica que no requiere reentrenamiento. El paquete incluye el modelo de texto en FP8, el codificador de visión, decodificación especulativa MTP por defecto, un borrador DFlash2 alternativo y la cabeza de propuesta de ninfer.

El modelo resuelve el despliegue de un modelo multimodal de 27B parámetros con memoria episódica persistente y ventana de contexto de 262144 tokens sobre una única GPU Blackwell (RTX PRO 6000 de 96 GB), ofreciendo una API compatible con OpenAI Chat Completions/Responses y Anthropic Messages a través del servidor nativo `ninfer-serve`. La relevancia actual radica en que combina cuantización FP8, decodificación especulativa, visión y memoria persistente en un único artefacto listo para producción, algo poco habitual en modelos de este tamaño.

La licencia es Apache 2.0, lo que permite uso comercial, aunque el modelo se distribuye como un paquete propietario de `ninfer` (no en safetensors/GGUF estándar) y requiere hardware NVIDIA Blackwell con arquitectura `sm_120a`. El repositorio tiene 50 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8) con memoria episódica V15 y decodificación especulativa MTP/DFlash2 |
| Parametros totales | 27B (según el nombre del modelo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262144 tokens |
| Tipos de cuantizacion | FP8 con escalado por filas (row-scaled FP8); KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete nativo `.ninfer` (30.3 GB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parámetros derivado de la familia Qwen3.8, según la nomenclatura del autor. Sobre esa base se aplica la técnica V15 de memoria episódica, que según la model card no requiere entrenamiento adicional: se implementa mediante configuración (`configuration_qwen_dense_v15.py`) y un núcleo de modelado específico (`modeling_qwen_dense_v15.py`), junto con marcadores de turno en el tokenizador y ajustes de memoria en `config.json`. El paquete FP8 se genera con escalado por filas para preservar precisión en la cuantización.

La innovación técnica principal es la combinación de memoria episódica persistente (almacén en formato FORMAT 6 sobre SQLite, con presupuesto de tokens de memoria configurable) con decodificación especulativa. El servidor soporta dos backends de especulación: MTP (Multi-Token Prediction) con 3 tokens borrador por defecto, y DFlash2 con 7 tokens borrador, seleccionable al arrancar. También incorpora una "cabeza de propuesta" propia de ninfer. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con memoria episódica persistente entre sesiones.
- Procesamiento de imagen y texto (`image-text-to-text`): el paquete incluye visión y permite recall visual nativo (la model card documenta la recuperación de un objeto visto en una imagen en un chat posterior solo de texto).
- Recuperación multi-hop sobre el almacén de memoria: la model card reporta mejora de 11/12 a 12/12 en preguntas de dos saltos con el lector MTP de 27B.
- Decodificación especulativa configurable (MTP o DFlash2) para acelerar la generación.
- Servidor con API compatible con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Modo sin memoria: el paquete puede servirse como modelo ninfer plano omitiendo `--v15-memory` y `--v15-model-dir` o con `MEMORY=0`.
- Control por petición de la memoria mediante `"memory": false` en la solicitud.
- Modo "uncensored" según la nomenclatura del autor (sin filtros de alineación declarados).
- Soporte de hasta 8 carriles (lanes) de concurrencia y capacidad de KV automática.

## Casos de uso

- Asistente conversacional con memoria persistente: el modelo puede recordar información de sesiones anteriores gracias al almacén episódico V15, adecuado para asistentes personales o de soporte que necesitan continuidad entre conversaciones.
- Análisis de documentos e imágenes con recall posterior: un usuario puede subir una imagen o documento y consultar detalles más tarde en una sesión de solo texto, aprovechando la capacidad de recall visual nativo documentada.
- Respuesta a preguntas multi-hop sobre bases de conocimiento: la recuperación multi-hop sobre el almacén FORMAT 6 permite resolver preguntas que requieren encadenar varios hechos, con la mejora de precisión reportada por el autor.
- Despliegue de API compatible con OpenAI/Anthropic: el servidor `ninfer-serve` expone endpoints compatibles, lo que facilita integrarlo como backend en aplicaciones existentes sin reescribir clientes.
- Generación acelerada en producción: la decodificación especulativa MTP o DFlash2 reduce la latencia en cargas de generación larga, útil para aplicaciones interactivas con requisitos de tiempo real.
- Procesamiento multimodal en un único servidor: al incluir visión y texto en un mismo paquete FP8, se puede atender tanto consultas visuales como textuales con un solo despliegue en una GPU Blackwell.
- Investigación sobre memoria episódica en LLM: el paquete permite experimentar con el almacén V15, cambiar namespace, rastrear votos (`--v15-trace`) y comparar configuraciones de memoria y especulación.

## Benchmarks y rendimiento

La model card no presenta una tabla de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento publicados son métricas internas de recuperación y recall:

| Prueba | Resultado reportado |
|---|---|
| Preguntas de dos saltos (6 actualizaciones + 6 multi-hop) | 11/12 → 12/12 con lector MTP de 27B |
| Preguntas independientes con controles (10) | 7/10 → 8/10 (el modelo falló 2 ítems) |
| Recall visual de taza roja en chat de solo texto | Recuperada correctamente (build anterior respondió azul acero) |
| Recall visual de fiambrera verde | Recuperada correctamente |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell con arquitectura `sm_120a` (el paquete se compiló y midió en una RTX PRO 6000 de 96 GB).
- VRAM estimada: el paquete FP8 ocupa 30.3 GB en disco; con KV cache FP8, contexto de 262144 tokens y 8 carriles, se midió en 96 GB. No se dispone de cifras de VRAM mínima exacta para configuraciones reducidas.
- No cabe en GPUs consumer convencionales (RTX 4090, etc.) por requisito de arquitectura Blackwell `sm_120a` y por el tamaño del contexto/KV.
- Despliegue mediante Docker (`lovewin10/ninfer-v15:5a5c2c1-cu13-v15`) o compilación desde fuente con CUDA 13.0, CMake 3.28+, Ninja, FFmpeg, libcurl y SQLite 3.
- Opciones de servidor: `ninfer-serve` con flags `--vision`, `--spec mtp --draft-tokens 3` o `--spec dflash2 --draft-tokens 7`, `--kv-dtype fp8`, `--max-context 262144`, `--kv-capacity auto`, `--max-concurrency 8`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (LTM-Lab FP8) | 27B | 262144 | Apache 2.0 | `.ninfer` (FP8) | Memoria episódica V15, visión, MTP/DFlash2, requiere Blackwell |
| Modelo base BF16 (LTM-Lab v15) | 27B | no disponible | Apache 2.0 | safetensors (presumible) | Misma funcionalidad sin cuantizar; referencia de implementación |
| DavidAU Qwen3.8-27B ... Uncensored | 27B | no disponible | no disponible | no disponible | Modelo del que deriva la versión V15 |
| Qwen3.8-27B (familia original) | 27B | no disponible | no disponible | no disponible | Base de la familia; sin memoria episódica ni paquete ninfer |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell (`sm_120a`); no funciona en GPUs anteriores ni en CPU.
- El formato `.ninfer` es propietario y no es compatible con vLLM, llama.cpp, Ollama ni TGI; el despliegue está atado al servidor `ninfer-serve` y a su parche V15 (commit upstream `5a5c2c1`).
- La cuantización FP8 puede degradar ligeramente la precisión frente al modelo BF16 de referencia; no se han publicado comparativas de calidad.
- El modelo se etiqueta como "uncensored" y "heretic", lo que implica ausencia de filtros de alineación; riesgo elevado de generar contenido inapropiado o dañino en producción.
- Riesgo de alucinación inherente a modelos de 27B; la memoria episódica puede amplificar errores si el almacén contiene información incorrecta.
- Idiomas soportados no documentados; no se garantiza calidad multilingüe fuera del inglés.
- La memoria episódica requiere persistir el volumen (`/memory` en Docker) y un timeout de parada de 150 segundos para drenar escrituras; mal configurado puede provocar pérdida de datos.
- Adopción muy temprana (50 descargas, 1 like) y nomenclatura no estándar; la trazabilidad del linaje del modelo base no está verificada de forma independiente.
- La licencia Apache 2.0 cubre el paquete, pero el parche `ninfer-v15-patch/` tiene su propia licencia que debe revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15-ninfer-FP8
- Modelo base V15: https://huggingface.co/LTM-Lab/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored-v15
- Modelo original de DavidAU: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-ULTRA-HERETIC-Uncensored
- Repositorio ninfer: https://github.com/MerkyorLynn/ninfer-rollout
- Imagen Docker: `lovewin10/ninfer-v15:5a5c2c1-cu13-v15`
