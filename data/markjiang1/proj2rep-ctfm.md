# markjiang1/Proj2Rep-CTFM

## Resumen

Proj2Rep-CTFM es un modelo de extracción de características para imagen médica desarrollado por el autor markjiang1 (identificado en Hugging Face como `markjiang1`). Su función no es generar texto ni imágenes, sino predecir embeddings de un modelo fundacional de tomografía computarizada (CT-FM) directamente a partir de las mediciones del detector del escáner, es decir, de las proyecciones CT sin necesidad de reconstruir previamente la imagen volumétrica. El modelo transforma las proyecciones en representaciones de 512 dimensiones mediante un denoiser de mediciones, una retroproyección analítica y un encoder aprendido.

El modelo resuelve un problema concreto de la investigación en imagen médica: obtener las representaciones latentes de un CT-FM de referencia sin tener que ejecutar el pipeline completo de reconstrucción y codificación sobre la imagen. Esto resulta relevante para flujos de trabajo que operan en el dominio de las proyecciones (por ejemplo, reconstrucción de dosis reducida o adaptación entre fabricantes) y que necesitan disponer de características de alto nivel sin reconstruir el volumen completo.

El repositorio ocupa 2,2 GB y se distribuye como pesos de PyTorch. Incluye tres variantes (Universal, Adaptive y Refined) más denoisers específicos por fabricante. El modelo está orientado a investigación en TC de tórax y abdomen, con resultados publicados en validación cruzada a nivel de paciente y en un conjunto de adaptación de 117 pacientes. No se trata de un modelo de lenguaje: la ficha describe sus especificaciones técnicas como extractor de características de imagen médica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de extraccion de caracteristicas: denoiser de mediciones, retroproyeccion analitica y encoder aprendido sobre CT-FM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre proyecciones y geometria del escaner) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | pesos de PyTorch (libreria `pytorch`); no se especifican safetensors ni GGUF |
| Dimension del embedding | 512 dimensiones (slab embeddings) mas caracteristicas regionales |
| Tamano del repositorio | 2,2 GB |
| Pipeline declarado | feature-extraction |
| Dominio | TC de torax y abdomen (chest / abdomen) |

## Arquitectura y entrenamiento

Proj2Rep no es un transformer ni un modelo de lenguaje, sino un pipeline de extraccion de representaciones compuesto por tres etapas: un denoiser aprendido que opera sobre las mediciones del detector (proyecciones), una retroproyeccion analitica que convierte esas mediciones en un volumen, y un encoder aprendido que produce embeddings alineados con las representaciones de un CT-FM de referencia. La salida son embeddings de slab de 512 dimensiones y caracteristicas regionales. El denoiser forma parte de la inferencia, de modo que el usuario no necesita aplicarlo por separado.

El entrenamiento se realizo sobre 197 escaneos de desarrollo (99 de torax y 98 de abdomen) en dosis rutinaria y vistas completas. La model card describe una validacion cruzada de cinco folds a nivel de paciente para la receta del measurement-encoder, y una evaluacion de adaptacion por fabricante con 117 pacientes (3.432 slabs). Existen tres variantes: Universal (encoder y denoiser entrenados sobre los 197 escaneos), Adaptive (encoders base GE/Siemens con readouts de torax y abdomen, con soporte para vistas completas o reducidas a 1/2, 1/4 y 1/8) y Refined (encoders GE/Siemens refinados con datos de soporte de vista completa, solo para inferencia de vista completa). Los denoisers por fabricante se encuentran en el directorio `preprocessing/`.

## Capacidades

- Extraccion de embeddings de slab de 512 dimensiones a partir de mediciones del detector CT, sin reconstruir previamente la imagen.
- Prediccion de representaciones de un CT-FM de referencia para investigacion en representacion de imagen medica.
- Denoising de mediciones integrado en el pipeline de inferencia (operacion sobre proyecciones antes de la retroproyeccion).
- Soporte de dos regiones anatomicas: torax y abdomen.
- Soporte de dos fabricantes de escaner: GE y Siemens.
- Inferencia con vistas completas o reducidas (1/2, 1/4, 1/8) en la variante Adaptive.
- Salida de caracteristicas regionales ademas de los embeddings de slab.
- Interfaz de linea de comandos (`infer.py` y `python -m proj2rep encode`) y API publica documentada en `USAGE.md`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni capacidades de agente.

## Casos de uso

- Investigacion en representaciones de TC: obtener embeddings de un CT-FM de referencia a partir de proyecciones para estudiar la relacion entre el dominio de mediciones y el espacio latente de la imagen reconstruida, sin ejecutar el pipeline completo de reconstruccion y codificacion.
- Reconstruccion de dosis reducida: el denoiser de mediciones permite caracterizar el efecto de la dosis rutinaria sobre las representaciones resultantes, comparando las proyecciones originales con las denoised en el mismo punto anatomico y ventana de visualizacion.
- Adaptacion entre fabricantes: las variantes Adaptive y Refined permiten generar embeddings consistentes para escaneres GE y Siemens, util en estudios multicentricos con equipos heterogeneos.
- Extraccion de caracteristicas para pipelines de analisis posteriores: los embeddings de 512 dimensiones pueden alimentar modelos de clasificacion, segmentacion o recuperacion sobre estudios de torax y abdomen.
- Procesamiento con vistas reducidas: la variante Adaptive con view-stride 2, 4 u 8 permite trabajar con submuestreo de vistas cuando el coste computacional o la disponibilidad de datos lo requieren.
- Reproducibilidad de experimentos: la CLI documentada (`infer.py scan` y `python -m proj2rep encode`) permite ejecutar lotes de casos siguiendo las convenciones de proyeccion y geometria, facilitando la replicacion de resultados.
- Analisis de sensibilidad al fabricante y a la region anatomica: la separacion en estratos GE/Siemens y torax/abdomen permite estudiar como varian las representaciones segun el equipo y la anatomia.

