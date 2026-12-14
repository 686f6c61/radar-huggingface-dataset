# ahmedheakl/EfficientStream-2B

## Resumen

EfficientStream-2B es un modelo de lenguaje multimodal especializado en comprensión de vídeo en streaming, desarrollado por Ahmed Heakl y colaboradores (con participación de Fahad Shahbaz Khan y Salman Khan). Se construye mediante fine-tuning sobre Qwen3.5-2B y está diseñado para procesar flujos de vídeo continuos en tiempo real, manteniendo memoria de eventos pasados y emitiendo respuestas proactivas solo cuando corresponde. Resuelve el problema de la latencia y el coste computacional en la comprensión de vídeo en directo, un escenario donde los modelos multimodales convencionales reconstruyen el contexto en cada consulta.

La propuesta técnica se apoya en tres ideas: cachear el contexto en lugar de reconstruirlo, almacenar cada fragmento de vídeo una sola vez y entrenar al modelo para responder una vez por evento. Según la model card, responde en 0,97 s y mejora 10,9 puntos en percepción y 27,6 puntos en respuesta proactiva respecto a su backbone Qwen3.5-2B. Con 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) y un repositorio de 4,4 GB, el modelo está pensado para despliegue en dispositivos móviles y entornos de borde.

El modelo forma parte de una familia de tres tamaños (0,8B, 2B y 4B) publicada bajo licencia MIT, lo que facilita su uso comercial e integración en productos. Su relevancia actual reside en que aborda la comprensión de vídeo en streaming sobre hardware limitado, un nicho donde la mayoría de los modelos multimodales requieren GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-2B |
| Parametros totales | 2.213.241.664 (~2,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 tokens en despliegue vLLM (--max-model-len 32768) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

EfficientStream-2B parte de Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5, y se ajusta mediante fine-tuning para la tarea de vídeo en streaming. La innovación principal no reside en la arquitectura base sino en el mecanismo de inferencia en streaming: el modelo cachea su contexto en lugar de reconstruirlo en cada paso, almacena cada fragmento de vídeo una sola vez y se entrena para responder una vez por evento (respuesta proactiva). Esto reduce el coste de memoria y cómputo frente a aproximaciones que reprocesan el flujo completo.

El entrenamiento incluye un ajuste específico para la detección de eventos y la emisión de respuestas proactivas, evaluado en benchmarks como OVO-Timing, OmniMMI-PA, ProactiveVQA y LiveProBench. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El bucle de streaming en vivo (contexto cacheado, memoria KV en disco, alertas proactivas) se implementa en el repositorio de código asociado, que carga el checkpoint desde un directorio local.

## Capacidades

- Comprensión de vídeo en streaming en tiempo real, con procesamiento de fotogramas a una tasa configurable (por ejemplo, fps=1 en el ejemplo de transformers).
- Memoria de eventos pasados dentro del flujo de vídeo, gracias al contexto cacheado (TwinPast evalúa esta capacidad).
- Respuesta proactiva: emite respuestas cuando detecta un evento relevante, sin necesidad de una consulta explícita.
- Respuesta a preguntas sobre el contenido del vídeo (percepción y descripción).
- Procesamiento de vídeo completo (whole-clip) mediante transformers o vLLM, además del modo streaming.
- Compatibilidad con la API de OpenAI a través de vLLM (chat completions con video_url).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Vigilancia inteligente en el borde: el modelo puede procesar el flujo de una cámara IP en un dispositivo móvil o gateway y emitir alertas proactivas cuando detecta eventos (una persona entrando en una zona restringida), gracias a su respuesta proactiva y a la latencia de 0,97 s.
- Asistencia a personas con discapacidad visual: un teléfono móvil puede enviar el flujo de cámara al modelo y recibir descripciones o avisos en tiempo real, aprovechando el despliegue en dispositivos móviles y la memoria de eventos recientes.
- Análisis de retransmisiones deportivas: el modelo puede seguir un partido en directo y responder preguntas sobre jugadas recientes o generar comentarios automáticos, usando el contexto cacheado para recordar eventos anteriores.
- Monitorización de procesos industriales: integrado en una cámara de planta, detecta anomalías en la línea de producción y emite avisos proactivos, con despliegue en hardware de borde mediante vLLM.
- Robots de servicio y domótica: un robot doméstico puede interpretar el flujo de su cámara para responder a comandos del usuario y anticipar eventos (por ejemplo, avisar de que alguien ha entrado en casa), con la ventaja de ejecutarse en local.
- Teleasistencia y videollamadas: el modelo puede analizar el flujo de una videollamada y generar resúmenes o alertas sobre el estado del interlocutor, aprovechando la ventana de 32.768 tokens para mantener contexto prolongado.
- Análisis de tráfico urbano: procesamiento de cámaras de tráfico en streaming para detectar incidentes y generar avisos proactivos, con despliegue en servidores de borde con GPUs de gama media.

## Benchmarks y rendimiento

Percepción y memoria (precisión, %):

| Modelo | OVO-Bench | StreamingBench | StreamBench | ODV-Bench | TwinPast | Media |
|---|---|---|---|---|---|---|
| EfficientStream-4B | 72,6 | 87,3 | 55,6 | 76,5 | 60,0 | 70,4 |
| EfficientStream-2B | 66,5 | 84,1 | 54,8 | 64,5 | 57,3 | 65,4 |
| EfficientStream-0.8B | 63,4 | 79,8 | 53,3 | 55,3 | 53,6 | 61,1 |
| OneStreamer-4B | 72,2 | 86,8 | 51,9 | 71,3 | 55,4 | 67,5 |

Respuesta proactiva (%) y latencia:

| Modelo | OVO-Timing | OmniMMI-PA | ProactiveVQA | LiveProBench | Media | Latencia (s) |
|---|---|---|---|---|---|---|
| EfficientStream-4B | 47,6 | 61,5 | 46,1 | 61,7 | 54,2 | 1,64 |
| EfficientStream-2B | 35,4 | 60,0 | 43,3 | 50,1 | 47,2 | 0,97 |
| EfficientStream-0.8B | 26,4 | 50,0 | 40,0 | 44,2 | 40,2 | 0,85 |
| OneStreamer-4B | 40,1 | 49,5 | 47,5 | 58,9 | 49,0 | 9,02 |

La latencia se mide desde la pregunta hasta el final de la respuesta, sobre una AMD MI210. La model card indica que EfficientStream-2B supera a su backbone Qwen3.5-2B en 10,9 puntos de percepción y 27,6 puntos de respuesta proactiva.

## Requisitos de hardware

- VRAM estimada: con 2,2 B parámetros en precisión completa (fp16/bf16) se requieren aproximadamente 4,4 GB de pesos, más el espacio para el contexto KV (hasta 32.768 tokens) y los fotogramas de vídeo procesados. En cuantización de 4 bits podría caber en torno a 1,5-2 GB de pesos, aunque la model card no confirma formatos de cuantización disponibles.
- GPU recomendadas: AMD MI210 es la plataforma usada en las mediciones de latencia; por tamaño, el modelo es compatible con GPUs de consumo como RTX 4090, RTX 3090 o incluso RTX 4060 Ti de 16 GB, siempre que se ajuste la ventana de contexto.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8-16 GB de VRAM en fp16, y en GPUs de menor memoria si se aplica cuantización.
- Opciones de despliegue: transformers (>=5.14) con torchcodec y accelerate; vLLM (>=0.19.1) con `--max-model-len 32768 --limit-mm-per-prompt '{"video": 1}'`; el bucle de streaming en vivo se ejecuta desde el repositorio de código asociado.
- Latencia y throughput: 0,97 s de latencia por respuesta en AMD MI210 según la model card; no se publica throughput (tokens/s) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media percepción | Media proactiva | Latencia (s) | Licencia |
|---|---|---|---|---|---|---|
| EfficientStream-2B | ~2,2 B | 32.768 | 65,4 | 47,2 | 0,97 | MIT |
| EfficientStream-4B | ~4 B | no disponible | 70,4 | 54,2 | 1,64 | MIT |
| EfficientStream-0.8B | ~0,8 B | no disponible | 61,1 | 40,2 | 0,85 | MIT |
| OneStreamer-4B | ~4 B | no disponible | 67,5 | 49,0 | 9,02 | no disponible |

Frente a OneStreamer-4B, EfficientStream-2B ofrece una latencia casi diez veces menor (0,97 s frente a 9,02 s) con una media de percepción ligeramente inferior (65,4 frente a 67,5) y una media proactiva algo menor (47,2 frente a 49,0), pero con la mitad de parámetros. Frente a sus hermanos de familia, el 4B obtiene mejores puntuaciones a costa de mayor latencia, y el 0.8B es el más rápido pero el menos preciso. La licencia MIT de toda la familia EfficientStream facilita el uso comercial, dato no confirmado para OneStreamer-4B.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de Qwen3.5-2B, puede heredar sesgos del backbone.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en tareas de percepción de vídeo puede describir eventos no observados, especialmente con flujos ambiguos o de baja calidad.
- Limitaciones de contexto o idioma: la ventana de contexto es de hasta 32.768 tokens en vLLM; no se especifican los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; conviene revisar las condiciones de los pesos base de Qwen3.5-2B.
- Caveats para producción: el bucle de streaming en vivo (contexto cacheado, memoria KV en disco, alertas proactivas) no está incluido en el checkpoint y requiere el repositorio de código; el modelo se ha evaluado principalmente en benchmarks de streaming y su robustez en dominios muy específicos no está documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedheakl/EfficientStream-2B
- Paper (Hugging Face): https://huggingface.co/papers/2612.17232
- arXiv: https://arxiv.org/abs/2612.17232
- Código: https://github.com/ahmedheakl/EfficientStream
- Página del proyecto: https://ahmedheakl.github.io/EfficientStream/
- Modelo hermano 0.8B: https://huggingface.co/ahmedheakl/EfficientStream-0.8B
- Modelo hermano 4B: https://huggingface.co/ahmedheakl/EfficientStream-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
