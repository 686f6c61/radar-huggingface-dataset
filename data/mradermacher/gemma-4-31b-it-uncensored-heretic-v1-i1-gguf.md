# mradermacher/gemma-4-31B-it-uncensored-heretic-v1-i1-GGUF

## Resumen

gemma-4-31B-it-uncensored-heretic-v1-i1-GGUF es una cuantizacion en formato GGUF del modelo llmfan46/gemma-4-31B-it-uncensored-heretic-v1, un derivado "abliterated" (tambien etiquetado como heretic, uncensored, decensored y ara) del Gemma 4 de 31B en su variante instruct. El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema GGUF, y emplea el metodo i1 (imatrix) para producir versiones optimizadas de pesos que van desde IQ1_S hasta Q6_K.

El modelo resuelve el problema de desplegar un LLM de ~30.700 millones de parametros en hardware modesto mediante cuantizacion agresiva, y ademas elimina parcialmente los mecanismos de rechazo del modelo original para permitir generacion de contenido sin las restricciones habituales de seguridad. Es relevante ahora porque combina tres tendencias: la popularidad de Gemma 4 como familia abierta, la tecnica de abliteration para "desbloquear" modelos y el ecosistema maduro de llama.cpp con cuantizaciones imatrix.

La ficha se centra en la version cuantizada i1-GGUF; los datos de arquitectura y entrenamiento del modelo subyacente no estan documentados en la informacion proporcionada, por lo que se indica explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, transformer; detalles no especificados) |
| Parametros totales | 30.697.345.596 (~30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (lista completa no confirmada por truncamiento del README) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); repo de 334,8 GB con todos los ficheros |
| Modelo base | llmfan46/gemma-4-31B-it-uncensored-heretic-v1 |
| Vision | si (la model card indica que es un modelo de vision; los ficheros mmproj, si existen, estan en el repo estatico) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base mas alla de que se trata de un Gemma 4 de 31B en variante instruct. No se especifican el numero de capas, la dimension oculta, el mecanismo de atencion ni si emplea alguna innovacion como atencion lineal o decodificacion especulativa. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: mradermacher aplica cuantizacion con fichero imatrix (i1), un metodo que calcula una matriz de importancia a partir de datos de calibracion para preservar mejor los pesos criticos en cuantizaciones de baja precision. El resultado son ficheros GGUF que van desde 7,3 GB (i1-IQ1_S) hasta las variantes Q5 y Q6. Ademas, el modelo base incorpora la tecnica de abliteration (etiquetas heretic, uncensored, decensored, ara), que consiste en modificar los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento, reduciendo la tendencia a negarse a responder.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del Gemma 4 instruct.
- Capacidades de vision: la model card indica que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Generacion sin filtros de rechazo: el proceso de abliteration reduce las negativas a responder peticiones que el modelo original rechazaria.
- Conversacion multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Razonamiento y codigo: capacidades esperables del modelo base, aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la abliteration afecta al comportamiento de rechazo, comparando respuestas con el Gemma 4 original en el mismo prompt.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas que el modelo original rechazaria, desplegada en local con llama.cpp.
- Despliegue en hardware de consumo: con la cuantizacion i1-Q4_K_M (18,8 GB) se puede ejecutar en una GPU con 24 GB de VRAM, como una RTX 4090, para prototipado e inferencia local.
- Procesamiento de imagenes y texto combinados: al ser un modelo de vision, permite tareas de descripcion de imagenes o VQA en ingles, cargando el fichero mmproj correspondiente.
- Experimentacion con cuantizaciones: el fichero imatrix incluido (0,1 GB) permite generar cuantizaciones propias con llama.cpp para ajustar el equilibrio tamano/calidad.
- Evaluacion comparativa de tecnicas de cuantizacion: util para medir la degradacion de calidad entre IQ1, IQ2, IQ3 y Q4 en un modelo de 31B, gracias a la amplia gama de variantes publicadas.
- Chatbot local sin censura para entornos controlados: integrable via endpoints compatibles con la API de OpenAI para pruebas internas de robustez frente a prompts adversarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-IQ1_S ~7,3 GB; i1-IQ2_M ~11,0 GB; i1-IQ3_S ~13,9 GB; i1-IQ4_XS ~16,8 GB; i1-Q4_K_M ~18,8 GB; i1-Q5_K_S ~21,4 GB; las variantes Q5_K_M y Q6_K superan los 22-25 GB (tamano exacto no confirmado por truncamiento del README).
- GPU recomendadas: para Q4_K_M o superiores, una RTX 4090 (24 GB) o A100/H100; para cuantizaciones IQ2-IQ3, GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_S; en GPUs de 12 GB solo con cuantizaciones IQ2 o IQ3, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y cualquier runtime compatible con GGUF; el repo incluye ficheros compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-31B-it-uncensored-heretic-v1-i1-GGUF | ~30,7B | no disponible | GGUF (i1) | apache-2.0 | Version imatrix con vision y abliteration |
| mradermacher/gemma-4-31B-it-uncensored-heretic-v1-GGUF | ~30,7B | no disponible | GGUF (estatico) | apache-2.0 | Misma base, cuantizaciones estaticas; incluye mmproj |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 | ~30,7B | no disponible | safetensors | apache-2.0 | Modelo base sin cuantizar, origen del derivado |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina parcialmente los filtros de seguridad: el modelo puede generar contenido danino, ilegal o eticamente problematico; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, agravado por las cuantizaciones de baja precision (IQ1, IQ2, Q2_K), que el propio autor etiqueta como "for the desperate" o "very low quality".
- Idioma limitado al ingles; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- La licencia apache-2.0 del repo remite a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial de dicha licencia antes de desplegar en produccion.
- El modelo base es un derivado no oficial de Gemma 4; no cuenta con el respaldo ni las garantias de Google.
- El repositorio ocupa 334,8 GB en total; la descarga de todas las cuantizaciones no es practica, conviene seleccionar un unico fichero.
- No hay informacion sobre la longitud de contexto efectiva, lo que impide garantizar conversaciones largas o tareas de retrieval con documentos extensos.
- Las capacidades de tool calling y de agente no estan documentadas, por lo que no deberian asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-v1-i1-GGUF
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-v1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-uncensored-heretic-v1-i1-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
