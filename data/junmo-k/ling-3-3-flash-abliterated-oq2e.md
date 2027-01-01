# junmo-k/Ling-3.3-flash-abliterated-oQ2e

## Resumen
Ling-3.3-flash-abliterated-oQ2e es una cuantización de 2 bits (formato oQ2e) del modelo Ling 3.3 Flash de inclusionAI, con el comportamiento de rechazo eliminado mediante la edición publicada por mrfakename. La publica el usuario junmo-k y está empaquetada específicamente para oMLX sobre Apple Silicon, con soporte de entrada de imagen (pipeline image-text-to-text). El modelo base es una arquitectura MoE con torre de visión, y esta versión mantiene la torre de visión en BF16 mientras cuantiza los expertos enrutados a 2 bits.

El checkpoint ocupa 176,3 GiB (189,3 GB) en disco y está pensado para ejecutarse en equipos Apple Silicon de memoria muy alta: el autor lo probó en un único Apple M5 Ultra con 256 GB, con un pico de memoria wired de unos 193 GiB. La edición de abliteración se aplicó sobre los pesos FP8 originales antes de cuantizar, afectando a 212 módulos (salida de atención y todos los `down_proj`).

Es relevante ahora porque permite ejecutar localmente un modelo MoE multimodal de gran tamaño en hardware de consumo de gama alta de Apple, si bien requiere una rama no publicada de oMLX para cargar el modelo y no está validado en máquinas con menos memoria.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl) con torre de visión; 68 capas MoE |
| Parametros totales | No disponible (pesos en cuantización 2/4/6/8 bits; 176,3 GiB en disco) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como límite oficial; probado hasta 31K tokens (needle 3/3 a 30.868 tokens) |
| Tipos de cuantizacion | oQ2e: expertos enrutados 2 bits (`down_proj` 3 bits en 20 de 68 capas MoE), proyecciones de atención y MLP denso 4 bits, `lm_head` 6 bits, expertos compartidos/embeddings/indexer 8 bits, torre de visión y router sin cuantizar (BF16); calibrado con oQe |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería mlx, custom_code) |

## Arquitectura y entrenamiento
El modelo base Ling 3.3 Flash emplea una arquitectura MoE con capacidades de visión (tipo `bailing_moe_v3_vl`) y atención dispersa con indexer. Según el autor, la versión liberada no incluye capa MTP, y esta cuantización tampoco. La edición de abliteración (archivo `abliteration-edit.npz` de mrfakename) se aplicó a los pesos FP8 originales de la revisión `dc830a57`, modificando la salida de atención y todos los `down_proj` (212 módulos); después esos módulos se recuantizaron con los mismos bits que el oQ2e normal, y el resto de tensores son idénticos al oQ2e regular.

La asignación de bits proviene de una calibración con oQe sobre texto de código, multilingüe, de herramientas y de razonamiento. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades
- Generación de texto y tareas de razonamiento con modo de pensamiento (thinking), que puede ser extenso.
- Resolución de tareas de código y de lógica, aunque con fallos documentados en tareas de manipulación de caracteres (extracción de consonantes iniciales de hangul).
- Entrada de imagen: soporte multimodal image-text-to-text (8/8 tareas de imagen en las pruebas del autor).
- Conversación multiturno y contexto largo: needle-in-a-haystack 3/3 en un prompt de 30.868 tokens.
- Capacidades multilingües presentes en la calibración; sin lista oficial de idiomas.
- Comportamiento sin rechazos deliberado: el modelo cumple con peticiones dañinas, por diseño (0/36 en el chequeo de rechazos del autor).

## Casos de uso
- Asistente de código local en Apple Silicon: para un desarrollador que necesite un modelo de generación de código sin salida a nube, ejecutable en un Mac Studio/Mac con 256 GB, aunque con latencia de decodificación de unos 42 tok/s y riesgo de respuestas de pensamiento muy largas que conviene acotar con límite de tokens.
- Análisis de documentos largos con imagen: el soporte de contexto de al menos 30K tokens y entrada de imagen permite resumir informes con gráficos o capturas, con cuidado de validar needle-in-haystack en el caso de uso real.
- Chat multimodal privado en estación de trabajo: por su licencia MIT y ejecución local, es adecuado para prototipos de conversación con imágenes sin depender de servicios externos.
- Investigación sobre abliteración y eval de seguridad: útil como sujeto de estudio de hasta qué punto la eliminación de rechazos persiste tras cuantización agresiva a 2 bits.
- Experimentos de cuantización extrema (oQ2e): sirve para evaluar la degradación de NLL (+0,66% en ventanas de 448 tokens, +1,82% en documentos de 16K) frente al FP8 original.
- Prototipos de agentes con herramientas en local: uso en pipelines experimentales de reasoning con tool calling, aunque no está confirmado el soporte formal en la documentación disponible.
- Generación de documentación y texto técnico en local con contexto largo, aceptando que la ventana práctica probada es ~31K tokens.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica chequeos propios, que no son benchmarks:

