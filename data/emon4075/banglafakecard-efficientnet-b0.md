# emon4075/banglafakecard-efficientnet-b0

## Resumen

EfficientNet-B0 — BanglaFakeCard Photocard Authenticity Classifier es un modelo de clasificación de imágenes desarrollado por emon4075 (Md Abdullah Al Mamun Emon y colaboradores) que distingue fotocards de noticias bengalíes auténticas ("Real") de fabricadas ("Fake"). Se trata de un clasificador binario basado en la arquitectura CNN EfficientNet-B0, con 4,01 millones de parámetros y 0,40 GFLOPs, entrenado sobre el corpus BanglaFakeCard (3.962 fotocards de 19 medios), una release complementaria para ICCIT 2026.

El modelo resuelve un problema específico de desinformación visual: la detección de tarjetas gráficas falsas que imitan el formato de medios bengalíes. Su relevancia técnica radica en la metodología de evaluación: además del split aleatorio estratificado (96,28% de accuracy), el autor reporta una evaluación outlet-disjoint (medios completos reservados para test), donde el rendimiento cae al 65,4% de accuracy y 0,639 de macro-F1, evidenciando el fenómeno de shortcut learning por el que los modelos memorizan cabeceras y resoluciones de captura en lugar de aprender señales de autenticidad.

