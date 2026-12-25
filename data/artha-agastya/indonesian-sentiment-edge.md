# artha-agastya/indonesian-sentiment-edge

## Resumen

`indonesian-sentiment-edge` es un clasificador de sentimiento en indonesio disenado para despliegue en dispositivos con recursos limitados. Lo desarrolla el usuario de Hugging Face artha-agastya y deriva de un proceso de destilacion de conocimiento desde IndoBERT-base (110M parametros) hacia una arquitectura TinyBERT-4L de 14M parametros con 4 capas y dimension oculta de 312. Clasifica texto en tres etiquetas: positive, negative y neutral.

El modelo resuelve un problema concreto: obtener analisis de sentimiento en indonesio con latencia baja y huella de memoria reducida en entornos edge (moviles, gateways IoT, servicios embebidos), donde un transformer de 110M parametros resulta demasiado costoso. Segun la model card, sacrifica aproximadamente 3 puntos de precision a cambio de una aceleracion de 20x frente al modelo profesor.

Es relevante ahora porque el indonesio es un idioma con relativamente pocos clasificadores especializados y ligeros, y porque el modelo se distribuye con pesos en formato ONNX listo para `onnxruntime`, lo que simplifica la integracion en produccion sin necesidad de un servidor de inferencia completo. El repositorio es muy reciente (actualizado el 2026-12-25) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyBERT-4L (4 capas, dimension oculta 312) |
| Parametros totales | 14M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; los ejemplos de uso truncan a `max_length=128` |
| Tipos de cuantizacion | no disponible (los pesos se publican en ONNX; no se detallan variantes int8/float16) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`); tokenizador compatible con `transformers` |
| Tarea | Clasificacion de texto (text-classification), 3 clases: negative, neutral, positive |
| Modelo profesor | IndoBERT-base (110M parametros) |
| Dataset de entrenamiento | `artha-agastya/indonesian-sentiment-dataset` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder compacto de tipo TinyBERT con 4 capas y dimension oculta de 312, con 14M de parametros totales. Se entreno mediante destilacion de conocimiento desde IndoBERT-base (110M parametros) combinada con ajuste fino sobre la tarea de clasificacion de sentimiento en tres clases. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de regularizacion adicionales.

La innovacion tecnica principal es el propio proceso de destilacion orientado a eficiencia: reduce el tamano en aproximadamente 7,8x respecto al profesor (14M frente a 110M) manteniendo un macro F1 de 0,891 en el conjunto de evaluacion de resenas. El modelo se exporta a ONNX, lo que permite ejecutarlo con `onnxruntime` en CPU y en dispositivos de borde sin depender de PyTorch en tiempo de inferencia. La model card indica una aceleracion de 20x frente al profesor, a costa de unos 3 puntos de precision.

## Capacidades

- Clasificacion de sentimiento en indonesio con tres etiquetas: positive, negative y neutral.
- Inferencia ligera mediante ONNX Runtime, sin necesidad de GPU.
- Clasificacion de textos cortos y medianos; los ejemplos de la model card truncan a 128 tokens.
- Ejecucion en entornos edge y moviles por su huella de 14M de parametros.
- Servido como API REST mediante FastAPI (`python -m inference.server`), segun la model card.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni capacidades de agente: es un modelo discriminativo de clasificacion.
- No dispone de modo de vision, audio ni thinking mode.
- Cobertura monoidioma: solo indonesio; no se declaran capacidades multilingues.

## Casos de uso

- Moderacion y analisis de resenas de comercio electronico: el modelo clasifica resenas de producto en indonesio y permite agregar el sentimiento por producto o vendedor. Su tamano de 14M lo hace viable para procesar lotes grandes en CPU.
- Monitorizacion de redes sociales en tiempo casi real: al ejecutarse con ONNX Runtime en un gateway o contenedor pequeño, puede puntuar miles de publicaciones por minuto y detectar picos de sentimiento negativo.
- Atencion al cliente en moviles: integrado en una aplicacion Android o iOS mediante ONNX Runtime Mobile para enrutar automaticamente quejas (negative) frente a consultas neutras o comentarios positivos.
- Enrutado de tickets en mesas de ayuda: clasificar el tono de un mensaje entrante como paso previo a un sistema de triaje, derivando los mensajes negativos a agentes humanos.
- Analisis de encuestas y formularios abiertos: procesar respuestas de texto libre en indonesio y convertir cada respuesta en una etiqueta de sentimiento para informes agregados.
- Deteccion de crisis de marca: alimentar un panel que vigile menciones publicas y dispare alertas cuando el porcentaje de sentimiento negativo supere un umbral.
- Sistemas offline en zonas con conectividad limitada: al no requerir GPU ni acceso a la nube, encaja en dispositivos desplegados en campo para analisis local de texto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente, `verified: false`):

| Dataset | Macro F1 | Accuracy |
|---|---|---|
| Indonesian Reviews (`artha-agastya/indonesian-sentiment-dataset`) | 0,891 | 0,895 |
| Indonesian Sarcasm | 0,898 | 0,902 |
| Indonesian News | 0,885 | 0,890 |

No se han publicado resultados de benchmarks comparativos con otros modelos ni metricas de tareas estandar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador de sentimiento.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia ONNX en CPU. Con pesos float32, los 14M de parametros ocupan aproximadamente 56 MB, mas el overhead del tokenizador y del grafo ONNX.
- GPU recomendadas: innecesarias. El modelo esta pensado para CPU y dispositivos de borde; puede ejecutarse en cualquier CPU x86 o ARM.
- Cabe en hardware consumer y en moviles sin problema por su tamano reducido.
- Opciones de despliegue: `onnxruntime` (Python), servidor FastAPI incluido en el repositorio segun la model card, y exportacion a ONNX Runtime Mobile para dispositivos.
- Latencia y throughput: no disponible en cifras absolutas; la model card solo afirma una aceleracion de 20x frente a IndoBERT-base (110M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| indonesian-sentiment-edge | 14M | no disponible | MIT | ONNX | Macro F1 0,891; accuracy 0,895 | Hugging Face |
| IndoBERT-base (profesor) | 110M | no disponible | no disponible en esta informacion | no disponible | no disponible en esta informacion | Hugging Face / IndoBERT |
| Otros clasificadores de sentimiento en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo compara con su profesor, IndoBERT-base (110M), senalando una perdida de aproximadamente 3 puntos de precision y una ganancia de 20x en velocidad. No se dispone de datos de benchmarks de otros clasificadores indonesios en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado principalmente con texto de redes sociales y comercio electronico; puede generalizar mal a indonesio formal o academico.
- La deteccion de sarcasmo sigue siendo dificil: la model card advierte que el rendimiento cae en textos fuertemente sarcasticos.
- El compromiso de destilacion implica una perdida de unos 3 puntos de precision frente a IndoBERT-base.
- Los resultados de benchmarks son declarados por el autor y no estan verificados por un tercero (`verified: false`).
- Cobertura monoidioma: no maneja textos en otros idiomas ni text mixing con indonesio.
- El repositorio es muy reciente y sin traccion (0 descargas, 0 likes); conviene auditar el dataset de entrenamiento y validar el modelo en datos propios antes de produccion.
- Licencia MIT: permite uso comercial con atribucion y sin garantia; revisar las obligaciones de la licencia en el despliegue.
- No se detalla la longitud de contexto real ni la cuantizacion recomendada para produccion; la model card acota el uso a `max_length=128`.
- La model card menciona sarcasmo en la evaluacion (Macro F1 0,898) pero a la vez advierte de caida en textos fuertemente sarcasticos; existe cierta tension entre ambas afirmaciones que conviene contrastar.

## Enlaces

- Hugging Face: https://huggingface.co/artha-agastya/indonesian-sentiment-edge
- Repositorio GitHub (segun la citacion de la model card): https://github.com/arthaAgastya/indonesian-sentiment-edge
- Dataset: artha-agastya/indonesian-sentiment-dataset (referenciado en la model card; sin URL completa en la informacion proporcionada)
