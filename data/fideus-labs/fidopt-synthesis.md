# fideus-labs/fidopt-synthesis

## Resumen

FidOpt synthesis es un paquete de aplicaciones de síntesis de imagen médica perteneciente al benchmark FidOpt, mantenido por fideus-labs. Reúne en un único repositorio de Hugging Face (13,8 GB) las líneas base de síntesis del benchmark: conversión de resonancia magnética (MR) a tomografía computarizada (CT), conversión de tomografía computarizada de haz cónico (CBCT) a CT, eliminación de ruido y reconstrucción de fluorescencia.

Cada aplicación está reescrita en términos de KonfAI, el framework de fideus-labs: la red se define en `model.py`, los pesos se convierten desde la publicación original de los autores mediante `convert.py` (verificados con SHA-256 y comparados numéricamente con la red original), y cada etapa previa y posterior se implementa como transformada de KonfAI. Las aplicaciones incluidas son `nnsyn_MR_AB`, `nnsyn_MR_TH`, `nnsyn_CBCT_AB`, `nnsyn_CBCT_HN`, `nnsyn_CBCT_TH`, `SynthSR`, `DFCAN_Factin`, `DFCAN_MTs`, `ANTs_Denoise`, `DIPY_NLMeans` y `Gaussian_Blur`.

Su relevancia radica en que empaqueta métodos de síntesis de imagen médica dispersos en una interfaz común de línea de comandos, con soporte de ensembles, copias de test-time, evaluación y ajuste fino, lo que facilita la reproducibilidad y la comparación entre métodos sobre un mismo corpus.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (varía por aplicación: redes nnsyn, DFCAN, SynthSR y métodos clásicos como ANTs, NLMeans y desenfoque gaussiano) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de imagen médica, no lingüístico) |
| Licencia | Per-app (`license: other`, `license_name: per-app`); cada app conserva la licencia de los autores originales; el código propio de fidopt es Apache-2.0 |
| Formato de pesos | ONNX y formato KonfAI; tamaño del repo 13,8 GB |

## Arquitectura y entrenamiento

No se dispone de una arquitectura única: el repositorio agrupa varias aplicaciones, cada una con su red y sus pesos convertidos desde la publicación de los autores originales. Las familias identificadas son nnsyn (conversión MR a CT y CBCT a CT), DFCAN (reconstrucción de fluorescencia en microscopía, F-actin y microtúbulos), SynthSR (síntesis de MRI de 3T a 7T) y métodos no neuronales de referencia (ANTs Denoise, DIPY NLMeans y Gaussian Blur).

No se proporcionan datos sobre número de tokens, composición de datasets de entrenamiento ni técnicas de ajuste como RLHF o DPO, al no tratarse de un modelo de lenguaje. Las innovaciones destacables del repositorio son de ingeniería: conversión verificada de pesos con SHA-256, comparación numérica con la red original de los autores, ejecución por ventanas que permite procesar casos de cualquier tamaño en GPUs de cualquier tamaño, y ejecución en KonfAI Edge para las aplicaciones cuyas etapas compilan.

## Capacidades

