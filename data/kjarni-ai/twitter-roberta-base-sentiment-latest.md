# kjarni-ai/twitter-roberta-base-sentiment-latest

## Resumen
`kjarni-ai/twitter-roberta-base-sentiment-latest` es un empaquetado del modelo `cardiffnlp/twitter-roberta-base-sentiment-latest`, un clasificador de sentimiento en ingles para textos cortos de redes sociales. Lo publica kjarni-ai y su aportacion no es un nuevo entrenamiento, sino un reempaquetado de los pesos originales en formato safetensors, listo para ejecutarse con la libreria Kjarni (una libreria nativa sin runtime de Python, servidor ni servicio en la nube).

El modelo base es un RoBERTa-base de Cardiff NLP (Universidad de Cardiff) afinado sobre el benchmark TweetEval, con unos 124,6 millones de parametros. Clasifica cada texto en tres etiquetas: `negative`, `neutral` y `positive`, y esta entrenado sobre texto de redes sociales, por lo que maneja bien emojis, jerga y mensajes cortos.

Su relevancia practica esta en el despliegue: al eliminar la dependencia de Python y ofrecer bindings en C#, Rust, Go, C++ y Python, permite integrar analisis de sentimiento en aplicaciones de escritorio, movil o backend con una huella de unos 500 MB y sin infraestructura adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) |
| Parametros totales | 124.647.939 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (RoBERTa-base admite hasta 512 tokens en el modelo base; el empaquetado no lo especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | kjarni |
| Tamano del repositorio | 0,5 GB |
| Modelo base | cardiffnlp/twitter-roberta-base-sentiment-latest |
| Dataset de entrenamiento | tweet_eval |

## Arquitectura y entrenamiento
El modelo es un RoBERTa-base, es decir, un transformer encoder con atencion bidireccional, afinado para clasificacion de secuencias en tres clases. El entrenamiento original lo realizo Cardiff NLP sobre aproximadamente 124 millones de tuits publicados entre 2018 y 2021, y el ajuste fino se hizo con el benchmark TweetEval. No se dispone en la informacion proporcionada de detalles sobre el procedimiento de ajuste (hiperparametros, uso de RLHF/DPO, composicion exacta del dataset de fine-tuning).

El empaquetado de kjarni-ai no altera los pesos: segun la model card, cada tensor es bit a bit identico al `pytorch_model.bin` original. Los cambios son de formato y limpieza: conversion a safetensors, eliminacion de la capa pooler y del buffer `position_ids` (no se usan en clasificacion), adicion de un `tokenizer.json` generado a partir del `vocab.json` y `merges.txt` originales, y reguardado de configuracion y tokenizer con una version mas reciente de transformers. Los archivos tambien cargan en transformers, y segun el autor las puntuaciones de Kjarni coinciden con las del modelo original a cuatro decimales.

## Capacidades
- Clasificacion de sentimiento en tres clases (`negative`, `neutral`, `positive`) con puntuacion de confianza por clase.
- Manejo de texto de redes sociales: emojis, jerga, abreviaturas y mensajes cortos.
- Clasificacion de frases cortas en ingles; no esta disenado para documentos largos.
- Inferencia local en CPU sin Python, servidor ni nube mediante la libreria Kjarni.
- Bindings oficiales en Python, Rust, C#, C++ (C++23) y Go, ademas de interfaz de linea de comandos.
- Compatibilidad con transformers para cargar los mismos archivos.
- No dispone de generacion de texto, razonamiento, tool calling, capacidades de agente, vision ni audio.

## Casos de uso
- Monitorizacion de marca en redes sociales: clasificar en tiempo real menciones y tuits en ingles para detectar picos de sentimiento negativo, aprovechando su entrenamiento especifico en texto social y su baja latencia en CPU.
- Atencion al cliente automatizada: etiquetar tickets y mensajes entrantes para enrutar automaticamente los casos negativos a agentes humanos y los neutros a respuestas automaticas.
- Analisis de encuestas abiertas y comentarios de producto: procesar respuestas cortas en ingles y agregar la distribucion de sentimiento por producto o campana.
- Moderacion de comunidades: priorizar comentarios con sentimiento negativo extremo para revision humana en foros o chats.
- Integracion en aplicaciones de escritorio nativas: al ejecutarse via Kjarni en C#, Rust, Go o C++, se puede incorporar analisis de sentimiento en herramientas locales sin empaquetar un runtime de Python.
- Pipelines de analisis de datos en backend: clasificar grandes volumenes de texto social en lotes con inferencia en CPU, reduciendo costes frente a APIs en la nube.
- Filtrado previo en sistemas de reputacion online: puntuar resenas cortas antes de pasarlas a un modelo mayor o a un sistema de agregacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de TweetEval ni comparaciones numericas; solo indica que las puntuaciones de Kjarni coinciden con las del modelo original a cuatro decimales en tres ejemplos concretos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 124,6 millones de parametros en safetensors, el repo ocupa 0,5 GB, por lo que la inferencia en CPU es viable y en GPU el consumo es inferior a 1 GB en precision completa.
- GPU recomendadas: no se especifican; al ser un modelo pequeno, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y el modelo esta pensado para ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, aunque el caso de uso principal es CPU.
- Opciones de despliegue: libreria Kjarni (CLI y bindings en Python, Rust, C#, C++, Go) y transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card muestra ejemplos de inferencia en CPU con la CLI, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/twitter-roberta-base-sentiment-latest | 124,6 M | no disponible | Sentimiento 3 clases (en) | CC BY 4.0 | Hugging Face, libreria Kjarni |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 124,6 M | hasta 512 tokens (RoBERTa-base) | Sentimiento 3 clases (en) | CC BY 4.0 | Hugging Face, transformers |
| Modelos de sentimiento basados en BERT/RoBERTa de terceros | variable | variable | Sentimiento (en) | variable | Hugging Face |

El modelo es funcionalmente identico al original de Cardiff NLP; la diferencia esta en el formato (safetensors en lugar de `pytorch_model.bin`), la eliminacion de capas no usadas y el soporte nativo de Kjarni sin Python. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias
- Solo soporta ingles; no se ha entrenado ni evaluado para otros idiomas.
- Entrenado con texto de redes sociales de 2018 a 2021: puede degradarse con vocabulario, jerga o temas posteriores, y hereda sesgos de esos datos.
- Riesgo de alucinacion no aplica como tal (es un clasificador, no generativo), pero si puede producir etiquetas erroneas con alta confianza en textos ambiguos, sarcasticos o fuera de dominio.
- No es adecuado para documentos largos: el empaquetado no especifica la longitud de contexto y el modelo base esta limitado a secuencias cortas.
- Licencia CC BY 4.0: permite uso comercial con atribucion a Cardiff NLP y a kjarni-ai; es obligatorio citar la autoria.
- La eliminacion del pooler y de `position_ids` no afecta a la clasificacion segun el autor, pero conviene validar en produccion si se reutilizan los archivos en pipelines personalizados.
- La libreria Kjarni es reciente (probado con la version 0.9.5) y su ecosistema es menos maduro que transformers; conviene evaluar el soporte a largo plazo antes de depender de ella en produccion.
- No se han publicado metricas de evaluacion en la informacion disponible, por lo que no se puede verificar el rendimiento real sin pruebas propias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/twitter-roberta-base-sentiment-latest
- Modelo original: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Guia de analisis de sentimiento en C#: https://kjarni.ai/blog/sentimentanalysis/
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo de analisis de sentimiento en C#: https://github.com/kjarni-ai/kjarni-examples/tree/main/sentiment-analysis-csharp
- Benchmark TweetEval: https://github.com/cardiffnlp/tweeteval
- TimeLMs: https://github.com/cardiffnlp/timelms
- TweetNLP: https://github.com/cardiffnlp/tweetnlp
- Libreria transformers: https://github.com/huggingface/transformers
