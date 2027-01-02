# mradermacher/Relic-Y2K-20B-Pheno-i1-GGUF

## Resumen

Relic-Y2K-20B-Pheno-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo base GeneralReasoning/Relic-Y2K-20B-Pheno, publicada por mradermacher el 2 de enero de 2027. El modelo original pertenece a la familia Relic, orientada a lo que el autor denomina "point-in-time" y "pheno-training", es decir, modelos base con un corte temporal historico concreto (en este caso, el cambio de milenio, "y2k"). El paquete GGUF facilita la ejecucion local y en entornos con recursos limitados mediante llama.cpp y derivados.

El modelo original cuenta con 20.356.438.400 parametros (aproximadamente 20,36 mil millones) segun los metadatos del Hub, y esta etiquetado como modelo base conversacional en ingles. Esta version i1 emplea cuantizacion ponderada con fichero imatrix, lo que permite generar una matriz de importancia y producir cuantizaciones de baja precision (desde IQ1_S e IQ2 hasta Q6_K) con menos perdida de calidad que las cuantizaciones estaticas equivalentes.

Es relevante ahora porque ofrece una alternativa ejecutable en hardware de consumo de un modelo de 20B orientado a investigacion historica y experimentacion con entrenamiento fenotipico, con licencia Apache 2.0 y un amplio catalogo de cuantizaciones listas para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun metadatos de transformers) |
| Parametros totales | 20.356.438.400 (aproximadamente 20,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q4_0, Q4_1, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K; existe tambien una version estatica en Relic-Y2K-20B-Pheno-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix adicional de 0,1 GB para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Los metadatos del Hub lo etiquetan como modelo de la libreria transformers, de tipo base y conversacional, con 20.356.438.400 parametros. La nomenclatura Relic, junto con las etiquetas "relic", "point-in-time", "historical", "y2k", "pheno-training" y "base-model", sugiere un modelo base entrenado con un corte temporal concreto y un enfoque de entrenamiento fenotipico, pero no se han publicado en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO ni innovaciones tecnicas especificas.

En cuanto a la version cuantizada, mradermacher aplica cuantizacion ponderada con imatrix (version de cuantizacion 2, salida quantised), generando el fichero imatrix a partir del modelo original. El repositorio pesa 61,4 GB en total e incluye cuantizaciones desde 11,6 GB (i1-IQ3_XXS y i1-Q2_K) hasta Q6_K. La model card destaca que las cuantizaciones IQ suelen ser preferibles frente a cuantizaciones no-IQ de tamano similar, y recomienda i1-Q4_K_S (14,1 GB) como equilibrio optimo entre tamano, velocidad y calidad.

## Capacidades

- Generacion de texto en ingles a partir de un modelo base conversacional.
- Razonamiento general y continuacion de texto propio de modelos base de 20B.
- Capacidad de punto en el tiempo ("point-in-time") sobre datos historicos del ano 2000 segun las etiquetas del modelo.
- Uso como modelo base para ajuste fino posterior (fine-tuning), ya que se clasifica como "base-model".
- Ejecucion local mediante el formato GGUF en herramientas compatibles (llama.cpp, Ollama y derivados).
- Generacion de cuantizaciones personalizadas a partir del fichero imatrix incluido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre modelos con corte temporal: usar el modelo para estudiar como un LLM entrenado con datos hasta el ano 2000 responde a preguntas sobre tecnologia, cultura y sociedad de la epoca, comparandolo con modelos actuales.
- Experimentacion academica con "pheno-training": emplear el modelo como linea base en estudios sobre entrenamiento fenotipico y sesgo temporal, dado su etiquetado especifico y su licencia Apache 2.0.
- Ajuste fino en hardware de consumo: el modelo en cuantizacion Q4_K_S (14,1 GB) permite hacer fine-tuning ligero o LoRA en GPUs de 24 GB como la RTX 4090, sirviendo de base para dominios especializados.
- Prototipos conversacionales en local: desplegar el modelo con llama.cpp u Ollama para chatbots de prueba en ingles sin depender de APIs externas, aprovechando que el catalogo cubre desde IQ3 hasta Q6_K.
- Estudio de degradacion por cuantizacion: comparar las distintas cuantizaciones i1 frente a la version estatica (Relic-Y2K-20B-Pheno-GGUF) para medir la perdida de calidad por precision, usando el fichero imatrix de 0,1 GB.
- Generacion de texto offline en entornos aislados: al ser un GGUF ejecutable en CPU y GPU, puede usarse en entornos sin conexion para tareas de generacion de texto en ingles con requisitos de privacidad.
- Evaluacion comparativa de modelos base: servir como referencia de 20B para benchmarks propios de investigacion sobre modelos con conocimiento historico limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el tamano de cada cuantizacion): aproximadamente 12-13 GB para i1-IQ3_XXS (11,6 GB) y i1-Q2_K (11,6 GB); ~13 GB para i1-IQ3_M (12,0 GB); ~15 GB para i1-Q4_K_S (14,1 GB); entre 16 y 22 GB para Q4_K_M, Q5_K_S y Q5_K_M; y hasta ~25-30 GB para Q6_K, asumiendo un pequeno margen para cache KV y contexto.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_S, Q4_K_M y Q5_K_M con contexto moderado; A100 40/80 GB o H100 para cuantizaciones altas y contexto largo o fine-tuning; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas para cuantizaciones IQ3/Q4; en tarjetas de 24 GB (RTX 3090/4090) para Q4 y Q5; con cuantizaciones IQ2/IQ3 puede ejecutarse tambien en GPUs de 12 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y otros servidores compatibles con GGUF; no se indica compatibilidad con vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: el fichero imatrix (0,1 GB) permite crear cuantizaciones propias de menor o mayor tamano segun las necesidades de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Pheno-i1-GGUF | 20,36B | no disponible | GGUF | apache-2.0 | Hugging Face (mradermacher) |
| Relic-Y2K-20B-Pheno-GGUF | 20,36B (mismo modelo, cuantizacion estatica) | no disponible | GGUF | apache-2.0 | Hugging Face (mradermacher) |
| GeneralReasoning/Relic-Y2K-20B-Pheno | 20,36B (modelo original) | no disponible | safetensors/transformers (no confirmado) | apache-2.0 (segun modelo derivado) | Hugging Face |

