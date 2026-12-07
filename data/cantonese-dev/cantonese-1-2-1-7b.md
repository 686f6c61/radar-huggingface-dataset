# cantonese-dev/cantonese-1.2-1.7b

## Resumen

cantonese-1.2-1.7b es un modelo de lenguaje publicado por la organizacion cantonese-dev en Hugging Face. Se trata de un modelo de aproximadamente 1.930 millones de parametros (1.928.677.440 segun los pesos en safetensors), distribuido bajo licencia Apache 2.0 y con un tamano de repositorio de 3,9 GB. El nombre y las etiquetas del repositorio indican que esta orientado al idioma cantonés, aunque la model card publicada es extremadamente escueta y no detalla arquitectura, datos de entrenamiento ni capacidades.

La relevancia de este modelo radica en su caracter especializado: frente a la mayoria de modelos multilingues que tratan el cantonés como un idioma secundario o inexistente, este checkpoint se presenta explicitamente como un modelo dedicado a dicha lengua. La version 1.2 indica una iteracion sobre una version anterior, y la unica nota de la model card senala que se ha entrenado con un nuevo conjunto de datos, sin especificar su composicion.

La informacion publica disponible es muy limitada: no se han publicado resultados de benchmarks, no se documentan los idiomas soportados de forma explicita ni los detalles de entrenamiento. Por tanto, esta ficha recoge los datos verificables del repositorio y marca como "no disponible" todo aquello que el autor no ha hecho publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.928.677.440 (aprox. 1,93 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a cantonés segun nombre y etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio. El unico dato estructural verificable es el numero de parametros (1.928.677.440) y el formato de pesos (safetensors). No se especifica si se trata de un transformer denso, un modelo MoE, un modelo hibrido o cualquier otra variante, ni se detalla el mecanismo de atencion o la ventana de contexto.

Respecto al entrenamiento, la model card unicamente indica "trained with new dataset" para la version 1.2, sin aportar el numero de tokens, la composicion del corpus, la presencia de fases de RLHF o DPO, ni el procedimiento de alineacion. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto en cantonés: el nombre y las etiquetas del modelo apuntan a un uso principal como generador de texto en dicha lengua, aunque no se documentan evaluaciones que lo confirmen.
- Capacidades multilingues: no disponibles; no se declara una lista de idiomas soportados mas alla de la orientacion al cantonés.
- Razonamiento, codigo y matematicas: no disponibles; no hay evidencia publicada de estas capacidades.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Procesamiento de texto en cantonés: el modelo puede emplearse para tareas de generacion y transformacion de texto en cantonés, aprovechando su especializacion declarada en ese idioma, si bien la ausencia de evaluaciones publicas obliga a validar la calidad con un conjunto de prueba propio antes de desplegarlo.
- Prototipado de asistentes conversacionales en cantonés: por su tamano contenido (aprox. 1,93 mil millones de parametros) puede ejecutarse en hardware modesto para experimentar con dialogos multi-turno en esta lengua.
- Normalizacion y reescritura de texto: util para tareas de limpieza, reformulacion o resumen de documentos en cantonés en pipelines de preprocesamiento.
- Generacion aumentada por recuperacion (RAG): puede integrarse como generador en un sistema RAG sobre corpus en cantonés, siempre que se valide su fidelidad al contexto recuperado.
- Experimentacion academica sobre lenguas de bajos recursos: sirve como punto de partida para estudiar el comportamiento de modelos pequenos especializados en una lengua regional con escasa representacion en corpus multilingues.
- Clasificacion y etiquetado asistido: con el prompting adecuado puede emplearse para tareas de etiquetado o extraccion de informacion en textos cantoneses, sujeto a validacion manual por la falta de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 3,9 GB solo para los pesos, mas el overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB de VRAM para fp16.
- Cuantizacion: al no publicarse variantes cuantizadas oficiales (no hay GGUF en el repositorio), seria necesario generarlas a partir de los safetensors; en cuantizacion de 8 bits cabria esperar un uso de unos 2 GB de VRAM y en 4 bits alrededor de 1-1,5 GB, aunque estos valores son estimaciones y no datos publicados.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores en fp16; para despliegues de mayor throughput se podrian usar A100 o H100, aunque por su tamano no las requiere.
- Opciones de despliegue: vLLM, TGI o transformers para inferencia en GPU; llama.cpp u Ollama requeririan convertir previamente los pesos a GGUF, ya que el repositorio solo contiene safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion publicada sobre modelos comparables especializados en cantonés con los que contrastar parametros, contexto, rendimiento y licencia en el momento de redactar esta ficha. La comparativa se considera no disponible.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no detalla arquitectura, datos de entrenamiento, contexto ni evaluaciones, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones de fidelidad publicadas, no puede descartarse un comportamiento propenso a inventar contenido, especialmente en un modelo de este tamano.
- Sesgos desconocidos: al no documentarse la composicion del dataset de entrenamiento, no es posible identificar sesgos linguisticos, culturales o sociales.
- Cobertura limitada de idiomas: el modelo se presenta como especializado en cantonés; su rendimiento en otras lenguas, incluido el chino mandarin, no esta documentado.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el rendimiento ni sobre el origen de los datos de entrenamiento.
- Adopcion muy baja: con 60 descargas y 2 likes en el momento de la consulta, no existe una comunidad amplia que haya validado el modelo.
- Ausencia de cuantizaciones oficiales: no se distribuyen pesos GGUF ni variantes optimizadas, lo que anade trabajo de conversion para despliegues en CPU o entornos con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cantonese-dev/cantonese-1.2-1.7b
- DOI asociado: doi:10.57967/hf/11388
- Wikipedia sobre el cantonés: https://en.wikipedia.org/wiki/Cantonese
- Wikipedia sobre la cultura cantonesa: https://en.wikipedia.org/wiki/Cantonese_culture
- Open Cantonese (recursos del idioma): https://opencantonese.org/
- CantoneseClass101 (recursos del idioma): https://www.cantoneseclass101.com/welcome
