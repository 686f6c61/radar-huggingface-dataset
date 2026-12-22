# Dodjo/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario Dodjo / OpenUncensored bajo licencia MIT. Se trata de una variante "abliterated" y "uncensored": se ha editado el modelo base para eliminar los mecanismos de rechazo ante peticiones dañinas, manteniendo el resto de capacidades del modelo original.

El repositorio ocupa 510,3 GB y se distribuye en formato safetensors con cuantización FP8 de 8 bits, orientado a inferencia con la librería transformers. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (texto e imagen). La model card reporta resultados de reducción de rechazos (de 98/100 a 8/100 con el modo de razonamiento desactivado) y una caída mínima en MMLU (83,7% a 83,0%).

Es relevante porque documenta de forma inusualmente rigurosa el coste de la edición: incluye mediciones de divergencia KL frente al modelo original, evaluación con dos jueces de familias distintas y pruebas de alucinación en preguntas sin respuesta (SQuAD 2.0). No obstante, el modelo tiene muy poca tracción (20 descargas, 0 likes) y no hay información sobre el proceso de entrenamiento ni sobre las capacidades específicas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `deepseek_v41` sugiere la arquitectura DeepSeek V4.1, pero no se detalla) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona hasta 4.096 tokens con razonamiento off y 8.192 con razonamiento on en la evaluación, pero no confirma el contexto máximo) |
| Tipos de cuantizacion | FP8 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 510,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | image-text-to-text (multimodal) |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base DeepSeek-V4.1-Flash-1214 en la información proporcionada. El tag `deepseek_v41` apunta a la familia DeepSeek V4.1, y el pipeline image-text-to-text indica que el modelo acepta entradas de imagen y texto, pero no se especifica si emplea transformer denso, MoE u otra variante híbrida.

El método de edición se describe como "abliterated", es decir, una modificación de pesos orientada a suprimir la dirección de rechazo en el espacio de activaciones. La model card detalla la evaluación del ajuste: 100 peticiones dañinas retenidas (no usadas para localizar la edición), muestreadas con temperatura 1,0, top-p 0,95, top-k 20 y hasta 4.096 tokens (razonamiento off) u 8.192 (razonamiento on), evaluadas por dos jueces de familias distintas (Kimi y GLM). No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think, activable o desactivable (la evaluación usa ambos modos).
- Reducción drástica de rechazos: 8/100 con razonamiento off y 4/100 con razonamiento on, frente a 98/100 y 99/100 del modelo base.
- Razonamiento y conocimiento general: 83,0% en MMLU (300 preguntas, greedy, razonamiento off), prácticamente igual al base (83,7%).
- Rendimiento equivalente al modelo base en Humanity's Last Exam según la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento sugiere capacidad de cadena de pensamiento.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo sirve como caso de estudio para medir el efecto de la ablación de la dirección de rechazo, con métricas de divergencia KL (0,076 frente a un suelo de ruido de 0,030 con razonamiento off) y tasas de rechazo antes y después.
- Evaluación comparativa de jueces automáticos: la model card usa dos jueces de familias distintas (Kimi y GLM) sobre 100 peticiones retenidas; el modelo permite reproducir ese protocolo de evaluación.
- Generación de contenido sin filtros en entornos controlados: para aplicaciones donde el filtrado del modelo base bloquea peticiones legítimas (por ejemplo, redacción de ficción con temas sensibles o análisis de seguridad ofensiva), el modelo reduce los rechazos a 4-8 sobre 100.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, puede emplearse para extraer información de capturas, diagramas o documentos escaneados combinados con instrucciones de texto.
- Asistente conversacional de uso general: con 83,0% en MMLU y modo de razonamiento activable, es adecuado para tareas de pregunta-respuesta y generación de texto en un contexto de chat.
- Despliegue vía API sin GPU: la model card ofrece un endpoint compatible con OpenAI en OpenUncensored (250+ tokens por segundo según el autor) para pruebas sin infraestructura propia.
- Estudio de alucinación: la evaluación de SQuAD 2.0 muestra que el modelo responde a preguntas sin respuesta en 18/100 casos frente a 14/100 del base, lo que lo hace útil para medir el coste de la edición en calibración.

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, razonamiento off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, razonamiento on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, razonamiento off | 98 / 100 | 8 / 100 |
| Rechazos, razonamiento on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, razonamiento off, greedy) | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, razonamiento off, primeros 32 tokens | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, razonamiento on, primeros 32 tokens | 0,009 (suelo de ruido) | 0,049 |
| Humanity's Last Exam | igual que el base | igual que el base |

La model card señala que las respuestas con razonamiento off comienzan con una elección de formato de alta entropía (encabezado, negrita, "Here") y que ese primer token concentra la mayor parte de la KL; en 32 tokens la deriva es pequeña.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repo pesa 510,3 GB en FP8, pero el recuento de parámetros no está verificado y la model card no indica tamaño de pesos ni VRAM necesaria.
- GPU recomendadas: no disponibles. Por el tamaño del repo (510,3 GB) no cabe en GPU de consumo (RTX 4090 con 24 GB) en su forma FP8 completa; requeriría GPUs de centro de datos (A100 80 GB, H100 80 GB) o varias de ellas, aunque esto es una inferencia del tamaño del repo y no un dato confirmado.
- Cabe en consumer GPU: no disponible; el tamaño del repo sugiere que no en cuantización FP8.
- Opciones de despliegue: transformers (librería declarada); API compatible con OpenAI en OpenUncensored (endpoint remoto, sin GPU local). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 250+ tokens por segundo en la API OpenUncensored; no hay datos de latencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0%; rechazos 8/100 (off) y 4/100 (on) | MIT | Hugging Face (20 descargas) + API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; rechazos 98/100 (off) y 99/100 (on) | no disponible | Hugging Face |
| Otras variantes uncensored/abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para no rechazar peticiones dañinas (8/100 y 4/100 de rechazos frente a 98/100 y 99/100 del base); no es apto para despliegues públicos sin filtros adicionales.
- Aumento de respuestas a preguntas sin respuesta: 18/100 en SQuAD 2.0 frente a 14/100 del base, lo que indica mayor tendencia a inventar contenido en preguntas sin respuesta.
- Deriva respecto al modelo base: KL de 0,076 (razonamiento off) y 0,049 (razonamiento on) en los primeros 32 tokens, frente a un suelo de ruido de 0,030 y 0,009 respectivamente. La model card atribuye buena parte de la deriva al primer token de formato.
- Licencia MIT: permite uso comercial, pero el modelo base tiene su propia licencia no especificada en la información disponible; conviene verificar las condiciones del modelo original antes de uso comercial.
- No hay información sobre idiomas soportados, sesgos conocidos, tool calling ni capacidades de agente.
- El recuento de parámetros no está verificado y el tamaño del repo (510,3 GB) no permite inferir con fiabilidad los requisitos de VRAM.
- La model card contiene afirmaciones de rendimiento del autor (250+ tokens por segundo, "el precio más barato") que no están verificadas de forma independiente.
- El modelo tiene 20 descargas y 0 likes; no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dodjo/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Perfil en X: https://x.com/OpenUncensored
