# locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-3

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-3` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-9B, publicado por el usuario locodoco, orientado a tareas de terminal basadas en texto. El modelo parte del checkpoint base Qwen3.5-9B y se entrena sobre el subconjunto `deepseek` del conjunto de datos `locodoco/terminal-lego-qwen35-matched-5296`, derivado a su vez de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por el profesor DeepSeek-V3.2.

El entrenamiento cubre 3 épocas completas, con 5.296 tareas por época, 1.986 pasos de optimizador, 98,1 millones de tokens de entrada y 38,4 millones de tokens supervisados, con una longitud máxima de secuencia de 16.384 tokens. Se actualizaron todos los parámetros de texto y la cabeza de salida, mientras que los pesos de visión y de predicción multi-token permanecieron congelados.

Su relevancia es acotada: se trata de un experimento de ajuste fino de nicho (tareas de terminal, seguimiento de trayectorias de un profesor concreto) con 0 descargas y 0 likes en el momento de la consulta, y con datos de benchmarks no publicados. Resulta interesante como referencia para quienes investigan SFT sobre trayectorias de agentes en entornos de terminal, no como modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | No disponible (el nombre indica 9B, sin verificar; el repo pesa 19,3 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (longitud máxima de secuencia usada en entrenamiento; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del checkpoint original de Qwen3.5) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen/Qwen3.5-9B. La model card no detalla la arquitectura interna más allá de indicar que se actualizaron todos los parámetros del modelo de texto y la cabeza de salida, mientras que los pesos de visión y de predicción multi-token se mantuvieron sin cambios. Esto implica que el modelo conserva componentes multimodales del base (etiqueta `image-text-to-text`), aunque el entrenamiento se centró en texto.

El proceso de entrenamiento usó 5.296 tareas por época durante 3 épocas, con un batch global de 8 trayectorias y 1.986 pasos de optimizador. En total se procesaron 98.100.414 tokens de entrada y 38.383.956 tokens supervisados, con secuencia máxima de 16.384 tokens. El optimizador fue AdamW con β = (0,9; 0,95) y weight decay cero; el learning rate tuvo 34 pasos de warmup hasta 1e-5 y después decaimiento coseno en cada época. Solo los tokens de contenido del asistente y de fin de turno contribuyeron a la pérdida. Los checkpoints de las épocas 1, 3 y 7 comparten una misma ejecución de entrenamiento por par estudiante-profesor, arrastrando el estado del optimizador. El profesor utilizado para generar las trayectorias fue DeepSeek-V3.2.

## Capacidades

- Generación de texto conversacional con la plantilla de chat de Qwen3.5.
- Ejecución de tareas de terminal basadas en texto: el ajuste se orienta a reproducir trayectorias de comandos y resolución de tareas en línea de comandos.
- Razonamiento multi-paso orientado a agentes, adquirido a partir de trayectorias del profesor DeepSeek-V3.2.
- Modo de razonamiento desactivable: la model card recomienda usar `enable_thinking=False` para coincidir con el entrenamiento (etiquetas think del modelo base).
- Capacidad multimodal heredada del base (etiqueta `image-text-to-text`), aunque los pesos de visión no se actualizaron durante el ajuste.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede generar secuencias de comandos de shell a partir de instrucciones en lenguaje natural, aprovechando el entrenamiento sobre trayectorias de terminal. Adecuado para prototipos de asistentes de operaciones, no para ejecución directa sin revisión.
- Agentes de resolución de incidencias en entornos aislados: integrado en un bucle de agente que propone comandos, observa la salida y corrige el plan, gracias al entrenamiento multi-paso sobre trayectorias.
- Generación de scripts de automatización en CI/CD: puede producir comandos y pipelines a partir de descripciones, aunque requiere validación humana antes de su ejecución en producción.
- Investigación en SFT sobre trayectorias de agentes: sirve como referencia reproducible para estudiar el efecto de destilar trayectorias de un profesor (DeepSeek-V3.2) en un estudiante de 9B con 3 épocas y 16.384 tokens de contexto.
- Evaluación comparativa de checkpoints intermedios: al existir checkpoints en las épocas 1, 3 y 7 de la misma ejecución, permite analizar la evolución del rendimiento con el número de épocas.
- Asistencia interactiva en consola para desarrolladores: como base para un asistente que explique comandos, sugiera correcciones y mantenga contexto de hasta 16.384 tokens en sesiones de depuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio pesa 19,3 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente bf16/fp16) para un modelo de ~9B; en bf16 se necesitarían del orden de 18-20 GB de VRAM solo para pesos, más overhead de contexto y activaciones, aunque este cálculo no está confirmado por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, cabría esperar viabilidad en GPU de 24 GB o superiores en precisión reducida, pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado. Con cuantización a 4-8 bits podría ser posible en tarjetas de 16-24 GB, pero no se documentan cuantizaciones publicadas.
- Opciones de despliegue: compatible con `transformers` (librería declarada) y con endpoints compatibles (etiqueta `endpoints_compatible`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-3 | No verificado (~9B por nombre) | 16.384 (entrenamiento) | SFT para tareas de terminal | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | Modelo multimodal de propósito general | Apache 2.0 | Hugging Face (modelo base) |
| Checkpoints epoch 1 y epoch 7 del mismo autor | No verificado (~9B) | 16.384 (entrenamiento) | Mismo SFT, distinto número de épocas | Apache 2.0 | Hugging Face (misma ejecución) |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo base y de trayectorias de un profesor concreto, puede heredar sesgos de ambos.
- Riesgo de alucinación: relevante en la generación de comandos de terminal; la propia model card advierte de revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Limitaciones de contexto: el entrenamiento se realizó con secuencia máxima de 16.384 tokens; no se documenta el contexto nativo del modelo base ni su comportamiento más allá de ese límite.
- Idiomas: no se especifican idiomas soportados; el entrenamiento se describe en inglés y orientado a terminal.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero los pesos han sido modificados mediante SFT y la licencia procede del checkpoint original de Qwen3.5; conviene revisar los términos del modelo base.
- Caveats para producción: 0 descargas y 0 likes en el momento de la consulta; sin benchmarks publicados; sin cuantizaciones documentadas; sin datos de latencia; el modo de razonamiento debe desactivarse (`enable_thinking=False`) para coincidir con el entrenamiento; los pesos de visión no se actualizaron, por lo que el rendimiento multimodal no está garantizado.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-deepseek-v3.2-epoch-3
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296
- Subconjunto `deepseek`: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/deepseek
- Conjunto de datos original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
