# mradermacher/phoenix-glide-2b-GGUF

## Resumen

phoenix-glide-2b-GGUF es la version cuantizada en formato GGUF del modelo Qucy/phoenix-glide-2b, publicada por mradermacher. El modelo base es un modelo de decision y clasificacion orientado a vigilancia de comunicaciones, con 2.390.384.448 parametros totales (aproximadamente 2,39 mil millones) y licencia Apache 2.0. La model card del repositorio cuantizado lo etiqueta explicitamente como "decision-model", "classification" y "communications-surveillance", y solo declara soporte para ingles.

Esta publicacion no es un modelo nuevo, sino una conversion de pesos del modelo base a multiples niveles de cuantizacion GGUF (desde Q2_K hasta f16), pensada para ejecucion local con llama.cpp y herramientas compatibles. El repositorio ocupa 22,5 GB y contiene 12 ficheros GGUF con tamanos que van de 1,3 GB (Q2_K) a 4,9 GB (f16). La relevancia practica reside en que permite desplegar un clasificador de 2,4B parametros en hardware modesto, aunque la informacion disponible sobre el modelo base es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como decision-model / classification) |
| Parametros totales | 2.390.384.448 (~2,39B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |
| Modelo base | Qucy/phoenix-glide-2b |
| Libreria | transformers |
| Tamano del repo | 22,5 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones de atencion, mecanismo de atencion) en la informacion disponible. Los metadatos de Hugging Face lo clasifican bajo la libreria transformers y con los tags "decision-model", "classification" y "communications-surveillance", lo que sugiere un modelo ajustado para tareas de clasificacion y toma de decisiones en el dominio de vigilancia de comunicaciones, pero no se detalla el proceso de entrenamiento, el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica informacion tecnica concreta del repositorio cuantizado es que las cuantizaciones son estaticas (convert_type: hf, quantize_version: 2) y que, segun el autor, no hay cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicacion. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Clasificacion y toma de decisiones: el modelo esta etiquetado como decision-model y classification, orientado a tareas de vigilancia de comunicaciones.
- Procesamiento de texto en ingles: unico idioma declarado en los metadatos.
- Conversacional: el tag "conversational" aparece en los metadatos del Hub, aunque no se detalla el formato de prompt.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- No se documentan capacidades de generacion de codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion de trafico y comunicaciones: el modelo puede emplearse para etiquetar flujos o mensajes en tareas de vigilancia, dado su etiquetado explicito como modelo de decision para communications-surveillance.
- Filtrado y triaje de contenido en ingles: al ser un clasificador de 2,4B parametros, puede integrarse en pipelines de moderacion o priorizacion de alertas donde se requiera baja latencia en CPU o GPU consumer.
- Despliegue local en entornos con recursos limitados: las cuantizaciones Q4_K_S y Q4_K_M (1,6 y 1,7 GB) permiten ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp.
- Prototipado de sistemas de decision automatizada: util como componente de clasificacion en pipelines experimentales que necesiten un modelo pequeno y con licencia permisiva (Apache 2.0).
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que permite medir el compromiso entre calidad y tamano en tareas de clasificacion.
- Integracion en servicios compatibles con endpoints: el tag endpoints_compatible facilita su despliegue detras de APIs de inferencia estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,3 GB (Q2_K) y 4,9 GB (f16) solo para los pesos; hay que anadir el espacio para el contexto KV, que no se puede estimar sin conocer la longitud de contexto.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en cualquier GPU consumer con 4 GB o mas en cuantizaciones Q4, y en 8 GB o mas en Q8_0/f16.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, usando cuantizaciones Q4_K_S/Q4_K_M (1,6-1,7 GB).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para los ficheros GGUF; el modelo base en transformers para el formato original; endpoints compatibles segun el tag del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, el modelo tiene ~2,39B parametros y licencia Apache 2.0, lo que lo situa en la categoria de modelos pequenos de clasificacion; sin embargo, no se conocen modelos comparables concretos en el dominio de communications-surveillance a partir de la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| phoenix-glide-2b (GGUF) | ~2,39B | no disponible | Apache 2.0 | Hugging Face (mradermacher) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay informacion sobre el dataset de entrenamiento ni sobre sesgos evaluados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de clasificacion, el riesgo principal es la clasificacion erronea, no la generacion libre.
- Limitaciones de contexto o idioma: solo se declara soporte para ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el dominio de aplicacion (vigilancia de comunicaciones) puede estar sujeto a normativa especifica segun la jurisdiccion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria; no hay cuantizaciones ponderadas/imatrix; la model card no documenta formato de prompt, tokenizador ni procedimiento de evaluacion.
- La informacion sobre el modelo base (arquitectura, entrenamiento, contexto) es practicamente inexistente en los datos disponibles, lo que impide garantizar su comportamiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/phoenix-glide-2b-GGUF
- Modelo base: https://huggingface.co/Qucy/phoenix-glide-2b
- Pagina de descargas del autor: https://hf.tst.eu/model#phoenix-glide-2b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del autor: https://www.nethype.de/