- Síntesis de imagen médica entre modalidades: MR a CT (cuerpo completo) y CBCT a CT (pelvis, cabeza y cuello, tórax).
- Eliminación de ruido en resonancia magnética (ANTs Denoise, DIPY NLMeans).
- Reconstrucción de fluorescencia en microscopía de campo amplio a SIM lineal (F-actin y microtúbulos con DFCAN).
- Síntesis de MRI de 3T a 7T (SynthSR).
- Procesamiento por ventanas para casos de tamaño arbitrario sobre GPUs de tamaño arbitrario.
- Soporte de ensembles y copias de test-time en todas las aplicaciones.
- Evaluación integrada mediante `Evaluation.yml`.
- Ajuste fino en las aplicaciones que incluyen `Config.yml`.
- Configuración por línea de comandos con `--set`.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Planificación de radioterapia basada en MR: `nnsyn_MR_AB` y `nnsyn_MR_TH` generan imágenes sintéticas de CT a partir de MR de cuerpo completo, lo que permite calcular la atenuación sin realizar una CT adicional.
- Guía de imagen intraoperatoria y verificación de posicionamiento con CBCT: `nnsyn_CBCT_AB`, `nnsyn_CBCT_HN` y `nnsyn_CBCT_TH` convierten CBCT a CT para pelvis, cabeza y cuello y tórax, facilitando la comparación con la CT de planificación.
- Mejora de MR de bajo campo en investigación: `ANTs_Denoise` y `DIPY_NLMeans` reducen el ruido de repeticiones T2 de 0,3 T del conjunto M4Raw, permitiendo aprovechar protocolos de bajo campo con calidad mejorada.
- Superresolución en microscopía de fluorescencia: `DFCAN_Factin` y `DFCAN_MTs` reconstruyen imágenes de campo amplio a SIM lineal en 2D sobre el conjunto BioSR, útil para laboratorios que no tienen microscopio SIM.
- Armonización de datos multi-campo: `SynthSR` sintetiza T1w de 7T a partir de T1w de 3T, útil para entrenar modelos que necesitan datos de alto campo sin disponer del escáner.
- Evaluación comparativa de métodos de síntesis: el paquete permite ejecutar de forma homogénea todos los métodos sobre un mismo corpus (fidopt) y comparar resultados con `Evaluation.yml` y los informes `REPORT.md`.
- Integración en pipelines de investigación clínica: la interfaz de línea de comandos `konfai-apps infer` facilita automatizar la inferencia sobre lotes de estudios NIfTI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que cada aplicación incluye un `REPORT.md` con los números obtenidos frente a la herramienta original de los autores, pero esos datos no aparecen en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible; depende de la aplicación y del tamaño del caso, aunque las aplicaciones con procesamiento por ventanas pueden ejecutarse en GPUs de cualquier tamaño.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el ejemplo de uso indica `--gpu 0` y que sin `--gpu` se ejecuta en el procesador, por lo que existe soporte de CPU.
- Opciones de despliegue: paquete `konfai-apps` (`pip install konfai-apps`), CLI `konfai-apps infer`, y KonfAI Edge para las aplicaciones cuyas etapas compilan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| FidOpt synthesis | Paquete de aplicaciones de síntesis de imagen médica | Per-app (algunas no comerciales) | Hugging Face, 13,8 GB | Incluye 11 aplicaciones de síntesis, denoising y reconstrucción |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No se dispone de información sobre comparadores concretos |

## Limitaciones y advertencias

- Licencia: no es una licencia única; cada aplicación conserva la licencia de los autores originales, indicada en su `app.json`. Algunas fueron entrenadas con datos que no permiten uso comercial, por lo que es imprescindible revisar la licencia de cada app antes de usarla en producción.
- No es un modelo de lenguaje: no sirve para tareas de texto, código o conversación.
- Datos de entrenamiento y métricas de rendimiento no están disponibles en la información proporcionada.
- Algunas aplicaciones quedan fuera de KonfAI Edge por requerir etapas que no compilan.
- El rendimiento de cada conversión puede diferir de la herramienta original de los autores; los informes `REPORT.md` detallan esas diferencias.
- Repositorio de gran tamaño (13,8 GB) y con 0 likes, lo que indica un proyecto reciente o poco difundido; conviene validar la calidad de las conversiones antes de adoptarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fideus-labs/fidopt-synthesis
- Sitio de FidOpt (métodos y licencias): https://fidopt.io/methods/
- Benchmark FidOpt: https://fidopt.io
- Conjunto M4Raw (Zenodo): https://zenodo.org/records/8056074
- Conjunto BioSR (figshare): https://figshare.com/articles/dataset/BioSR/13264793
- Conjunto de MRI cerebral emparejado 3T-7T (UNC): https://doi.org/10.6084/m9.figshare.c.6485272.v1
- Conjunto Pelvic-Reference-Data (TCIA): https://www.cancerimagingarchive.net/collection/pelvic-reference-data/
- Conjunto Head Neck CBCT (Zenodo): https://zenodo.org/records/13231287
- Conjunto 4D-Lung (TCIA): https://www.cancerimagingarchive.net/collection/4d-lung/
- Conjunto Multimodal-HC (Hugging Face): https://huggingface.co/datasets/DEPICT-RH/Multimodal-HC
