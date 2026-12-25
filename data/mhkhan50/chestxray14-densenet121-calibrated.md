# MHkhan50/chestxray14-densenet121-calibrated

## Resumen

`MHkhan50/chestxray14-densenet121-calibrated` es un clasificador multi-etiqueta de radiografías de tórax frontales basado en DenseNet121, preentrenado en ImageNet y ajustado sobre el conjunto NIH ChestX-ray14. Devuelve una probabilidad independiente para cada uno de los 14 hallazgos clínicos del dataset (atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia) junto con mapas de activación de clase (CAM) de 7×7 para localizar la región relevante de la imagen.

Su rasgo diferencial es la calibración: los autores aplican una calibración de Platt por clase, ajustada sobre las 8.805 imágenes de validación, que convierte las salidas sigmoides brutas en probabilidades fiables. En el test oficial (25.596 imágenes, partición por paciente) el error de calibración esperado medio (ECE) baja de 0,261 a 0,011 y el Brier score de 0,174 a 0,058, manteniendo un AUROC medio de 0,803. Se distribuye como grafo ONNX (float32, entrada 1×3×224×224) para inferencia ligera con `onnxruntime`.

El modelo es de investigación: el propio autor advierte que no es un dispositivo médico y que sus salidas no son diagnósticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet121 (CNN convolucional densa), preentrenada en ImageNet y ajustada |
| Parametros totales | no disponible (DenseNet121 estándar, no se indica recuento en la ficha) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 1×3×224×224 píxeles) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es ONNX float32) |
| Idiomas soportados | no aplica (clasificación de imagen) |
| Licencia | MIT (con aviso de uso exclusivamente investigador en la model card) |
| Formato de pesos | ONNX (`chest_xray_densenet121.onnx`) y parámetros de calibración en JSON (`platt_params.json`) |

## Arquitectura y entrenamiento

DenseNet121 con entrada en escala de grises repetida en tres canales, redimensionada a 224×224 con interpolación bilineal, normalizada con media y desviación típica de ImageNet. El grafo ONNX expone dos salidas: `probs` (14 sigmoides brutas, una por hallazgo) y `cams` (mapas de activación de clase de 7×7). La calibración se aplica fuera del grafo mediante `p_cal = sigmoid(a · logit(p_raw) + b)`, con un par (a, b) por clase ajustado en validación.

Entrenamiento sobre NIH ChestX-ray14 (Wang et al., 2017) con la partición oficial por paciente: 77.719 imágenes de entrenamiento, 8.805 de validación y 25.596 de test, sin pacientes compartidos entre particiones. Se usaron volteos horizontales como aumento de datos, AdamW con tasa de aprendizaje 1e-4, batch de 128, entropía cruzada binaria ponderada por clase y parada temprana según AUROC medio de validación, en una GPU Kaggle T4. Se entrenaron tres semillas; el checkpoint publicado es la semilla 2, elegida por AUROC medio de validación (0,831) y no por test.

## Capacidades

- Clasificación multi-etiqueta de 14 hallazgos torácicos en radiografías frontales, con probabilidades independientes por hallazgo.
- Calibración de probabilidades por clase mediante Platt scaling, con ECE medio de 0,011 tras calibrar.
- Localización débil mediante mapas de activación de clase (7×7 para entrada 224×224), pensados para reescalarse a la radiografía original.
- Inferencia portable en ONNX Runtime, sin dependencias de PyTorch.
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües.
- No es un modelo multimodal: no acepta informes, texto clínico ni preguntas en lenguaje natural.

## Casos de uso

- Investigación en clasificación multi-etiqueta de radiología: sirve como línea base reproducible sobre la partición oficial de ChestX-ray14 para comparar arquitecturas o métodos de calibración.
- Estudio de calibración de modelos médicos: el par de checkpoints bruto y calibrado permite medir el efecto de los pesos de clase sobre ECE y Brier score.
- Experimentos de localización débil: las CAM permiten generar mapas de calor sobre hallazgos concretos sin anotaciones de caja delimitadora.
- Prototipos de triaje académico: con probabilidades calibradas, un investigador puede fijar umbrales por hallazgo de forma más sensata que con sigmoides sin calibrar.
- Extracción de características para modelos aguas abajo: el modelo puede actuar como extractor congelado en estudios de transferencia sobre otros datasets torácicos.
- Demostración educativa en navegador: el Space asociado ejecuta el ONNX en cliente, útil para docencia sobre incertidumbre y calibración.
- Auditoría de sesgo y prevalencia: útil para estudiar cómo cambia el rendimiento entre subpoblaciones o entre particiones con distinta prevalencia de hallazgos.

