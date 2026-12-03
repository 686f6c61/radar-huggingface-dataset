# mradermacher/Inkling-2-Mini-LV-i1-GGUF

## Resumen

Inkling-2-Mini-LV-i1-GGUF es la distribucion en formato GGUF del modelo Inkling-2-Mini-LV, una cuantizacion de tipo imatrix realizada por mradermacher sobre los pesos originales publicados por svensziglevics. El modelo base es un transformer de arquitectura MoE (mixture of experts) de aproximadamente 26.070 millones de parametros totales, orientado a conversacion y con capacidades de vision segun indica la propia model card del cuantizador. Su idioma principal es el leton (lv), con soporte declarado de ingles (en).

La relevancia de esta publicacion es practica: el repositorio original en safetensors pesa cientos de gigabytes, mientras que esta version ofrece 23 variantes de cuantizacion GGUF que van desde los 8,7 GB del i1-IQ1_S hasta los 23,6 GB del i1-Q6_K. Esto permite ejecutar un modelo MoE de 26B en hardware de consumo mediante llama.cpp u Ollama, algo inviable con los pesos completos en precision nativa.

La licencia es Apache 2.0, lo que facilita el uso comercial. No obstante, la informacion publicada es escasa: no se detallan la composicion del dataset de entrenamiento, la longitud de contexto, el numero de parametros activos del MoE ni resultados de benchmarks. Esta ficha refleja unicamente los datos verificables en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun tag `moe` de la model card |
| Parametros totales | 26.070.385.152 (~26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | leton (lv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini-LV emplea una arquitectura MoE, tal como declara la etiqueta `moe` de la model card. Se desconoce el numero de expertos, la proporcion de parametros activos por token, la dimension oculta y el numero de capas. La model card del cuantizador menciona tambien que se trata de un modelo de vision, aunque los ficheros mmproj (proyeccion multimodal) no se incluyen en este repositorio i1, sino en el repositorio de cuantizaciones estaticas.

No hay informacion publicada sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La cuantizacion i1 de mradermacher se genera con un fichero imatrix (incluido en el repositorio, 0,2 GB) que pondera la importancia de los tensores, lo que en la practica mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline declarado apuntan a un uso de chat multi-turno.
- Capacidades de vision: la model card indica explicitamente que es un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico.
- Multilingue limitado: leton como idioma principal e ingles como secundario; no se declaran otros idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en leton: el modelo puede gestionar conversaciones multi-turno en leton con un coste de inferencia reducido gracias a las cuantizaciones de 16-20 GB (i1-Q4_K_S, i1-Q4_K_M), adecuadas para despliegues en servidores con una sola GPU de 24 GB.
- Procesamiento de documentos con imagenes en leton: al ser un modelo de vision, permite extraer y resumir informacion de capturas, formularios o documentos escaneados, usando los ficheros mmproj del repositorio estatico junto con una cuantizacion i1.
- Traduccion leton-ingles en entornos con recursos limitados: el soporte bilingue declarado permite usarlo como traductor local en estaciones de trabajo sin conexion, con la cuantizacion i1-Q4_K_M (17,6 GB) como equilibrio entre calidad y velocidad.
- Asistente local en hardware de consumo: la cuantizacion i1-IQ2_M (10,8 GB) o i1-IQ3_S (12,7 GB) cabe en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) mediante llama.cpp u Ollama, habilitando un asistente privado sin enviar datos a la nube.
- Prototipado de investigacion sobre modelos MoE: el repositorio ofrece 23 niveles de cuantizacion, lo que permite estudiar la degradacion de calidad de un MoE de 26B en funcion de la precision sin necesidad de infraestructura de gran escala.
- Generacion de contenido editorial en leton: redaccion y reescritura de textos con un modelo afinado para conversacion, desplegado en local para cumplir requisitos de soberania de datos en el contexto leton y baltico.
- Educacion y tutoria en leton: respuestas conversacionales en un entorno controlado, con la ventaja de que el modelo puede ejecutarse en una unica GPU consumer y sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los ficheros GGUF, sin contar cache KV):
  - i1-IQ1_S: 8,7 GB
  - i1-IQ2_M: 10,8 GB
  - i1-IQ3_S: 12,7 GB
  - i1-IQ4_XS: 14,5 GB
  - i1-Q4_K_M: 17,6 GB
  - i1-Q5_K_M: 20,0 GB
  - i1-Q6_K: 23,6 GB
- GPUs recomendadas: RTX 4090 (24 GB) para i1-Q5_K_M e i1-Q6_K; RTX 3090 o A100 40 GB para cuantizaciones altas con contexto largo; RTX 4060 Ti 16 GB o RTX 3060 12 GB para i1-IQ2_M e i1-IQ3_S.
- Cabe en GPU de consumo: si, desde 12 GB de VRAM con cuantizaciones IQ2/IQ3; con 24 GB se puede usar Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). Para vision, es necesario cargar el fichero mmproj del repositorio estatico.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-LV (este) | 26,1B totales (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Enfoque leton-ingles, vision |
| Inkling-2-Mini-LV-GGUF (estatico) | 26,1B totales (MoE) | no disponible | Apache 2.0 | GGUF | Mismas cuantizaciones sin imatrix; incluye mmproj |
| Modelos MoE ~26B de proposito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria; los datos de rendimiento y contexto del modelo base no han sido publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado principalmente en leton e ingles, es probable un sesgo cultural y linguistico hacia esas comunidades.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo conversacional, puede producir afirmaciones incorrectas con aparente seguridad.
- Limitaciones de idioma: solo se declaran leton e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Limitaciones de contexto: la longitud de contexto no esta publicada, por lo que no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribucion del modelo base y del cuantizador.
- Cuantizaciones de muy baja precision: las variantes i1-IQ1_S, i1-IQ1_M e i1-Q2_K_S degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Vision incompleta en este repositorio: los ficheros mmproj no estan en el repositorio i1; para uso multimodal hay que descargarlos del repositorio estatico.
- Procedencia: el modelo base lo publica un autor individual (svensziglevics) sin documentacion tecnica detallada; no hay garantias de reproducibilidad del entrenamiento.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Inkling-2-Mini-LV-i1-GGUF
- Modelo base: https://huggingface.co/svensziglevics/Inkling-2-Mini-LV
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Inkling-2-Mini-LV-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-LV-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
