# nagarhimanshu37/Nex-N2.5-mini-GGUF

## Resumen

Nex-N2.5-mini es un modelo multimodal de tipo image-text-to-text desarrollado por nex-agi, distribuido originalmente en Hugging Face bajo licencia Apache 2.0. Con 34.660.610.688 parametros (aproximadamente 35B), esta pensado para tareas que combinan comprension de imagenes y generacion de texto, incluyendo modos de razonamiento explicito mediante etiquetas think. La ficha que nos ocupa documenta la version cuantizada en formato GGUF del modelo base, publicada por el usuario nagarhimanshu37 a partir de las cuantizaciones de bartowski realizadas con llama.cpp (release b10896).

El interes de esta publicacion radica en que permite ejecutar un modelo de 35B con capacidades de vision en hardware de consumo mediante cuantizaciones que van desde bf16 completo (69,38 GB) hasta IQ2 (a partir de 13,84 GB en Q2_K). La cuantizacion emplea imatrix, lo que mejora la calidad respecto a cuantizaciones sin matriz de importancia, y la ventana de contexto, los idiomas soportados y los detalles de entrenamiento no estan documentados en la informacion disponible.

Se trata de un modelo reciente (creado el 5 de diciembre de 2026) sin descargas ni likes registrados en el momento de la consulta, por lo que la informacion tecnica disponible se limita a la model card de la cuantizacion y a los metadatos del repositorio. No se han publicado resultados de benchmarks ni detalles sobre la composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no documentada) |
| Parametros totales | 34.660.610.688 (aproximadamente 35B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, IQ4_NL, Q4_1, Q4_K_S, Q4_0, IQ4_XS, IQ3_M, Q3_K_L, Q3_K_M, IQ3_XS, Q3_K_S, IQ3_XXS, Q2_K, IQ2_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para entrada de imagen) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base nex-agi/Nex-N2.5-mini. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text con soporte de entrada de texto e imagen (esta ultima mediante un archivo mmproj separado en la version GGUF). El recuento de parametros de 34,66B corresponde a los pesos en safetensors del modelo original. No se documenta si emplea un transformer denso, una mezcla de expertos o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo etapas de RLHF o DPO.

La cuantizacion se ha realizado con llama.cpp release b10896 empleando imatrix, una tecnica que calcula una matriz de importancia a partir de datos de calibracion para preservar mejor los pesos sensibles y mejorar la calidad de las cuantizaciones de baja precision. La model card indica explicitamente que el modelo no soporta decodificacion especulativa. El formato de prompt sigue el esquema ChatML con etiquetas im_start e im_end, y el asistente abre la respuesta con etiquetas think, lo que sugiere un modo de razonamiento explicito previo a la respuesta final.

## Capacidades

- Generacion de texto conversacional en formato multi-turno mediante prompt ChatML.
- Comprension de imagenes combinada con texto (pipeline image-text-to-text), requiriendo el archivo mmproj para el procesamiento visual.
- Modo de razonamiento explicito: el modelo abre la respuesta con etiquetas think antes del contenido final.
- Capacidades de razonamiento y generacion de codigo: no documentadas explicitamente en la informacion disponible.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de documentos escaneados con texto e imagenes: el modelo puede recibir una imagen de un documento y generar una descripcion o extraccion de contenido textual, aprovechando su naturaleza image-text-to-text y su despliegue local mediante GGUF.
- Asistencia en entornos con hardware de consumo: gracias a las cuantizaciones de 13,84 a 22,32 GB, puede ejecutarse en estaciones de trabajo con una sola GPU de 24 GB o en configuraciones con RAM abundante, lo que permite prototipar aplicaciones multimodales sin infraestructura en la nube.
- Descripcion automatica de imagenes en pipelines de accesibilidad: integrado con llama.cpp, el modelo puede generar texto alternativo para imagenes en un flujo de publicacion de contenidos, manteniendo los datos en local.
- Razonamiento guiado con trazas explicitas: el modo con etiquetas think permite obtener cadenas de razonamiento antes de la respuesta final, util para tareas de analisis donde se quiere auditar el proceso de decision del modelo.
- Chat multimodal en aplicaciones de escritorio: mediante Ollama o llama.cpp, puede embeberse en herramientas de escritorio que combinen capturas de pantalla con preguntas del usuario, con la ventaja de la licencia Apache 2.0 para redistribucion.
- Experimentacion e investigacion en cuantizacion: al incluir un amplio abanico de cuantizaciones con imatrix (de Q8_0 a IQ2_M), sirve como banco de pruebas para medir el impacto de la precision en tareas multimodales sobre un modelo de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV ni el proyector visual): aproximadamente 69,4 GB en bf16, 36,9 GB en Q8_0, 29,4 GB en Q6_K, 22,3 GB en Q4_K_M, 19,9 GB en IQ4_XS y 13,8 GB en Q2_K.
- El archivo mmproj para vision anade un consumo adicional de VRAM no cuantificado en la informacion disponible.
- GPU recomendadas: para bf16 se requiere hardware de clase A100 80 GB o H100; para Q8_0 y Q6_K, GPUs de 40-48 GB (A100 40 GB, A6000 48 GB); para Q4_K_M e IQ4_XS, una RTX 4090 de 24 GB resulta suficiente para los pesos, con margen limitado para contexto.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con cuantizaciones IQ3 o Q2, con riesgo de desbordamiento a RAM segun la longitud de contexto.
- Opciones de despliegue: llama.cpp (release b10896 o posterior), Ollama, y cualquier runtime compatible con GGUF; los endpoints son compatibles segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, se indica lo siguiente:

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| Nex-N2.5-mini (esta ficha) | 34,66B | no disponible | Apache 2.0 | GGUF, safetensors (modelo base) |
| Alternativas multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion no evaluado: al no haber benchmarks ni evaluaciones publicadas, no puede cuantificarse la fiabilidad factual.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Los idiomas soportados no estan listados; no puede asumirse un rendimiento adecuado en castellano sin evaluacion previa.
- La cuantizacion a precisiones bajas (Q3, Q2, IQ2) degrada la calidad de forma notable; la propia model card desaconseja Q3_K_S y califica Q2_K como de calidad muy baja.
- El repositorio de cuantizacion no registra descargas ni validacion de la comunidad; conviene verificar la integridad de los archivos antes de usarlos en produccion.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero debe confirmarse que la cuantizacion derivada mantiene dicha licencia y que el modelo base no impone restricciones adicionales no reflejadas en los metadatos.
- El soporte de vision requiere descargar y configurar el archivo mmproj; sin el, el modelo solo procesa texto.
- No hay soporte de decodificacion especulativa, lo que limita las optimizaciones de latencia disponibles.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/nagarhimanshu37/Nex-N2.5-mini-GGUF
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Cuantizacion original de bartowski: https://huggingface.co/bartowski/nex-agi_Nex-N2.5-mini-GGUF
- Release de llama.cpp utilizada: https://github.com/ggml-org/llama.cpp/releases/tag/b10896
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp/
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/nex-agi_Nex-N2.5-mini-GGUF/blob/main/nex-agi_Nex-N2.5-mini-Q4_K_M.gguf
