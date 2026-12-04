# kjarni-ai/distilbert-base-uncased-finetuned-sst-2-english

## Resumen

Este repositorio aloja una copia sin modificaciones del modelo `distilbert-base-uncased-finetuned-sst-2-english` de Hugging Face, publicada por kjarni-ai para su uso con Kjarni, una libreria nativa de inferencia que permite ejecutar modelos localmente sin runtime de Python, PyTorch, ONNX Runtime ni servidor. El modelo en si es un DistilBERT de 66,9 millones de parametros afinado para clasificacion de sentimiento binaria (POSITIVE/NEGATIVE) en textos en ingles, con una ventana de hasta 512 tokens y una precision del 91,3% en el conjunto de desarrollo de SST-2.

La relevancia de esta publicacion no reside en el modelo, cuyos pesos, configuracion y tokenizer son identicos byte a byte a los del original en la revision `714eb0fa89d2f80546fda750413ed43d93601a13`, sino en el ecosistema de despliegue: Kjarni ofrece bindings en Rust, Python, C#, C++ y Go sobre una unica libreria nativa, lo que simplifica la integracion de clasificacion de sentimiento en aplicaciones de produccion sin dependencias pesadas. El repositorio ocupa 0,3 GB e incluye unicamente los pesos en safetensors, omitiendo las copias en PyTorch, TensorFlow y ONNX del repositorio original.

Se trata, por tanto, de un artefacto de distribucion mas que de un modelo nuevo: un clasificador de sentimiento pequeno, rapido y con licencia Apache 2.0, empaquetado para consumo offline desde multiples lenguajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors en precision original) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DistilBERT es una version destilada de BERT-base que reduce el numero de capas de 12 a 6 y los parametros de 110 a 66 millones, manteniendo aproximadamente el 97% del rendimiento del modelo profesor en las tareas originales de BERT. La destilacion se realizo mediante knowledge distillation sobre las distribuciones de salida del profesor, sin datos de entrenamiento supervisados adicionales en la fase de destilacion. El modelo base es `distilbert-base-uncased`, con vocabulario WordPiece de 30.522 tokens y embeddings de 768 dimensiones.

El afinamiento posterior sobre SST-2 (Stanford Sentiment Treebank) convierte la cabeza de enmascaramiento en una cabeza de clasificacion de dos clases. SST-2 contiene frases de resenas de cine etiquetadas como positivas o negativas; el modelo alcanza un 91,3% de precision en el split de desarrollo. No se dispone de informacion en la model card sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO, mas alla de la referencia al dataset SST-2. Esta publicacion de kjarni-ai no modifica pesos, configuracion ni tokenizer respecto al original.

## Capacidades

- Clasificacion de sentimiento binaria en ingles: devuelve `POSITIVE` o `NEGATIVE` con una puntuacion de confianza por clase; no existe etiqueta neutra.
- Procesamiento de textos de hasta 512 tokens, adecuado para frases, parrafos y resenas de longitud media.
- Inferencia offline sin dependencias de Python, PyTorch, ONNX Runtime ni servidor, gracias a la libreria nativa Kjarni.
- API multi-lenguaje: Rust, Python, C#, C++23 y Go, con resultados que incluyen todas las etiquetas ordenadas por puntuacion.
- Ejecucion en CPU por defecto; no requiere GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto. Es exclusivamente un clasificador.

## Casos de uso

