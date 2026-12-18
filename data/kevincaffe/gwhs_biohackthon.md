# KevinCaffe/GWHS_BioHackthon

## Resumen

GWHS_BioHackthon es un repositorio de Hugging Face publicado por el usuario KevinCaffe que contiene dos modelos de segmentación de instancias basados en Mask2Former con backbone ResNet-50, entrenados sobre el conjunto de datos GWHS v1.0 de espigas de trigo etiquetadas. No es un modelo de lenguaje, sino un par de modelos de visión por computador especializados en agricultura: uno para segmentar la estructura de la espiga (7 clases: espiguillas laterales 1 y 2, espiguilla terminal, sus formas subdesarrolladas y pedúnculo) y otro para clasificar síntomas (5 clases: verde, blanqueada, blanqueada con manchas negras, marrón y ennegrecida).

El repositorio incluye código de entrenamiento y evaluación, configuraciones, parches sobre Mask2Former, scripts de preparación de datos y pesos entrenados. Ambos modelos se entrenaron con todas las imágenes de entrenamiento (Lab y Field combinadas) durante 6.000 iteraciones con batch size 8 en una GPU, seleccionando el mejor checkpoint por mask AP50-95 en validación y evaluándolo sobre un conjunto de test de 540 imágenes. La relevancia actual radica en su aplicación a fenotipado vegetal automatizado y detección temprana de enfermedades en cultivos de trigo.

