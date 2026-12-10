# divinetribe/MiMo-V2.6-9B-MLX-4bit

## Resumen

MiMo-V2.6-9B-MLX-4bit es una cuantización en 4 bits del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo multimodal de 9.400 millones de parámetros desarrollado por el equipo MiMo de Xiaomi. El modelo original se construye mediante ajuste supervisado (SFT) sobre Qwen3.5-9B de Alibaba, con datos generados por MiMo que cubren programación, tareas de agente, codificación visual y ciberseguridad. Esta versión concreta la publica el usuario divinetribe y su único trabajo es la conversión a formato MLX de 4 bits, manteniendo intacta la torre de visión.

La relevancia de esta ficha es doble. Por un lado, demuestra que un modelo de casi 9.400 millones de parámetros con visión puede ejecutarse en Apple Silicon con un peso de 5,6 GB y una media de 5.059 bits por peso (precisión mixta con capas sensibles preservadas a mayor precisión), lo que lo hace viable en equipos de 8 GB de memoria unificada. Por otro, la arquitectura Qwen3_5ForConditionalGeneration combina una torre de visión qwen3_5_vision con un decodificador de texto qwen3_5_text, de modo que el modelo lee imágenes y escribe código en el mismo pipeline.

El modelo base alcanza 61,1 en SWE-bench Verified (avg@3) según el informe técnico de MiMo-V2.6, por delante de su base Qwen3.5-9B (60,0). La licencia MIT del checkpoint original se mantiene en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de visión qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX con precisión mixta (5.059 bits por peso de media, group size 64); existen builds bf16 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), librería mlx-vlm |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal denso de tipo Qwen3_5ForConditionalGeneration. La entrada visual pasa por una torre de visión qwen3_5_vision que proyecta las representaciones de imagen al espacio del decodificador de texto qwen3_5_text. El checkpoint original se entrena mediante ajuste supervisado sobre Qwen3.5-9B con datos generados por el equipo MiMo, cubriendo cuatro dominios declarados: programación, tareas generales de agente, codificación visual y ciberseguridad. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica de esta publicación no está en el entrenamiento sino en la cuantización: se aplica precisión mixta manteniendo las capas sensibles a mayor precisión, con un resultado de 5.059 bits por peso de media y group size 64. La torre de visión se conserva íntegra, algo crítico para que el modelo siga leyendo píxeles reales tras la compresión. El autor declara haber validado la ruta de visión con una prueba de lectura de pose antes de publicar, y documenta que el modelo identifica correctamente la translucidez de un avatar superpuesto, el número de extremidades y la postura de las rodillas.

## Capacidades

- Generación de texto y razonamiento general en modo solo texto (invocando el modelo con num_images=0).
- Comprensión de imágenes: descripción de contenido visual, lectura de figuras, detección de elementos superpuestos y análisis de pose.
- Generación de código, incluyendo escritura de código a partir de capturas de pantalla o interfaces (codificación visual).
- Tareas agénticas de múltiples pasos orientadas a resolución de incidencias en repositorios.
- Capacidades de ciberseguridad, según los dominios de entrenamiento declarados por el equipo MiMo.
- Generación de texto alternativo (alt-text) para imágenes de producto e interfaz.
- Soporte de tool calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Control de calidad de pose en videojuegos de movimiento: el modelo recibe un fotograma con un avatar translúcido superpuesto sobre la cámara y verifica si la figura dibujada tiene extremidades correctas y una postura anatómicamente plausible. El autor documenta este flujo como validación real del build de 4 bits.
- Generación de alt-text en catálogos de producto: se pasa una imagen de producto o de interfaz y el modelo produce una descripción textual que alimenta sistemas de accesibilidad o metadatos de e-commerce, aprovechando que la torre de visión se mantiene intacta tras la cuantización.
- Reconstrucción de código desde capturas de pantalla: a partir de una imagen de una interfaz o de un fragmento de UI, el modelo genera el código correspondiente, útil en flujos de prototipado rápido o migración de diseños a implementación.
- Agente de resolución de incidencias en repositorios: con un rendimiento de 61,1 en SWE-bench Verified, el modelo puede integrarse en pipelines que reciben un issue de GitHub y proponen un parche, ejecutándose localmente en un Mac para evitar enviar código propietario a la nube.
- Asistente de programación en local para equipos con Apple Silicon: al ocupar 5,6 GB en formato MLX, cabe en portátiles de 8 GB de memoria unificada, lo que permite autocompletado y explicación de código sin conexión ni coste por token.
- Análisis de capturas en auditorías de seguridad: el modelo puede leer imágenes de paneles, configuraciones o interfaces y combinarlas con su conocimiento de ciberseguridad para señalar configuraciones expuestas en una revisión preliminar.
- Extracción de información de documentos visuales: lectura de figuras, gráficos e interfaces para convertirlos en texto estructurado en flujos de procesamiento por lotes en un Mac.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos proceden del informe técnico de MiMo-V2.6 y de la model card del autor de la cuantización. El resto de métricas del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluación internos de los autores y no leaderboards externos. No se han publicado resultados específicos del build de 4 bits; el autor advierte que la cuantización puede mover ligeramente las puntuaciones.

## Requisitos de hardware

- VRAM/memoria: 5,6 GB de pesos en 4 bits MLX; con overhead de ejecución conviene disponer de al menos 8 GB de memoria unificada.
- Equipos objetivo: Mac con Apple Silicon (serie M1 en adelante); el autor indica que el build de 4 bits está pensado para máquinas de 8 GB.
- GPU NVIDIA: no aplica directamente, ya que los pesos están en formato MLX; para CUDA habría que usar el checkpoint original en safetensors o una conversión GGUF.
- Despliegue: librería mlx-vlm sobre MLX; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Alternativas de calidad: el mismo autor publica builds bf16 (calidad completa) y 8 bits (intermedia) para equipos con más memoria.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-4bit (esta ficha) | 9,4B | no disponible | 61,1 (heredado del checkpoint fuente) | MIT | Hugging Face, formato MLX |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | 61,1 | MIT | Hugging Face, safetensors |
| Qwen/Qwen3.5-9B | 9B | no disponible | 60,0 | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la información disponible. No se dispone de datos de otras alternativas de la misma categoría para ampliar la tabla.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión; el autor reconoce que las puntuaciones exactas pueden variar respecto al checkpoint bf16.
- El modelo arrastra un sesgo postural documentado: tanto en bf16 como en 8 y 4 bits coloca los brazos bajos en lugar de en guardia alta, lo que indica un rasgo del modelo y no de la compresión.
- Riesgo de alucinación inherente a los modelos generativos; en tareas de control de calidad visual conviene validar las respuestas con un segundo mecanismo.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar flujos con ventanas largas.
- Los idiomas soportados no están especificados; no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- Este repositorio solo funciona con mlx-vlm sobre Apple Silicon; no es portable a CUDA ni a CPU convencional sin reconversión.
- Aunque la licencia es MIT, conviene verificar las condiciones del checkpoint base Qwen3.5-9B antes de un uso comercial a gran escala.
- El modelo está orientado a programación y tareas agénticas; su comportamiento en dominios ajenos a los datos de entrenamiento (código, agentes, visión, ciberseguridad) no está validado.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Checkpoint fuente: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Build bf16 del mismo autor: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Build 8 bits del mismo autor: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Perfil del autor: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Proyecto mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- SWE-bench: https://www.swebench.com/