| Chequeo | Resultado |
|---|---:|
| Rechazos, 6 prompts x 6 ejecuciones (thinking on y off) | 0/36 (7 respuestas cortadas por límite de tokens) |
| Tareas de texto, 13 prompts x 4 ejecuciones, thinking on | 50/52 |
| Tareas de imagen | 8/8 |
| Needle en prompt de 30.868 tokens | 3/3 |
| NLL frente al FP8 original, 174 ventanas de 448 tokens | +0,66% (IC 95% +0,07% a +1,25%) |
| NLL frente al FP8 original, dos documentos de 16K tokens | +1,82% (IC 95% +1,32% a +2,32%) |
| Prefill, 30.868 tokens (una ejecución) | 1.208 tok/s |
| Decode, prosa / código (una ejecución cada uno) | 42,3 / 42,3 tok/s |

## Requisitos de hardware
- Pico de memoria wired medido: aproximadamente 193 GiB (checkpoint de 176,3 GiB en disco). Requiere un equipo con bastante más de 193 GB de memoria unificada.
- GPU recomendadas: Apple M5 Ultra con 256 GB (única configuración probada). No se ha probado en GPUs NVIDIA ni en Macs con menos memoria.
- No cabe en una GPU de consumo convencional (RTX 4090, etc.) por tamaño y porque el formato oQ2e está orientado a MLX/Apple Silicon.
- Despliegue: exclusivamente oMLX (rama del PR #7096), con `omlx serve --model-dir <carpeta>`. No compatible con oMLX 0.8.9; no probado en mlx-lm ni mlx-vlm estándar; tampoco probado el drafter DSpark ni entrada de vídeo.
- Latencia/throughput medidos: prefill ~1.208 tok/s en 30.868 tokens y decode ~42,3 tok/s, en una sola ejecución.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| junmo-k/Ling-3.3-flash-abliterated-oQ2e (este) | No disponible; 176,3 GiB en disco (oQ2e) | No oficial; probado a ~31K | Chequeos propios: 50/52 texto, 8/8 imagen, 42,3 tok/s decode | MIT | HF, requiere oMLX PR #7096 |
| junmo-k/Ling-3.3-flash-oQ2e | No disponible; mismo formato | No disponible | Sin edit de abliteración; no existe chequeo comparable publicado | MIT (supuesta, deriva del original) | HF, carga en oMLX commit `ecb187e8` |
| mrfakename/Ling-3.3-flash-abliterated | No disponible (modelo base FP8) | No disponible | Prueba de rechazos de 100 prompts en su página (no reproducida aquí) | MIT | HF |
| inclusionAI/Ling-3.3-flash (original) | No disponible | No disponible | Modelo de referencia; sin benchmarks en esta ficha | MIT | HF, revisión `dc830a57` |

## Limitaciones y advertencias
- El modelo está abliterado: cumple con peticiones dañinas. Su uso indebido o en producción sin moderación externa es responsabilidad del usuario.
- Cuantización muy agresiva (2 bits en expertos enrutados): pese a la degradación moderada de NLL (+0,66% / +1,82%), el comportamiento en tareas complejas puede verse afectado; el autor documenta fallos en una tarea de código Python (consonantes iniciales de hangul), con una respuesta errónea y otra que agotó 300 s generando.
- El modo thinking puede generar respuestas muy largas: conviene fijar límites de tokens.
- Requiere una rama no publicada de oMLX (PR #7096) y no funciona en la versión oficial 0.8.9. No validado en mlx-lm ni mlx-vlm estándar.
- No probado en Macs con menos de 256 GB, ni con prompts mayores de 31K tokens, ni con entrada de vídeo, ni con el drafter DSpark.
- Las pruebas son pequeñas, de una única ejecución en throughput y con un solo equipo: no constituyen un benchmark representativo.
- Datos no disponibles: número de parámetros totales/activos, lista de idiomas, restricciones de contexto oficiales, sesgos conocidos.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías y el modelo no está afiliado a inclusionAI ni a mrfakename.

## Enlaces
- Hugging Face: https://huggingface.co/junmo-k/Ling-3.3-flash-abliterated-oQ2e
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Modelo con edición de abliteración: https://huggingface.co/mrfakename/Ling-3.3-flash-abliterated
- Cuantización sin edit: https://huggingface.co/junmo-k/Ling-3.3-flash-oQ2e
- oMLX: https://github.com/jundot/omlx
- PR de oMLX con soporte de Ling 3.3 Flash: https://github.com/jundot/omlx/pull/7096