El tamaño del repositorio es de 0,4 GB y la licencia declarada es MIT. No se dispone de información sobre idiomas, pipeline ni descargas (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask2Former con backbone ResNet-50 (segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (.pth) |
| Tarea | Segmentación de instancias (Structure y Symptom) |
| Clases Structure | 7 (side-1, side-2, terminal spikelets, sus formas subdesarrolladas, peduncle) |
| Clases Symptom | 5 (green, bleached, bleached with black spots, brown, blackened) |
| Entrenamiento | 6.000 iteraciones, batch size 8, 1 GPU |
| Framework | Detectron2 + Mask2Former (commit 9b0651c) |

## Arquitectura y entrenamiento

Los modelos siguen la arquitectura Mask2Former, un transformer de segmentación universal que predice máscaras mediante attention sobre características multi-escala extraídas por un backbone ResNet-50. El repositorio aplica un parche (`mask2former_gwhs.patch`) sobre el código oficial de Mask2Former e incorpora un nuevo archivo `gwhs_bg_blur.py` para el dataset mapper, lo que sugiere una modificación específica del preprocesamiento de imágenes (posiblemente desenfoque de fondo) adaptada al dominio agrícola.

El entrenamiento se realizó sobre todas las imágenes de entrenamiento del dataset GWHS v1.0 (combinando las particiones Lab y Field), con 6.000 iteraciones, batch size 8 y una sola GPU. Tras cada checkpoint guardado se evaluó en validación usando mask AP50-95 como criterio de selección, y el mejor checkpoint se evaluó sobre el conjunto de test completo (540 imágenes) y sobre sus subconjuntos Lab y Field. No se especifica en la información disponible el número de tokens de entrenamiento (no aplica), la composición detallada del dataset ni si se empleó RLHF/DPO (no aplica a un modelo de visión).

## Capacidades

- Segmentación de instancias de estructuras de espigas de trigo en 7 clases (espiguillas laterales, terminal, subdesarrolladas y pedúnculo).
- Clasificación y segmentación de síntomas en 5 clases (verde, blanqueada, blanqueada con manchas negras, marrón y ennegrecida).
- Evaluación end-to-end a nivel de espiguilla para la tarea de síntomas (`eval_symptom_e2e.py`).
- Predicción sobre imágenes nuevas individuales o carpetas completas (`predict.py`, `scripts/predict.sh`).
- Soporte de entrenamiento y evaluación reproducibles mediante `scripts/run.sh` y `tools/train_net.py`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al tratarse de un modelo de visión especializado.

## Casos de uso

- Fenotipado vegetal automatizado: el modelo Structure segmenta espiguillas laterales, terminales y pedúnculo, permitiendo contar y medir componentes de la espiga para caracterización agronómica de variedades de trigo.
- Detección temprana de enfermedades del trigo: el modelo Symptom clasifica espiguillas en cinco estados (verde, blanqueada, con manchas negras, marrón, ennegrecida), útil para monitorizar la progresión de patologías como fusariosis o golpe de calor.
- Estimación de rendimiento en campo: combinando la segmentación estructural con el estado sintomático se pueden derivar indicadores de daño por espiga sobre imágenes de campo (partición Field).
- Control de calidad en laboratorio: la partición Lab del dataset permite usar el modelo en entornos controlados para validar anotaciones o generar pseudo-etiquetas sobre nuevas imágenes.
- Investigación en visión agrícola: el repositorio sirve como baseline reproducible (Mask2Former R50) para comparar futuros métodos de segmentación de instancias en el dataset GWHS v1.0.
- Integración en pipelines de análisis de imágenes aéreas o de proximidad: `predict.py` permite procesar carpetas de imágenes y exportar predicciones para su posterior análisis estadístico.
- Validación de anotaciones existentes: las métricas Precision/Recall con umbral de score 0,5 e IoU ≥ 0,5 permiten auditar etiquetas manuales y detectar instancias mal anotadas.

## Benchmarks y rendimiento

Resultados en el conjunto de test (540 imágenes), medias por clase en porcentaje:

| Tarea | Precision | Recall | AP50 | AP50-95 |
|---|---|---|---|---|
| Structure | 64,8 | 82,6 | 79,6 | 55,5 |
| Symptom | 75,9 | 88,5 | 88,4 | 63,3 |

Conteos detallados en test (TP = predicción con score > 0,5 emparejada uno a uno con una instancia GT de la misma clase e IoU de máscara ≥ 0,5):

| Tarea | TP | Predicciones (score > 0,5) | GT | FP | FN |
|---|---|---|---|---|---|
| Structure | 9.625 | 13.767 | 10.425 | 4.142 | 800 |
| Symptom | 8.883 | 11.386 | 9.894 | 2.503 | 1.011 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Entrenamiento: 1 GPU, 6.000 iteraciones, batch size 8 (según la model card). La VRAM exacta no está indicada; por el tamaño del backbone ResNet-50 y la resolución típica de Mask2Former, es esperable que quepa en GPUs consumer de gama alta, aunque este dato no está confirmado en la información proporcionada.
- Inferencia: no se especifica VRAM estimada ni latencia/throughput. El tamaño del repositorio (0,4 GB) sugiere pesos ligeros compatibles con GPUs de gama media.
- GPUs recomendadas: no disponible en la información proporcionada.
- Despliegue: requiere PyTorch y Detectron2; el repositorio incluye scripts propios (`scripts/run.sh`, `scripts/predict.sh`, `tools/predict.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Compilación opcional de la operación CUDA `MultiScaleDeformableAttention`; si no se compila, la model card indica cómo sustituirla por `MSDA = None`.
- Gestión de pesos con Git LFS (`git lfs pull --include="models/*"`).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, la arquitectura base Mask2Former (ResNet-50) es la misma empleada en otros baselines de segmentación de instancias, pero no se dispone de métricas de terceros en esta ficha para establecer una comparación numérica rigurosa.

| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| GWHS_BioHackthon (Structure) | Mask2Former R50 | Segmentación de estructura de espiga (7 clases) | MIT | Hugging Face |
| GWHS_BioHackthon (Symptom) | Mask2Former R50 | Segmentación de síntomas (5 clases) | MIT | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de visión especializado: no es un modelo de lenguaje ni soporta texto, código, razonamiento o tool calling.
- Dominio muy restringido: entrenado exclusivamente sobre el dataset GWHS v1.0 de espigas de trigo; su generalización a otras especies, condiciones de iluminación o sensores no está evaluada.
- Precision relativamente baja en la tarea Structure (64,8 %) con 4.142 falsos positivos frente a 9.625 verdaderos positivos, lo que indica una tasa apreciable de sobre-segmentación.
- Dependencia de Detectron2 y de una versión concreta de Mask2Former (commit 9b0651c) más un parche propio, lo que complica la reproducibilidad y el mantenimiento.
- La operación CUDA `MultiScaleDeformableAttention` puede requerir compilación manual; la alternativa documentada (`MSDA = None`) puede afectar al rendimiento.
- Pesos gestionados con Git LFS: sin `git lfs pull` los archivos `.pth` no se descargan correctamente.
- Licencia MIT declarada en Hugging Face, pero no se detallan restricciones adicionales sobre el dataset GWHS v1.0 ni sobre su uso comercial; conviene verificar los términos del dataset original.
- No se han publicado datos sobre sesgos, alucinaciones (no aplica) ni evaluación en dominios fuera del conjunto de test descrito.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento activo más allá de la fecha de actualización indicada.

## Enlaces

- Hugging Face: https://huggingface.co/KevinCaffe/GWHS_BioHackthon
- Mask2Former (repositorio oficial): https://github.com/facebookresearch/Mask2Former
- Detectron2: https://github.com/facebookresearch/detectron2
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