## Benchmarks y rendimiento

Resultados en el test oficial de NIH ChestX-ray14 (25.596 imágenes, partición por paciente):

| Metrica | Valor |
|---|---|
| AUROC medio (14 hallazgos) | 0,803 (intervalo bootstrap por paciente al 95%: 0,797 a 0,808) |
| ECE medio, bruto a calibrado | 0,261 a 0,011 |
| Brier score medio, bruto a calibrado | 0,174 a 0,058 |
| AUROC medio en validación | 0,831 (semilla 2) |

AUROC por hallazgo:

| Hallazgo | AUROC | Hallazgo | AUROC |
|---|---|---|---|
| Atelectasis | 0,759 | Neumotórax | 0,857 |
| Cardiomegaly | 0,874 | Consolidación | 0,733 |
| Effusion | 0,822 | Edema | 0,835 |
| Infiltración | 0,692 | Enfisema | 0,918 |
| Masa | 0,807 | Fibrosis | 0,812 |
| Nódulo | 0,745 | Engrosamiento pleural | 0,771 |
| Neumonía | 0,703 | Hernia | 0,911 |

Consistencia de la exportación: en el Space de demostración, el ONNX coincide con el modelo PyTorch dentro de 0,2 puntos porcentuales en las tres imágenes de ejemplo.

## Requisitos de hardware

- Inferencia en CPU: viable para uso individual en un único grafo ONNX de DenseNet121 a 224×224; el tamaño exacto del fichero no está disponible en la información proporcionada.
- VRAM: no se indica cifra concreta; por la arquitectura (DenseNet121 a 224×224 con batch 1) el requisito es reducido y cabe en GPUs de consumo.
- GPU recomendadas: no se especifican en la ficha; el autor entrenó en una Kaggle T4.
- Cabe en GPU de consumo: sí, dado el tamaño y la resolución de entrada, aunque no se publican mediciones de latencia.
- Opciones de despliegue: ONNX Runtime (Python y navegador vía Space), sin soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/entrada | AUROC medio en ChestX-ray14 | Calibración | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (DenseNet121 calibrado) | DenseNet121 | 224×224×3 | 0,803 (test oficial) | Platt por clase | MIT | Hugging Face, ONNX |
| Wang et al. (2017), línea base ChestX-ray14 | ResNet-50 / DenseNet-121 | 224×224 | Resultados publicados en el paper original (no reproducidos aquí) | Sin calibrar | Uso académico del dataset | Peso no incluido en esta ficha |
| Clasificadores DenseNet121 sin calibrar sobre ChestX-ray14 | DenseNet121 | 224×224 | no disponible | Sin calibrar | Variable | Múltiples repositorios públicos, no comparados aquí |

No se dispone en la información proporcionada de comparativas directas con otros checkpoints concretos de Hugging Face.

## Limitaciones y advertencias

- Aviso explícito del autor: uso exclusivamente investigador, no es un dispositivo médico; las salidas no son diagnósticos y no deben usarse para atención al paciente.
- Las etiquetas de NIH ChestX-ray14 se extrajeron automáticamente de informes radiológicos mediante NLP y contienen errores.
- Entrenado y evaluado con un único dataset de un único sistema hospitalario; no hay validación externa.
- El test es más grave que la validación (62% frente a 43% de imágenes con algún hallazgo), lo que distorsiona la calibración: el neumotórax queda subpredicho (media 0,065 frente a prevalencia 0,104). Cualquier otro centro debe recalibrar sobre sus propios pacientes.
- Hallazgos más débiles: infiltración (AUROC 0,692) y neumonía (AUROC 0,703).
- Solo acepta radiografías frontales en escala de grises; no cubre proyecciones laterales ni otras modalidades.
- La licencia declarada es MIT, pero la model card restringe el uso a investigación; conviene revisar esa contradicción antes de cualquier uso derivado.
- Al ser un clasificador sobre etiquetas minadas de informes, hereda los sesgos de codificación y prevalencia del dataset de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/chestxray14-densenet121-calibrated
- Demo en el navegador: https://huggingface.co/spaces/MHkhan50/chest-xray-14-findings
- Paper (Zenodo): https://doi.org/10.5281/zenodo.23840865
- Código y resultados (Zenodo): https://doi.org/10.5281/zenodo.23065563
- Repositorio GitHub: https://github.com/MHKhan50/lung-disease-classification
- Dataset original (Wang et al., CVPR 2017): NIH ChestX-ray14
