# ChitrankDixit/navarasa-affective-ai-weights

## Resumen

Navarasa Affective AI es un modelo de clasificación de imágenes centrado en el reconocimiento de expresiones faciales afectivas según las nueve navarasas (emociones canónicas) descritas en el *Natya Shastra* de Bharata Muni. Lo desarrolla ChitrankDixit y se publica bajo licencia MIT. El problema que aborda es la clasificación afectiva culturalmente situada: en lugar de mapear rostros a las seis emociones universales de Ekman, propone un espacio de nueve clases con raíces en la estética teatral clásica india.

Técnicamente es una red neuronal de fusión intermedia de doble flujo (`NavarasaFusionNet`): un backbone ResNet-34 preentrenado en ImageNet procesa recortes faciales de 224×224 y genera un embedding visual de 512 dimensiones, mientras un MLP consume 468 puntos faciales 3D de MediaPipe (1404 valores aplanados) y produce un embedding geométrico de 128 dimensiones. Ambos se concatenan en una representación de 640 dimensiones que alimenta un clasificador MLP de tres capas con 9 salidas.

Es relevante como pieza de investigación en computación afectiva multimodal y como ejemplo de integración de geometría facial 3D con apariencia visual, además de ofrecer explicabilidad mediante Grad-CAM. Conviene subrayar que el checkpoint publicado es una demostración: 85,42 MB, entrenado solo 3 épocas y con una precisión de validación de 0,6667 y un F1 macro de 0,2074, lo que indica un rendimiento muy desigual entre clases. No es un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN dual-stream con fusión intermedia (ResNet-34 + MLP sobre landmarks) |
| Parametros totales | no disponible (checkpoint de 85,42 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224×3 + 1404 valores de landmarks) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en coma flotante) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), checkpoint `best_navarasa_fusion.pt` |
| Clases de salida | 9 (shringara, hasya, karuna, raudra, veera, bhayanaka, bibhatsa, adbhuta, shanta) |
| Entrada visual | Recorte facial alineado 224×224×3 RGB, normalizado ImageNet |
| Entrada geométrica | 1404-d (468 landmarks 3D de MediaPipe, normalizados interoculares) |
| Hardware de inferencia | CPU y CUDA |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

`NavarasaFusionNet` sigue un esquema de fusión intermedia. El flujo visual emplea un ResNet-34 de `timm` con `num_classes=0`, es decir, sin la cabeza de clasificación original, y produce un vector de 512 dimensiones tras el pooling. El flujo geométrico es un MLP de cuatro capas (1404 → 512 → 256 → 128) con LayerNorm, activación GELU y dropout de 0,3, que consume las coordenadas 3D de 468 puntos faciales de MediaPipe FaceLandmarker, normalizadas respecto a la distancia interocular para reducir la variabilidad de escala y posición. La cabeza de fusión concatena ambos embeddings (640 dimensiones) y aplica un clasificador 640 → 256 → 64 → 9.

El checkpoint publicado corresponde a la época 3 de entrenamiento sobre un conjunto de datos compacto multi-rasa, según la model card. No se especifican el número de tokens ni de imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de aumento de datos, balanceo de clases o ajuste fino diferencial. Tampoco se documenta RLHF ni preferencias, algo esperable en un clasificador. La innovación destacable es la exposición de `layer4[-1]` del backbone para generar mapas de saliencia Grad-CAM en tiempo real, lo que permite visualizar qué regiones del rostro sustentan la predicción.

## Capacidades

- Clasificación de expresiones faciales en 9 clases afectivas (navarasas) a partir de una imagen de rostro.
- Fusión multimodal de apariencia visual (ResNet-34) y geometría facial 3D (468 landmarks de MediaPipe).
- Explicabilidad espacial mediante Grad-CAM sobre las activaciones de `layer4[-1]`.
- Inferencia en CPU y GPU, sin requisitos de acelerador dedicado.
- Integración con la aplicación Navarasa Studio (Streamlit) mediante la variable de entorno `NAVARASA_HF_MODEL_REPO`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general, audio ni modo de razonamiento.

## Casos de uso

