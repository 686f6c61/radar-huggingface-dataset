# Ambarella/RetinaFace

## Resumen

RetinaFace es un detector de caras de una sola etapa (single-stage) que combina un backbone convolucional con aprendizaje multitarea para predecir simultáneamente cajas delimitadoras de caras, puntos clave faciales (landmarks) y características contextuales. El modelo original se publicó en el artículo "RetinaFace: Single-Shot Multi-Level Face Localisation in the Wild" (arXiv:1905.00641), y esta ficha corresponde a una conversión distribuida por Ambarella con backbone ResNet-50.

La versión publicada por Ambarella está orientada a la inferencia en los aceleradores de visión de la compañía (SoCs N1-655, X7, CV7, CV72 y CV75) mediante su SDK Cooper 3.0.0 y Cooper Foundry 3.0. El repositorio incluye pesos binarios optimizados para cada dispositivo, además de la configuración de referencia (entrada 3x640x640, entrenamiento sobre WIDER FACE).

Su relevancia práctica radica en que RetinaFace-ResNet50 ofrece un equilibrio entre precisión de detección y coste computacional, lo que lo hace adecuado para autenticación, videovigilancia e interacción persona-máquina en dispositivos con recursos limitados. No obstante, la información disponible sobre esta conversión concreta es escasa: no se publican parámetros totales, licencia ni resultados de benchmarks propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN single-stage (RetinaFace) con backbone ResNet-50 y cabezas multitarea (detección, landmarks, contexto) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | Amba_optimized y Activation_fp16 (formatos binarios propietarios por dispositivo) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | binarios propietarios (.bin) para N1-655, X7, CV7, CV72 y CV75; librería pytorch declarada en el repo |

## Arquitectura y entrenamiento

RetinaFace es un detector de caras de una sola etapa que emplea un backbone convolucional (en esta versión, ResNet-50) y cabezas de predicción multinivel con Feature Pyramid Network. Sobre cada nivel de la pirámide predice tres tipos de salida de forma conjunta: clasificación de cara/no cara, regresión de cajas delimitadoras y regresión de cinco puntos clave faciales (landmarks). El entrenamiento multitarea con supervisión adicional de landmarks y de información contextual (partes de la cara) es una de las innovaciones del artículo original, y permite mejorar la localización en escenarios no controlados ("in the wild").

El modelo se entrena sobre el conjunto de datos WIDER FACE, según indica la model card, con resolución de entrada 3x640x640. No se especifican en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino adicionales como RLHF o DPO (no aplicables a un detector de visión). Tampoco se detallan innovaciones específicas de la conversión de Ambarella más allá de la optimización para sus aceleradores (Amba_optimized) y la variante con activaciones en fp16.

## Capacidades

- Detección de caras en imágenes: localización de cajas delimitadoras con puntuación de confianza.
- Localización de landmarks faciales: predicción de cinco puntos clave por cara.
- Predicción de características contextuales de la cara (partes faciales) como salida auxiliar del modelo multitarea.
- Procesamiento de imágenes a resolución 3x640x640.
- Inferencia optimizada en aceleradores de visión de Ambarella (N1-655, X7, CV7, CV72, CV75) mediante Cooper SDK.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe, al no ser un modelo de lenguaje.
- No se documentan capacidades de visión más allá de la detección y localización facial (no hay descripción de imágenes, OCR ni segmentación).

## Casos de uso

