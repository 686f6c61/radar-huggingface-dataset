# kjarni-ai/twitter-roberta-base-sentiment-latest

## Resumen

`kjarni-ai/twitter-roberta-base-sentiment-latest` es un reempaquetado del modelo de análisis de sentimiento `cardiffnlp/twitter-roberta-base-sentiment-latest`, desarrollado originalmente por Cardiff NLP en la Universidad de Cardiff. El modelo clasifica textos cortos en inglés en tres categorías: negativo, neutro y positivo. Está basado en RoBERTa-base, con 124,6 millones de parámetros, y fue entrenado sobre aproximadamente 124 millones de tuits publicados entre 2018 y 2021, además de ajustado con el benchmark TweetEval.

La relevancia de este reempaquetado radica en su formato de distribución: los pesos se almacenan como safetensors y se eliminan capas no utilizadas para clasificación (pooler y buffer `position_ids`), lo que permite cargarlos con la librería nativa Kjarni sin necesidad de un runtime de Python, servidor o servicio en la nube. El repositorio ocupa unos 0,5 GB y el modelo se descarga en el primer uso.

Los pesos son idénticos bit a bit a los del modelo original; solo cambia el empaquetado (formato safetensors, tokenizer en formato `tokenizer.json` y ficheros de configuración regenerados con una versión más reciente de transformers). Esto lo convierte en una opción práctica para despliegues locales en C#, C++, Go, Rust o Python mediante la API de Kjarni.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) |
| Parametros totales | 124.647.939 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo RoBERTa-base con 124,6 millones de parámetros, especializado en clasificación de secuencias. La cabeza de clasificación produce tres etiquetas (negative, neutral, positive). El modelo original fue entrenado por Cardiff NLP sobre aproximadamente 124 millones de tuits publicados entre 2018 y 2021 y ajustado para análisis de sentimiento con el benchmark TweetEval. No se dispone de información detallada sobre la composición exacta del dataset ni sobre el uso de RLHF o DPO en la información proporcionada.

El reempaquetado de kjarni-ai no modifica los pesos: cada tensor es idéntico bit a bit al `pytorch_model.bin` original. Los cambios son puramente de empaquetado: conversión a safetensors, eliminación de la capa pooler y del buffer `position_ids` (no usados en clasificación), adición de un `tokenizer.json` generado a partir de `vocab.json` y `merges.txt`, y regeneración de los ficheros de configuración con una versión más reciente de transformers. Los ficheros también cargan en transformers, y según la model card los resultados de Kjarni coinciden con los de transformers hasta cuatro decimales en los ejemplos probados.

## Capacidades

- Clasificación de sentimiento en tres clases (negative, neutral, positive) para textos cortos en inglés.
- Manejo de texto de redes sociales: emojis, jerga, abreviaturas y mensajes cortos.
- Inferencia local sin dependencia de Python, servidor ni servicios en la nube mediante la librería Kjarni.
- API disponible en múltiples lenguajes: línea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Moderación de comentarios en redes sociales: clasificar automáticamente respuestas de usuarios en negativas, neutras o positivas para priorizar revisiones humanas o activar alertas ante oleadas de negatividad.
- Monitorización de reputación de marca: procesar menciones y tuits en tiempo real para calcular un índice de sentimiento agregado por producto o campaña, aprovechando el manejo nativo de emojis y jerga.
- Enrutamiento de tickets de soporte: etiquetar el tono de los mensajes entrantes para dirigir los casos negativos a agentes senior y los neutros a respuestas automatizadas.
- Análisis de encuestas abiertas y feedback de clientes: clasificar respuestas cortas de NPS o formularios para obtener métricas cuantitativas de satisfacción sin revisión manual.
- Investigación en ciencias sociales: análisis de sentimiento sobre corpus históricos de tuits (2018-2021) con un modelo entrenado específicamente en ese dominio y periodo.
- Integración en aplicaciones de escritorio o móviles: al ejecutarse mediante una librería nativa sin Python, puede embeberse en aplicaciones C#, C++ o Go para clasificar texto localmente sin enviar datos a la nube.
- Filtrado previo en pipelines de datos: preetiquetar grandes volúmenes de texto social antes de un análisis más costoso, reduciendo el trabajo de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 124,6 millones de parámetros en safetensors (aproximadamente 0,5 GB en disco), la inferencia en CPU es viable; en GPU la huella de memoria es inferior a 1 GB en precisión completa.
- GPU recomendadas: no se especifican en la información disponible; cualquier GPU consumer moderna es sobradamente suficiente.
- Cabe en cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: librería nativa Kjarni (CLI, Python, Rust, C#, C++, Go); los ficheros también cargan en transformers.
- Latencia y throughput: no disponibles en la información proporcionada. La model card muestra inferencia en CPU (`Device: Cpu`) sin métricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kjarni-ai/twitter-roberta-base-sentiment-latest | 124,6 M | no disponible | en | CC-BY-4.0 | safetensors (Kjarni) |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 124,6 M | no disponible | en | CC-BY-4.0 | pytorch_model.bin |
| cardiffnlp/twitter-roberta-base-sentiment (versión anterior) | 124,6 M | no disponible | en | CC-BY-4.0 | pytorch_model.bin |

El modelo de kjarni-ai es funcionalmente idéntico al original de Cardiff NLP en cuanto a pesos y salidas; la diferencia es el empaquetado y la integración con la librería Kjarni. La versión anterior de Cardiff NLP difiere en los datos de entrenamiento y calibración de etiquetas, pero no se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado.
- Entrenado sobre tuits de 2018 a 2021: puede no reflejar el vocabulario, la jerga o los temas actuales.
- Riesgo de sesgo: al entrenarse con datos de redes sociales, puede heredar sesgos demográficos, culturales y de plataforma presentes en los tuits.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas en textos ambiguos, irónicos o fuera de dominio.
- La licencia CC-BY-4.0 exige atribución al modelo original (Cardiff NLP, Universidad de Cardiff) en usos derivados.
- El reempaquetado no está afiliado ni respaldado por Cardiff NLP ni por la Universidad de Cardiff.
- La longitud de contexto no se especifica en la información disponible; RoBERTa-base está limitado típicamente a 512 tokens, insuficiente para documentos largos.
- No es un modelo generativo: no puede usarse para resumen, traducción ni diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/twitter-roberta-base-sentiment-latest
- Modelo original: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Ejemplos Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo de análisis de sentimiento en C#: https://github.com/kjarni-ai/kjarni-examples/tree/main/sentiment-analysis-csharp
- TweetEval: https://github.com/cardiffnlp/tweeteval
- TimeLMs: https://github.com/cardiffnlp/timelms
- TweetNLP: https://tweetnlp.org
- Transformers: https://github.com/huggingface/transformers
