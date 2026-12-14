# ahmedheakl/EfficientStream-4B

## Resumen

EfficientStream-4B es un modelo de lenguaje y vision especializado en la comprension de video en streaming en tiempo real, desarrollado por Ahmed Heakl y colaboradores (con la participacion de Fahad Shahbaz Khan y Salman Khan). Se construye mediante fine-tuning supervisado sobre Qwen3-VL-4B-Instruct y esta disenado para procesar flujos de video continuos manteniendo un contexto en cache, almacenando cada fragmento de video una sola vez y respondiendo de forma proactiva cuando ocurre un evento relevante. Resuelve el problema de la comprension de video en directo con latencia baja y memoria acotada, un escenario donde los modelos de video convencionales recompilan el contexto en cada fotograma.

El modelo forma parte de una familia de tres tamanos (0.8B, 2B y 4B), siendo esta la variante insignia. Cuenta con aproximadamente 4.437 millones de parametros (4.437.815.808 segun los metadatos del Hub), un repositorio de 8,9 GB en safetensors y soporte de contexto de hasta 32.768 tokens segun la configuracion de despliegue con vLLM. Su propuesta diferencial es la eficiencia: responde 5,5 veces mas rapido que OneStreamer-4B (1,64 s frente a 9,02 s de latencia) manteniendo un promedio superior en benchmarks de percepcion y de respuesta proactiva.

La relevancia actual del modelo radica en su orientacion a dispositivos moviles y a la inferencia en el borde, combinada con una licencia MIT permisiva. Esto lo situa como una opcion practica para aplicaciones de asistencia en directo, vigilancia inteligente, accesibilidad o robotica donde el video llega de forma continua y la respuesta debe producirse en el momento adecuado, no tras procesar el clip completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL-4B-Instruct), con cache de contexto y memoria KV en disco para streaming |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

EfficientStream-4B parte de Qwen3-VL-4B-Instruct, un transformer multimodal de tipo image-text-to-text, y se adapta mediante fine-tuning supervisado para la tarea de video-text-to-text en streaming. La innovacion principal no reside en la arquitectura base sino en el diseno del pipeline de inferencia: el modelo cachea su contexto en lugar de reconstruirlo en cada paso, almacena cada fragmento de video una unica vez y se entrena para responder una sola vez por evento. Esto reduce el coste computacional del procesamiento continuo y habilita la memoria KV en disco mencionada en el codigo del proyecto.

El modelo se entrena especificamente para respuestas proactivas, es decir, para decidir cuando emitir una respuesta en funcion de los eventos observados en el flujo de video, no solo para responder a preguntas explicitas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El paper asociado (arXiv 2612.17232) contiene las tablas completas de resultados y presumiblemente los detalles de entrenamiento, aunque no se incluyen en la informacion disponible.

## Capacidades

- Comprension de video en streaming en tiempo real, con procesamiento de fotogramas a 1 fps en el ejemplo de uso.
- Generacion de texto y respuesta a preguntas sobre el contenido de un video (video-text-to-text).
- Respuesta proactiva: el modelo emite alertas o respuestas cuando detecta un evento relevante, sin necesidad de una pregunta explicita.
- Memoria de contexto a largo plazo dentro del flujo de video (benchmark TwinPast), recordando lo observado tiempo atras.
- Procesamiento de clips completos mediante Transformers o vLLM, ademas del bucle de streaming en vivo del repositorio de codigo.
- Soporte multimodal de imagen y texto heredado de Qwen3-VL-4B-Instruct (vision de imagenes y texto).
- Compatible con endpoints y con la API de OpenAI a traves de vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia en directo para personas con discapacidad visual: el modelo procesa el flujo de camara del movil y describe o alerta sobre eventos relevantes en tiempo real, aprovechando su baja latencia (1,64 s) y su capacidad de respuesta proactiva.
- Vigilancia inteligente en el borde: desplegado en dispositivos con GPU modesta, analiza camaras de seguridad de forma continua y emite alertas solo cuando detecta un evento, gracias al entrenamiento para responder una vez por evento y a la cache de contexto.
- Robotica y drones: integrado en un bucle de percepcion en streaming, el modelo mantiene memoria de lo observado y responde a eventos sin reconstruir el contexto, lo que reduce el coste computacional a bordo.
- Analisis de retransmisiones deportivas o eventos en vivo: identifica momentos clave y genera comentarios o resumenes en el momento en que ocurren, usando los benchmarks de timing (OVO-Timing, LiveProBench) como referencia de su idoneidad.
- Accesibilidad en videollamadas o clases online: monitoriza el video entrante y avisa de eventos o cambios relevantes, con memoria de lo sucedido minutos antes (TwinPast).
- Moderacion de contenido en directo: procesa el flujo de video de una plataforma y detecta contenido inapropiado de forma proactiva, con latencia compatible con la intervencion en tiempo real.
- Automatizacion de tareas de inspeccion industrial: analiza video de camaras en lineas de produccion y alerta de anomalias, aprovechando el bajo consumo de memoria del cacheo de contexto.

