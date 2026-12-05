# Intel/fight-and-violence-detection

## Resumen

Fight and Violence Detection es un caso de uso de analitica para metro (transporte ferroviario urbano) publicado por Intel en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que empaqueta Qwen3.5-2B, un modelo de lenguaje y vision (VLM) de Alibaba bajo licencia Apache-2.0, cuantizado a INT4 en formato OpenVINO IR y acompanado de scripts de ejemplo que lo aplican a la deteccion de peleas y agresiones fisicas en imagenes y flujos de video. El identificador del repositorio agrupa pesos pre-cuantizados, un clip de video de muestra y codigo Python de inferencia.

El problema que aborda es el filtrado automatico de incidentes violentos en entornos de vigilancia: plataformas, tornos, pasillos y zonas restringidas. En lugar de entrenar un clasificador binario especifico, el ejemplo formula la tarea como una pregunta en lenguaje natural al VLM ("does this image show people boxing, punching, or physically fighting each other?"), de modo que la misma tuberia puede reorientarse a otros comportamientos editando el prompt, sin reentrenamiento.

Su relevancia actual es doble: por un lado demuestra el patron de reutilizacion de un VLM generico como clasificador de alerta con umbrales de prompt, y por otro documenta el despliegue local en CPU y GPU mediante OpenVINO GenAI y DLStreamer, sin dependencia de servicios en la nube. El repositorio es pequeno (0,1 GB) y tiene un uso muy limitado en la comunidad (133 descargas, 1 like), lo que conviene tener en cuenta al evaluarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3.5-2B (transformer multimodal) |
| Parametros totales | 2 mil millones (heredados del modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (unica precision soportada por el script de exportacion) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (pesos derivados de Qwen3.5-2B, Apache-2.0) |
| Formato de pesos | OpenVINO IR (modelo y tokenizer); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un VLM de Alibaba con 2 mil millones de parametros que procesa pares imagen-texto y genera texto autoregresivo. Intel no aporta entrenamiento propio: el repositorio contiene una conversion a OpenVINO IR y una cuantizacion INT4 del modelo base, junto con el tokenizer. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se reproducen aqui.

La innovacion tecnica del artefacto esta en el pipeline de inferencia, no en los pesos. El ejemplo de OpenVINO GenAI muestrea un fotograma cada `FRAME_STRIDE` (15 por defecto) y envia ese fotograma al VLM con un prompt corto y `max_new_tokens = 8`; la respuesta yes/no se mantiene entre inferencias y se superpone como banner de alerta, lo que reduce la carga computacional frente a evaluar cada fotograma. El ejemplo de DLStreamer integra el mismo modelo en una tuberia de video nativa. El soporte se limita a CPU y GPU integrada; la NPU no esta soportada.

## Capacidades

- Clasificacion de violencia en imagenes y video mediante prompt en lenguaje natural, con respuesta de una sola palabra (yes/no).
- Deteccion de peleas, boxeo, sparring y confrontaciones fisicas; el ejemplo trata el sparring como positivo y no lo distingue de una agresion real.
- Reorientacion a otros comportamientos (vandalismo, aglomeraciones agresivas) editando el prompt, sin reentrenamiento.
- Procesamiento de flujo de video con muestreo de fotogramas y persistencia de la alerta entre inferencias.
- Generacion de texto e imagen-texto a texto propias del VLM base Qwen3.5-2B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales: modo thinking, vision adicional o audio no documentados; la unica modalidad confirmada es imagen mas texto.

## Casos de uso

- Seguridad en plataformas y vestibulos de metro: el pipeline evalua fotogramas muestreados de las camaras y activa un banner de alerta cuando el VLM responde afirmativamente, lo que permite al operador revisar el clip antes de escalar el incidente.
- Monitorizacion de tornos y colas: al aplicar el mismo prompt a las camaras de las canceladoras, se detectan confrontaciones fisicas en zonas de alta densidad de pasajeros, con la ventaja de que la alerta se mantiene entre inferencias y evita parpadeos.
- Vigilancia de cocheras e instalaciones restringidas: el modelo se ejecuta en CPU o GPU integrada local, sin enviar video a la nube, lo que encaja con requisitos de privacidad de instalaciones criticas.
- Escalado automatizado de incidentes: al confirmarse violencia, el script puede disparar la captura de video y la notificacion al centro de control, usando la respuesta yes/no como condicion booleana en la logica de negocio.
- Reorientacion a otros comportamientos sin reentrenar: cambiando el prompt se puede usar el mismo artefacto para vandalismo o aglomeraciones agresivas, lo que reduce el coste de cubrir nuevos casos de uso.
- Prototipado y evaluacion de VLM en el borde: sirve como referencia para medir latencia y precision de un VLM de 2B cuantizado a INT4 en hardware Intel antes de comprometerse con un despliegue mayor.
- Filtrado previo en archivos de video: el muestreo cada 15 fotogramas permite procesar grabaciones historicas para localizar segmentos candidatos y reducir el volumen de revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni latencia para la tarea de deteccion de violencia, ni comparaciones con clasificadores especializados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un modelo de 2B en INT4, la huella de pesos ronda los 1-1,5 GB, pero la memoria adicional para vision y cache KV no esta documentada.
- GPU recomendadas: GPU integradas Intel (el ejemplo usa `DEVICE = "GPU"` con cache en disco); no se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado; el soporte declarado es CPU y GPU Intel, sin referencia a GPUs de consumo de NVIDIA o AMD.
- NPU: no soportada.
- Opciones de despliegue: OpenVINO GenAI 2026.4.1 con Tokenizers 2026.4.1.0, o DLStreamer 2026.2.0 enlazado a ese stack; la imagen oficial de DLStreamer 2026.2.0 incluye librerias mas antiguas y no es compatible.
- Requisitos de software: Python 3.11 o superior, FFmpeg para transcodificar el video de muestra, entorno virtual con `--system-site-packages`.
- Latencia y throughput: no disponibles; el diseno con `FRAME_STRIDE = 15` sugiere que la inferencia por fotograma es el cuello de botella y que no se busca tiempo real denso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Intel/fight-and-violence-detection | 2B (Qwen3.5-2B INT4) | no disponible | Alerta de violencia via VLM | MIT | Hugging Face, OpenVINO IR |
| Qwen3.5-2B (base) | 2B | no disponible | VLM generalista | Apache-2.0 | Hugging Face |
| Clasificadores binarios de violencia especializados | no disponible | no aplica | Clasificacion de imagen | variable | variable |

La comparacion con clasificadores especializados no puede cuantificarse porque no hay benchmarks publicados en la informacion disponible. La diferencia cualitativa es que este artefacto no entrena un clasificador, sino que reutiliza un VLM generico con prompt, lo que facilita reorientar la tarea a costa de una precision y latencia no verificadas.

## Limitaciones y advertencias

- El sparring se trata como ejemplo positivo y no se distingue de una agresion real; la model card recomienda revisar las alertas antes de actuar.
- No hay metricas de falsos positivos ni de falsos negativos; el riesgo de alucinacion del VLM al responder yes/no no esta cuantificado.
- Solo soporta ingles en los prompts y en la documentacion.
- La licencia del artefacto es MIT, pero los pesos derivan de Qwen3.5-2B (Apache-2.0); conviene verificar el cumplimiento de ambas al redistribuir.
- El script de exportacion solo acepta INT4 y no exporta pesos ni cuantiza localmente; no hay opcion de FP16 u otras precisiones.
- La NPU no esta soportada y la imagen oficial de DLStreamer 2026.2.0 no es compatible, lo que complica el despliegue en entornos estandarizados.
- El repositorio tiene un uso comunitario muy bajo (133 descargas, 1 like) y fue actualizado por ultima vez en noviembre de 2026; no hay evidencia de mantenimiento activo.
- El muestreo cada 15 fotogramas puede perder incidentes breves entre fotogramas evaluados.
- No se documentan sesgos demograficos ni de contexto del VLM base; en vigilancia, esto es un riesgo relevante para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/fight-and-violence-detection
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Version pre-cuantizada OpenVINO: https://huggingface.co/OpenVINO/Qwen3.5-2B-int4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
- Pagina corporativa de Intel: https://www.intel.com/content/www/us/en/homepage.html
