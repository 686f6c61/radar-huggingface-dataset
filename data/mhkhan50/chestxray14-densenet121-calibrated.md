# MHkhan50/chestxray14-densenet121-calibrated

## Resumen

`chestxray14-densenet121-calibrated` es un clasificador de imagen multi-etiqueta basado en DenseNet121, preentrenado en ImageNet y afinado sobre el conjunto NIH ChestX-ray14, que devuelve una probabilidad para cada uno de los 14 hallazgos radiológicos del dataset (atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia). Lo desarrolla Muzammal Hussain (MHkhan50) y se distribuye en formato ONNX junto con los parámetros de calibración de Platt por clase.

Su rasgo diferencial no es la arquitectura —DenseNet121 estándar con entrada de 224 × 224 en escala de grises replicada a tres canales— sino el tratamiento de la calibración: las puntuaciones sigmoideas sin calibrar, entrenadas con cross-entropy binaria ponderada por clase, presentan un error de calibración esperado (ECE) medio de 0,261, que baja a 0,011 tras aplicar una transformación de Platt ajustada por clase sobre las 8.805 imágenes de validación. El modelo también expone mapas de activación de clase (7 × 7 para una entrada de 224 × 224) como segunda salida del grafo ONNX.

Es relevante para investigadores que trabajen en clasificación débilmente supervisada de radiografías de tórax y, sobre todo, para quienes necesiten probabilidades interpretables como frecuencias esperadas y no solo rankings de AUROC. El autor lo publica explícitamente como material de investigación y no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet121 (preentrenada en ImageNet, afinada) |
| Parametros totales | no disponible (DenseNet121 estándar, ~8 M; el autor no lo indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 224 × 224) |
| Tipos de cuantizacion | no disponible (se distribuye en float32 ONNX) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT (con la restricción declarada de uso solo en investigación) |
| Formato de pesos | ONNX (`chest_xray_densenet121.onnx`) + JSON de calibración (`platt_params.json`) |
| Entrada | `image`, float32 `[1, 3, 224, 224]`, gris replicado a 3 canales, normalización ImageNet |
| Salidas | `probs` (14 sigmoides crudas) y `cams` (mapas de activación de clase 7 × 7) |
| Tarea | Clasificación multi-etiqueta de 14 hallazgos torácicos |

## Arquitectura y entrenamiento

La red es una DenseNet121 preentrenada en ImageNet y adaptada a entrada de un solo canal replicado en tres canales, con resolución de 224 × 224. El entrenamiento emplea el split oficial por paciente de NIH ChestX-ray14 (Wang et al., 2017): 77.719 imágenes de entrenamiento, 8.805 de validación y 25.596 de test, sin pacientes compartidos entre particiones. Se usaron volteos horizontales como aumento de datos, optimizador AdamW con tasa de aprendizaje 1e-4, tamaño de lote 128 y cross-entropy binaria ponderada por clase, con parada temprana según el AUROC medio de validación. El entrenamiento se realizó en una GPU Kaggle T4.

Se entrenaron tres semillas y se seleccionó la semilla 2 por tener el mejor AUROC medio de validación (0,831), decisión tomada sobre validación y no sobre test. La innovación técnica principal es la calibración post-hoc: se ajusta un par `(a, b)` por clase sobre los logits de las 8.805 imágenes de validación mediante `p_cal = sigmoid(a · logit(p_raw) + b)`, de modo que las probabilidades resultantes reflejen la prevalencia real de cada hallazgo. El trabajo asociado, *Class Weights Miscalibrate Chest X-ray Classifiers by a Predictable Amount*, documenta que el uso de pesos de clase en el entrenamiento introduce un sesgo de calibración cuantificable y corregible.

## Capacidades

- Clasificación multi-etiqueta simultánea de 14 hallazgos torácicos sobre radiografía frontal de tórax.
- Probabilidades calibradas por clase, interpretables como frecuencias esperadas (ECE medio de 0,011 tras calibración).
- Mapas de activación de clase (7 × 7) como salida del propio grafo ONNX, útiles para localización aproximada y revisión cualitativa.
- Inferencia ligera con ONNX Runtime, sin dependencia de PyTorch en producción; el autor reporta coincidencia con el modelo PyTorch dentro de 0,2 puntos porcentuales en tres imágenes de ejemplo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en clasificación débilmente supervisada: reproducción y comparación de resultados sobre el split oficial de ChestX-ray14 con métricas de calibración además de AUROC.
- Estudio del efecto de los pesos de clase en la calibración: el checkpoint sirve como caso de referencia para medir cómo la cross-entropy ponderada desplaza las probabilidades y cómo Platt por clase lo corrige.
- Selección de umbrales operativos en pipelines de cribado experimental: al estar calibradas las probabilidades, un umbral de 0,10 corresponde aproximadamente a una prevalencia esperada del 10 % para esa clase, lo que simplifica la elección de puntos de corte.
- Auditoría de modelos mediante mapas de activación: la salida `cams` permite inspeccionar qué región de la radiografía impulsa cada puntuación y detectar falsos positivos asociados a artefactos o a errores de etiquetado, como el caso de cardiomegalia descrito por el autor.
- Docencia y demostración en el navegador: el Space asociado ejecuta el ONNX en cliente, lo que permite ilustrar calibración y clasificación multi-etiqueta sin infraestructura de servidor.
- Prototipado de sistemas de triaje en entornos de investigación: integración vía ONNX Runtime en servicios Python o C++ para experimentar con umbrales por hallazgo antes de cualquier validación externa.
- Análisis de sensibilidad a la prevalencia: útil para estudiar cómo se degrada la calibración cuando la distribución del centro receptor difiere de la del dataset original (el autor documenta el caso de neumotórax, con media predicha de 0,065 frente a prevalencia de 0,104 en test).

