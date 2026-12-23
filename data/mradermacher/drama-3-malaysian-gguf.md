# mradermacher/Drama-3-Malaysian-GGUF

## Resumen

Drama-3-Malaysian-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Drama-3-Malaysian, publicada por el usuario mradermacher en Hugging Face. El modelo original pertenece a Scicom-intl y, por el nombre, esta orientado a generacion de texto conversacional en malayo. El repositorio contiene unicamente los pesos cuantizados estaticos, no una model card detallada del modelo base.

El paquete incluye 34.676.863.616 parametros totales (unos 34,7 mil millones) y un tamano de repositorio de 103,9 GB, lo que indica que se ofrecen multiples niveles de cuantizacion que cubren desde F16 hasta Q2_K. La relevancia practica de esta publicacion es que permite ejecutar un modelo de ~35B en hardware de consumo o en servidores con VRAM limitada mediante llama.cpp y derivados, aunque la informacion publicada sobre arquitectura, entrenamiento, licencia y capacidades es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 34.676.863.616 (~34,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponibles (el nombre sugiere malayo) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Drama-3-Malaysian en la informacion proporcionada. Los metadatos del Hub indican 34,7 mil millones de parametros totales, pero no se especifica si se trata de un transformer denso, un MoE u otra variante, ni el numero de parametros activos. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

La unica informacion tecnica disponible corresponde al proceso de cuantizacion: el repositorio contiene cuantizaciones estaticas generadas con quantize_version 2 y output_tensor_quantised 1, a partir de pesos en formato Hugging Face (convert_type hf). Se ofrecen doce variantes de cuantizacion, desde x-f16 sin perdida hasta Q2_K e IQ4_XS para entornos con poca memoria.

## Capacidades

- Generacion de texto conversacional: la etiqueta del repositorio es "conversational", por lo que el modelo esta pensado para dialogos multi-turno.
- Idiomas: no se confirma oficialmente, pero el nombre "Malaysian" sugiere soporte de malayo.
- Razonamiento, codigo, matematicas, vision, audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Chat conversacional en malayo: el modelo puede utilizarse como backend de un asistente conversacional en malayo mediante llama.cpp o servidores compatibles con la API de OpenAI, aprovechando la etiqueta conversational del repositorio.
- Despliegue en hardware limitado: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar un modelo de ~35B en GPUs de consumo o en CPU con RAM suficiente, algo inviable con los pesos F16 originales.
- Prototipado local de aplicaciones de lenguaje: investigadores pueden evaluar el comportamiento del modelo en un portatil o estacion de trabajo con una RTX 4090 usando Q4_K_S o IQ4_XS antes de comprometer infraestructura mayor.
- Servicio de atencion al cliente en malayo: si el modelo base rinde bien en conversacion, las cuantizaciones Q5_K_M o Q6_K ofrecen un equilibrio entre calidad y coste para despliegues en produccion con vLLM o llama.cpp server.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir la degradacion de calidad entre Q8_0, Q4_K_M y Q2_K sobre el mismo modelo base, util para decidir el nivel de compresion adecuado.
- Integracion en pipelines con endpoints compatibles: la etiqueta endpoints_compatible indica que puede servirse con herramientas estandar de inferencia, facilitando su inclusion en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 70 GB en F16; unos 20-24 GB en Q4_K_M; unos 12-14 GB en Q2_K (estimaciones basadas en 34,7B parametros y el tamano de cada cuantizacion, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para F16 y Q8_0; RTX 4090 (24 GB) para Q4_K_M con contexto moderado; GPUs de 12-16 GB para Q2_K o IQ4_XS.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M o inferiores, y en GPUs de 12 GB con Q2_K, siempre que el contexto se mantenga corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de arquitectura del modelo base que permitan una comparacion rigurosa con alternativas de tamano similar.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; no se puede asumir uso comercial sin verificar la licencia del modelo base Scicom-intl/Drama-3-Malaysian.
- No hay model card del modelo base en este repositorio: se desconoce la arquitectura, el contexto maximo, los idiomas oficiales y los datos de entrenamiento.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad de generacion de forma notable en modelos de este tamano.
- Riesgo de alucinacion: no evaluado; sin benchmarks publicados no se puede estimar la fiabilidad.
- Sesgos conocidos: no disponibles.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- El tamano del repositorio (103,9 GB) implica costes de almacenamiento y descarga considerables si se quieren todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Drama-3-Malaysian-GGUF
- Modelo base: https://huggingface.co/Scicom-intl/Drama-3-Malaysian