- Autenticación biométrica en dispositivos: el modelo detecta la cara y localiza los cinco landmarks, lo que permite alinear el rostro antes de compararlo con una plantilla almacenada; su coste computacional moderado con ResNet-50 lo hace viable en dispositivos embebidos con acelerador de visión.
- Videovigilancia y análisis de aforo: al ser un detector single-stage, procesa fotogramas de vídeo con baja latencia y puede contar y localizar personas en escenas con múltiples caras, integrándose en pipelines de cámaras conectadas a SoCs Ambarella.
- Interacción persona-máquina: la localización de landmarks permite estimar la orientación de la cabeza o el parpadeo para interfaces gestuales o de seguimiento de mirada en quioscos y terminales.
- Preprocesado para reconocimiento facial: las cajas y landmarks generados sirven como etapa de detección y alineación previa a un modelo de reconocimiento (embedding) en un pipeline de verificación de identidad.
- Control de acceso en entornos industriales o de oficina: detección en tiempo real sobre flujos de cámara para registrar entradas y salidas, con despliegue en los dispositivos N1-655 o CV7/CV72/CV75 soportados por el SDK Cooper.
- Anonimización de vídeo: detección de todas las caras presentes en un fotograma para aplicar desenfoque o pixelado antes de almacenar o publicar el material, reduciendo el riesgo de exposición de datos personales.
- Análisis de imágenes en movilidad: integración en cámaras inteligentes o sistemas de automoción con SoC Ambarella para detectar ocupantes o peatones en el campo de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (AP, mAP) sobre WIDER FACE ni comparativas cuantitativas con otras variantes de RetinaFace o detectores alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeño (del orden de decenas de MB por variante binaria), pero no se confirma el tamaño exacto de los pesos.
- GPU recomendadas: el modelo está optimizado para los aceleradores de visión de Ambarella (N1-655, X7, CV7, CV72, CV75). Para ejecución en GPU convencional se dispone de la implementación de referencia en PyTorch (biubug6/Pytorch_Retinaface), que puede correr en GPUs NVIDIA de gama media como RTX 3060 o superiores; no se especifican requisitos mínimos.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del repositorio (0,1 GB) y el backbone ResNet-50, aunque no se documenta VRAM exacta.
- Opciones de despliegue: Cooper SDK 3.0.0 y Cooper Foundry 3.0 para los SoCs Ambarella; PyTorch para la implementación de referencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaFace-ResNet50 (Ambarella) | ResNet-50 | Detección de caras + landmarks | 3x640x640 | no disponible | Hugging Face (Ambarella/RetinaFace) |
| RetinaFace (implementación original, biubug6) | ResNet-50 / MobileNet | Detección de caras + landmarks | 3x640x640 | no disponible en la información | GitHub (biubug6/Pytorch_Retinaface) |
| MTCNN | CNN ligera | Detección + landmarks | variable | no disponible en la información | Ampliamente disponible en librerías (p. ej. facenet-pytorch) |
| YOLOv5-face | CSPDarknet | Detección de caras + landmarks | variable | GPL-3.0 (según versión) | GitHub (deepcam-cn/yolov5-face) |

La comparativa se basa en conocimiento general de la categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada para esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como detector entrenado sobre WIDER FACE, es previsible que el rendimiento varíe según condiciones de iluminación, oclusión, pose y diversidad demográfica, pero no hay datos que lo confirmen.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos; sí existe riesgo de falsos positivos y falsos negativos en la detección, sin métricas publicadas para cuantificarlo.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); no se especifica el rango de resoluciones soportadas más allá de la entrada 3x640x640.
- Restricciones de licencia para uso comercial: la licencia no está disponible en la información proporcionada; debe verificarse antes de cualquier uso comercial, especialmente por la dependencia de los binarios propietarios de Ambarella y del SDK Cooper.
- Caveats para producción: los pesos publicados son binarios optimizados para SoCs Ambarella concretos, por lo que no son directamente utilizables en GPU convencional sin recurrir a la implementación de referencia en PyTorch. No se documentan métricas de precisión ni latencia, lo que impide validar el rendimiento en producción sin pruebas propias. El modelo está orientado exclusivamente a detección y localización facial, no a reconocimiento de identidad ni a descripción de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/Ambarella/RetinaFace
- Artículo original (arXiv): https://arxiv.org/abs/1905.00641
- Implementación de referencia (GitHub): https://github.com/biubug6/Pytorch_Retinaface
- Pesos originales (Google Drive): https://drive.google.com/file/d/14KX6VqF69MdSPk3Tr9PlDYbq7ArpdNUW/view?usp=drive_link
- Dataset WIDER FACE: http://shuoyang1213.me/WIDERFACE/
