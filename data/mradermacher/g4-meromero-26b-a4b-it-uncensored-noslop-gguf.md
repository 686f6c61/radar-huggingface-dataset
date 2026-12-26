# mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF

## Resumen
G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF es la version cuantizada en formato GGUF del modelo alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop, un fine-tuning de tipo Mixture-of-Experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token (de ahi la nomenclatura A4B). El autor de las cuantizaciones es mradermacher, que publica conversiones estaticas listas para su uso en llama.cpp y motores compatibles con GGUF.

El modelo esta orientado a generacion de texto creativo y conversacional, con etiquetas que indican roleplay, creative-writing, heretic y no-slop. La variante "heretic" hace referencia a los metodos de ablation de alineacion (abliteration) para reducir los rechazos del modelo, lo que implica un modelo sin las restricciones habituales de seguridad de los modelos base. La variante "noslop" apunta a un ajuste fino orientado a eliminar respuestas genericas o relleno tipico en tareas creativas.

El modelo se distribuye bajo licencia Apache 2.0, con soporte limitado al ingles segun los metadatos del Hub, y con archivos de proyeccion multimodal (mmproj) disponibles, lo que indica capacidad de vision. Su relevancia practica esta en disponer de un modelo MoE de gran tamano y bajo coste de activacion en cuantizaciones que van de 10,7 GB (Q2_K) a 15,6 GB (Q4_K_S), desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Gemma 4 (segun tags gemma4 y moe) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (segun nomenclatura A4B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 28,0 GB); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer con capas de mezcla de expertos (MoE), identificada en los tags como gemma4 y moe, con aproximadamente 25.233 millones de parametros totales y del orden de 4.000 millones activos por token. Este diseno permite mantener la capacidad de un modelo de 26B con el coste computacional de inferencia propio de un modelo de 4B activos, que es lo que hace viable ejecutar las cuantizaciones Q4_K_S (15,6 GB) o Q2_K (10,7 GB) en GPUs de consumo.

El fine-tuning original fue realizado por alazlam sobre un modelo base de la familia Gemma 4. Las etiquetas "uncensored" y "heretic" indican la aplicacion de tecnicas de abliteration o ablation direccional para reducir la tasa de rechazos del modelo, y "noslop" indica un ajuste orientado a calidad de escritura creativa. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. mradermacher ha generado cuantizaciones estaticas (sin imatrix), por lo que no hay cuantizaciones ponderadas disponibles en la fecha de publicacion. La disponibilidad de archivos mmproj confirma la incorporacion de un proyector multimodal en la cadena de pesos.

## Capacidades
- Generacion de texto conversacional multi-turno con orientacion a chat.
- Escritura creativa y roleplay, con ajuste especifico "noslop" para evitar respuestas genericas.
- Generacion de codigo y tareas de razonamiento general derivadas del modelo base Gemma 4 (no verificables con datos de benchmarks en la informacion disponible).
- Capacidades multimodales (vision) segun la presencia de archivos mmproj-Q8_0 y mmproj-f16.
- Funcionamiento sin rechazos frecuentes gracias al ajuste de alineacion tipo heretic.
- No se indica soporte explicito de tool calling, function calling ni modo razonamiento en la informacion proporcionada.

