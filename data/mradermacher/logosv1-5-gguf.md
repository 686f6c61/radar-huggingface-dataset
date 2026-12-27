# mradermacher/LOGOSv1.5-GGUF

## Resumen

LOGOSv1.5 es un modelo de lenguaje cientifico de tipo mixture-of-experts (MoE) autoregresivo desarrollado por LOGOS-Hub, orientado a razonamiento cientifico y modelado de entidades biologicas y quimicas como ADN, ARN, proteinas, anticuerpos, moleculas, retrosintesis y ciencia de materiales. Esta ficha cubre la distribucion en cuantizaciones GGUF realizada por mradermacher a partir de los pesos originales de LOGOS-Hub/LOGOSv1.5.

El repo GGUF incluye cuantizaciones estaticas desde Q2_K (13,1 GB) hasta Q8_0 (37,0 GB), ademas de suplementos multimodales (mmproj en Q8_0 y f16), lo que permite ejecutar el modelo con llama.cpp y derivados en hardware muy diverso sin necesidad de los pesos en safetensors. Con 34.660.610.688 parametros totales declarados en los metadatos del Hub y licencia CC-BY-4.0, es relevante para investigadores que necesitan desplegar un modelo cientifico especializado en local o en entornos con recursos limitados de GPU.

La model card del repo GGUF es una ficha de cuantizacion generada por mradermacher y no documenta arquitectura interna, contexto, datos de entrenamiento ni benchmarks del modelo base; por tanto, buena parte de las especificaciones quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con mixture-of-experts (MoE), segun tags del repo; detalle interno no disponible |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes complementarias mmproj-Q8_0 y mmproj-f16; tambien disponibles cuantizaciones weighted/imatrix en LOGOSv1.5-i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (repo de cuantizacion); modelo base en formato transformers/safetensors segun library_name del repo original |

## Arquitectura y entrenamiento

El unico dato arquitectonico documentado en la informacion disponible es que LOGOSv1.5 es un modelo autoregresivo con mixture-of-experts, segun los tags de la model card del repo GGUF (cientifico-mixture-of-experts-autoregressive). El numero de parametros totales declarado en los metadatos del Hub es de 34.660.610.688; no se especifican parametros activos por token, numero de expertos, dimension oculta, numero de capas ni mecanismo de atencion.

No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO u otras) ni innovaciones tecnicas concretas. La presencia de ficheros mmproj en el repo GGUF sugiere soporte multimodal en el modelo base, pero no se detalla que modalidades cubre ni con que codificador.

## Capacidades

- Generacion de texto autoregresiva en ingles, con enfasis declarado en lenguaje cientifico y razonamiento cientifico.
- Procesamiento de representaciones de ADN, ARN, proteinas, anticuerpos y moleculas, segun los tags del repo.
- Tareas de retrosintesis quimica y ciencia de materiales, segun los tags del repo.
- Soporte multimodal en la distribucion GGUF: el repo incluye ficheros mmproj-Q8_0 y mmproj-f16 como suplementos multimodales, aunque no se detalla que entradas aceptan.
- Conversacional: el repo esta etiquetado como conversational.
- Compatibilidad con endpoints: etiqueta endpoints_compatible en el Hub.
- Tool calling, function calling, modo thinking y capacidades de agentes: no disponible en la informacion proporcionada.
- Idiomas adicionales al ingles: no disponible.

## Casos de uso