## Benchmarks y rendimiento

La model card reporta resultados de correlacion de Pearson (r) y R² entre las caracteristicas predichas y las del CT-FM de referencia, en dosis rutinaria y vistas completas.

Validacion cruzada de cinco folds (197 pacientes, modelos de fold held-out de la receta Universal):

| Grupo | Pacientes | r de medicion (IC 95%) | r de imagen entrenada | R² de medicion |
|---|---:|---|---:|---:|
| Torax | 99 | 0,970 (0,967-0,972) | 0,968 | 0,940 |
| Abdomen | 98 | 0,959 (0,955-0,962) | 0,957 | 0,919 |
| Abdomen GE | 49 | 0,944 (0,938-0,950) | 0,941 | 0,890 |
| Abdomen Siemens | 49 | 0,956 (0,951-0,961) | 0,954 | 0,913 |

Evaluacion de adaptacion (117 pacientes, 3.432 slabs, dosis rutinaria y vistas completas):

| Grupo | Pacientes | r Adaptive (IC 95%) | r Refined (IC 95%) | R² Refined |
|---|---:|---|---:|---:|
| GE torax | 29 | 0,952 (0,946-0,957) | 0,955 (0,949-0,961) | 0,906 |
| GE abdomen | 29 | 0,913 (0,893-0,934) | 0,923 (0,912-0,934) | 0,846 |
| Siemens torax | 30 | 0,938 (0,926-0,950) | 0,958 (0,953-0,964) | 0,913 |
| Siemens abdomen | 29 | 0,931 (0,921-0,938) | 0,942 (0,933-0,948) | 0,881 |

Resultado global: Adaptive r = 0,933 (0,927-0,940); Refined r = 0,945 (0,941-0,948). El refinamiento mejora el R² sobre el parent sin refinar en 0,013 (IC 95% 0,012-0,015). No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas de correlacion con el CT-FM de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio pesa 2,2 GB, lo que da una referencia del orden de magnitud de los pesos, pero no se detalla la VRAM necesaria.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la model card.
- Compatibilidad con GPU de consumo: no disponible. No se confirma ni se descarta.
- Opciones de despliegue: PyTorch (libreria declarada) con instalacion de dependencias via `requirements.txt`; interfaz `infer.py` y modulo `proj2rep`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible. No se publican estimaciones de latencia ni de rendimiento por segundo.
- Requisito de datos: el directorio del caso debe seguir las convenciones de proyeccion y geometria documentadas en `USAGE.md`; los ficheros de imagen CT convencionales por si solos no son suficientes como entrada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no menciona alternativas de la misma categoria (prediccion de representaciones de CT-FM a partir de mediciones del detector) ni ofrece comparaciones con otros modelos. No disponible.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo etiqueta explicitamente como `research`; no se declara apto para uso clinico ni para produccion medica.
- Licencia no disponible: no se especifica licencia, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Idiomas: solo se declara ingles; no aplica soporte multilingue.
- Ambito anatomico limitado: entrenado y evaluado en torax y abdomen; no se documenta su comportamiento en otras regiones anatomicas.
- Ambito de fabricantes limitado: las variantes Adaptive y Refined cubren GE y Siemens; no se documenta soporte para otros fabricantes.
- Dependencia de convenciones de entrada: requiere proyecciones y geometria del escaner preparadas segun `USAGE.md`; los ficheros de imagen CT convencionales no bastan, lo que limita su uso directo sobre datos ya reconstruidos.
- Resultados condicionados: las metricas de correlacion se miden frente a un CT-FM de referencia concreto; no indican calidad diagnostica ni rendimiento en tareas clinicas.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las representaciones predichas son aproximaciones (r y R² menores que 1) y pueden desviarse del CT-FM de referencia, especialmente en abdomen GE (R² Refined = 0,846).
- Vistas reducidas: la variante Refined solo admite inferencia de vista completa; para vistas reducidas debe usarse Adaptive.
- Draws de soporte: los draws 0 y 1 son selecciones alternativas de pacientes de soporte, no cohortes de evaluacion independientes; no deben interpretarse como validacion cruzada.
- Sesgos conocidos: no se documentan sesgos demograficos, de equipo ni de adquisicion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/markjiang1/Proj2Rep-CTFM
- Paper citado: *Proj2Rep: Predicting image foundation-model representations from CT detector measurements* (no se proporciona URL en la informacion disponible)
- Documentacion de preparacion de entrada y API publica: `USAGE.md` (dentro del repositorio)
- Resultados de validacion cruzada: `results/cv.csv` (dentro del repositorio)
- Resultados globales de adaptacion: `results/overall.csv` (dentro del repositorio)
- Resultados por fabricante y region: `results/adaptation.csv` (dentro del repositorio)
- Figuras: `figures/routine_results.pdf`, `figures/routine_demo.pdf`, `figures/workflow.pdf` (dentro del repositorio)
