# NairaHealth/TotalSegmentator-mirror

## Resumen

TotalSegmentator-mirror es un espejo de los pesos publicados por los autores del proyecto TotalSegmentator, desarrollado originalmente por Wasserthal y colaboradores (Universidad de Basilea) y publicado en Radiology: Artificial Intelligence en 2023. Este repositorio, mantenido por NairaHealth, no introduce modificaciones ni entrenamiento adicional: replica los ficheros originales de la version 3.0.0, cada uno nombrado por su hash SHA-256, para garantizar su disponibilidad cuando los enlaces de origen dejen de funcionar.

El modelo resuelve la segmentacion automatica de 104 estructuras anatomicas en imagenes de tomografia computarizada (TC), cubriendo organos, vertebras, corazon, musculos y costillas. Se distribuye como un conjunto de siete archivos comprimidos que corresponden a distintas tareas de segmentacion y a dos resoluciones espaciales (3 mm y 6 mm), con un peso total de aproximadamente 2,1 GB en el repositorio.

Su relevancia actual reside en la reproducibilidad y la cadena de suministro: al almacenar los ficheros con su hash verificable y bajo licencia Apache-2.0, permite a proyectos de investigacion instalar el modelo de forma trazable. Es una herramienta de imagen medica, no un modelo de lenguaje: no tiene ventana de contexto, idiomas ni capacidad generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de segmentacion 3D para TC; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | Apache-2.0 |
| Formato de pesos | archivos ZIP con pesos por tarea (nombrados por SHA-256); formato interno no detallado en la informacion proporcionada |

Adicionalmente, el repositorio contiene siete ficheros con los siguientes tamanos:

| Fichero (hash SHA-256) | Contenido | Bytes |
|---|---|---|
| `ed3990bd...f89b84a` | Dataset831, organos (1830 sujetos) | 434.915.575 |
| `0bc10da4...1528063` | Dataset832, vertebras (1559 sujetos) | 334.822.528 |
| `27721bc6...9b0e422` | Dataset833, cardiaco (1830 sujetos) | 334.155.206 |
| `4d07332e...b9c96ed` | Dataset834, musculos (1830 sujetos) | 334.231.870 |
| `ddcdaac3...57102ea` | Dataset835, costillas (1559 sujetos) | 334.519.368 |
| `45574e45...2f6477` | Dataset836, total 3 mm (1559 sujetos) | 242.248.414 |
| `45381db2...426ad01f` | Dataset837, total 6 mm (1559 sujetos) | 132.026.264 |

## Arquitectura y entrenamiento

La model card del espejo no describe la arquitectura ni el proceso de entrenamiento; se limita a indicar que los ficheros son los publicados por los autores sin cambios, con referencia al articulo de Wasserthal et al. (Radiology: Artificial Intelligence, 2023) y al repositorio GitHub del proyecto. No se proporcionan datos sobre numero de tokens, composicion del dataset, tecnicas de aumento de datos ni uso de RLHF o DPO, que en cualquier caso no aplican a un modelo de segmentacion de imagen medica.

Lo que si se deduce de la informacion disponible es que el modelo se divide en cinco tareas especializadas (organos, vertebras, cardiaco, musculos y costillas) y dos modelos "total" a resolucion de 3 mm y 6 mm, entrenados sobre cohortes de 1559 a 1830 sujetos. Los numeros de dataset (831 a 837) son compatibles con el particionado habitual de nnU-Net, aunque esta afirmacion es una inferencia y no aparece explicitada en la informacion proporcionada. La innovacion principal documentada en la publicacion citada es la segmentacion robusta de 104 estructuras anatomicas en TC, pero los detalles tecnicos no estan recogidos en la model card del espejo.

## Capacidades

- Segmentacion automatica de 104 estructuras anatomicas en imagenes de TC.
- Submodelos especializados por region: organos, vertebras, corazon, musculos y costillas.
- Dos variantes de resolucion espacial: 3 mm y 6 mm.
- Generacion de mascaras de segmentacion etiquetadas por estructura.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision general fuera del dominio de imagen medica.
- No dispone de tool calling, function calling, soporte de agentes ni modo de razonamiento.
- No tiene capacidades multilingues.
- Uso declarado para investigacion; no es un dispositivo medico.

## Casos de uso