- Analisis de secuencias biologicas asistido: el modelo puede procesar y razonar sobre secuencias de ADN y ARN en tareas de anotacion o explicacion, aprovechando su entrenamiento declarado en lenguaje cientifico. La cuantizacion Q4_K_M (21,3 GB) permite desplegarlo en una unica GPU de gama alta.
- Diseno y analisis de proteinas y anticuerpos: uso como asistente de razonamiento sobre propiedades, variantes o hipotesis experimentales de proteinas y anticuerpos, integrándolo en un pipeline de investigacion con revision humana.
- Planificacion de retrosintesis: propuesta y discusion de rutas sinteticas para moleculas objetivo, con el modelo como componente generativo dentro de una herramienta de quimica computacional.
- Descubrimiento en ciencia de materiales: generacion de hipotesis y analisis de candidatos de materiales en flujos de cribado, usando las cuantizaciones bajas (Q3_K_S, 15,3 GB) para exploracion masiva en menos VRAM.
- Asistente de literatura cientifica en ingles: resumen, extraccion de entidades y respuesta a preguntas sobre articulos tecnicos en dominio biologico y quimico, dado que el modelo solo declara ingles.
- Despliegue local con llama.cpp: ejecucion en estaciones de trabajo de investigacion mediante GGUF y los ficheros mmproj, sin dependencia de API externa, util en entornos con datos sensibles o sin acceso a red.
- Integracion en endpoints compatibles: uso de la etiqueta endpoints_compatible para servir el modelo a traves de backends con interfaz compatible con OpenAI, facilitando su insercion en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun el tamano de cada cuantizacion del repo: Q2_K 13,1 GB; Q3_K_S 15,3 GB; Q3_K_M 16,9 GB; Q3_K_L 18,3 GB; IQ4_XS 19,1 GB; Q4_K_S 20,0 GB; Q4_K_M 21,3 GB; Q5_K_S 24,1 GB; Q5_K_M 24,8 GB; Q6_K 28,6 GB; Q8_0 37,0 GB. A estas cifras hay que sumar la memoria de contexto KV y, si se usa, el suplemento multimodal (mmproj-Q8_0 0,7 GB o mmproj-f16 1,0 GB).
- GPU recomendadas: no hay recomendacion oficial; por tamano, las cuantizaciones Q2_K a Q4_K_M encajan en GPUs de 16-24 GB, mientras que Q6_K y Q8_0 requieren GPUs de 32-40 GB o superiores (por ejemplo A100 40 GB, H100 80 GB) o configuraciones multi-GPU.
- Cabe en GPU consumer: Q2_K, Q3_K_S y probablemente IQ4_XS/Q4_K_S en GPUs de 24 GB (RTX 4090) con contexto moderado; en GPUs de 16 GB solo la cuantizacion Q2_K queda muy justa.
- Opciones de despliegue: llama.cpp y derivados con formato GGUF; tambien Ollama u otros runners GGUF. Para el modelo base en transformers se indica library_name transformers, pero la informacion no detalla backends de alta concurrencia como vLLM o TGI para esta version.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (modelos cientificos MoE con soporte de ADN, ARN, proteinas y moleculas) ni de sus especificaciones. No obstante, a modo de referencia de formato de despliegue, la tabla siguiente resume las variantes de cuantizacion de este mismo modelo:

| Variante | Tamano (GB) | Nota de la model card |
|---|---|---|
| Q2_K | 13,1 | cuantizacion minima |
| Q3_K_M | 16,9 | lower quality |
| Q4_K_S | 20,0 | fast, recommended |
| Q4_K_M | 21,3 | fast, recommended |
| Q6_K | 28,6 | very good quality |
| Q8_0 | 37,0 | fast, best quality |
| mmproj-Q8_0 | 0,7 | suplemento multimodal |
| mmproj-f16 | 1,0 | suplemento multimodal |

## Limitaciones y advertencias

- La model card disponible es la de la cuantizacion (mradermacher), no la del modelo base; no documenta datos de entrenamiento, evaluacion, sesgos ni rendimiento.
- Idioma: solo se declara ingles (en), lo que limita su uso directo en castellano u otros idiomas sin evaluacion previa.
- Contexto: la longitud de contexto no esta disponible, por lo que no se puede planificar su uso en tareas que requieran ventanas largas sin verificar el repo base LOGOS-Hub/LOGOSv1.5.
- Riesgo de alucinacion: al no haber benchmarks publicados ni evaluaciones de seguridad en la informacion proporcionada, no es posible cuantificar su tasa de alucinacion en dominios cientificos; en proteinas, moleculas o retrosintesis, cualquier salida debe validarse con herramientas especializadas y revision experta.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality".
- Licencia CC-BY-4.0: permite uso comercial y derivados con atribucion; no incluye patentes ni garantias. Hay que revisar la licencia y condiciones del modelo base LOGOS-Hub/LOGOSv1.5 por si impone terminos adicionales.
- El repo GGUF ocupa 238,9 GB en total, por lo que descargar todas las variantes es costoso en disco y ancho de banda; seleccionar solo la cuantizacion necesaria.
- No se documenta soporte de tool calling ni de agentes, de modo que su uso en pipelines automatizados debe verificarse empiricamente.
- La existencia de ficheros mmproj indica multimodalidad, pero sin especificar modalidades ni requisitos; probar antes de asumir soporte de imagen.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/LOGOSv1.5-GGUF
- Modelo base: https://huggingface.co/LOGOS-Hub/LOGOSv1.5
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/LOGOSv1.5-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#LOGOSv1.5-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
