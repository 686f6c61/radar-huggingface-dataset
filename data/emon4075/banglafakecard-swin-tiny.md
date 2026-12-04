# emon4075/banglafakecard-swin-tiny

## Resumen

El modelo `emon4075/banglafakecard-swin-tiny` es un clasificador de imágenes binario (Real vs. Fake) especializado en fotocards de noticias bengalíes, desarrollado por Md Abdullah Al Mamun Emon y colaboradores como parte del corpus BanglaFakeCard, un benchmark académico presentado para ICCIT 2026. Se trata de un fine-tuning del backbone Swin-Tiny (`swin_tiny_patch4_window7_224`) sobre 3.962 fotocards procedentes de 19 medios de comunicación bengalíes, con el objetivo de detectar tarjetas de noticias fabricadas o de parodia.

El modelo resuelve un problema concreto de verificación visual: distinguir entre fotocards auténticas de medios verificados y fabricaciones que imitan el branding de esos medios. Su principal aportación metodológica es la evaluación *outlet-disjoint*, en la que se retienen pares completos de medios (auténtico/parodia) para evitar que el modelo aprenda atajos basados en la resolución de captura o en los logotipos de cabecera, un sesgo documentado en el corpus.

Con 27,52 millones de parámetros y 4,51 GFLOPs, es un modelo ligero orientado a investigación, no a producción. Su rendimiento es modesto bajo evaluación rigurosa (Macro-F1 de 0,677 en outlet-disjoint) frente al techo artificial del split aleatorio (0,956), lo que refleja la dificultad real del problema. La licencia es MIT y los pesos se distribuyen en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (Vision Transformer con ventanas desplazadas), `swin_tiny_patch4_window7_224` |
| Parametros totales | 27,52 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 224x224 RGB) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | bn, en (metadatos; el modelo no procesa texto, solo imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y ONNX single-file (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo es un Swin-Tiny preentrenado en ImageNet y fine-tuneado como clasificador binario de dos clases (`0 = Real`, `1 = Fake`). La entrada se procesa con `Resize(255)` → `CenterCrop(224)` → normalización ImageNet. Se incluyen dos conjuntos de pesos: uno entrenado con protocolo *outlet-disjoint* (validación cruzada de 5 folds) y otro con split aleatorio estratificado 70/15/15 (un solo fold).

El entrenamiento incorpora `ResolutionJitter` para mitigar el atajo de resolución de captura, un sesgo documentado en el corpus: un clasificador que solo lee metadatos (cero píxeles) alcanza el 93,8% en split aleatorio, y un histograma de color de 16 bins llega al 82,6%. Bajo outlet-disjoint, el suelo del histograma de color cae al 0,682, lo que sitúa el rendimiento del modelo (0,677 Macro-F1) prácticamente al nivel de un baseline trivial de color, un dato crítico para interpretar sus resultados. No se documenta el uso de RLHF, DPO ni datos de texto; el corpus excluye explícitamente OCR y fusión multimodal.

## Capacidades

- Clasificación de imágenes binaria: distingue fotocards auténticas de fabricadas.
- Detección de branding falso o de parodia en tarjetas de noticias bengalíes.
- Evaluación robusta a cambio de medio (outlet-disjoint) gracias al entrenamiento con `ResolutionJitter`.
- Procesamiento de imágenes RGB a 224x224 con normalización estándar ImageNet.
- Exportación a ONNX para despliegue en entornos sin PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No realiza OCR ni lee el texto bengalí de los titulares (excluido del benchmark).
- Capacidades multilingües limitadas a los metadatos; el modelo no procesa lenguaje.

## Casos de uso

- Investigación académica en detección de desinformación visual: el modelo sirve como baseline reproducible para comparar arquitecturas (ResNet-50, ViT, etc.) bajo protocolos outlet-disjoint en el corpus BanglaFakeCard.
- Auditoría de sesgos en datasets de noticias: permite cuantificar cuánto del rendimiento aparente se debe a atajos de resolución o branding, usando el suelo del histograma de color como referencia.
- Docencia en visión por computador: ejemplo práctico de fine-tuning de Swin-Tiny con protocolos de validación estrictos y análisis de shortcut learning.
- Prototipado de verificación de fotocards en entornos de investigación periodística, siempre como señal auxiliar y nunca como decisión automática.
- Evaluación comparativa de técnicas de mitigación de atajos (jitter de resolución, splits disjuntos) sobre un corpus controlado.
- Desarrollo de demos interactivas de clasificación de imágenes con ONNX Runtime en entornos sin GPU, dado el reducido tamaño del modelo (27,52 M parámetros, 4,51 GFLOPs).

## Benchmarks y rendimiento

| Protocolo | Accuracy | Macro-F1 | Balanced Acc. | ROC-AUC | Notas |
|---|---|---|---|---|---|
| Outlet-Disjoint (5-Fold CV) | 0,686 | 0,677 ± 0,134 | 0,687 ± 0,124 | 0,756 ± 0,116 | IC bootstrap 95%: [0,564, 0,782] |
| Random Stratified (70/15/15) | 0,9560 | 0,9560 | 0,9565 | 0,9945 | Techo por atajo de medio (Δ = 0,270) |

Desglose por fold (outlet-disjoint):

| Fold | Medios retenidos | Macro-F1 | Balanced Acc. | ROC-AUC |
|---|---|---|---|---|
| Fold 0 | KK, BK, ST, BS | 0,738 | 0,744 | 0,795 |
| Fold 1 | DS, DES, IT, GV | 0,529 | 0,552 | 0,600 |
| Fold 2 | PA, PU, RT, XX | 0,581 | 0,603 | 0,754 |
| Fold 3 | JM, JO, JG | 0,668 | 0,669 | 0,715 |
| Fold 4 | CH, CB, SM, MB | 0,869 | 0,867 | 0,918 |

Recall por nivel de credibilidad (outlet-disjoint):

| Nivel | Recall | Descripción |
|---|---|---|
| Tier 1 (auténtico) | 0,757 | Fotocards de medios verificados |
| Tier 2 (falso con marca) | 0,671 | Fabricaciones con branding falso consistente |
| Tier 3 (falso sin marca) | 0,330 | Fabricaciones genéricas sin marca (solo fold 2, medio XX) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (27,52 M parámetros); menos de 500 MB en FP16 o INT8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 o superior) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: ONNX Runtime (pesos ONNX incluidos), PyTorch con `timm`, y el helper `inference.py` del repositorio. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Macro-F1 outlet-disjoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banglafakecard-swin-tiny | 27,52 M | 224x224 RGB | 0,677 | MIT | Hugging Face (este repo) |
| ResNet-50 (referencia del benchmark) | No disponible | 224x224 RGB | No disponible (empatado en F1/Acc en split aleatorio) | No disponible | No disponible |
| Clasificador de metadatos (baseline) | 0 | N/A | No disponible | N/A | Baseline del paper |
| Histograma de color 16 bins (baseline) | 0 | N/A | 0,682 (suelo) | N/A | Baseline del paper |

El autor indica que el modelo es el número 3 en outlet-disjoint (top Transformer) y número 3 en split aleatorio, empatado en F1/Acc con ResNet-50. No se proporcionan los resultados completos del resto de modelos del benchmark.

## Limitaciones y advertencias

- Solo para investigación: el autor lo declara explícitamente no apto para moderación automática de contenido ni verificación periodística.
- No lee texto: el modelo es solo imagen; no realiza OCR ni interpreta titulares bengalíes, lo que limita su utilidad en verificación factual.
- Recall bajo en fabricaciones sin marca (Tier 3: 0,330): depende de convenciones de branding visual, no de la veracidad del contenido.
- Rendimiento cercano al baseline trivial: el Macro-F1 outlet-disjoint (0,677) es prácticamente igual al suelo del histograma de color (0,682), lo que sugiere que el modelo apenas supera señales de color simples en evaluación estricta.
- Alta varianza entre folds: Macro-F1 oscila entre 0,529 (fold 1) y 0,869 (fold 4), con desviación de ±0,134.
- Sesgo de dataset: cada medio es 100% real o 100% falso, y las resoluciones de captura difieren sistemáticamente, lo que favorece atajos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí de falsos positivos/negativos con confianza mal calibrada fuera de la distribución de entrenamiento.
- Licencia MIT permite uso comercial, pero las imágenes del corpus son material con copyright de terceros y no se incluyen; el acceso académico requiere solicitud vía Harvard Dataverse (DOI: 10.7910/DVN/W8K5BE).
- Fecha de creación del repositorio (2026-11-30) y escasez de descargas/likes (0/0) indican un modelo recién publicado y sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emon4075/banglafakecard-swin-tiny
- Demo interactiva (Space): https://huggingface.co/spaces/emon4075/banglaphotocard-checker
- Dataset en Harvard Dataverse: https://doi.org/10.7910/DVN/W8K5BE