- Moderacion de resenas en plataformas de e-commerce: clasificar resenas de productos en positivas y negativas para priorizar respuestas del equipo de atencion al cliente o detectar resenas problematicas; el modelo procesa cada resena en milisegundos en CPU.
- Analisis de sentimiento en encuestas de satisfaccion (NPS, CSAT): procesar respuestas abiertas en ingles y agregar la polaridad por segmento, con la ventaja de que Kjarni permite integrar el clasificador directamente en servicios backend en Go, C# o Rust sin un microservicio de Python.
- Monitorizacion de menciones en redes sociales: clasificar tuits o comentarios en tiempo real dentro de un pipeline en Rust o Go, aprovechando la inferencia nativa y el bajo consumo de memoria (unos 270 MB).
- Enrutamiento de tickets de soporte: etiquetar automaticamente tickets en ingles como positivos o negativos para asignar prioridad o detectar clientes insatisfechos antes de que escalen.
- Filtrado de feedback en aplicaciones moviles: integrar el clasificador en el backend de una app para procesar comentarios de usuarios sin depender de APIs externas, manteniendo los datos en la infraestructura propia.
- Preetiquetado en pipelines de anotacion: usar el modelo como primer paso para etiquetar grandes volumenes de texto en ingles y reducir el trabajo manual de anotadores humanos, con revision posterior.
- Analisis de sentimiento en resenas de peliculas o series: uso directo alineado con el dominio de entrenamiento (SST-2), con alta fiabilidad esperada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| SST-2 (dev accuracy) | 91,3% | Dato proporcionado en la model card para el modelo original |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput especificas para esta publicacion.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa aproximadamente 270 MB en memoria y puede ejecutarse en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con al menos 1 GB de memoria libre puede alojarlo (GTX 1050, RTX 3050, etc.), aunque no aporta ventajas significativas frente a CPU para este tamano.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de borde (Raspberry Pi, mini-PC) con memoria suficiente.
- Opciones de despliegue: libreria Kjarni (Rust, Python, C#, C++, Go) con descarga automatica en el primer uso; el modelo original tambien puede desplegarse con Transformers, ONNX Runtime o TGI, aunque esta publicacion esta pensada para Kjarni.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en el orden de milisegundos por frase en CPU, pero no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | 91,3% | Apache 2.0 | Hugging Face, via Kjarni |
| distilbert/distilbert-base-uncased-finetuned-sst-2-english (original) | 66,9 M | 512 | 91,3% | Apache 2.0 | Hugging Face |
| BERT-base-uncased fine-tuned en SST-2 | 110 M | 512 | ~93% (referencia habitual) | Apache 2.0 | Hugging Face |
| RoBERTa-base fine-tuned en SST-2 | 125 M | 512 | ~94-95% (referencia habitual) | MIT | Hugging Face |

Los datos de BERT-base y RoBERTa-base en SST-2 son valores de referencia habituales en la literatura y no se han verificado en la informacion proporcionada; se incluyen solo como orientacion. La ventaja de este modelo frente a alternativas mas grandes es su menor tamano (66,9 M frente a 110-125 M) y su integracion nativa multi-lenguaje via Kjarni.

## Limitaciones y advertencias

- Solo admite ingles; textos en otros idiomas produciran clasificaciones poco fiables.
- Clasificacion estrictamente binaria: no existe etiqueta neutra, por lo que textos neutrales o mixtos se forzaran a POSITIVE o NEGATIVE.
- Entrenado sobre resenas de cine (SST-2); su rendimiento puede degradarse en dominios muy distintos (texto legal, tecnico, conversacional informal).
- Riesgo de alucinacion no aplica (no genera texto), pero si de clasificaciones erroneas en textos sarcasticos, ironicos o con negaciones complejas.
- Sesgos heredados de BERT-base y del dataset SST-2, incluyendo posibles sesgos de dominio y de estilo de escritura; la model card original remite a su seccion de limitaciones y sesgos.
- Licencia Apache 2.0 permite uso comercial, pero kjarni-ai no esta afiliado ni respaldado por Hugging Face; el modelo original conserva su propia licencia.
- El repositorio solo incluye safetensors; no se publican versiones cuantizadas (GGUF, ONNX) en esta publicacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/distilbert-base-uncased-finetuned-sst-2-english
- Modelo original: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english
- Documentacion de Kjarni: https://kjarni.ai
- Script de instalacion: https://kjarni.ai/install.sh
- Paquete Python: `pip install kjarni`
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
- Paquete C#: `dotnet add package Kjarni`
- Paquete Rust: `cargo add kjarni`