- Investigación en computación afectiva culturalmente situada: como referencia para comparar un espacio de 9 emociones de raíz teatral india frente a taxonomías occidentales de 6 emociones, usando las predicciones y los mapas Grad-CAM como material de análisis.
- Análisis de expresividad en artes escénicas: procesar fotogramas de actuaciones de danza clásica india para estudiar la correspondencia entre gesto facial y rasa declarada por el intérprete, aprovechando la fusión de geometría y apariencia.
- Prototipado de interfaces afectivas: integrar el modelo en una demo de Streamlit o Gradio para explorar cómo responde a rostros de distintas personas, siempre como experimento y no como decisión automatizada.
- Docencia y divulgación sobre fusión multimodal: el código y los pesos sirven para explicar en un curso cómo se combinan un backbone CNN y un MLP sobre landmarks, y cómo se interpreta un Grad-CAM.
- Evaluación comparativa de pipelines de detección facial: usar MediaPipe FaceLandmarker como extractor de geometría y medir el impacto de la calidad del recorte y la alineación en la precisión de clasificación.
- Generación de datasets etiquetados de forma asistida: preetiquetar grandes volúmenes de imágenes de rostros para revisión humana posterior, dado el bajo coste de inferencia en CPU y el tamaño reducido del checkpoint.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas de validación del checkpoint de demostración.

| Metrica | Valor |
|---|---|
| Epoca guardada | 3 |
| Precision de validacion | 0,6667 |
| F1 macro de validacion | 0,2074 |
| Tamaño del checkpoint | 85,42 MB |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni equivalentes de visión como FER2013 o AffectNet) en la información disponible. La brecha entre precisión (0,6667) y F1 macro (0,2074) sugiere un fuerte desequilibrio de clases y un rendimiento deficiente en varias de las nueve rasas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 para el checkpoint de 85,42 MB; en la práctica, unos pocos cientos de MB adicionales por los buffers de activación de ResNet-34 a 224×224.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo funciona igualmente en CPU, que es el modo documentado como suficiente.
- Cabe en cualquier GPU de consumo: GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, así como en portátiles integrados con CPU moderna.
- Opciones de despliegue: PyTorch nativo, TorchScript o exportación a ONNX para servir con ONNX Runtime; la aplicación de referencia es un contenedor Streamlit (Navarasa Studio). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera del orden de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Navarasa Affective AI (este) | no disponible (85,42 MB) | Imagen 224×224 + 468 landmarks | Val acc 0,6667, F1 macro 0,2074 (9 clases) | MIT | Hugging Face |
| ResNet-34 ImageNet (baseline) | 21,8 M | Imagen 224×224 | Top-1 ImageNet ~73 % | BSD-3 / pesos con licencia propia | torchvision, timm |
| Modelos FER de 7 emociones (p. ej. variantes basadas en ResNet o ViT) | variable | Imagen de rostro | Depende del dataset (FER2013, AffectNet) | variable | Hugging Face, repositorios académicos |
| MediaPipe FaceLandmarker (solo geometría) | no disponible | Imagen de rostro | No clasifica emociones, extrae 468 landmarks | Apache 2.0 | Google MediaPipe |

La comparación directa es limitada porque la taxonomía de 9 rasas no coincide con los conjuntos de 6 o 7 emociones habituales, por lo que las métricas no son trasladables. El modelo se distingue por la fusión explícita de geometría 3D y apariencia, y por el Grad-CAM integrado.

## Limitaciones y advertencias

- Checkpoint de demostración: solo 3 épocas y un F1 macro de 0,2074, lo que indica que varias clases se predicen mal o casi nunca.
- Dataset de entrenamiento no documentado: se desconoce su tamaño, composición demográfica y balance de clases, lo que impide evaluar sesgos.
- Riesgo elevado de sesgo demográfico y cultural: los landmarks de MediaPipe y el backbone ImageNet pueden comportarse de forma distinta según edad, tono de piel, género, iluminación y presencia de adornos o maquillaje.
- Alucinación en sentido clasificatorio: el modelo siempre emite una de las 9 clases, incluso ante rostros neutros, borrosos u ocluidos, sin umbral de confianza documentado.
- Dependencia de un pipeline externo: requiere detección y alineación facial previa y la extracción de 468 landmarks con MediaPipe; errores en ese paso degradan la predicción.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no puede usarse para generación, razonamiento ni tool calling.
- Uso comercial: la licencia MIT permite uso comercial, pero el rendimiento actual desaconseja cualquier despliegue en producción sin reentrenamiento y validación propios.
- Falta de documentación sobre calibración de probabilidades y sobre el preprocesado exacto de normalización interocular, lo que complica la reproducibilidad.
- Fecha de creación del repositorio poco habitual (2026-11-28), lo que conviene verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChitrankDixit/navarasa-affective-ai-weights
- Perfil del autor: https://huggingface.co/ChitrankDixit
- MediaPipe FaceLandmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- `timm` (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Grad-CAM (referencia metodológica): https://arxiv.org/abs/1610.02391
- No se han encontrado en la información proporcionada enlaces a paper, blog, repositorio de código o demo adicionales.