Es el modelo más ligero del benchmark y ocupa el segundo puesto en el protocolo de split aleatorio. Se distribuye con pesos en safetensors y ONNX, licencia MIT, y está pensado exclusivamente como benchmark de investigación, no para moderación automática de contenido ni verificación periodística.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN) |
| Parámetros totales | 4,01 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 RGB) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | bn, en (etiquetas de metadatos; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX (modelo de un solo archivo) |

## Arquitectura y entrenamiento

El modelo emplea EfficientNet-B0, una red neuronal convolucional con compound scaling que equilibra profundidad, anchura y resolución. La entrada es una imagen RGB de 224x224 píxeles procesada con `Resize(255)` → `CenterCrop(224)` → normalización ImageNet. La salida es una clasificación binaria: `0 = Real` (auténtica) y `1 = Fake` (fabricada). El modelo consume 0,40 GFLOPs por inferencia.

El entrenamiento se realizó sobre el corpus BanglaFakeCard (3.962 fotocards de 19 medios). La innovación metodológica clave es la inclusión de `ResolutionJitter` durante el entrenamiento y la evaluación outlet-disjoint, en la que pares completos de parodia (`KK/BK`, `DS/DES`, `PA/PU`, `JM/JO`, `CH/CB`) se reservan íntegramente para test. Esta configuración combate el shortcut learning: bajo split aleatorio, un clasificador que solo lee metadatos sin píxeles alcanza el 93,8% y un histograma de color de 16 bins el 82,6%, mientras que bajo outlet-disjoint el suelo del histograma de color es 0,682. Los pesos incluidos en el repositorio corresponden al protocolo `random` (fold `[0]`). No se especifican en la información disponible el número de tokens ni detalles de RLHF/DPO (no aplicables a un clasificador de imágenes).

## Capacidades

- Clasificación binaria de imágenes: distingue fotocards auténticas de fabricadas.
- Procesamiento de imágenes RGB a 224x224 con normalización ImageNet.
- Detección basada en convenciones visuales de branding (cabeceras, logotipos, resolución de captura).
- Evaluación robusta a cambio de medio mediante protocolo outlet-disjoint.
- Inferencia ligera (4,01 M parámetros, 0,40 GFLOPs) apta para CPU y dispositivos de borde.
- Exportación a ONNX para despliegue en runtimes no-PyTorch.
- Soporte de etiquetas en bengalí e inglés a nivel de metadatos del dataset.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Investigación en detección de desinformación visual: servir como baseline reproducible para comparar arquitecturas CNN frente a transformers de visión en el corpus BanglaFakeCard, con métricas outlet-disjoint publicadas.
- Estudio de shortcut learning: el modelo y sus métricas (caída de 0,963 a 0,654 en accuracy al pasar de split aleatorio a outlet-disjoint) permiten analizar cómo los modelos explotan sesgos de resolución y branding.
- Benchmark de clasificadores ligeros: con 4,01 M parámetros y 0,40 GFLOPs, es adecuado para comparar eficiencia frente a modelos más pesados en el mismo corpus.
- Prototipado de verificación de fotocards en entornos de investigación periodística, siempre como señal auxiliar y nunca como decisión automatizada.
- Despliegue en dispositivos de borde o CPU: el tamaño reducido y la exportación ONNX permiten ejecutar inferencia en hardware modesto para experimentos de campo.
- Docencia y reproducción académica: el repositorio incluye `inference.py` y pesos para el protocolo `random`, facilitando la replicación de resultados del paper ICCIT 2026.
- Análisis de robustez por tiers de credibilidad: permite estudiar el bajo recall en fabricaciones sin marca (Tier 3, 36,2%) frente a las branded (Tier 2, 69,2%).

## Benchmarks y rendimiento

| Protocolo | Accuracy | Macro-F1 | Balanced Acc. | ROC-AUC | Notas |
|---|---|---|---|---|---|
| Outlet-disjoint (5-fold CV) | 0,654 | 0,639 ± 0,045 | 0,652 ± 0,029 | 0,717 ± 0,016 | IC bootstrap 95%: [0,531, 0,750] |
| Random estratificado (70/15/15) | 0,9628 | 0,9628 | 0,9630 | 0,9944 | Techo por shortcut de medio visto (Δ = 0,309) |

Desglose outlet-disjoint por fold:

| Fold | Medios reservados | Macro-F1 | Balanced Acc. | ROC-AUC |
|---|---|---|---|---|
| Fold 0 | KK, BK, ST, BS | 0,672 | 0,676 | 0,731 |
| Fold 1 | DS, DES, IT, GV | 0,647 | 0,648 | 0,701 |
| Fold 2 | PA, PU, RT, XX | 0,562 | 0,610 | 0,706 |
| Fold 3 | JM, JO, JG | 0,641 | 0,641 | 0,708 |
| Fold 4 | CH, CB, SM, MB | 0,671 | 0,684 | 0,736 |

Recall por tier de credibilidad (outlet-disjoint):

| Tier | Recall | Descripción |
|---|---|---|
| Tier 1 (auténtica) | 0,665 | Fotocards de medios auténticos verificados |
| Tier 2 (fake con marca) | 0,692 | Fabricaciones con branding falso/parodia consistente |
| Tier 3 (fake sin marca) | 0,362 | Fabricaciones genéricas sin marca (XX, solo Fold 2) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (4,01 M parámetros); en la práctica, unos pocos cientos de MB incluyendo buffers de activación a 224x224.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona en CPU sin problema. Para lotes grandes, una RTX 4090 o A100 no aportan ventaja significativa por el bajo coste computacional (0,40 GFLOPs).
- Cabe en cualquier GPU de consumo, incluida GTX 1050 Ti, RTX 3050 o integradas modernas; también en dispositivos de borde y Raspberry Pi.
- Opciones de despliegue: PyTorch con `timm`, ONNX Runtime (peso `model.onnx` incluido), y exportación a TensorRT o OpenVINO para optimización.
- Latencia y throughput estimados: no se han publicado cifras concretas; por el tamaño del modelo se espera latencia de milisegundos en CPU y throughput de miles de imágenes por segundo en GPU para lotes grandes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento (outlet-disjoint) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet-B0 (este modelo) | 4,01 M | 224x224 RGB | Acc 0,654; Macro-F1 0,639 | MIT | Hugging Face |
| Otras arquitecturas del benchmark BanglaFakeCard | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de las métricas de las demás arquitecturas del benchmark (el autor indica que este modelo es el más ligero y el segundo en el split aleatorio), por lo que no es posible completar una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- Solo para benchmark de investigación: no es apto para moderación automática de contenido ni verificación periodística.
- No lee texto bengalí de los titulares: el modelo es exclusivamente de imagen y excluye OCR y fusión multimodal.
- Recall muy bajo en fabricaciones sin marca (Tier 3: 36,2%), lo que demuestra dependencia de convenciones de branding visual más que de la veracidad factual.
- Riesgo de shortcut learning: bajo split aleatorio el rendimiento es engañosamente alto (96,28%) por memorización de cabeceras y resolución de captura; el rendimiento realista es el outlet-disjoint (65,4%).
- Sesgo de resolución: las fotocards reales y falsas difieren sistemáticamente en resolución de captura, lo que puede sesgar predicciones si el dominio de despliegue difiere del corpus.
- Las imágenes del dataset son material con copyright de terceros y no se incluyen en el repositorio; el acceso académico requiere solicitud vía Harvard Dataverse (DOI: 10.7910/DVN/W8K5BE).
- Licencia MIT permite uso comercial del código y pesos, pero el modelo no está validado para producción y sus limitaciones de rendimiento lo desaconsejan.
- Solo se incluyen pesos del protocolo `random` (fold 0); no se distribuyen los cinco folds del protocolo outlet-disjoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emon4075/banglafakecard-efficientnet-b0
- Demo interactiva (Space): https://huggingface.co/spaces/emon4075/banglaphotocard-checker
- Dataset (Harvard Dataverse, DOI): https://doi.org/10.7910/DVN/W8K5BE
- Cita del corpus: BanglaFakeCard — An OCR-Annotated Corpus of Authentic and Fabricated Bengali News Photocards (ICCIT 2026)
