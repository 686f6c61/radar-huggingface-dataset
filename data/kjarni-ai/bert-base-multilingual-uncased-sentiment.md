# kjarni-ai/bert-base-multilingual-uncased-sentiment

## Resumen

`kjarni-ai/bert-base-multilingual-uncased-sentiment` es un reempaquetado del modelo `nlptown/bert-base-multilingual-uncased-sentiment`, un clasificador de sentimiento basado en BERT que asigna una valoracion de 1 a 5 estrellas a resenas de productos. El autor del reempaquetado es `kjarni-ai`, que lo distribuye como parte del ecosistema Kjarni, una libreria nativa (Rust, C++, C#, Go, Python) que permite ejecutar modelos localmente sin runtime de Python, servidor ni servicio en la nube. El modelo original fue desarrollado por NLP Town y afinado sobre BERT multilingual uncased.

La relevancia de esta version radica en su empaquetado: el archivo `model.safetensors` es identico byte a byte al del modelo original, pero se anaden un `tokenizer.json` generado a partir del `vocab.txt` original y archivos de configuracion re-guardados con una version mas reciente de transformers. Esto permite cargarlo tanto en Kjarni como en transformers, con puntuaciones que coinciden hasta cuatro decimales en los ejemplos de la model card.

El modelo tiene 167.360.261 parametros (aproximadamente 167 M), un tamano de repositorio de 1,3 GB y esta pensado para clasificacion de sentimiento multilingue en seis idiomas: ingles, neerlandes, aleman, frances, italiano y espanol. Su licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, uncased) para clasificacion de secuencias |
| Parametros totales | 167.360.261 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, nl, de, fr, it, es |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Clase de modelo | BertForSequenceClassification |
| Modelo base | nlptown/bert-base-multilingual-uncased-sentiment |
| Libreria | kjarni (tambien compatible con transformers) |
| Tamano del repositorio | 1,3 GB |
| Etiquetas de salida | 1 star, 2 stars, 3 stars, 4 stars, 5 stars |

## Arquitectura y entrenamiento

El modelo es un BERT multilingual uncased afinado para clasificacion de secuencias con cinco clases de salida (una por cada nivel de estrellas). La arquitectura es un transformer encoder estandar de BERT, con la cabeza de clasificacion `BertForSequenceClassification`. El modelo original de NLP Town fue entrenado sobre resenas de productos multilingues etiquetadas con valoraciones de 1 a 5 estrellas.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El reempaquetado de kjarni-ai no modifica los pesos: solo anade `tokenizer.json` y re-guarda configuracion y tokenizer con una version mas reciente de transformers. La model card indica que los archivos tambien cargan en transformers y que las puntuaciones de Kjarni coinciden con las de transformers ejecutando el modelo original hasta cuatro decimales en los ejemplos mostrados.

## Capacidades

- Clasificacion de sentimiento en resenas de productos con salida de 1 a 5 estrellas.
- Multilingue: ingles, neerlandes, aleman, frances, italiano y espanol.
- Devuelve etiqueta y puntuacion de confianza (probabilidad) por clase.
- Ejecucion local sin Python runtime, servidor ni servicio en la nube mediante Kjarni.
- APIs nativas en Rust, C++, C#, Go y Python, ademas de linea de comandos.
- Compatible con transformers para carga e inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador, no un modelo generativo).
- No soporta vision, audio ni modo thinking.

## Casos de uso

- Analisis de resenas de e-commerce: clasificar automaticamente resenas de clientes en seis idiomas y agregar la distribucion de estrellas para paneles de satisfaccion. El modelo devuelve probabilidades por clase, lo que permite umbrales de confianza.
- Moderacion y triaje de feedback: detectar resenas con sentimiento muy negativo (1 estrella con alta confianza) para escalarlas a atencion al cliente o a equipos de calidad.
- Monitorizacion de reputacion multilingue: procesar opiniones en ingles, aleman, frances, italiano, neerlandes y espanol con un unico modelo, evitando mantener seis clasificadores separados.
- Enrutamiento de tickets de soporte: usar la etiqueta de estrellas como senal para priorizar incidencias graves frente a comentarios neutros o positivos.
- Analisis de encuestas NPS o CSAT: mapear respuestas abiertas a una escala de 1 a 5 estrellas para complementar metricas cuantitativas.
- Integracion en aplicaciones nativas: desplegar el clasificador dentro de aplicaciones Rust, C++, C#, Go o Python mediante Kjarni, sin dependencia de un servidor Python, util en entornos de escritorio o edge.
- Procesamiento por lotes en pipelines de datos: clasificar grandes volumenes de resenas en local con la CLI de Kjarni o con la API del lenguaje elegido.

## Benchmarks y rendimiento

La model card original reporta precision sobre 5.000 resenas de productos reservadas por idioma. "Exact" es la proporcion de resenas clasificadas exactamente con el numero de estrellas del revisor; "off by one" es la proporcion dentro de una estrella. La informacion proporcionada se corta en la tabla, por lo que no se dispone de los valores numericos.

| Idioma | Exact | Off by one |
|---|---|---|
| no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 167 M parametros en fp32 el modelo ocupa aproximadamente 670 MB, coherente con el tamano indicado en la model card ("about 670 MB").
- GPU recomendadas: no disponible; el modelo es lo suficientemente pequeno para ejecutarse en CPU, como muestra el ejemplo de la CLI con `Device: Cpu`.
- Cabe en GPU consumer: si, por su tamano reducido (167 M parametros); cualquier GPU consumer moderna es suficiente, aunque no se especifican modelos concretos.
- Opciones de despliegue: Kjarni (CLI, Rust, C++, C#, Go, Python) y transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kjarni-ai/bert-base-multilingual-uncased-sentiment | 167.360.261 | no disponible | en, nl, de, fr, it, es | MIT | safetensors |
| nlptown/bert-base-multilingual-uncased-sentiment | no disponible en la informacion | no disponible | en, nl, de, fr, it, es | no disponible en la informacion | no disponible en la informacion |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable en la informacion es el modelo base `nlptown/bert-base-multilingual-uncased-sentiment`, del que este es un reempaquetado con pesos identicos. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador de sentimiento, no un modelo generativo: no puede responder preguntas, generar texto ni razonar.
- Entrenado sobre resenas de productos; su rendimiento puede degradarse en otros dominios (redes sociales, noticias, texto tecnico).
- Solo cubre seis idiomas; el resto no esta soportado.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza en textos ambiguos o sarcasticos.
- La model card no detalla sesgos conocidos; al derivar de resenas de productos, puede reflejar sesgos de esos datos.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo original de NLP Town antes de redistribuir.
- El reempaquetado anade `tokenizer.json` y re-guarda configuracion; aunque la model card afirma compatibilidad con transformers, conviene validar en el entorno de produccion.
- No se especifica la longitud maxima de contexto; textos muy largos pueden truncarse segun la configuracion de BERT.
- La fecha de creacion indicada (2026-01-20) y la de actualizacion (2026-12-07) deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/bert-base-multilingual-uncased-sentiment
- Modelo base: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Paquete Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Transformers: https://github.com/huggingface/transformers
