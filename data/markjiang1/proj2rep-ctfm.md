# markjiang1/Proj2Rep-CTFM

## Resumen

Proj2Rep-CTFM es un modelo de extraccion de caracteristicas para tomografia computarizada (TC) desarrollado por el autor markjiang1. Su proposito es predecir las representaciones internas de un modelo fundacional de imagen medica (CT-FM) directamente a partir de las mediciones del detector de TC, sin necesidad de reconstruir la imagen completa. Para ello combina un denoiser de mediciones, una retroproyeccion analitica y un encoder aprendido, produciendo embeddings de slab de 512 dimensiones y caracteristicas regionales orientadas a la investigacion de representaciones en TC de torax y abdomen.

El modelo se distribuye en tres variantes (Universal, Adaptive y Refined) con distintos regimenes de entrenamiento y casos de uso previstos. La variante Universal se entrena con las 197 exploraciones de desarrollo; Adaptive emplea encoders base de GE y Siemens con readouts especificos para torax y abdomen; Refined refina esos encoders con datos de soporte de vistas completas. El repositorio ocupa 2,2 GB y se distribuye como pesos de PyTorch.

La relevancia del trabajo reside en su enfoque: en lugar de reconstruir la imagen para luego extraer caracteristicas, predice directamente las representaciones del modelo fundacional desde el dominio de proyeccion, lo que puede reducir el coste computacional y preservar informacion que se pierde en la reconstruccion. Los resultados publicados en la model card muestran correlaciones de Pearson de hasta 0,970 en dosis rutinaria y 0,967 en dosis simulada al 2,5% para torax en validacion cruzada de cinco folds.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de denoiser de mediciones, retroproyeccion analitica y encoder aprendido (no se detalla la arquitectura interna del encoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (no aplica a un modelo de vision medica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen medica, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | pesos de PyTorch (libreria pytorch); no se especifica safetensors ni GGUF |
| Dimension del embedding | 512 dimensiones (slab embeddings) |
| Tamano del repositorio | 2,2 GB |
| Pipeline | feature-extraction |
| Modalidad | TC de torax y abdomen (imagen medica) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card consta de tres componentes: un denoiser de mediciones que filtra las mediciones del detector, una retroproyeccion analitica que transforma esas mediciones en el dominio de imagen, y un encoder aprendido que produce los embeddings de 512 dimensiones. El modelo predice las representaciones de un modelo fundacional de imagen medica (CT-FM) en lugar de generar imagenes diagnosticas; sus salidas son exclusivamente embeddings y caracteristicas regionales.

El entrenamiento se realizo sobre 197 exploraciones de desarrollo (99 de torax, 98 de abdomen) con validacion cruzada de cinco folds. Existen tres variantes: Universal, entrenada con las 197 exploraciones; Adaptive, que emplea encoders base de GE y Siemens con readouts de torax y abdomen, dos sorteos de soporte y regimenes de vistas completas o reducidas (1/2, 1/4, 1/8); y Refined, que refina los encoders de GE y Siemens con datos de soporte de vistas completas y solo admite inferencia de vistas completas. Los denoisers especificos por fabricante se encuentran en el directorio `preprocessing/`. La evaluacion de adaptacion se realizo con 117 pacientes y 3.432 slabs, con una media ponderada de cuatro estratos fabricante/region corporal.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO, lo cual es esperable en un modelo de vision medica orientado a extraccion de caracteristicas.

## Capacidades

- Extraccion de embeddings de slab de 512 dimensiones a partir de mediciones de TC, sin reconstruccion de imagen completa.
- Prediccion de representaciones de un modelo fundacional de imagen medica (CT-FM) para investigacion de representaciones.
- Extraccion de caracteristicas regionales para TC de torax y abdomen.
- Funcionamiento bajo condiciones de dosis reducida (hasta 2,5% de dosis simulada) y vistas angulares reducidas (hasta 1/8 de vistas).
- Variante Adaptive con soporte para multiples regimenes de vistas y readouts por region corporal.
- Variante Refined para inferencia de vistas completas con mayor correlacion en dosis rutinaria.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, multilingue, vision general, audio ni modo de razonamiento.

## Casos de uso

- Investigacion en representaciones de imagen medica: el modelo permite obtener embeddings de TC comparables a los de un modelo fundacional sin reconstruir la imagen, lo que facilita estudios sobre que informacion codifican las representaciones en el dominio de proyeccion.
- Analisis de TC con dosis reducida: con correlaciones de Pearson de 0,967 (torax) y 0,955 (abdomen) a dosis simulada del 2,5%, el modelo es adecuado para pipelines de investigacion que trabajen con adquisiciones de baja dosis y necesiten representaciones estables.
- Estudio de adquisicion con vistas angulares reducidas: la variante Adaptive mantiene r = 0,907 en 1/8 de vistas (R² = 0,813) en la evaluacion de adaptacion, lo que la hace util para investigar reconstrucciones sparse-view.
- Extraccion de caracteristicas para modelos posteriores: los embeddings de 512 dimensiones pueden alimentar clasificadores, modelos de segmentacion o analisis de similitud entre exploraciones en entornos de investigacion.
- Adaptacion a fabricantes especificos: las variantes Adaptive y Refined permiten trabajar con datos de GE y Siemens con readouts ajustados por fabricante y region corporal.
- Validacion de pipelines de procesamiento: el CLI (`infer.py scan`, `python -m proj2rep encode`) permite reproducir los flujos de extraccion sobre directorios de casos con convenciones de proyeccion definidas, util para verificar preprocesamiento antes de estudios a mayor escala.
- Comparacion entre regimenes de dosis y vistas: las tablas de resultados por condicion (dosis rutinaria, 2,5%, 1/8 de vistas) permiten disenar experimentos que aislen el efecto de cada estresor sobre las representaciones.

## Benchmarks y rendimiento

Resultados de validacion cruzada de cinco folds (197 pacientes: 99 torax, 98 abdomen). Correlacion de Pearson por caracteristica agregada segun el protocolo del estudio:

| Region | Condicion | Encoder de medicion r | Comparador de imagen entrenado r | Comparador de imagen congelado r |
|---|---|---:|---:|---:|
| Torax | Dosis rutinaria | 0,970 | 0,968 | 0,878 |
| Torax | Dosis simulada 2,5% | 0,967 | 0,957 | 0,568 |
| Torax | 1/8 de vistas | 0,953 | 0,954 | 0,448 |
| Abdomen | Dosis rutinaria | 0,959 | 0,957 | 0,735 |
| Abdomen | Dosis simulada 2,5% | 0,955 | 0,937 | 0,444 |
| Abdomen | 1/8 de vistas | 0,940 | 0,940 | 0,553 |

Resultados de adaptacion (117 pacientes de evaluacion, 3.432 slabs, media de cuatro estratos fabricante/region corporal):

| Adquisicion | Adaptive r | Refined r | Adaptive R² | Refined R² |
|---|---:|---:|---:|---:|
| Dosis rutinaria | 0,933 | 0,945 | 0,860 | 0,886 |
| Dosis 25% | 0,935 | 0,946 | 0,865 | 0,889 |
| Dosis 10% | 0,934 | 0,944 | 0,864 | 0,883 |
| Dosis 5% | 0,933 | 0,942 | 0,862 | 0,875 |
| Dosis 2,5% | 0,930 | 0,939 | 0,855 | 0,862 |
| 1/2 de vistas | 0,929 | 0,926 | 0,853 | 0,657 |
| 1/4 de vistas | 0,923 | 0,918 | 0,842 | 0,598 |
| 1/8 de vistas | 0,907 | 0,895 | 0,813 | 0,490 |

Nota de la model card: las entradas de Refined en vistas reducidas son pruebas de estres fuera de su modo de inferencia soportado; para vistas reducidas debe usarse Adaptive. Los valores de r y R² responden a preguntas distintas y no deben compararse como si se hubieran medido en la misma cohorte. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de imagen medica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 2,2 GB, lo que da una cota inferior orientativa del espacio en disco de los pesos, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponible. No se documentan modelos de GPU concretos (A100, H100, RTX 4090 u otros).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: se documenta el uso mediante PyTorch con el CLI `infer.py` (subcomandos `scan`) y el modulo `proj2rep` (`python -m proj2rep encode`), con instalacion de dependencias via `requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, lo cual es coherente con un modelo de vision medica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo se compara internamente con dos referencias en la propia model card (comparador de imagen entrenado y comparador de imagen congelado), pero no con otros modelos publicos de extraccion de caracteristicas en TC.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Proj2Rep-CTFM | no disponible | no aplica | r hasta 0,970 (CV, dosis rutinaria torax) | no disponible | Hugging Face |
| Alternativas publicas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las salidas del modelo son embeddings, no imagenes diagnosticas; la model card advierte explicitamente que las imagenes de demostracion ilustran el preprocesamiento y no son salidas diagnosticas generadas.
- Los resultados de validacion cruzada validan la receta de entrenamiento con modelos de fold retenidos y no constituyen un test independiente del checkpoint Universal liberado con todos los datos.
- Los paneles de resultados describen protocolos de evaluacion distintos y sus puntuaciones no deben compararse como si se midieran en la misma cohorte.
- En vistas reducidas, Refined presenta r = 0,895 con R² = 0,490 en 1/8 de vistas: las caracteristicas correlacionadas pueden tener errores sustanciales de escala u offset. Para vistas reducidas debe usarse Adaptive.
- Los sorteos 0 y 1 de Adaptive son selecciones alternativas de soporte, no cohortes de evaluacion independientes.
- El directorio de casos debe seguir las convenciones de proyeccion del modelo; no se detalla la especificacion completa en la informacion disponible.
- No se especifica la licencia, lo que impide confirmar si se permite el uso comercial; debe consultarse con el autor antes de cualquier uso en produccion.
- No se documentan sesgos conocidos, riesgos de alucinacion (no aplica a generacion de texto) ni limitaciones de idioma.
- El modelo esta restringido a TC de torax y abdomen dentro de las convenciones de datos soportadas; no se documenta su validez fuera de ese dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/markjiang1/Proj2Rep-CTFM
- Paper citado en la model card: *Proj2Rep: Predicting image foundation-model representations from CT detector measurements* (no se proporciona URL en la informacion disponible)
- Resultados de validacion cruzada (CV CSV): results/cv.csv (ruta relativa dentro del repositorio)
- Resultados de adaptacion: results/overall.csv y results/adaptation.csv (rutas relativas dentro del repositorio)
- Figuras de resultados: figures/results_overview.png, figures/fig1_concept.png, figures/fig2_dose_views.png, figures/fig8_pearson_reporting.png (rutas relativas dentro del repositorio)
