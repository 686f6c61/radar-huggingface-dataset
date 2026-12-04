# Kylewqw/Qwen4-35B-A3B-3bit

## Resumen

Qwen4-35B-A3B-3bit es una cuantización en formato MLX del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales de entrada imagen-texto, convertido a 3 bits afines (group size 64, es decir, unos 3,6 bits por peso) para su ejecución eficiente en hardware Apple Silicon mediante la librería MLX. La conversión la firma el usuario Kylewqw, aunque la model card referencia el repositorio original de mlx-community.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en equipos con memoria unificada limitada: los pesos en bf16 se comprimen a 3 bits manteniendo el router y el codificador de visión en bf16 para preservar la calidad de enrutamiento y percepción visual. El repositorio ocupa 25,2 GB y el pico de memoria medido en una prueba corta con imagen fue de unos 26 GB en un M3 Ultra, lo que lo sitúa en el rango de estaciones de trabajo Apple de gama alta.

Es relevante ahora porque demuestra la viabilidad de ejecutar modelos MoE multimodales de decenas de miles de millones de parámetros en local sobre Apple Silicon, con soporte de razonamiento configurable (reasoning effort alto por defecto) y plantilla de chat Jinja estándar que no requiere `trust_remote_code`. La conversión no incluye la cabeza MTP ni soporte de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe), transformer con codificador de visión |
| Parametros totales | 55.964.571.376 (según safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero la cifra exacta de activos no se detalla en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine, group size 64 (3,6 bits por peso); router y vision encoder en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la composición del dataset de entrenamiento ni las etapas de alineación (RLHF/DPO) del modelo base Qwen4-35B-A3B. La arquitectura es un transformer MoE con capacidades multimodales de entrada (imagen y texto), tal como indica el pipeline `image-text-to-text` y la presencia de un codificador de visión que se mantiene en bf16 tras la cuantización. El nombre del modelo sugiere 35B de parámetros activos sobre un total mayor, aunque el recuento real de safetensors (55,96B) no coincide exactamente con esa nomenclatura, probablemente por incluir pesos del codificador de visión y embeddings.

La innovación técnica principal de esta ficha es la propia cuantización: los pesos bf16 se comprimen a 3 bits afines con group size 64, mientras que el router (crítico para la selección de expertos) y el codificador de visión permanecen en bf16 para evitar degradación en el enrutamiento y en la percepción visual. La conversión se realizó con mlx-lm (PR ml-explore/mlx-lm#2141) y se probó con MLX 0.32.5. La cabeza MTP (multi-token prediction) no está incluida y no hay soporte de entrada de vídeo.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable (reasoning effort alto por defecto, ajustable a bajo o desactivable).
- Entrada multimodal imagen-texto: descripción y análisis de imágenes mediante los tokens especiales de visión.
- Conversación multi-turno con plantilla de chat Jinja estándar.
- Razonamiento multi-paso y agentes (heredado del modelo base, aunque no se detalla soporte explícito de tool calling en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin soporte de vídeo ni de la cabeza MTP en esta conversión.

## Casos de uso

- Análisis de imágenes en local sobre Apple Silicon: el modelo acepta imágenes mediante los tokens de visión y puede describir o razonar sobre su contenido, adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Asistentes conversacionales de escritorio: con un pico de memoria de unos 26 GB en M3 Ultra, puede ejecutarse como servidor local (`mlx_lm.server`) para chatbots multi-turno con razonamiento configurable.
- Procesamiento de documentos escaneados: combinación de entrada de imagen y razonamiento textual para extraer información de facturas, formularios o capturas.
- Prototipado de agentes con razonamiento: el modo de pensamiento ajustable permite equilibrar latencia y calidad según la tarea, útil en pipelines de razonamiento multi-paso.
- Evaluación de modelos MoE cuantizados: sirve como referencia para estudiar la degradación de calidad al pasar de bf16 a 3 bits en modelos multimodales.
- Investigación en eficiencia de inferencia: útil para medir throughput y consumo de memoria de un MoE de ~56B parámetros en hardware consumer de gama alta Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pico de unos 26 GB en una prueba corta con imagen sobre M3 Ultra (memoria unificada).
- GPU recomendadas: Apple Silicon de gama alta con al menos 32 GB de memoria unificada (M3 Ultra probado); no está pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en consumer GPU: no en el sentido tradicional; requiere hardware Apple con memoria unificada suficiente (32 GB o más recomendable).
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.server` con la rama del PR ml-explore/mlx-lm#2141 y MLX 0.32.5 o superior.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3bit (esta ficha) | 55,96B totales | no disponible | MLX safetensors 3-bit | apache-2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | no disponible | no disponible | bf16 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-3bit-text (mlx-community) | no disponible | no disponible | MLX 3-bit (solo texto) | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits puede degradar la calidad respecto al modelo bf16 original, especialmente en tareas de razonamiento complejo y percepción visual fina.
- No incluye la cabeza MTP ni soporte de vídeo.
- Requiere una rama específica de mlx-lm (PR #2141) y MLX 0.32.5; no funciona con versiones estándar sin ese parche.
- Solo es ejecutable en hardware Apple Silicon mediante MLX; no es portable a CUDA ni a llama.cpp.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Licencia apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria de la conversión.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/Kylewqw/Qwen4-35B-A3B-3bit
- Conversión de referencia mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit
- Variante solo texto: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit-text
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
