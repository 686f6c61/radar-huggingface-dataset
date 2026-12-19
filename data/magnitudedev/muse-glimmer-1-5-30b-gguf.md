# magnitudedev/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicado por magnitudedev a partir del modelo base `meta-models/Muse-Glimmer-1.5-30B`. Se trata de una cuantizacion de punto bajo (3 y 2 bits) orientada a ejecucion local mediante el runtime Magnitude, con pipeline `image-text-to-text`, lo que indica capacidad de entrada de imagen y texto y salida de texto.

El modelo base cuenta con 27.854.794.240 parametros (aproximadamente 27,85 mil millones) y el repositorio ocupa 19,9 GB, repartido entre dos variantes GGUF: `IQ3_XXS` (11,29 GB) e `IQ2_XXS` (8,63 GB). La relevancia de esta publicacion radica en que aplica una tecnica de destilacion consciente de cuantizacion (QAD) con profesor BF16 para reducir el peso del modelo entre un 28 % y un 45 % respecto a una cuantizacion Q4_K de referencia, manteniendo una fidelidad medida frente al profesor en terminos de divergencia KL, perplejidad y acierto top-1.

La licencia es Apache 2.0, lo que facilita su uso comercial, y el modelo esta etiquetado como compatible con endpoints y con fines conversacionales. No obstante, la informacion publicada es escasa en lo relativo a arquitectura interna, datos de entrenamiento, idiomas y benchmarks estandar, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal image-text-to-text; detalles internos no publicados) |
| Parametros totales | 27.854.794.240 (aprox. 27,85 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (se evaluan fragmentos de 8K y 32K tokens, lo que sugiere soporte de al menos 32K) |
| Tipos de cuantizacion | IQ3_XXS (3 bits) e IQ2_XXS (2 bits), con Q8_0 en proyecciones KV y Q6_K en embeddings y cabeza de salida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la informacion disponible. El pipeline declarado es `image-text-to-text`, lo que implica un componente de codificacion de imagen acoplado a un modelo de lenguaje generativo, pero no se especifica si se trata de un transformer denso, un Mixture of Experts o una arquitectura hibrida. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: se parte del modelo base en BF16 y se aplica una cuantizacion post-entrenamiento ponderada por importancia (importance-weighted PTQ), seguida de una destilacion consciente de cuantizacion (QAD) con profesor BF16 en modo solo-escalas. En la variante IQ3_XXS se cuantizan con IQ3_XXS las proyecciones lineales del tronco, se mantienen las proyecciones KV en Q8_0 y los embeddings y la cabeza en Q6_K. En la variante IQ2_XXS se usa IQ2_XXS en el tronco, con 36 unidades de alta sensibilidad (atencion, salida y MLP) promovidas a IQ3_XXS, y el mismo esquema de Q8_0 y Q6_K. El autor reporta paridad de logits de 0,000000 tras recargar el GGUF, lo que indica que la destilacion se integro en los pesos cuantizados sin perdida adicional en la recarga.

## Capacidades

- Generacion de texto conversacional en un pipeline multimodal de imagen y texto.
- Procesamiento de entradas de imagen junto con texto (image-text-to-text).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Contexto largo: se evalua en fragmentos de 8K y 32K tokens, lo que sugiere capacidad de manejar contextos de al menos 32K, aunque no se declara la longitud maxima oficial.
- Integracion con el runtime Magnitude para API local compatible con OpenAI y Anthropic.

## Casos de uso

- Asistente multimodal local en escritorio: el modelo puede recibir imagenes y texto y responder de forma conversacional dentro de la aplicacion Magnitude Desktop, aprovechando la cuantizacion de 8,63-11,29 GB para ejecutarse en equipos con GPU de consumo.
- Analisis de documentos con imagenes: al soportar image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados en flujos locales sin depender de la nube.
- Prototipado de agentes conversacionales con API compatible: el runtime expone una API local compatible con OpenAI y Anthropic, lo que permite conectar el modelo a frameworks de agentes existentes sin reescribir el cliente.
- Evaluacion de cuantizaciones de bajo bit en investigacion: las metricas de fidelidad frente al profesor BF16 (KL, EAR@10, top-1, PPL) permiten estudiar el impacto de IQ3_XXS e IQ2_XXS en tareas reales.
- Despliegue en entornos con VRAM limitada: la variante IQ2_XXS de 8,63 GB cabe en GPUs de 12 GB o incluso 10 GB con overhead reducido, facilitando inferencia local en estaciones de trabajo modestas.
- Generacion de descripciones y etiquetado de imagenes en pipelines internos: el modelo puede integrarse en procesos batch de clasificacion o descripcion de imagenes cuando no se requiere precision de frontera.
- Chat multi-turno con contexto largo: los fragmentos de evaluacion de 8K y 32K indican que el modelo puede sostener conversaciones con historial extenso, util en atencion al cliente o asistencia tecnica local.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son las metricas de fidelidad frente al profesor BF16 en secuencias multi-dominio reservadas, incluyendo fragmentos de 8K y 32K tokens, evaluadas sobre el vocabulario completo de 202K.

| Variante | Tamano | Eval KL (menor es mejor) | EAR@10 | Top-1 | PPL | Asst KL | 8K KL | 32K KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| IQ3_XXS | 11,29 GB | 0,06468 | 0,92710 | 0,92481 | 9,400 | 0,06115 | 0,08862 | 0,26481 |
| IQ2_XXS | 8,63 GB | 0,13810 | 0,88507 | 0,88447 | 9,693 | 0,12295 | 0,20872 | 0,44673 |
| Referencia Q4_K (QAT) | 15,65 GB | 0,09468 | 0,90775 | 0,90261 | 8,980 | 0,05314 | 0,07830 | 0,21422 |

Observaciones: IQ3_XXS obtiene mejor KL global y mejor top-1 que la referencia Q4_K, aunque peor KL en 8K y 32K y peor Asst KL. IQ2_XXS degrada de forma mas notable, especialmente en 32K (KL 0,44673 frente a 0,21422 de Q4_K). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,3 GB para IQ3_XXS y 8,6 GB para IQ2_XXS solo en pesos; anadir 1-3 GB adicionales para contexto KV y overhead del runtime.
- GPU recomendadas: para IQ3_XXS, GPUs de 16 GB o mas (RTX 4080, RTX 4090, A10, L4); para IQ2_XXS, GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) o 10 GB con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con la variante IQ2_XXS; IQ3_XXS requiere al menos 16 GB para operar con comodidad.
- Opciones de despliegue: runtime Magnitude (Desktop, CLI y API local compatible con OpenAI y Anthropic) mediante `magnitude models pull`; al ser GGUF, es compatible con llama.cpp y derivados como Ollama, aunque no se confirma soporte oficial en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoria y tamano, ya que no se publican benchmarks estandar ni se identifican alternativas equivalentes en la informacion proporcionada. La unica comparacion interna disponible es entre las dos variantes cuantizadas y la referencia Q4_K, resumida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (IQ3_XXS) | 27,85B | No disponible (evaluado a 32K) | Apache 2.0 | Hugging Face y runtime Magnitude |
| Muse-Glimmer-1.5-30B-GGUF (IQ2_XXS) | 27,85B | No disponible (evaluado a 32K) | Apache 2.0 | Hugging Face y runtime Magnitude |
| Modelos comparables de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no publicarse composicion del dataset ni detalles de entrenamiento, no es posible evaluar sesgos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, existe riesgo, especialmente en tareas de extraccion de informacion de imagenes.
- Limitaciones de contexto o idioma: la longitud maxima oficial no se declara; la evaluacion a 32K muestra degradacion notable en IQ2_XXS (KL 0,44673), por lo que se recomienda IQ3_XXS para contextos largos. Los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` por si impone terminos adicionales.
- Caveats para produccion: la cuantizacion de 2 bits (IQ2_XXS) degrada de forma apreciable la fidelidad frente al profesor, especialmente en contexto largo; para produccion se recomienda IQ3_XXS o una cuantizacion superior. El despliegue esta orientado al runtime Magnitude, y no se confirma soporte oficial en otros motores GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion muy reciente y sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/magnitudedev/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Web de Magnitude: https://magnitude.dev
- Descarga de Magnitude: https://magnitude.dev/download
- Documentacion: https://docs.magnitude.dev
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- Twitter/X: https://x.com/usemagnitude