## Casos de uso
- Escritura creativa y narrativa: el modelo esta ajustado (etiqueta creative-writing y noslop) para generar ficcion, dialogos y narrativa sin el relleno esteril tipico de modelos alineados; sus ~4B parametros activos permiten generacion relativamente rapida en CPU/GPU de consumo con la cuantizacion Q4_K_S.
- Roleplay y personajes en produccion de juegos de texto: el ajuste heretic elimina rechazos frecuentes en escenarios dramaticos, lo que reduce la friccion en experiencias interactivas; el formato GGUF y el proyecto multimodal permiten enriquecer las respuestas con imagenes de contexto.
- Asistente creativo multimodal offline: con mmproj-Q8_0 (0,9 GB) se puede describir una imagen y redactar una pieza a partir de ella, ejecutando el modelo de forma local en una RTX 3060/4070 con la cuantizacion Q4_K_S.
- Prototipado rapido de chatbots sin censura: para pruebas de pesquisa de usuarios o evaluacion interna de conversaciones sensibles, la variante "uncensored" permite medir comportamiento sin la capa de rechazos del modelo base; util en investigacion de seguridad y sesgos.
- Generacion de guiones y material editorial en ingles: con una ventana de contexto no especificada en la informacion, el modelo es adecuado para piezas de distension media y corta, aunque no se recomienda para documentos de contexto muy largo sin validar la longitud real soportada.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de Q2_K a Q8_0 en un MoE de 26B con 4B activos permite medir el impacto de la cuantizacion en calidad y latencia para decidir el punto de despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada solo para pesos segun la cuantizacion: Q2_K ~10,7 GB; Q4_K_S ~15,6 GB; mmproj adicional 0,9 GB (Q8_0) o 1,3 GB (f16). En f16 completa, los 25,2B parametros rondan los 50 GB, por lo que las cuantizaciones son la ruta practica.
- Recomendacion por cuantizacion: Q4_K_S en RTX 3090/4090 (24 GB) cabe con margen; Q2_K puede ejecutarse en GPUs de 12 GB (RTX 3060/4070) siempre que la ventana de contexto no consuma la totalidad de la VRAM.
- En CPU: al ser un MoE con ~4B parametros activos, la inferencia en CPU es viable con llama.cpp o Ollama, especialmente con Q4_K_S o Q2_K, aunque no hay datos de throughput en la informacion proporcionada.
- Motores de despliegue compatibles con GGUF: llama.cpp, Ollama, y en general cualquier runtime con soporte GGUF (el modelo base en safetensors puede servirse con transformers, vLLM o TGI si el soporte de la arquitectura Gemma 4 MoE esta implementado; no confirmado en la informacion).
- Latencia y throughput: no disponibles en la informacion proporcionada. Mencion del autor: la cuantizacion Q4_K_S esta marcada como "fast, recommended".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF (este) | ~25,2B totales / ~4B activos | No disponible | Apache 2.0 | GGUF | Fine-tuning creativo sin censura de Gemma 4 MoE |
| alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop | ~25,2B totales / ~4B activos | No disponible | Apache 2.0 | safetensors/transformers | Modelo base sin cuantizar |
| Gemma 4 MoE base (version original de Google) | Segun version base | No disponible | Terminos Gemma (presumibles) | safetensors | Modelo alineado con rechazos, base del que deriva el fine-tuning |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada. La diferencia principal con el modelo base reside en la eliminacion del comportamiento de rechazo y el ajuste creativo; no hay datos que confirmen si esto conlleva degradacion de capacidades generales.

## Limitaciones y advertencias
- Sesgos: el ajuste "uncensored/heretic" reduce las negativas a producir contenido, lo que incrementa el riesgo de generar material sensible, ofensivo o inseguro si no se aplican filtros en la capa de aplicacion. En produccion se recomienda moderacion externa obligatoria.
- Alucinacion: los fine-tunings creativos sacrifican datos de evaluacion factual; no hay benchmarks en la informacion proporcionada que avalen fiabilidad en tareas de contexto o razonamiento verificable.
- Idioma: por los metadatos, el soporte se limita a ingles. No se garantiza calidad en castellano ni en otros idiomas.
- Contexto: no se ha confirmado la ventana real que soporta el modelo; el modelo base Gemma 4 puede tener contexto amplio, pero esta informacion no aparece en la documentacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Gemma 4 de Google, que puede imponer terminos adicionales sobre derivados.
- Cuantizaciones: solo hay cuantizaciones estaticas; el autor indica que las versiones ponderadas con imatrix no estan disponibles y que podrian no solicitarse en una semana. La cuantizacion Q2_K puede degradar notablemente la calidad.
- El repo no registra descargas ni likes en la fecha de creacion, por lo que no hay evidencia de comunidad que valide su comportamiento en produccion.
- Es un modelo basado en un formato propietario de familia (Gemma) sobre el que no se ha confirmado el soporte en todos los runtimes; validar el soporte de la arquitectura antes de desplegar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF
- Modelo base: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop
- Pagina de resumen de cuantizaciones (enlace del autor): https://hf.tst.eu/model#G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF
- Guia de uso de GGUF (referencia del autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones por ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
