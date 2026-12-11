# gary8564/MedSliM-kneeMRI

## Resumen

MedSliM-kneeMRI es el checkpoint del codificador de momento (momentum encoder) del modelo MedSliM, un sistema de aprendizaje de representaciones a nivel de volumen para imagen médica desarrollado por Chia-Hao Chang, Patrick Wienholt, Daniel Truhn y Dennis Eschweiler (preprint de 2026). El modelo no procesa imágenes directamente: parte de embeddings de cortes (slices) ya calculados por modelos fundacionales 2D de imagen médica congelados, los proyecta a un espacio compartido y los agrega en una representación de volumen completa.

La arquitectura combina un enrutador suave (soft router) que pondera subconjuntos de modelos fundacionales, un bloque Mamba-2 para modelar la secuencia ordenada de cortes y un pooling de atención multi-cabeza con compuertas. El preentrenamiento es autosupervisado con MoCo-v3 en espacio de características, usando vistas positivas con los mismos cortes pero distintos subconjuntos de modelos fundacionales.

Es relevante porque permite reutilizar modelos fundacionales 2D heterogéneos (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MRI-CORE, MedImageInsight, Curia) para tareas volumétricas de rodilla sin reentrenar los codificadores base, y porque las ponderaciones de atención aprendidas pueden aplicarse a modelos fundacionales no vistos durante el preentrenamiento. El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: proyección de features, soft router, secuencia modelada con Mamba-2 y pooling de atención multi-cabeza con compuertas (gated MHA pooling) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia de hasta 32 cortes muestreados de la porción central de la serie |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante, `medslim-knee-mri.pth.tar`) |
| Idiomas soportados | no disponible (modelo de imagen médica, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth.tar`) más `config.yaml` asociado; features de entrada en `.safetensors` |
| Pipeline | feature-extraction |
| Dimensiones de features de entrada | 512 (BiomedCLIP), 768 (RAD-DINO, MRI-CORE, Curia), 1024 (MedImageInsight), 1152 (MedSigLIP), 1376 (Ark) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

MedSliM opera en dos etapas. Primero, un modelo fundacional 2D congelado calcula embeddings por corte, almacenados en caché como un tensor `feats` de forma `[num_slices, feature_dim]` en un fichero `.safetensors`. Después, MedSliM proyecta esas características heterogéneas a un espacio compartido, las combina de forma adaptativa mediante un soft router que selecciona subconjuntos de modelos fundacionales, modela la secuencia ordenada de cortes con Mamba-2 y agrega la secuencia con pooling de atención multi-cabeza con compuertas para producir el embedding de volumen.

El preentrenamiento usa MoCo-v3 en espacio de características: cada par contrastivo emplea dos subconjuntos disjuntos de tres modelos fundacionales y muestrea hasta 32 cortes de la porción central de una serie larga. El checkpoint se preentrenó sobre MRNet, fastMRI, KMAR-50K, OAI y RSNA-Knee. La innovación principal es que las ponderaciones de atención de cortes aprendidas permiten agregar características de un modelo fundacional excluido del preentrenamiento, habilitando inferencia con un solo modelo fundacional, con varios o híbrida. La evaluación downstream debe usar el codificador de momento almacenado en el checkpoint.

## Capacidades

- Extracción de representaciones a nivel de volumen a partir de secuencias ordenadas de cortes de resonancia magnética de rodilla.
- Agregación de características de múltiples modelos fundacionales 2D heterogéneos (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MRI-CORE, MedImageInsight, Curia) en un único embedding de volumen.
- Inferencia con un solo modelo fundacional, con varios o híbrida, reutilizando las mismas ponderaciones de atención.
- Generalización a modelos fundacionales no vistos durante el preentrenamiento mediante las ponderaciones de atención aprendidas.
- Procesamiento de series largas mediante muestreo de hasta 32 cortes de la porción central.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es exclusivamente un extractor de características de imagen médica.

## Casos de uso

- Investigación en clasificación de patología de rodilla: el embedding de volumen puede alimentar clasificadores ligeros para tareas como desgarro de menisco o lesión de ligamento cruzado, reutilizando los conjuntos MRNet y RSNA-Knee sobre los que se preentrenó.
- Recuperación de estudios similares (retrieval): los embeddings de volumen permiten indexar cohortes de resonancias de rodilla y buscar casos anatómicamente o patológicamente parecidos.
- Aprendizaje con pocas etiquetas: al ser un extractor autosupervisado, sirve como base congelada para fine-tuning con cohorts pequeñas, reduciendo la necesidad de anotaciones radiológicas.
- Evaluación comparativa de modelos fundacionales 2D: el soft router y las ponderaciones de atención permiten cuantificar qué modelo fundacional aporta más información para una tarea volumétrica concreta.
- Integración de modelos fundacionales nuevos: un modelo externo configurado puede agregarse mediante las ponderaciones de atención sin reentrenar MedSliM, útil para adoptar codificadores recién publicados.
- Investigación en representaciones volumétricas multimodales: al aceptar features de distinta dimensionalidad (512 a 1376), facilita experimentos que combinan varios codificadores médicos en un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 0,6 GB y el modelo opera sobre tensores de features de hasta 32 cortes, por lo que la huella de pesos es reducida frente a modelos de imagen completos.
- GPU recomendadas: no disponible. El repositorio requiere CUDA y la instalación de `mamba-ssm`, lo que condiciona las GPU compatibles.
- Cabe en GPU de consumo: probablemente sí por tamaño de pesos, pero no confirmado en la información disponible; la dependencia de `mamba-ssm` y CUDA debe verificarse.
- Opciones de despliegue: el código oficial en GitHub (instalación con `uv`, Python 3.12 y `mamba-ssm`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Requisito adicional: la caché de features por corte debe precalcularse con los modelos fundacionales 2D, lo que añade coste de cómputo externo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Contexto/secuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedSliM-kneeMRI | Agregador de features de volumen con Mamba-2 y atención | Features de slices de modelos fundacionales 2D | Hasta 32 cortes | Apache 2.0 | Hugging Face y GitHub |
| MRI-CORE | Modelo fundacional 2D de MRI | Imágenes de corte | no aplica | no disponible | Usado como codificador base en MedSliM |
| RAD-DINO | Modelo fundacional 2D de radiología | Imágenes 2D | no aplica | no disponible | Usado como codificador base en MedSliM |
| MedSigLIP | Modelo fundacional médico visión-lenguaje | Imágenes 2D | no aplica | no disponible | Usado como codificador base en MedSliM |

No se dispone de datos de rendimiento comparativo entre MedSliM y alternativas de agregación volumétrica en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está liberado únicamente para investigación en resonancia magnética de rodilla; su comportamiento depende de la cohorte, la adquisición y el codificador de cortes congelado empleado.
- No procesa imágenes directamente: requiere precalcular la caché de features con modelos fundacionales 2D, lo que introduce dependencias externas y posibles sesgos heredados de esos codificadores.
- Cuando se usan varios modelos fundacionales, sus embeddings deben describir los mismos cortes en el mismo orden anatómico; un desalineamiento invalida la agregación.
- El muestreo se limita a hasta 32 cortes de la porción central de la serie, por lo que información de los extremos de series largas puede quedar fuera.
- Los términos de uso de los datasets (MRNet, fastMRI, KMAR-50K, OAI, RSNA-Knee) y de cada modelo fundacional prevalecen sobre la licencia Apache 2.0 del checkpoint.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de representaciones poco fiables fuera de la distribución de entrenamiento (otras articulaciones, otras modalidades, otros protocolos).
- No se documentan sesgos demográficos ni de adquisición específicos; deben evaluarse por cohorte antes de cualquier uso clínico.
- No apto para uso clínico diagnóstico sin validación externa y sin cumplimiento regulatorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gary8564/MedSliM-kneeMRI
- Repositorio de código: https://github.com/gary8564/MedSliM
- Documentación de modelos y preprocesamiento: `docs/models.md` en el repositorio de código
- Documentación de datos: `docs/data.md` en el repositorio de código
- Cita del preprint: Chang, Chia-Hao; Wienholt, Patrick; Truhn, Daniel; Eschweiler, Dennis. "MedSliM: Adaptive Routing of Heterogeneous 2D Foundation Model Features for Volumetric Representation Learning in Medicine", 2026 (preprint).
