# dh-unibe/kraken-german-xix-v1

## Resumen

kraken-german-xix-v1 es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el grupo dh-unibe (Digital Humanities de la Universidad de Berna) para transcribir documentos historicos alemanes del siglo XIX. No es un modelo de lenguaje: es un modelo de vision entrenado con la libreria kraken que recibe una imagen de linea de texto manuscrito y devuelve la transcripcion correspondiente. Su interes actual radica en que aborda un nicho muy concreto, la escritura administrativa y parlamentaria suiza alemana del siglo XIX, con un checkpoint afinado sobre corpus reales de archivo.

El modelo se distribuye como pesos de kraken (ficheros de modelo, no safetensors) y se ha entrenado con el repositorio `training-atr-models`. La model card indica explicitamente que los pesos corresponden al mejor checkpoint de validacion de la ejecucion, no a la ultima epoca. Se publica bajo licencia MIT, lo que facilita su reutilizacion en proyectos de digitalizacion.

La relevancia practica es alta para bibliotecas, archivos y proyectos de humanidades digitales que trabajan con fondos manuscritos en aleman decimononico: el modelo ofrece un CER de referencia del 11,18 % sobre un conjunto de test externo de actas del Consejo Federal suizo (1848-1903), con un WER del 39,62 %, y un CER de validacion interna del 3,12 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional-recurrente de kraken (spec de capas convolucionales y recurrentes; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada por lineas de imagen; no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos kraken; no se documentan cuantizaciones) |
| Idiomas soportados | aleman (corpus historicos del siglo XIX); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | pesos de kraken (libreria `kraken`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tipica de kraken para HTR: una pila de capas convolucionales para extraer caracteristicas de la imagen de la linea de texto, seguidas de capas recurrentes y una capa de salida CTC para producir la secuencia de caracteres. La model card incluye un fragmento de la especificacion de capas (`[256,64,0,1 Cr4,2,8,4,2 Cr4,2,32,1, ...]`) que confirma el uso de bloques convolucionales con pooling y dimensiones de 256 y 64 canales, pero el fragmento esta truncado y no permite reconstruir la arquitectura completa.

El entrenamiento se realizo con el repositorio `training-atr-models` sobre cuatro corpus de dh-unibe: actas del Regierungsrat de Zúrich, el corpus Kurrent-XIX (manuscritos alemanes en escritura Kurrent), actas de los servicios parlamentarios y actas de la Asamblea Federal suiza de 1848. En total se materializaron 15.527 paginas y 405.955 lineas transcritas, con topes de paginas por corpus (8.000, 19.808, 138 y 52 respectivamente) y particiones de validacion por proyecto o por pagina con semilla fija (`partition=0.9`, `seed=42`). No se documentan fases de RLHF ni DPO, algo esperable en un modelo de reconocimiento y no de generacion.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de lineas de documentos historicos alemanes del siglo XIX.
- Transcripcion de escritura Kurrent y de manos administrativas y parlamentarias suizas.
- Salida de texto plano a nivel de caracter mediante decodificacion CTC.
- Procesamiento por lineas: requiere segmentacion previa de la pagina en lineas de texto.
- Integracion con el ecosistema kraken (segmentacion, reconocimiento y exportacion de ALTO/XML).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- No dispone de capacidades multimodales mas alla de la imagen a texto; sin audio ni vision general.
- Capacidad multilingue limitada al aleman historico; no se declaran otros idiomas.

## Casos de uso

- Digitalizacion de actas parlamentarias suizas del siglo XIX: el modelo transcribe lineas de los protocolos de la Asamblea Federal y del Consejo Federal, fondos para los que fue entrenado, reduciendo la revision manual a la correccion de errores sobre el 11 % de caracteres estimado.
- Proyectos de humanidades digitales con escritura Kurrent: archivos y bibliotecas que conservan manuscritos alemanes en Kurrent pueden usar el modelo como base para transcripcion asistida, dado que el corpus Kurrent-XIX forma parte del entrenamiento.
- Creacion de corpus de entrenamiento para modelos mayores: las transcripciones generadas pueden servir como datos debilmente etiquetados para afinar otros modelos HTR o para alimentar pipelines de busqueda full-text.
- Indexacion y busqueda en archivos historicos: al convertir imagenes en texto, el modelo permite construir indices buscables sobre fondos que hasta ahora solo eran consultables por imagen.
- Investigacion historica cuantitativa: la transcripcion de series documentales completas (por ejemplo, actas del Regierungsrat) habilita analisis de frecuencias, entidades y evolucion del lenguaje administrativo.
- Preservacion y difusion: generacion de transcripciones para exposiciones digitales y ediciones criticas de documentos del siglo XIX, con la licencia MIT como ventaja para su publicacion.
- Correccion y control de calidad: el modelo puede usarse como primer paso de un flujo con revision humana, dado su CER de validacion del 3,12 % en dominios cercanos al entrenamiento.

## Benchmarks y rendimiento

Los resultados proceden del model-index de la model card y estan declarados por el autor (no verificados de forma independiente):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (benchmark) | 11,18 % | Actas del Consejo Federal 1848-1903, 2.751 lineas (held-out) |
| WER (benchmark) | 39,62 % | Actas del Consejo Federal 1848-1903, 2.751 lineas (held-out) |
| Caracteres evaluados (benchmark) | 116.143 | Actas del Consejo Federal 1848-1903 |
| CER (validacion interna) | 3,12 % | Split propio de la ejecucion |
| WER (validacion interna) | 13,72 % | Split propio de la ejecucion |
| Caracteres evaluados (validacion) | 1.813.372 | Split propio de la ejecucion |
| Errores de caracter (validacion) | 56.519 | Split propio de la ejecucion |

No se han publicado en la informacion disponible resultados comparativos con otros modelos HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo convolucional-recurrente de HTR, el consumo es muy inferior al de un modelo de lenguaje de gran tamano, pero no se documenta cifra concreta.
- GPU recomendadas: no disponible; kraken funciona en CPU y en GPU, pero la model card no especifica requisitos.
- Compatibilidad con GPU de consumo: probable en tarjetas consumer por el tipo de arquitectura, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: libreria `kraken` (CLI y API Python); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos HTR (por ejemplo, otros modelos kraken o modelos de Transkribus), ni datos de parametros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- El modelo esta especializado en aleman historico del siglo XIX; su rendimiento en otras lenguas, epocas o escrituras no esta documentado y probablemente sea deficiente.
- El WER del 39,62 % en el benchmark externo es alto: la transcripcion requiere revision humana, especialmente en palabras largas o nombres propios.
- La diferencia entre el CER de validacion (3,12 %) y el de benchmark (11,18 %) sugiere sobreajuste a los dominios de entrenamiento y una degradacion notable en documentos no vistos.
- Riesgo de errores sistematicos en caracteres tipicos de Kurrent y en abreviaturas administrativas; no se documentan analisis de sesgo.
- Requiere segmentacion previa de lineas; errores de segmentacion degradan la transcripcion.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la calidad en dominios distintos al entrenamiento.
- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- No es un modelo generativo: no debe emplearse para tareas de lenguaje, razonamiento o dialogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dh-unibe/kraken-german-xix-v1
- Repositorio de entrenamiento: https://github.com/thodel/training-atr-models
- Dataset Regierungsratsprotokolle: https://huggingface.co/datasets/dh-unibe/image-text_zh-regierungsratsprotokolle
- Dataset Kurrent-XIX: https://huggingface.co/datasets/dh-unibe/image-text_kurrent-xix
- Dataset Parlamentsdienste-Protokolle: https://huggingface.co/datasets/dh-unibe/image-text_parlamentsdienste-protokolle
- Dataset NR-SR Vereinigte Bundesversammlung XIX: https://huggingface.co/datasets/dh-unibe/image-text_nr-sr-vereinigte-bundesversammlung-xix
- Conjunto de test (actas del Consejo Federal): https://huggingface.co/datasets/dh-unibe/image-text_federal-minutes-testset
- DOI del corpus de actas del Consejo Federal: https://doi.org/10.5281/zenodo.4746342
