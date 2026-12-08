# bohdanhapak/emotion-mdeberta-v3-en-sk

## Resumen

El modelo `bohdanhapak/emotion-mdeberta-v3-en-sk` es un clasificador de emociones de texto ajustado (fine-tuned) a partir de `microsoft/mdeberta-v3-base`. Lo desarrolla el autor bohdanhapak en el marco de un proyecto de fin de grado en la FEI TUKE, y resuelve una tarea concreta: asignar a un texto en inglés o eslovaco una de las seis emociones del dataset `dair-ai/emotion` (sadness, joy, love, anger, fear, surprise).

Tecnicamente es un transformer encoder de la familia DeBERTa-v2 (mDeBERTa-v3), con 278.813.958 parametros totales y pesos en formato safetensors. La innovacion respecto al modelo base es el ajuste supervisado sobre datos en ingles mas eslovaco traducido automaticamente (estrategia translate-train), lo que extiende la cobertura a un idioma de bajos recursos como el eslovaco.

Su relevancia practica es acotada pero clara: sirve como segundo nivel de un sistema de deteccion de toxicidad en dos etapas, clasificando el espectro emocional de un texto. La licencia MIT facilita su uso comercial y su integracion en pipelines de moderacion de contenido o analisis de sentimiento fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, DeBERTa-v2 (mDeBERTa-v3-base) |
| Parametros totales | 278.813.958 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base mDeBERTa-v3 admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | ingles (en), eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 1.1 GB |
| Pipeline | text-classification |
| Modelo base | microsoft/mdeberta-v3-base |
| Dataset de entrenamiento | dair-ai/emotion |
| Etiquetas | sadness, joy, love, anger, fear, surprise |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de mDeBERTa-v3-base, un encoder transformer multilingue de la familia DeBERTa-v2 con atencion disentangled y embeddings de posicion relativos. Sobre esa base se anade una cabeza de clasificacion de seis clases y se ajusta de forma supervisada para la tarea de reconocimiento de emociones.

El entrenamiento usa datos en ingles junto con datos en eslovaco traducidos automaticamente a partir del conjunto original (translate-train), con hiperparametros de learning rate 2e-5, batch size 16, 3 epocas y semilla 42. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un ajuste supervisado clasico de clasificacion. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la fuente `dair-ai/emotion`.

## Capacidades

- Clasificacion de texto en seis emociones: sadness, joy, love, anger, fear, surprise.
- Procesamiento de texto en ingles y en eslovaco.
- Salida de etiqueta de clasificacion con puntuacion de confianza (pipeline `text-classification` de transformers).
- Integracion con text-embeddings-inference y endpoints compatibles.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de capacidades de vision, audio ni modo de pensamiento (thinking).
- No es un modelo de agentes ni de conversacion multi-turno.

## Casos de uso

- Moderacion de contenido en dos niveles: como segundo nivel de un sistema de deteccion de toxicidad, clasifica el espectro emocional de un mensaje ya marcado como potencialmente toxico, permitiendo distinguir entre anger, fear o sadness y graduar la respuesta.
- Analisis de sentimiento fino en redes sociales: clasificar publicaciones en ingles o eslovaco en seis emociones para estudios de opinion o monitorizacion de marca, con la ventaja de cubrir un idioma poco representado en modelos comerciales.
- Enrutamiento de tickets de soporte: etiquetar automaticamente la emocion dominante de un mensaje de cliente (por ejemplo, anger o fear) para priorizar la atencion o derivar a un agente humano.
- Investigacion en linguistica computacional: usar el modelo como linea base para experimentos de clasificacion emocional bilingue en eslovaco, un idioma con pocos recursos anotados.
- Filtrado de comentarios en comunidades online: detectar mensajes con carga emocional negativa (anger, fear, sadness) para revisarlos antes de su publicacion.
- Analisis de resenas de producto: extraer la emocion predominante de opiniones de usuarios en ingles o eslovaco para agregar metricas de satisfaccion mas alla del sentimiento positivo/negativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los pesos mas overhead de activaciones; en fp16 alrededor de 0,6 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para cargas moderadas.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir por lotes; no requiere GPU de gama alta.
- Opciones de despliegue: transformers (pipeline), text-embeddings-inference, endpoints compatibles; no se han publicado pesos GGUF ni ONNX, por lo que llama.cpp y Ollama no estan soportados directamente sin conversion manual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tarea |
|---|---|---|---|---|---|
| bohdanhapak/emotion-mdeberta-v3-en-sk | 278,8 M | no disponible | en, sk | MIT | Clasificacion de emociones (6 clases) |
| microsoft/mdeberta-v3-base | 278,8 M | 512 tokens | multilingue | MIT | Modelo base, sin cabeza de clasificacion |
| Modelos de analisis de sentimiento genericos (p. ej. cardiffnlp/twitter-roberta-base-sentiment) | ~125 M | 512 tokens | en | MIT | Sentimiento positivo/negativo/neutro |

La comparativa directa con alternativas de clasificacion emocional bilingue en eslovaco no esta disponible; el modelo se distingue por cubrir en y sk con seis emociones, mientras que la mayoria de alternativas publicas se limitan al ingles o a polaridad de sentimiento.

## Limitaciones y advertencias

- El eslovaco se entrena con datos traducidos automaticamente (translate-train), lo que puede introducir ruido y artefactos de traduccion que degraden la precision en ese idioma.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea en textos ambiguos, sarcasticos o muy cortos.
- Solo cubre seis emociones basicas; no distingue matices emocionales finos ni emociones compuestas.
- La model card no documenta sesgos demograficos, de dominio ni de registro linguistico; se desconoce su comportamiento en dominios alejados del dataset de entrenamiento.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que el rendimiento real en produccion es incierto.
- La longitud de contexto efectiva no esta confirmada en la model card; conviene asumir el limite del modelo base y truncar textos largos.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones del modelo base y del dataset de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bohdanhapak/emotion-mdeberta-v3-en-sk
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- Paper de DeBERTa-v2 (referencia del modelo base): https://arxiv.org/abs/2006.03654
