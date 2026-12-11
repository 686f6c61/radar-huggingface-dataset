# mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-i1-GGUF

## Resumen

Luro-Nemotron-3.5-Bolt-E4B-Heretic-i1-GGUF es una cuantizacion en formato GGUF realizada por mradermacher sobre el modelo therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic, un modelo derivado de la familia Nemotron con herencia arquitectonica de Gemma 4, segun indican las etiquetas del repositorio. El modelo base se presenta como una variante "heretic", "abliterated" o "decensored", es decir, con las capas de rechazo y alineacion de seguridad parcialmente eliminadas mediante tecnicas de abliteracion. Esta cuantizacion pone a disposicion de la comunidad una version ejecutable en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo cuenta con aproximadamente 7.518 millones de parametros totales (7.5B), lo que lo situa en la gama media de modelos locales. Las etiquetas indican capacidades multimodales de vision y audio, aunque la cuantizacion i1-GGUF incluye solo los pesos de lenguaje y remite a la version estatica del repositorio para los ficheros mmproj necesarios para procesar imagenes. El repositorio incluye un amplio abanico de cuantizaciones que van desde IQ1_S (3.4 GB) hasta Q5_K_M (5.8 GB), ademas del fichero imatrix para generar cuantizaciones personalizadas.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar localmente un modelo derivado de Nemotron con capacidades multimodales declaradas, sin las restricciones de rechazo habituales del modelo original. No obstante, la informacion publicada es escasa: no se documentan datos de entrenamiento, benchmarks ni la longitud de contexto, por lo que las evaluaciones deben tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Nemotron con base Gemma 4 (segun etiquetas del repositorio); detalles no disponibles |
| Parametros totales | 7.518.069.290 (aproximadamente 7.5B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M (mas fichero imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas del repositorio indican herencia de Nemotron y Gemma 4, lo que sugiere una arquitectura transformer con posibles componentes multimodales de vision y audio, pero no se confirma si emplea mezcla de expertos (MoE), atencion lineal u otras innovaciones. El numero de parametros totales (7.5B) es el unico dato estructural verificable.

Respecto al entrenamiento, no se publican datos sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Si se sabe que el modelo base ha sido sometido a un proceso de abliteracion o "decensored", que elimina o atenua las capas de rechazo del modelo alineado original. Esta cuantizacion concreta emplea cuantizacion ponderada con imatrix (i1), lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Capacidades multimodales declaradas de vision y audio en el modelo base; los ficheros mmproj para vision se alojan en el repositorio estatico, no en esta cuantizacion i1.
- Comportamiento "uncensored" o "abliterated": el modelo no aplica los filtros de rechazo habituales del modelo alineado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): vision y audio declarados en las etiquetas del modelo base.

## Casos de uso

- Generacion creativa sin restricciones de contenido: el caracter abliterated permite redactar ficcion, dialogos o guiones con tematicas que los modelos alineados rechazan, siempre que se cumplan las obligaciones legales aplicables.
- Prototipado local de asistentes conversacionales: con cuantizaciones de 5.3-5.4 GB (Q4_K_S o Q4_K_M) puede ejecutarse en GPUs de consumo de 8 GB o superiores, lo que facilita pruebas de concepto sin infraestructura en la nube.
- Investigacion sobre abliteracion y seguridad: util para estudiar como se comporta un modelo derivado de Nemotron tras eliminar sus capas de rechazo, comparando respuestas con el modelo original.
- Experimentacion multimodal en local: usando los ficheros mmproj del repositorio estatico, se pueden probar tareas de descripcion de imagenes o procesamiento de audio en hardware modesto, aunque la calidad en cuantizaciones bajas puede degradarse.
- Analisis de documentos y resumenes en ingles: el modelo puede procesar textos largos si su contexto lo permite, aunque la longitud no esta documentada; conviene validar el limite real antes de usarlo en produccion.
- Desarrollo de chatbots de nicho: para comunidades o productos que requieren respuestas sin filtros editoriales, el modelo ofrece una alternativa local y autoalojada.
- Educacion e investigacion en PLN: sirve como banco de pruebas para estudiar el efecto de la cuantizacion i1 con imatrix frente a cuantizaciones estaticas en un modelo de 7.5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3.4 GB para i1-IQ1_S, 5.3-5.4 GB para i1-Q4_K_S y i1-Q4_K_M, y 5.8 GB para i1-Q5_K_M, sin contar el overhead del contexto y de los ficheros mmproj si se usa vision.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q4, aunque con contexto limitado; para vision se necesita margen adicional para el proyector multimodal.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; los ficheros estan etiquetados como "endpoints_compatible".
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Luro-Nemotron-3.5-Bolt-E4B-Heretic-i1-GGUF | 7.5B | no disponible | openmdw-1.1 | GGUF i1 | Variante abliterated con vision/audio declarados |
| Modelo base therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic | 7.5B | no disponible | openmdw-1.1 | safetensors | Version sin cuantizar |
| Cuantizaciones estaticas mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF | 7.5B | no disponible | openmdw-1.1 | GGUF estatico | Incluye ficheros mmproj para vision |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal; el uso en produccion exige moderacion externa.
- Riesgo elevado de alucinacion: no se documentan evaluaciones de fidelidad ni de tasas de error.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin validacion previa.
- Capacidades multimodales no verificadas en esta cuantizacion: los ficheros mmproj estan en el repositorio estatico y la calidad en cuantizaciones bajas puede degradarse notablemente.
- Licencia openmdw-1.1: conviene revisar el texto completo antes de uso comercial, ya que las condiciones no estan resumidas en la informacion disponible.
- El repositorio tiene muy pocas interacciones (1 like) y fue creado y actualizado el mismo dia, lo que sugiere escasa validacion por parte de la comunidad.
- El tamano del repositorio (111.7 GB) incluye todas las cuantizaciones; descargar solo los ficheros necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/therealluro/Luro-Nemotron-3.5-Bolt-E4B-Heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Luro-Nemotron-3.5-Bolt-E4B-Heretic-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Licencia: https://huggingface.co/mradermacher/Luro-Nemotron-3.5-Bolt-E4B-Heretic-i1-GGUF/blob/main/LICENSE
