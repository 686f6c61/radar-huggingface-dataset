# kjarni-ai/twitter-roberta-base-sentiment-latest

## Resumen

`kjarni-ai/twitter-roberta-base-sentiment-latest` es un reempaquetado del modelo `cardiffnlp/twitter-roberta-base-sentiment-latest` desarrollado por Cardiff NLP (Universidad de Cardiff). No se trata de un modelo nuevo: los pesos son idénticos bit a bit a los del original; lo único que cambia es el formato de distribución, orientado a ejecutarse localmente con la librería Kjarni (una biblioteca nativa sin runtime de Python). Resuelve un problema muy concreto: clasificación de sentimiento en tres clases (`negative`, `neutral`, `positive`) sobre texto corto en inglés, especialmente publicaciones de redes sociales.

Arquitectura RoBERTa-base con 124.647.939 parámetros (aproximadamente 125 M), encoder transformer solo. El modelo original fue entrenado sobre unos 124 millones de tuits publicados entre 2018 y 2021 y afinado con el benchmark TweetEval. Está pensado para frases cortas con emojis, jerga y abreviaturas, no para documentos largos.

Su relevancia actual es de tipo práctico: ofrece inferencia de sentimiento en CPU sin dependencias pesadas, con bindings en Python, Rust, C#, C++, Go y CLI, lo que lo hace atractivo para integrar en aplicaciones de escritorio, servicios embebidos o pipelines ligeros donde no se quiere desplegar un stack de Python/transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (encoder transformer) |
| Parametros totales | 124.647.939 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite hasta 512 tokens de posicion; la model card no lo explicita) |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors en precision original; la model card no documenta cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (reempaquetado desde `pytorch_model.bin` del original) |

## Arquitectura y entrenamiento

El modelo es un RoBERTa-base estándar: encoder transformer con 12 capas, atención multi-cabeza y tokenizador BPE derivado del original (construido a partir de `vocab.json` y `merges.txt`). La cabeza de clasificación produce tres logits correspondientes a `negative`, `neutral` y `positive`. En este reempaquetado se han eliminado la capa pooler y el buffer `position_ids`, que la clasificación no utiliza, y se ha añadido un `tokenizer.json` unificado.

El entrenamiento original, obra de Cardiff NLP, consistió en preentrenamiento sobre aproximadamente 124 millones de tuits (2018-2021) y posterior fine-tuning para análisis de sentimiento con el benchmark TweetEval. La model card de este repositorio no aporta detalles adicionales sobre hiperparámetros, composición exacta del dataset, ni si hubo RLHF o DPO (en un modelo de clasificación de este tamaño no es lo habitual). La innovación técnica de este paquete es de ingeniería de distribución: pesos en safetensors, archivos de configuración y tokenizador regenerados con una versión reciente de transformers, y verificación de que las puntuaciones coinciden con transformers hasta cuatro decimales en los ejemplos de la model card. Los archivos también cargan en transformers.

## Capacidades

- Clasificación de sentimiento en tres clases (`negative`, `neutral`, `positive`) con puntuación de confianza por clase.
- Manejo de texto corto de redes sociales: emojis, jerga, abreviaturas y mensajes informales.
- Inferencia local en CPU sin runtime de Python, servidor ni servicio en la nube.
- API multi-lenguaje: CLI, Python (`pip install kjarni`), Rust, C#, C++23 y Go.
- Compatibilidad con transformers para quienes prefieran el stack clásico.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre.
- Capacidad monolingüe: solo inglés.

## Casos de uso

