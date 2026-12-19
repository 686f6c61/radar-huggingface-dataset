# fideus-labs/fidopt-synthesis

## Resumen

`fideus-labs/fidopt-synthesis` es un repositorio de aplicaciones KonfAI que empaqueta las líneas base de síntesis de imágenes médicas del proyecto fidopt: conversión de MR a CT, de CBCT a CT, eliminación de ruido y reconstrucción de fluorescencia. No es un único modelo de lenguaje, sino una colección de 12 aplicaciones independientes, cada una con su red neuronal, pesos convertidos desde la publicación original de los autores y configuración de inferencia en `Prediction.yml`. El repositorio ocupa 13,8 GB y se distribuye bajo licencia Apache-2.0, aunque cada aplicación declara su propia licencia en `app.json` (Apache-2.0, MIT o BSD-3-Clause según el caso).

El interés actual del repositorio reside en que ofrece implementaciones reproducibles y verificables de métodos de síntesis de imagen médica que normalmente solo existen como código de investigación disperso. Cada aplicación se valida contra el caso de uso original de sus autores mediante un `REPORT.md` que documenta métricas, omisiones de la adaptación y diferencias residuales. Además, las aplicaciones admiten ensembles, test-time augmentation, evaluación, incertidumbre, fine-tuning y ejecución por ventanas para procesar volúmenes de cualquier tamaño en GPUs de cualquier capacidad.

Las aplicaciones cubren tres dominios principales: eliminación de ruido en resonancia magnética (ANTs DenoiseImage, DIPY NLMeans, Gaussian Blur), síntesis de CT desde CBCT y MR con nnU-Net ResEnc-L (seis variantes de nnsyn para SynthRAD2025) y reconstrucción de fluorescencia con DFCAN (F-actin y microtúbulos), más SynthSR para normalización de contraste en RM cerebral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Múltiple: nnU-Net ResEnc-L (nnsyn), U-Net Keras (SynthSR, DFCAN), filtros clásicos (ANTs DenoiseImage, DIPY NLMeans, Gaussian Blur) |
| Parametros totales | No disponible (depende de cada aplicación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de imagen) |
| Tipos de cuantizacion | No disponible; exportación a ONNX y ejecución en KonfAI |
| Idiomas soportados | No aplica (procesamiento de imagen médica) |
| Licencia | Apache-2.0 para el repositorio; por aplicación: Apache-2.0, MIT o BSD-3-Clause |
| Formato de pesos | Pesos convertidos por `convert.py` desde la publicación original; exportación ONNX mediante KonfAI |

## Arquitectura y entrenamiento

El repositorio agrupa 12 aplicaciones KonfAI, cada una reescrita en términos de KonfAI: la red en `model.py`, los pesos convertidos desde la publicación de los autores mediante `convert.py` (descargados por URL y verificados con SHA-256 contra la red original), y cada etapa previa y posterior como transformación KonfAI. Las arquitecturas subyacentes son: nnU-Net ResEnc-L para las seis variantes nnsyn de SynthRAD2025 (CBCT a CT y MR a CT en abdomen, cabeza y cuello, y tórax); U-Net en Keras para SynthSR (normalización de RM cerebral a T1 MPRAGE de 1 mm) y DFCAN (reconstrucción de fluorescencia de campo amplio a SIM lineal); y filtros clásicos para ANTs DenoiseImage (non-local means adaptativo), DIPY NLMeans (non-local means con modelo de ruido Rician) y Gaussian Blur (suavizado gaussiano recursivo de SimpleITK con sigma en milímetros).

No se dispone de información sobre el número de tokens de entrenamiento, la composición de los datasets ni el uso de técnicas de alineación como RLHF o DPO, ya que se trata de modelos de imagen médica y no de modelos de lenguaje. Como innovaciones técnicas destacables, el repositorio ofrece ejecución por ventanas que permite procesar volúmenes de cualquier tamaño en GPUs de cualquier capacidad, soporte de ensembles y test-time copies, estimación de incertidumbre (`Uncertainty.yml`), evaluación integrada (`Evaluation.yml`), fine-tuning (`Config.yml`) y configuración por línea de comandos con `--set`. Las aplicaciones cuyas etapas compilan completamente pueden ejecutarse en KonfAI Edge.

## Capacidades

