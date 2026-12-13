# mradermacher/Ta7ki-Tounsi-12B-GGUF

## Resumen

Ta7ki-Tounsi-12B es un modelo de lenguaje conversacional de aproximadamente 11.900 millones de parametros, desarrollado originalmente por ESPRIT-Group y distribuido en formato GGUF por mradermacher. Su proposito es cubrir el arabe tunecino (derja) y el arabizi, variedades de bajo recursos y escasa representacion en los grandes modelos multilingues, manteniendo competencia en arabe estandar, frances e ingles. Se construye sobre una base de arquitectura tipo Gemma (etiqueta gemma-4 en la model card) y se afina mediante ORPO (Odds Ratio Preference Optimization) para el formato conversacional.

La relevancia de este modelo radica en su especializacion: la mayoria de los LLM disponibles tratan el arabe tunecino como una variante marginal del arabe estandar, con resultados pobres en registro coloquial, code-switching y transcripcion latinizada (arabizi). Ta7ki-Tounsi aborda ese hueco con un entrenamiento preferencial orientado a chat. El repositorio GGUF facilita su despliegue en entornos con recursos limitados mediante llama.cpp y derivados.

Esta ficha documenta la version cuantizada de mradermacher, que ofrece un abanico de cuantizaciones estaticas (desde Q2_K hasta Q8_0) mas suplementos multimodales mmproj, lo que permite ajustar el consumo de memoria entre aproximadamente 5 GB y 13 GB segun la variante elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma, segun etiqueta gemma-4 de la model card) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | aeb (arabe tunecino), ar, fr, en |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | GGUF (original en safetensors via ESPRIT-Group/Ta7ki-Tounsi-12B) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer de tipo Gemma, segun la etiqueta gemma-4 presente en la model card, con 11.900 millones de parametros. El ajuste conversacional se realizo mediante ORPO, un metodo de alineacion que combina el ajuste supervisado y la optimizacion de preferencias en una sola etapa sin necesidad de un modelo de recompensa separado. Esta eleccion es coherente con un objetivo de chat en un idioma de bajos recursos, donde el volumen de datos de preferencias suele ser limitado.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el proceso de recopilacion de datos en derja y arabizi. La model card del repositorio cuantizado no incluye esos detalles y solo remite al modelo base. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La presencia de archivos mmproj sugiere capacidades multimodales (entrada de imagen) en el modelo base, aunque no se detalla su alcance.

## Capacidades

- Generacion de texto conversacional en arabe tunecino (derja), arabe estandar, frances e ingles.
- Manejo de arabizi, la transliteracion latinizada del arabe tunecino usada en mensajes y redes sociales.
- Code-switching entre frances, arabe y derja, frecuente en el registro coloquial tunecino.
- Formato de chat optimizado mediante ORPO.
- Soporte multimodal potencial a traves de los suplementos mmproj (entrada de imagen), aunque no se documenta su alcance exacto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Atencion al cliente en Tunez: el modelo puede gestionar conversaciones multi-turno en derja y arabizi, adaptandose al registro coloquial del usuario, algo que los modelos multilingues genericos rara vez consiguen con fluidez.
- Moderacion de contenido en redes sociales: clasificacion y comprension de mensajes escritos en arabizi y derja, variedades que los filtros entrenados solo en arabe estandar suelen pasar por alto.
- Traduccion asistida derja-frances-ingles: util para organizaciones que necesitan convertir comunicaciones informales tunecinas a idiomas de trabajo, manteniendo el sentido del registro coloquial.
- Asistentes conversacionales locales: al estar disponible en GGUF desde 4,9 GB (Q2_K), puede desplegarse en estaciones de trabajo sin GPU dedicada o con GPU de consumo mediante llama.cpp u Ollama.
- Investigacion en PLN de bajos recursos: sirve como linea base afinada para experimentos sobre dialectos arabes, evaluacion de arabizi y estudios de code-switching.
- Generacion de dialogos sinteticos: produccion de corpus conversacionales en derja para aumentar datasets de entrenamiento de otros sistemas, con la advertencia de revisar sesgos y calidad.
- Prototipado de chatbots para pymes tunecinas: el coste de inferencia en cuantizaciones Q4 es bajo y el modelo cabe en una unica GPU de consumo, lo que facilita pilotos sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto): Q2_K ~5 GB, Q4_K_M ~7,5 GB, Q6_K ~10 GB, Q8_0 ~13 GB; anadir margen para la cache KV segun la longitud de contexto.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 4060 Ti 16 GB o RTX 4070 Ti Super para Q4_K_M; A100/H100 solo justificables para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6-8 GB (con contexto corto) hasta Q8_0 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; los archivos mmproj permiten inferencia multimodal en llama.cpp. Para el modelo original en safetensors, transformers y vLLM (sujeto a soporte de la arquitectura Gemma correspondiente).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la cuantizacion, el hardware y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Formato |
|---|---|---|---|---|---|
| Ta7ki-Tounsi-12B (este) | 11,9 B | no disponible | aeb, ar, fr, en | CC BY-NC-SA 4.0 | GGUF, safetensors |
| Modelos Gemma base de tamano similar | ~12 B (segun familia) | no disponible | multilingue general | licencia Gemma | safetensors, GGUF |
| LLM multilingues genericos de ~7-13 B | 7-13 B | variable | multilingue general | variable | variable |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros y licencia; para una evaluacion de calidad en derja seria necesario consultar la model card del modelo base (ESPRIT-Group/Ta7ki-Tounsi-12B), no incluida en la informacion disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion expresa; cualquier obra derivada debe compartirse bajo la misma licencia.
- Riesgo de alucinacion inherente a los modelos de 12 B, especialmente en temas factuales y en variedades de bajos recursos con menos datos de entrenamiento.
- Posibles sesgos derivados de los datos de entrenamiento, no documentados en la informacion disponible.
- Longitud de contexto no especificada; conviene validarla empiricamente antes de usarla en produccion con conversaciones largas.
- El alcance real de las capacidades multimodales (mmproj) no esta documentado; no asumir vision robusta sin pruebas.
- No se documentan capacidades de tool calling ni de agente; no recomendable para pipelines que dependan de ellas sin validacion previa.
- Al ser una cuantizacion, las variantes de baja precision (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- El modelo esta especializado en un dialecto concreto; su rendimiento fuera del dominio tunecino puede ser inferior al de modelos generalistas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ta7ki-Tounsi-12B-GGUF
- Modelo base: https://huggingface.co/ESPRIT-Group/Ta7ki-Tounsi-12B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Ta7ki-Tounsi-12B-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Ta7ki-Tounsi-12B-GGUF
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