- Segmentacion de organos en estudios de TC abdominal: cargar el fichero del Dataset831 y ejecutar inferencia sobre volumenes DICOM para obtener mascaras de organos etiquetadas, util como paso previo a analisis volumetrico.
- Analisis de densitometria muscular y sarcopenia en investigacion: usar el Dataset834 (musculos) para calcular volumenes musculares por paciente en cohortes de 1830 sujetos o nuevas.
- Estudio de fracturas y morfologia vertebral: el Dataset832 (vertebras, 1559 sujetos) permite segmentar cuerpos vertebrales para medir alturas y detectar deformidades.
- Evaluacion cardiaca en TC: el Dataset833 segmenta estructuras cardiacas, util en estudios de calcio coronario o planificacion de intervenciones en investigacion.
- Segmentacion rapida de baja resolucion: las variantes total_6mm y total_3mm ofrecen un compromiso entre coste computacional y detalle para analisis exploratorios o generacion de contornos preliminares.
- Reproducibilidad de pipelines cientificos: al almacenar los ficheros con hash SHA-256 y licencia Apache-2.0, el espejo permite verificar integridad en entornos aislados o sin acceso a GitHub Releases.
- Docencia y benchmarking en imagen medica: usar el modelo como referencia para comparar otros segmentadores en publicaciones y cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas (Dice, Sorensen, etc.) y se remite unicamente al articulo de Wasserthal et al. (2023) para resultados detallados que no estan reproducidos aqui.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Dado el tamano de cada submodelo (entre ~132 MB y ~435 MB comprimidos), la inferencia cabria en GPUs de consumo, pero esta afirmacion es una estimacion basada en el tamanos los ficheros y no un dato confirmado.
- GPU recomendadas: no disponibles.
- Cabe en consumer GPU: no confirmado; previsiblemente si para los submodelos mas pequenos, condicionado al entorno de ejecucion del proyecto.
- Opciones de despliegue: no se detallan en la model card; el proyecto de origen (github.com/wasserth/TotalSegmentator) es la via recomendada, segun la propia model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales.

| Modelo | Enfoque | Estructuras | Licencia | Disponibilidad |
|---|---|---|---|---|
| TotalSegmentator v3 (via este espejo) | Segmentacion 3D en TC, submodelos por tarea | 104 | Apache-2.0 | Espejo en Hugging Face y releases de GitHub |
| Otros segmentadores de imagen medica | no disponible | no disponible | no disponible | no disponible |
| Modelos de lenguaje generales | Generacion de texto | no aplica | variable | amplia, pero no resuelven segmentacion 3D |

No se han podido comparar modelos de la misma categoria con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Solo para investigacion: la model card indica explicitamente que los modelos no son dispositivos medicos y no deben usarse en practica clinica sin las validaciones regulatorias pertinentes.
- Es un espejo, no el modelo original: los autores del trabajo son Wasserthal et al., y cualquier error o limitacion del modelo debe atribuirse a los autores originales, no a NairaHealth.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la ficha, lo que no permite inferir validacion comunitaria por parte de terceros.
- Sin informacion sobre sesgos: no hay datos en la informacion proporcionada sobre sesgos demograficos o tecnicos derivados de las cohortes de entrenamiento.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si existe riesgo de segmentaciones incorrectas o etiquetado erroneo en casos fuera de distribucion (patologias raras, artefactos de TC, distintas adquisiciones).
- Sin soporte de cuantizacion documentado ni formatos GGUF/ONNX indicados en la model card.
- Dependencia de la disponibilidad de los enlaces originales de GitHub Releases: el espejo cubre esa contingencia, pero su integridad depende de que los hashes se verifiquen manualmente.
- Licencia Apache-2.0 permite uso comercial siempre que se cumplan las obligaciones de atribucion y aviso, pero eso no autoriza su uso como dispositivo medico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NairaHealth/TotalSegmentator-mirror
- Proyecto original en GitHub: https://github.com/wasserth/TotalSegmentator
- Articulo original (DOI): https://doi.org/10.1148/ryai.230024
- Repositorio Naira (proyecto que consume estos pesos): https://github.com/amlarraz/Naira
- Releases con los ficheros originales v3.0.0: https://github.com/wasserth/TotalSegmentator/releases/tag/v3.0.0-weights