- Síntesis de CT desde CBCT para abdomen, cabeza y cuello, y tórax (aplicaciones `nnsyn_CBCT_AB`, `nnsyn_CBCT_HN`, `nnsyn_CBCT_TH`).
- Síntesis de CT desde MR para abdomen, cabeza y cuello, y tórax (aplicaciones `nnsyn_MR_AB`, `nnsyn_MR_HN`, `nnsyn_MR_TH`).
- Eliminación de ruido en imágenes de resonancia magnética mediante tres métodos: ANTs DenoiseImage (non-local means adaptativo), DIPY NLMeans (non-local means con modelo de ruido Rician) y Gaussian Blur (suavizado gaussiano recursivo).
- Reconstrucción de fluorescencia de campo amplio a SIM lineal para F-actin y microtúbulos (aplicaciones `DFCAN_Factin` y `DFCAN_MTs`).
- Normalización de contraste en RM cerebral: cualquier contraste, orientación y resolución a T1 MPRAGE de 1 mm (`SynthSR`).
- Procesamiento de volúmenes de cualquier tamaño mediante ejecución por ventanas.
- Soporte de ensembles y test-time copies para mejorar la robustez de la predicción.
- Estimación de incertidumbre de las predicciones.
- Evaluación integrada y fine-tuning de las aplicaciones.
- Configuración por línea de comandos mediante `--set`.
- Cada aplicación acepta una imagen y, cuando el dataset lo proporciona, una máscara, y produce la imagen de la modalidad objetivo en la rejilla de la imagen de entrada y en las unidades de esa modalidad.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Planificación de radioterapia con CBCT: las aplicaciones `nnsyn_CBCT_AB`, `nnsyn_CBCT_HN` y `nnsyn_CBCT_TH` convierten CBCT de abdomen, cabeza y cuello, y tórax en CT sintético, lo que permite calcular dosis sobre una imagen con valores de unidades Hounsfield fiables sin necesidad de un CT adicional.
- Planificación de radioterapia basada en MR: las aplicaciones `nnsyn_MR_AB`, `nnsyn_MR_HN` y `nnsyn_MR_TH` generan CT sintético desde MR para abdomen, cabeza y cuello, y tórax, habilitando flujos de trabajo de solo RM en los que el cálculo de dosis se realiza sobre la imagen sintética.
- Mejora de imágenes de RM de bajo campo: `ANTs_Denoise`, `DIPY_NLMeans` y `Gaussian_Blur` permiten reducir el ruido de adquisiciones de RM de baja relación señal-ruido, como las de 0,3 T del corpus M4Raw, antes de su análisis o visualización.
- Reconstrucción de microscopía de fluorescencia: `DFCAN_Factin` y `DFCAN_MTs` transforman imágenes de campo amplio en imágenes equivalentes a SIM lineal para F-actin y microtúbulos, lo que permite obtener resolución superior sin adquirir una imagen SIM física.
- Normalización de contraste en estudios de RM cerebral: `SynthSR` convierte RM cerebral de cualquier contraste, orientación y resolución a una imagen T1 MPRAGE de 1 mm, lo que facilita la comparación entre sujetos y la integración en pipelines de análisis morfométrico.
- Procesamiento de volúmenes grandes en GPUs limitadas: la ejecución por ventanas de las aplicaciones KonfAI permite procesar estudios de cualquier tamaño en GPUs de cualquier capacidad, lo que resulta útil en entornos clínicos con hardware modesto.
- Investigación reproducible en síntesis de imagen médica: el repositorio sirve como referencia verificable de las líneas base de fidopt, con pesos convertidos y validados contra la publicación original y métricas documentadas en cada `REPORT.md`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que cada aplicación incluye un `REPORT.md` con los números obtenidos frente al caso de uso de sus autores, pero los valores concretos no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende de la aplicación y del tamaño del volumen de entrada. El repositorio completo ocupa 13,8 GB, pero cada aplicación se carga de forma independiente.
- GPU recomendadas: no disponible. La model card menciona ejecución en GPUs de cualquier capacidad mediante procesamiento por ventanas, y ejecución en KonfAI Edge para las aplicaciones cuyas etapas compilan completamente.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; la ejecución por ventanas sugiere que las aplicaciones que la soportan pueden ejecutarse en GPUs con memoria limitada.
- Opciones de despliegue: KonfAI y KonfAI Edge; exportación a ONNX; instalación mediante `pip install konfai-apps`; inferencia con `konfai-apps infer fideus-labs/fidopt-synthesis:<App> -i <entrada> -o <salida>`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de síntesis de imagen médica con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; en síntesis de imagen médica el riesgo equivalente es la generación de estructuras anatómicas inexistentes o la distorsión de valores de unidades Hounsfield, que debe evaluarse caso por caso con los `REPORT.md`.
- Limitaciones de contexto o idioma: no aplica; son modelos de imagen. Cada aplicación está especializada en una modalidad y región anatómica concretas (por ejemplo, `nnsyn_CBCT_AB` solo para abdomen), por lo que no deben usarse fuera de su dominio.
- Restricciones de licencia para uso comercial: el repositorio es Apache-2.0, pero cada aplicación declara su propia licencia en `app.json` (Apache-2.0, MIT o BSD-3-Clause); es necesario verificar la licencia de la aplicación concreta antes de un uso comercial.
- Caveats para producción: cada `REPORT.md` documenta lo que la adaptación a KonfAI omite y en qué difiere respecto a la implementación original de los autores, por lo que los resultados pueden no ser idénticos a los publicados. Las imágenes de previsualización proceden de datasets con licencias CC BY 3.0, CC BY 4.0 o CC0 1.0, que deben respetarse en su uso.
- El repositorio no incluye una pipeline de Hugging Face ni idiomas declarados; su uso está orientado a aplicaciones KonfAI y a imágenes médicas en formato NIfTI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fideus-labs/fidopt-synthesis
- Proyecto fidopt: https://github.com/fideus-labs/fidopt
- Dataset M4Raw: https://zenodo.org/records/8056074
- Dataset BioSR: https://figshare.com/articles/dataset/BioSR/13264793
- Dataset Paired 3T-7T brain MRI (UNC): https://doi.org/10.6084/m9.figshare.c.6485272.v1
- Dataset Pelvic-Reference-Data: https://www.cancerimagingarchive.net/collection/pelvic-reference-data/
- Dataset Head Neck CBCT to CT (HUST): https://zenodo.org/records/13231287
- Dataset 4D-Lung: https://www.cancerimagingarchive.net/collection/4d-lung/
- Dataset Multimodal-HC: https://huggingface.co/datasets/DEPICT-RH/Multimodal-HC
