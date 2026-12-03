# ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-Basalt

## Resumen

Swift 1.5 Qwen3.8 27B Uncensored, en su empaquetado Basalt NVFP4, es una distribucion del modelo Qwen3.8-27B afinado por ukisai y posteriormente modificado por ajgazin para eliminar los mecanismos de rechazo (abliteration), presentado como un unico fichero `.basalt` de 23,75 GB listo para el motor de inferencia Basalt 0.5.6. El modelo conserva la torre de vision, una capa MTP (multi-token prediction) y un drafter DFlash2 para decodificacion especulativa, todo empaquetado junto con el tokenizer y la plantilla de chat original del checkpoint.

La relevancia de esta publicacion es fundamentalmente de infraestructura: demuestra como comprimir un modelo multimodal de 27B en un solo fichero que cabe en una GPU Blackwell de 32 GB (RTX 5090) y que sirve endpoints compatibles con OpenAI Chat Completions, Responses y Anthropic Messages. La cuantizacion es mixta: NVFP4 para las proyecciones MLP y la cabeza de salida, FP8 E4M3 para las proyecciones de atencion, BF16 para embeddings y vision, y Q8_0 para las proyecciones del MTP y del drafter.

El modelo base es Qwen3.8-27B (licencia Apache 2.0), sobre el que se ha aplicado abliteration para eliminar el comportamiento de rechazo. El resultado es un modelo de la familia Qwen3 con capacidades de vision, contexto nativo de 81.920 tokens y decodificacion especulativa integrada, pero con un perfil de seguridad sustancialmente distinto al del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Qwen3.8) con atencion lineal hibrida, torre de vision Qwen3-VL y capa MTP |
| Parametros totales | 27B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 81.920 tokens (configurado en el pack) |
| Tipos de cuantizacion | NVFP4 (MLP y output head), FP8 E4M3 (proyecciones de atencion), BF16 (embeddings y vision), Q8_0 (MTP y DFlash2), F32 (norms, biases, scales) |
| Idiomas soportados | en (ingles declarado; el modelo base Qwen3.8 soporta mas idiomas, pero esta ficha solo declara ingles) |
| Licencia | Swift Open License 1.0 (modelo base Qwen3.8 y drafter DFlash2 bajo Apache 2.0) |
| Formato de pesos | `.basalt` (single-file, 23.749.973.375 bytes); tambien disponibles safetensors, GGUF y NInfer |
| Motor de inferencia | Basalt 0.5.6 (commit 7e241125) |
| KV cache | int8 |
| VRAM estimada | 23,8 GiB sin drafter; 26,1 GiB con drafter a 81.920 de contexto y KV int8 |
| Hash sha256 | dce0ec06e5d57490796f71369a36b5fa6b5ae5c723c46a3f27fc2871ac27935d |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3.8-27B, un transformer denso multimodal de la familia Qwen3 que combina atencion completa con proyecciones de atencion lineal (linear-attention projections), segun se deduce de la tabla de precision del pack, que separa "attention and linear-attention projections" en FP8. Incluye una torre de vision identificada como `qwen3vl_merger`, lo que confirma capacidades de image-text-to-text. Sobre el checkpoint base se ha aplicado abliteration para eliminar el comportamiento de rechazo, dando lugar a la variante "Uncensored".

El pack anade una capa MTP (multi-token prediction) y un drafter DFlash2 entrenado sobre Qwen3.8 base por z-lab, que habilita decodificacion especulativa por defecto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card solo documenta el proceso de conversion y cuantizacion, no el entrenamiento del modelo base ni del afinado. La innovacion tecnica destacable es la cuantizacion mixta por tipo de tensor: NVFP4 para las matrices grandes de MLP y output head, FP8 para atencion, BF16 para embeddings y vision, y Q8_0 para las proyecciones del MTP y del drafter, lo que permite reducir el peso total a 23,75 GB manteniendo precision en las partes sensibles.

## Capacidades

- Generacion de texto y razonamiento en ingles, heredadas de Qwen3.8-27B.
- Vision: descripcion de imagenes y tareas image-text-to-text mediante la torre `qwen3vl_merger` (verificado en la model card con `--vision dynamic`).
- Generacion de codigo y matematicas (capacidad esperada del modelo base Qwen3.8, no verificada en la informacion disponible).
- Decodificacion especulativa integrada mediante drafter DFlash2, activada por defecto y desactivable con `--spec 0`.
- Multi-token prediction (MTP) con una capa dedicada.
- Servido de endpoints compatibles con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Comportamiento sin rechazo (abliterated/uncensored): el modelo no aplica los filtros de seguridad del checkpoint original.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente multi-paso: no confirmado en la informacion disponible.
- Multilingue: solo se declara ingles; el resto de idiomas del modelo base no se documenta en esta ficha.

## Casos de uso