- Moderación y monitorización de redes sociales: clasificar en tiempo real el tono de menciones o respuestas a una marca; el modelo está entrenado específicamente sobre tuits, por lo que el dominio se ajusta bien.
- Análisis de opiniones en encuestas abiertas: procesar respuestas cortas de formularios y agregar la distribución de sentimiento por segmento sin salir del entorno local.
- Atención al cliente: etiquetar tickets o mensajes entrantes para priorizar los negativos y enrutarlos a un agente humano, con inferencia en CPU dentro del propio backend.
- Aplicaciones de escritorio y herramientas CLI: integrar el clasificador mediante los bindings de C#, C++ o Go en apps nativas que no quieren empaquetar Python.
- Investigación en ciencias sociales: análisis de corpus de tuits históricos (el modelo original cubre 2018-2021) con resultados reproducibles y licencia permisiva.
- Enrutamiento en pipelines de datos: preetiquetar grandes volúmenes de texto corto antes de un paso de revisión humana o de un modelo mayor, reduciendo coste computacional.
- Prototipado rápido: validar una idea de producto de análisis de sentimiento con el CLI de Kjarni en minutos, sin infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de TweetEval ni comparaciones numéricas; solo reporta la coincidencia de puntuaciones con transformers hasta cuatro decimales en tres ejemplos concretos, lo que valida la fidelidad del reempaquetado, no su calidad predictiva.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 0,5 GB; en CPU la inferencia requiere del orden de 500 MB de memoria para los pesos en precisión original.
- GPU: no es necesario GPU; el modelo corre en CPU por diseño (la model card muestra `Device: Cpu` en el ejemplo de CLI).
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en sistemas sin GPU dedicada.
- Despliegue: CLI de Kjarni, librería Kjarni en Python/Rust/C#/C++/Go, o transformers estándar. La model card no menciona vLLM, llama.cpp, Ollama ni TGI; al ser un clasificador pequeño, esos stacks no son el objetivo.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (125 M de parámetros) y la ejecución en CPU, se espera latencia de milisegundos por frase corta, pero no hay cifras publicadas que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/twitter-roberta-base-sentiment-latest | 124,6 M | no disponible | Sentimiento 3 clases (en) | CC BY 4.0 | Hugging Face, Kjarni |
| cardiffnlp/twitter-roberta-base-sentiment-latest (original) | ~125 M | 512 tokens (RoBERTa) | Sentimiento 3 clases (en) | CC BY 4.0 | Hugging Face, transformers |
| cardiffnlp/twitter-roberta-base-sentiment (versión anterior) | ~125 M | 512 tokens (RoBERTa) | Sentimiento 3 clases (en) | CC BY 4.0 | Hugging Face, transformers |

La comparación relevante es con el original de Cardiff NLP: mismos pesos, misma licencia y misma tarea; la diferencia es el formato (safetensors, sin pooler, con `tokenizer.json`) y el ecosistema de ejecución (Kjarni nativo frente a transformers/PyTorch). No se dispone de datos de benchmarks para comparar calidad predictiva con alternativas.

## Limitaciones y advertencias

- Modelo monolingüe: solo inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Diseñado para texto corto de redes sociales; en documentos largos o registros formales puede degradarse.
- Riesgo de sesgo: entrenado sobre tuits de 2018-2021, puede reflejar sesgos de esa muestra (demográficos, de plataforma y temporales).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos, irónicos o sarcásticos.
- El modelo original puede estar desactualizado respecto al lenguaje y los temas actuales (datos hasta 2021).
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar a Cardiff NLP y respetar los términos.
- Este repositorio no está afiliado ni respaldado por Cardiff NLP ni por la Universidad de Cardiff; para producción conviene evaluar si usar este paquete o el original según el stack.
- La model card no documenta cuantizaciones ni límites de longitud de entrada; verificar el comportamiento en textos cercanos al límite de tokens de RoBERTa antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/twitter-roberta-base-sentiment-latest
- Modelo original: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Kjarni: https://kjarni.ai
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo de análisis de sentimiento en C#: https://github.com/kjarni-ai/kjarni-examples/tree/main/sentiment-analysis-csharp
- TweetEval: https://github.com/cardiffnlp/tweeteval
- TimeLMs: https://github.com/cardiffnlp/timelms
- TweetNLP: https://tweetnlp.org
- Transformers: https://github.com/huggingface/transformers
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