## Benchmarks y rendimiento

Resultados sobre el conjunto de test oficial (25.596 imágenes, split por paciente):

| Metrica | Valor |
|---|---|
| AUROC medio (14 hallazgos) | 0,803 (intervalo bootstrap por paciente al 95 %: 0,797 a 0,808) |
| AUROC medio en validación (semilla 2) | 0,831 |
| ECE medio, crudo → calibrado | 0,261 → 0,011 |
| Brier score medio, crudo → calibrado | 0,174 → 0,058 |

AUROC por hallazgo en test:

| Hallazgo | AUROC |
|---|---|
| Atelectasis | 0,759 |
| Cardiomegaly | 0,874 |
| Effusion | 0,822 |
| Infiltration | 0,692 |
| Mass | 0,807 |
| Nodule | 0,745 |
| Pneumonia | 0,703 |
| Pneumothorax | 0,857 |
| Consolidation | 0,733 |
| Edema | 0,835 |
| Emphysema | 0,918 |
| Fibrosis | 0,812 |
| Pleural thickening | 0,771 |
| Hernia | 0,911 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; DenseNet121 en float32 con entrada 1 × 3 × 224 × 224 ocupa del orden de decenas de megabytes de pesos, por lo que cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se requiere GPU dedicada; el autor entrenó en una Kaggle T4, pero la inferencia funciona en CPU con ONNX Runtime. Cualquier RTX, GTX o incluso un Apple Silicon vía Core ML/ONNX es suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales y en hardware integrado.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), ejecución en navegador vía el Space del autor, o exportación a otros runtimes compatibles con ONNX. No hay pesos GGUF ni safetensors en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño reducido del modelo, se espera inferencia en milisegundos por imagen en CPU moderna y sub-milisegundo en GPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AUROC medio en ChestX-ray14 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MHkhan50/chestxray14-densenet121-calibrated | DenseNet121 (~8 M, no confirmado) | 224 × 224 | 0,803 (test oficial, con calibración) | MIT (research only declarado) | ONNX en HF |
| DenseNet121 baseline de Wang et al. (2017) | DenseNet121 | 224 × 224 | 0,745 (referencia publicada en el paper original) | según implementación | Repos académicos |
| Otros clasificadores ChestX-ray14 en HF | no disponible | no disponible | no disponible | variable | variable |

La comparación con el baseline de Wang et al. se incluye como referencia histórica del propio dataset; el autor no publica una tabla comparativa con otros checkpoints de la comunidad. No se dispone de datos verificados de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Uso solo en investigación: el autor declara explícitamente que no es un dispositivo médico y que las salidas no son diagnósticos ni deben usarse para atención al paciente.
- Las etiquetas de ChestX-ray14 se extrajeron de informes radiológicos mediante NLP y contienen errores; el propio autor documenta un falso positivo de cardiomegalia que corresponde a otra película del mismo paciente etiquetada como "No Finding".
- Un único dataset y un único sistema hospitalario, sin validación externa; cualquier otro centro requeriría recalibrar con sus propios pacientes.
- El conjunto de test está más enfermo que el de validación (62 % frente a 43 % de imágenes con algún hallazgo), lo que provoca subestimación tras la calibración en algunas clases: neumotórax tiene media predicha de 0,065 frente a una prevalencia de 0,104.
- Hallazgos más débiles: infiltración (AUROC 0,692) y neumonía (AUROC 0,703).
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: los mapas de activación muestran falsos positivos que siguen líneas de la pared torácica, lo que sugiere dependencia de artefactos.
- Aunque la licencia es MIT, la model card incluye la etiqueta `research-only` y un aviso explícito contra el uso clínico; conviene tratar esa restricción como condición de uso aunque no esté reflejada en el texto legal de la licencia.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe evaluarse como tal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/chestxray14-densenet121-calibrated
- Demo en el navegador (Space): https://huggingface.co/spaces/MHkhan50/chest-xray-14-findings
- Repositorio de código: https://github.com/MHKhan50/lung-disease-classification
- Paper (Zenodo): https://doi.org/10.5281/zenodo.23840865
- Software y resultados (Zenodo): https://doi.org/10.5281/zenodo.23065563
- Dataset original: Wang, X., Peng, Y., Lu, L., Lu, Z., Bagheri, M. and Summers, R. M. (2017), *ChestX-ray8: Hospital-scale chest X-ray database and benchmarks on weakly-supervised classification and localization of common thorax diseases*, CVPR.
