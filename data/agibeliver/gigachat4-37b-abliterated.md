# agibeliver/GigaChat4-37B-Abliterated

## Resumen

GigaChat4-37B-Abliterated es una versión modificada del checkpoint GigaChat4-37B-A4B-bf16 desarrollado originalmente por ai-sage (Sber). El modelo ha sido publicado por el usuario agibeliver bajo licencia MIT y se distribuye como un ajuste fino del modelo base con la etiqueta "abliterated", término que en la comunidad open source designa la eliminación o atenuación de las capas de rechazo y alineamiento de seguridad del modelo original. El resultado es un modelo de generación de texto conversacional con mayor permisividad ante ciertas peticiones.

Se trata de un modelo de aproximadamente 37.470 millones de parámetros totales, con arquitectura de mezcla de expertos (MoE) según la nomenclatura "A4B" del modelo base, que indica en torno a 4.000 millones de parámetros activos por token. El checkpoint completo en BF16 ocupa unos 75 GB distribuidos en 15 shards, y el repositorio incluye además una revisión cuantizada a 4 bits en formato MLX para Apple Silicon (21,64 GB). Los idiomas declarados son ruso e inglés.

La relevancia de esta ficha radica en que se trata de una modificación no oficial de un modelo propietario-original publicado como abierto, con código de modelado personalizado que requiere `trust_remote_code=True`. Es un caso representativo de la práctica de "abliteration" en la comunidad, y conviene evaluarlo con cautela tanto por su procedencia como por las implicaciones de seguridad de su alineamiento reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun nomenclatura A4B del modelo base |
| Parametros totales | 37.471.461.376 |
| Parametros activos | Aproximadamente 4.000 millones (inferido de la nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint completo) y MLX affine 4-bit (revision mlx-4bit) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); revision MLX 4-bit para Apple Silicon |

## Arquitectura y entrenamiento

El modelo base ai-sage/GigaChat4-37B-A4B-bf16 emplea una arquitectura de mezcla de expertos, tal como indica el sufijo "A4B" (aproximadamente 4.000 millones de parámetros activos sobre un total de 37.000 millones). La model card del checkpoint modificado no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la innovación técnica concreta del modelo base más allá de la propia arquitectura MoE.

La modificación introducida por agibeliver consiste en un proceso de "abliteration", que típicamente implica la identificación y supresión de direcciones en el espacio de activaciones asociadas a comportamientos de rechazo, seguida de un ajuste fino para consolidar el efecto. La model card no documenta la metodología exacta, el dataset empleado ni las métricas de degradación asociadas a este proceso. El modelo requiere código de modelado personalizado (`custom_code`) y la versión de Transformers 5.24.1, lo que indica que su implementación depende de código no estándar incluido en el repositorio.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Razonamiento y resolución de problemas aritméticos y lógicos (el ejemplo de la model card emplea una multiplicación).
- Modo de razonamiento controlable mediante el parámetro `reasoning` en la plantilla de chat.
- Soporte de plantilla de chat (`apply_chat_template`) con roles de sistema, usuario y asistente.
- Capacidad de ejecución en Apple Silicon mediante el runtime MLX y en LM Studio.
- Alineamiento de seguridad atenuado (abliterated), lo que amplía el rango de peticiones que el modelo acepta responder.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades multimodales en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar empíricamente el efecto de la abliteración comparando sus respuestas con las del checkpoint original en un mismo conjunto de prompts, gracias a que ambos comparten arquitectura y tokenizador.
- Generación de texto creativo sin restricciones temáticas: útil para escritura de ficción, guiones o narrativa que aborde temas sensibles, donde el modelo base podría rechazar la petición.
- Prototipado conversacional en ruso: el modelo cubre ruso e inglés, lo que lo hace adecuado para asistentes y chatbots dirigidos a mercados de habla rusa en fase de experimentación.
- Evaluación de robustez de salvaguardas: equipos de seguridad pueden emplearlo como modelo "red team" para probar si sus propios filtros externos detectan contenido que un modelo sin alineamiento produce.
- Despliegue local en Apple Silicon: la revisión MLX 4-bit (21,64 GB) permite ejecutar el modelo en equipos Mac con memoria unificada suficiente, sin depender de GPUs dedicadas, para tareas de generación de texto offline.
- Docencia y demostraciones de arquitecturas MoE: el modelo sirve para ilustrar el comportamiento de un MoE de 37B con ~4B activos en entornos controlados, midiendo latencia y consumo de memoria frente a modelos densos equivalentes.
- Traducción y paráfrasis ruso-inglés en pipelines internos: para flujos donde no se requiere alineamiento estricto y se prioriza el control local de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 75 GB solo para pesos, más memoria para caché KV y contexto; se recomienda un mínimo de 80 GB y margen adicional.
- GPUs recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2× RTX 4090 de 24 GB con sharding, aunque el reparto de un MoE puede degradar el rendimiento).
- Cuantización 4-bit MLX: 21,64 GB de pesos, viable en Apple Silicon con memoria unificada de 32 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max).
- No cabe en una GPU de consumo de 24 GB en BF16; en 4 bits requeriría cuantización GGUF/AWQ no publicada en el repositorio.
- Opciones de despliegue documentadas: Transformers 5.24.1 con PyTorch CUDA, MLX-LM 0.32.2 y LM Studio con runtime MLX 1.15.2.
- En LM Studio MLX se recomienda fijar Max Concurrent Predictions a 1 para evitar problemas de memoria.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GigaChat4-37B-Abliterated | 37,47B (MoE, ~4B activos) | no disponible | MIT | Hugging Face (BF16 y MLX 4-bit) | Modificación no oficial, alineamiento atenuado |
| ai-sage/GigaChat4-37B-A4B-bf16 | 37,47B (MoE, ~4B activos) | no disponible | no disponible en la informacion | Hugging Face | Modelo base original, con alineamiento estándar |
| Alternativas MoE abiertas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El proceso de abliteración reduce o elimina las capas de rechazo del modelo, por lo que puede generar contenido que el modelo base rechazaría; no es adecuado para aplicaciones de cara al público sin filtros externos.
- No se documenta la metodología de abliteración ni las métricas de degradación; es probable que el proceso haya afectado a capacidades generales, aunque no se cuantifica.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan estimarlo.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Requiere `trust_remote_code=True` y código de modelado personalizado; debe revisarse el código antes de ejecutarlo en producción por motivos de seguridad.
- La licencia MIT se aplica al checkpoint publicado, pero la procedencia del modelo base y las condiciones originales de ai-sage no se detallan en la model card; conviene verificar los términos del modelo base antes de un uso comercial.
- Repositorio con pocas descargas (857) y pocos likes (3) en el momento de la consulta; no hay evidencia de validación comunitaria extensa.
- El tamaño del repositorio (96,6 GB) y la necesidad de Transformers 5.24.1 limitan su integración en stacks con versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated
- Revisión MLX 4-bit: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated-MLX-4bit
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- Guía de configuración en LM Studio: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated-MLX-4bit#lm-studio