- Despliegue local en una sola GPU consumer de gama alta: el pack cabe en una RTX 5090 de 32 GB con 26,1 GiB de VRAM a 81.920 de contexto y KV int8, lo que permite ejecutar un modelo multimodal de 27B en hardware de escritorio sin offloading a CPU.
- Procesamiento de documentos largos con imagenes: la ventana de 81.920 tokens y la torre de vision permiten analizar contratos, informes o articulos con figuras en una sola pasada, extrayendo texto y describiendo graficos.
- Generacion de codigo en pipelines locales: el modelo puede integrarse en un servidor Basalt con endpoint compatible con OpenAI y consumirse desde editores o agentes de CI/CD, aunque la ausencia de datos de benchmarks impide garantizar su calidad frente a alternativas.
- Investigacion sobre abliteration y seguridad: util para estudiar como la eliminacion de rechazos afecta al comportamiento del modelo, comparando respuestas con el Qwen3.8-27B original.
- Prototipado de asistentes conversacionales sin restricciones de contenido: en entornos controlados de investigacion donde se requiera un modelo que no aplique filtros de seguridad, con las advertencias legales y eticas correspondientes.
- Evaluacion de decodificacion especulativa: el pack incluye el drafter DFlash2 y permite comparar latencia con `--spec 0` y sin el, sirviendo como banco de pruebas para tecnicas de aceleracion.
- Servido de API multi-formato: al exponer simultaneamente Chat Completions, Responses y Anthropic Messages, puede actuar como backend unificado para herramientas que esperan distintas APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta comprobaciones funcionales: coincidencia de hashes de todas las secciones, salida greedy identica de 189 tokens con y sin drafting, y descripcion correcta de una imagen con `--vision dynamic`. No se ha medido KLD para este pack.

## Requisitos de hardware

- VRAM: 23,8 GiB sin drafter y 26,1 GiB con drafter a 81.920 de contexto y KV int8, con aproximadamente 2,1 GiB de escritorio en la misma tarjeta.
- GPU recomendada: una unica GPU Blackwell de 32 GB; la model card cita explicitamente la RTX 5090 bajo Windows 11.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB). No cabe en GPUs de 24 GB (RTX 4090, 3090) con esta configuracion de contexto.
- Sistemas operativos: Windows o Linux, de forma nativa.
- Despliegue: motor Basalt 0.5.6 mediante `basalt serve`; el pack debe pasarse por su ruta real, no mediante enlace simbolico.
- Formatos alternativos para otros motores: safetensors, GGUF y NInfer publicados por el mismo autor.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash2 esta activada por defecto y puede desactivarse con `--spec 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-27B Uncensored NVFP4 Basalt | 27B (denso) | 81.920 | `.basalt` single-file | Swift Open License 1.0 | Hugging Face, 47 descargas |
| ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP | 27B (denso) | no disponible | safetensors | Swift Open License 1.0 | Hugging Face |
| ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF | 27B (denso) | no disponible | GGUF | Swift Open License 1.0 | Hugging Face |
| Qwen3.8-27B (base) | 27B (denso) | no disponible | safetensors | Apache 2.0 | Hugging Face |

Los tres primeros son variantes del mismo checkpoint en distintos formatos, no alternativas independientes. Frente al Qwen3.8-27B base, la diferencia principal es la abliteration (eliminacion de rechazos) y el empaquetado para Basalt; el rendimiento en benchmarks no se ha publicado para ninguna de las variantes.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: no aplica los filtros de seguridad del checkpoint original; puede generar contenido que el Qwen3.8-27B base rechazaria.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo de 27B cuantizado, el riesgo es comparable al de otros modelos de su tamano, sin datos que lo confirmen.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Licencia Swift Open License 1.0: no es una licencia de codigo abierto estandar; es necesario revisar el texto completo antes de uso comercial. El modelo base Qwen3.8 y el drafter DFlash2 son Apache 2.0, pero la licencia del pack prevalece.
- Sin KLD medido: la model card indica explicitamente que no se ha medido la divergencia respecto al modelo original, por lo que la perdida de calidad por cuantizacion no esta cuantificada.
- Hardware restringido: requiere una GPU Blackwell de 32 GB; no funciona en GPUs de 24 GB con esta configuracion de contexto.
- Dependencia del motor Basalt: el formato `.basalt` solo lo lee el motor Basalt 0.5.6; para otros motores hay que usar los formatos alternativos (safetensors, GGUF, NInfer).
- Fecha de creacion futura (2026-12-02) y solo 47 descargas: ecosistema muy reciente y poco validado por la comunidad.
- La plantilla de chat es la del checkpoint original, byte-identica; cualquier modificacion manual puede romper el formato esperado.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-Basalt
- Modelo base NVFP4: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4
- Variante safetensors: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- Variante GGUF: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- Variante NInfer: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4-NInfer
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Licencia Swift Open License 1.0: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