No se dispone de datos de rendimiento benchmark para comparar frente a alternativas de otros desarrolladores; la comparativa se limita a las variantes del mismo modelo (cuantizacion i1 con imatrix frente a cuantizacion estatica) y al modelo original.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo con corte temporal "point-in-time" hacia el ano 2000 y entrenado solo en ingles, su conocimiento de tecnologia, cultura y eventos posteriores sera inexistente o incorrecto; el sesgo de idioma limita su uso fuera del ingles.
- Riesgo de alucinacion: es un modelo base conversacional sin datos publicados de evaluacion; en tareas factuales puede generar contenido plausible pero no verificado, especialmente sobre temas posteriores a su corte temporal.
- Limitaciones de contexto o idioma: longitud de contexto no disponible; solo ingles ("en"); no se indica soporte multilingue.
- Cuantizaciones muy bajas: i1-IQ3_XXS y i1-Q2_K (11,6 GB) tienen calidad reducida segun la propia model card; la autora recomienda i1-Q4_K_S como equilibrio y advierte que IQ3_XXS probablemente es mejor que Q2_K en tamano similar.
- Restricciones de licencia: apache-2.0 permitiria uso comercial, pero no se detallan terminos adicionales del modelo original GeneralReasoning/Relic-Y2K-20B-Pheno; conviene verificar la licencia del modelo base antes de uso en produccion.
- Caveat para produccion: el autor de la cuantizacion (mradermacher) no garantiza calidad de las cuantizaciones IQ bajas; no hay benchmarks publicados ni informacion sobre tool calling, agentes o contextos extendidos.
- Sin adopcion registrada: 0 descargas y 0 likes en el Hub en el momento de la ficha, lo que reduce el respaldo comunitario.

## Enlaces

- Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/Relic-Y2K-20B-Pheno-i1-GGUF
- Pagina de resumen del modelo cuantizado: https://hf.tst.eu/model#Relic-Y2K-20B-Pheno-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Relic-Y2K-20B-Pheno-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Pheno
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
