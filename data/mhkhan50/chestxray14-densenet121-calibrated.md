# MHkhan50/chestxray14-densenet121-calibrated

## Resumen

El modelo `chestxray14-densenet121-calibrated` es un clasificador de imagen médica desarrollado por Muzammal Hussain (MHkhan50) que detecta 14 hallazgos radiológicos en radiografías de tórax frontales del dataset NIH ChestX-ray14. Se basa en una DenseNet121 preentrenada en ImageNet y ajustada fina sobre 77.719 imágenes de entrenamiento, con un split oficial por paciente. El resultado es un modelo multi-etiqueta que devuelve una probabilidad calibrada por cada hallazgo, junto con mapas de activación de clase (CAM) para localización débil.

Su principal aportación técnica es la calibración por clase mediante Platt scaling, ajustada sobre el conjunto de validación (8.805 imágenes). Según la model card, esto reduce el error de calibración esperado (ECE) medio de 0,261 a 0,011 y el Brier score de 0,174 a 0,058, lo que convierte puntuaciones sigmoides brutas en probabilidades con significado frecuentista. El modelo se distribuye en formato ONNX (float32, entrada `[1, 3, 224, 224]`) y está pensado exclusivamente para investigación: no es un dispositivo médico y sus salidas no constituyen diagnósticos.

La relevancia actual del modelo reside en su enfoque metodológico: el paper asociado, *Class Weights Miscalibrate Chest X-ray Classifiers by a Predictable Amount*, estudia cómo el uso de pesos de clase en el entrenamiento descalibra los clasificadores de radiografías de tórax de forma predecible y corregible. El modelo es, por tanto, tanto una herramienta de investigación como una demostración reproducible de esa corrección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DenseNet121 (preentrenada en ImageNet, ajustada fina) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 × 224 píxeles) |
| Tipos de cuantización | no disponible (pesos distribuidos en float32 ONNX) |
| Idiomas soportados | no aplica (modelo de imagen; etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (`chest_xray_densenet121.onnx`) + JSON de calibración (`platt_params.json`) |

## Arquitectura y entrenamiento

DenseNet121 es una red convolucional con conexiones densas entre capas, lo que favorece la reutilización de características y reduce el número de parámetros frente a arquitecturas equivalentes. El modelo parte de pesos preentrenados en ImageNet y se ajusta fina con entrada en escala de grises repetida en tres canales, redimensionada bilinealmente a 224 × 224, normalizada a rango 0–1 y estandarizada con media y desviación típica de ImageNet. La cabeza de clasificación produce 14 salidas sigmoides independientes (clasificación multi-etiqueta), y el grafo ONNX exporta además los mapas de activación de clase.

El entrenamiento utiliza el split oficial por paciente de NIH ChestX-ray14 (Wang et al., 2017): 77.719 imágenes de entrenamiento, 8.805 de validación y 25.596 de test, sin solapamiento de pacientes entre particiones. Se emplean volteos horizontales como aumento de datos, optimizador AdamW con tasa de aprendizaje 1e-4, batch de 128, entropía cruzada binaria ponderada por clase y parada temprana sobre el AUROC medio de validación. Se entrenaron tres semillas y se seleccionó la semilla 2 por su AUROC medio de validación (0,831), sin usar el test para la selección. La calibración Platt por clase se ajusta a posteriori sobre las 8.805 imágenes de validación mediante `p_cal = sigmoid(a · logit(p_raw) + b)`.

## Capacidades

- Clasificación multi-etiqueta de 14 hallazgos en radiografías de tórax frontales: atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia.
- Salida de probabilidades calibradas por clase, interpretables como frecuencias esperadas del hallazgo.
- Generación de mapas de activación de clase (CAM) para localización débil de las regiones relevantes.
- Exportación ONNX con inferencia verificada: la model card indica que las probabilidades coinciden con las del modelo PyTorch dentro de 0,2 puntos porcentuales en las tres imágenes de ejemplo.
- Inferencia en navegador mediante ONNX Runtime (demo pública en Hugging Face Spaces).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Investigación en calibración de modelos médicos: el modelo sirve como referencia reproducible para estudiar cómo los pesos de clase afectan a la calibración y cómo corregirlo con Platt scaling, gracias a los parámetros `a` y `b` publicados por clase.
- Docencia y formación en radiología computacional: permite ilustrar la diferencia entre puntuación bruta y probabilidad calibrada, y visualizar CAM sobre imágenes de ejemplo sin necesidad de GPU.
- Prototipado de pipelines de clasificación torácica: su formato ONNX y su tamaño contenido permiten integrarlo en entornos de investigación con ONNX Runtime, incluyendo despliegue en navegador o en CPU.
- Evaluación de transferencia entre dominios: la model card documenta validación externa en CheXpert (64.534 pacientes con etiquetas minadas de informes y 202 imágenes etiquetadas por radiólogos), útil para estudiar la degradación de rendimiento entre hospitales.
- Análisis de prevalencia y umbrales: al disponer de probabilidades calibradas, se pueden fijar umbrales operativos por hallazgo y comparar con prevalencias observadas, como el caso documentado de neumotórax (media predicha 0,065 frente a prevalencia 0,104).
- Desarrollo de herramientas de anotación asistida en investigación: los CAM y las probabilidades por clase pueden priorizar imágenes para revisión por expertos en estudios retrospectivos, nunca en atención clínica.
- Reproducibilidad de experimentos: los notebooks y resultados del repositorio asociado permiten replicar el entrenamiento y la calibración con el mismo split por paciente.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test oficial (25.596 imágenes, split por paciente):

| Métrica | Valor |
|---|---|
| AUROC medio (14 hallazgos) | 0,803 (IC bootstrap al 95 % a nivel de paciente: 0,797–0,808) |
| ECE medio, bruto → calibrado | 0,261 → 0,011 |
| Brier score medio, bruto → calibrado | 0,174 → 0,058 |

AUROC por hallazgo en test NIH:

| Hallazgo | AUROC |
|---|---|
| Atelectasia | 0,759 |
| Cardiomegalia | 0,874 |
| Derrame | 0,822 |
| Infiltración | 0,692 |
| Masa | 0,807 |
| Nódulo | 0,745 |
| Neumonía | 0,703 |
| Neumotórax | 0,857 |
| Consolidación | 0,733 |
| Edema | 0,835 |
| Enfisema | 0,918 |
| Fibrosis | 0,812 |
| Engrosamiento pleural | 0,771 |
| Hernia | 0,911 |

Validación externa en CheXpert (sin reentrenamiento, siete hallazgos compartidos):

| Hallazgo | Test NIH | CheXpert (etiquetas de informe) | CheXpert (etiquetas de radiólogo) |
|---|---|---|---|
| Atelectasia | 0,759 | 0,680 | 0,751 |
| Cardiomegalia | 0,874 | 0,791 | 0,794 |
| Derrame | 0,822 | 0,824 | 0,851 |
| Neumonía | 0,703 | 0,580 | 0,840 |
| Neumotórax | 0,857 | 0,693 | 0,675 |
| Consolidación | 0,733 | 0,683 | 0,872 |
| Edema | 0,835 | 0,728 | 0,808 |
| Media | 0,798 | 0,711 | 0,799 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño típico de DenseNet121 en float32 (del orden de decenas de MB de pesos), cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el autor entrenó en una Kaggle T4. Para inferencia basta CPU.
- Cabe en GPU consumer: sí, en cualquier modelo con soporte ONNX Runtime (RTX 20xx en adelante, e incluso GPUs integradas).
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/Web), integración en navegador mediante la demo pública, y exportación a otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo indica que la inferencia en navegador reproduce las probabilidades de PyTorch con una diferencia máxima de 0,2 puntos porcentuales.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Hallazgos | AUROC medio (NIH test) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (semilla 2) | DenseNet121 + calibración Platt | 224 × 224 gris | 14 | 0,803 | MIT | ONNX |
| Clasificador DenseNet121 estándar sobre ChestX-ray14 | DenseNet121 | 224 × 224 gris | 14 | no disponible (referencia habitual en la literatura, sin datos en esta ficha) | variable | PyTorch |
| Modelos multimodales médicos tipo CheXzero/BioViL | ViT / CLIP adaptado | variable | variable | no disponible | variable | variable |