## Benchmarks y rendimiento

Percepcion y memoria (precision, %):

| Modelo | OVO-Bench | StreamingBench | StreamBench | ODV-Bench | TwinPast | Media |
|---|---|---|---|---|---|---|
| EfficientStream-4B | 72.6 | 87.3 | 55.6 | 76.5 | 60.0 | 70.4 |
| EfficientStream-2B | 66.5 | 84.1 | 54.8 | 64.5 | 57.3 | 65.4 |
| EfficientStream-0.8B | 63.4 | 79.8 | 53.3 | 55.3 | 53.6 | 61.1 |
| OneStreamer-4B | 72.2 | 86.8 | 51.9 | 71.3 | 55.4 | 67.5 |

Respuesta proactiva (%) y latencia:

| Modelo | OVO-Timing | OmniMMI-PA | ProactiveVQA | LiveProBench | Media | Latencia (s) |
|---|---|---|---|---|---|---|
| EfficientStream-4B | 47.6 | 61.5 | 46.1 | 61.7 | 54.2 | 1.64 |
| EfficientStream-2B | 35.4 | 60.0 | 43.3 | 50.1 | 47.2 | 0.97 |
| EfficientStream-0.8B | 26.4 | 50.0 | 40.0 | 44.2 | 40.2 | 0.85 |
| OneStreamer-4B | 40.1 | 49.5 | 47.5 | 58.9 | 49.0 | 9.02 |

La latencia se mide desde la pregunta hasta el final de la respuesta, sobre una AMD MI210. Las tablas completas estan en el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en safetensors ocupan 8,9 GB, por lo que en precision completa se necesitan al menos 10-12 GB de VRAM; con cuantizacion de 8 bits o 4 bits el requisito baja aproximadamente a 5-6 GB y 3-4 GB respectivamente (estimacion, no publicada en la model card).
- GPU recomendadas: AMD MI210 (usada en los benchmarks de latencia), NVIDIA A100 y H100 para despliegues de produccion con vLLM; RTX 4090 y RTX 3090 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en precision completa y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (>=4.57) con torchcodec y accelerate, vLLM (>=0.19.1) con `--max-model-len 32768 --limit-mm-per-prompt '{"video": 1}'`, y el bucle de streaming en vivo del repositorio de codigo. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: latencia de 1,64 s por respuesta en AMD MI210; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media percepcion | Media proactiva | Latencia (s) | Licencia |
|---|---|---|---|---|---|---|
| EfficientStream-4B | 4,4B | 32.768 | 70.4 | 54.2 | 1.64 | MIT |
| OneStreamer-4B | no disponible | no disponible | 67.5 | 49.0 | 9.02 | no disponible |
| EfficientStream-2B | ~2B | 32.768 | 65.4 | 47.2 | 0.97 | MIT |
| EfficientStream-0.8B | ~0,8B | 32.768 | 61.1 | 40.2 | 0.85 | MIT |

EfficientStream-4B supera a OneStreamer-4B en las cinco metricas de percepcion y en las cuatro de respuesta proactiva, con una latencia 5,5 veces menor. Frente a sus hermanos menores de la misma familia, ofrece la mejor precision a costa de mayor latencia y requisitos de memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar de Qwen3-VL-4B-Instruct, puede arrastrar los sesgos de su modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier LLM; en tareas de video en streaming puede describir eventos no observados o malinterpretar fotogramas ambiguos.
- Limitaciones de contexto o idioma: la model card no especifica los idiomas soportados; el contexto maximo recomendado es de 32.768 tokens y el ejemplo de uso procesa video a 1 fps, lo que limita la resolucion temporal.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-4B-Instruct por si imponen restricciones adicionales.
- Caveats para produccion: el ejemplo de Transformers y vLLM procesa clips completos, no el bucle de streaming en vivo, que requiere el codigo del repositorio y la memoria KV en disco; la latencia de 1,64 s se midio en AMD MI210 y puede variar en otras GPU. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que su madurez en produccion esta por validar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedheakl/EfficientStream-4B
- Paper (Hugging Face Papers): https://huggingface.co/papers/2612.17232
- arXiv: https://arxiv.org/abs/2612.17232
- Codigo: https://github.com/ahmedheakl/EfficientStream
- Pagina del proyecto: https://ahmedheakl.github.io/EfficientStream/
- Variante 0.8B: https://huggingface.co/ahmedheakl/EfficientStream-0.8B
- Variante 2B: https://huggingface.co/ahmedheakl/EfficientStream-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
