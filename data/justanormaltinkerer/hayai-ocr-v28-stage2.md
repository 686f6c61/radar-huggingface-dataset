# JustANormalTinkerer/hayai-ocr-v28-stage2

## Resumen

`hayai-ocr-v28-stage2` es un modelo publicado en Hugging Face por el usuario JustANormalTinkerer, orientado por su nombre a tareas de OCR (reconocimiento optico de caracteres) y en su segunda etapa ("stage2") de una version v28. Se distribuye en formato `safetensors` con codigo personalizado (`custom_code`), lo que implica que su carga requiere confiar en codigo Python del repositorio y no basta con las clases estandar de Transformers.

Los metadatos del Hub indican 165.424.465 parametros (aproximadamente 165 millones) y un tamano de repositorio de 2,6 GB, lo que sugiere pesos en precision alta (posiblemente fp32 o bf16 con varios ficheros). El modelo acumula 69 descargas y 1 like desde su creacion el 24 de diciembre de 2026, con actualizacion el 28 de diciembre de 2026; se trata, por tanto, de un modelo muy reciente y con adopcion todavia minima.

La relevancia actual es limitada pero puede resultar de interes para quienes experimentan con OCR ligero de menos de 200 millones de parametros desplegable en GPU de consumo. No obstante, la ausencia de model card publica, licencia, idiomas y benchmarks en la informacion disponible obliga a tratarlo como un artefacto experimental no verificado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `custom_code`; no se especifica si es transformer, CNN u otra) |
| Parametros totales | 165.424.465 (segun metadatos de pesos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos `safetensors`; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Etiquetas del Hub | safetensors, hayai, custom_code, region:us |
| Tamano del repositorio | 2,6 GB |
| Descargas / likes | 69 / 1 |
| Fecha de creacion | 2026-12-24 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los datos disponibles. Las etiquetas del Hub (`custom_code`) indican que el repositorio incluye codigo propio necesario para instanciar el modelo, pero no se detalla si se trata de un transformer encoder-decoder, un modelo de vision-lenguaje o una arquitectura hibrida. Tampoco consta el mecanismo de atencion, el tipo de tokenizador ni la resolucion de imagen de entrada, aspectos criticos en cualquier sistema de OCR.

Respecto al entrenamiento, se desconoce el numero de tokens o imagenes utilizadas, la composicion del dataset, si hubo ajuste con RLHF o DPO y que justifica la nomenclatura "v28" y "stage2" (probablemente iteraciones y una segunda fase de entrenamiento, pero es una inferencia no confirmada). No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o tecnicas de destilacion.

## Capacidades

- Reconocimiento optico de caracteres: la denominacion `ocr` sugiere extraccion de texto desde imagenes, aunque no se documenta el formato de salida ni el esquema de entrada.
- Generacion de texto a partir de imagen: no confirmada explicitamente en la informacion disponible.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declara ningun idioma.
- Capacidades especiales (modo thinking, vision, audio): el nombre sugiere vision aplicada a OCR, pero no hay confirmacion documental.

## Casos de uso

- Digitalizacion de documentos escaneados en un pipeline local: si el modelo funciona como OCR ligero de 165 millones de parametros, permitiria extraer texto de facturas o formularios en una GPU de consumo sin depender de APIs externas, aunque requiere validar primero su calidad con datos propios.
- Preprocesado para RAG sobre archivos PDF escaneados: el OCR alimentaria un indice vectorial con texto extraido de imagenes, reduciendo coste frente a servicios en la nube si la precision resulta aceptable.
- Lectura de matriculas o etiquetas en proyectos de vision: un modelo pequeno encaja en flujos de inspeccion industrial o prototipos de IoT con GPU embebida, siempre que se confirme su tolerancia a dominios distintos del entrenamiento.
- Extraccion de texto en aplicaciones de accesibilidad: conversion de capturas o fotografias a texto legible en tiempo real en equipos modestos.
- Automatizacion de archivado administrativo: clasificacion y volcado de documentos historicos en lotes, aprovechando el bajo requisito de VRAM estimado para procesar volumen alto en paralelo.
- Investigacion en ocr ligero: servir como linea base reproducible para comparar tecnicas de reconocimiento con menos de 200 millones de parametros y estudiar el efecto de las fases "stage2".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 165 millones de parametros, en fp16/bf16 los pesos ocupan aproximadamente 0,33 GB y en fp32 unos 0,66 GB; anadiendo activaciones y buffers de imagen, cabe holgadamente en 2-4 GB de VRAM para lotes pequenos (estimacion propia, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) seria mas que suficiente; en entorno profesional, A100, H100 o L4 quedarian muy sobredimensionadas salvo para procesamiento masivo por lotes.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia de baja latencia si el modelo es pequeno en operaciones.
- Opciones de despliegue: al ser `custom_code` y no existir conversiones GGUF ni integracion documentada, el despliegue previsible es cargando el repositorio con `trust_remote_code=True` en Transformers; no hay constancia de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hayai-ocr-v28-stage2 | 165,4 M | no disponible | no disponible | Hugging Face, 69 descargas | `custom_code`, sin model card |
| Alternativas OCR open source de ~100-200 M | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No se aportan datos comparativos |
| Alternativas OCR de gran escala (VLM) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No se aportan datos comparativos |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni metricas de calidad, lo que impide evaluar su idoneidad.
- Riesgo de alucinacion y errores de transcripcion: en OCR, la ausencia de evaluacion publicada implica riesgo desconocido de caracteres erroneos, lineas omitidas o texto inventado, especialmente con imagenes de baja calidad.
- Licencia no disponible: no puede asumirse uso comercial; se debe contactar con el autor o localizar el fichero de licencia en el repositorio antes de cualquier despliegue productivo.
- Requiere `trust_remote_code`: la carga ejecuta codigo arbitrario del repositorio, con el consiguiente riesgo de seguridad; conviene auditar el codigo antes de usarlo.
- Idiomas no declarados: no hay garantia de soporte para castellano ni para alfabetos no latinos.
- Adopcion minima (69 descargas, 1 like): no existe evidencia de comunidad, issues resueltos ni mantenimiento continuado.
- Nomenclatura "v28-stage2" sugiere un proyecto en evolucion con posibles cambios incompatibles entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v28-stage2
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