No se dispone en la información proporcionada de resultados numéricos de modelos comparables bajo el mismo protocolo, por lo que la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Uso exclusivamente investigador: no es un dispositivo médico y sus salidas no deben emplearse en atención al paciente.
- Las etiquetas del dataset fueron minadas de informes radiológicos mediante NLP y contienen errores; el modelo aprende esos errores.
- Procede de un único sistema hospitalario (NIH) y no dispone de validación externa completa más allá del estudio exploratorio en CheXpert.
- El conjunto de test es más enfermo que el de validación (62 % frente a 43 % de imágenes con algún hallazgo), lo que provoca infrapredicción tras la calibración: el neumotórax queda con media 0,065 frente a prevalencia 0,104. Cualquier otro centro necesitaría recalibrar con sus propios pacientes.
- Hallazgos más débiles: infiltración (0,692) y neumonía (0,703).
- La validación externa en CheXpert con etiquetas de radiólogo se basa en solo 202 imágenes y 7–8 positivos para neumotórax y neumonía, por lo que esos valores son inciertos.
- Licencia MIT permite uso comercial del software, pero la naturaleza de investigación y la ausencia de certificación regulatoria impiden su uso clínico; además, el dataset NIH tiene sus propias condiciones de uso que deben respetarse.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: las probabilidades calibradas reflejan frecuencias poblacionales, no garantías por imagen individual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/chestxray14-densenet121-calibrated
- Demo en navegador: https://huggingface.co/spaces/MHkhan50/chest-xray-14-findings
- Paper (Zenodo): https://doi.org/10.5281/zenodo.23840865
- Software y notebooks (Zenodo): https://doi.org/10.5281/zenodo.23065563
- Repositorio GitHub: https://github.com/MHKhan50/lung-disease-classification
- Dataset NIH ChestX-ray14 (Wang et al., 2017, CVPR): no disponible como enlace directo en la información proporcionada
- ORCID del autor: 0009-0001-2570-5686
