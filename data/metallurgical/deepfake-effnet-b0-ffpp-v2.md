# metallurgical/deepfake-effnet-b0-ffpp-v2

## Resumen

`metallurgical/deepfake-effnet-b0-ffpp-v2` es un clasificador binario de rostros reales frente a manipulados (deepfakes), desarrollado por el usuario de Hugging Face `metallurgical`. Se basa en el backbone `efficientnet_b0.ra_in1k` de la librería `timm`, con 4.050.845 parámetros, y ha sido ajustado sobre el conjunto de datos FaceForensics++ en su versión de compresión c23. Su salida es un único logit: aplicando la función sigmoide se obtiene la probabilidad de que el rostro esté manipulado, con un umbral de decisión calibrado en 0,9004.

El modelo resuelve una tarea concreta de visión por computador: clasificar recortes de rostro extraídos de fotogramas de vídeo como auténticos o falsificados. Es relevante porque los detectores de deepfakes de gran tamaño no siempre son desplegables en entornos con recursos limitados, y este clasificador de 4 millones de parámetros ofrece un punto de partida ligero con métricas publicadas en varios escenarios de compresión y resolución. No es un modelo generativo ni multimodal: no procesa texto ni audio, y su uso está estrictamente condicionado a un pipeline de detección y recorte de rostros muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (`efficientnet_b0.ra_in1k`, librería `timm`) |
| Parametros totales | 4.050.845 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea el backbone `efficientnet_b0.ra_in1k` de `timm`, una red convolucional EfficientNet-B0 preentrenada con el esquema de entrenamiento `ra_in1k` (ReaL ImageNet-1k) y posteriormente ajustada como clasificador binario de una sola salida. La cabeza produce un logit que, tras aplicar sigmoide, representa la probabilidad de manipulación del rostro. El umbral de decisión de 0,9004 se obtuvo mediante el estadístico J de Youden sobre el split de validación de FF++ c23/c40 a nivel de fotograma.

El ajuste se realizó sobre FaceForensics++ con compresión c23. El mejor epoch fue el 6 de 9, con una precisión de entrenamiento (sobre fotogramas aumentados, umbral 0,5) de 0,897, una precisión de validación a nivel de fotograma de 0,844 y un AUC de vídeo de validación de 0,964. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO, algo por otra parte esperable en un clasificador discriminativo. El preprocesado es parte integral del modelo: los rostros deben detectarse con OpenCV YuNet y recortarse siguiendo el código del proyecto (caja cuadrada ampliada ×1,3, redimensionado a 256 px, recorte central de 224 px y normalización ImageNet).

## Capacidades

- Clasificación binaria de rostros: real frente a manipulado, con salida de probabilidad vía sigmoide sobre un único logit.
- Detección de deepfakes en fotogramas individuales y agregación a nivel de vídeo (las métricas publicadas cubren ambos niveles).
- Funcionamiento bajo compresión JPEG moderada (c23) y fuerte (c40), con degradación documentada.
- Robustez parcial frente a reescalados del rostro (96 px, 64 px y 48 px con JPEG 60), con caída progresiva de métricas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión general (solo rostros recortados), audio ni generación de texto.

## Casos de uso

- Moderación de contenido en plataformas de vídeo: integrado en un pipeline que detecte rostros con YuNet y clasifique cada recorte, el modelo puede marcar fotogramas sospechosos para revisión humana. Su coste computacional de 4 millones de parámetros permite ejecutarlo en CPU a escala de miles de fotogramas por minuto.
- Verificación preliminar en flujos de autenticación de identidad: como primera capa de filtrado antes de un sistema biométrico más costoso, siempre que se combine con otras señales y no se use como evidencia única.
- Análisis forense de material audiovisual: para priorizar manualmente qué vídeos o segmentos requieren inspección pericial detallada, aprovechando las métricas a nivel de vídeo (AUC 0,979 en FF++ c23 con métodos vistos).
- Investigación académica en detección de deepfakes: como línea base ligera y reproducible con licencia MIT para comparar frente a detectores más grandes o métodos específicos.
- Monitorización de campañas de desinformación: procesado por lotes de vídeos de redes sociales para cuantificar la prevalencia de rostros manipulados, aceptando la tasa de falsos positivos documentada (FPR 0,080 a nivel de fotograma en c23).
- Sistemas embebidos o de borde: el tamaño reducido del modelo permite desplegarlo en dispositivos con poca VRAM o incluso en CPU, cubriendo escenarios donde un detector de mayor tamaño no cabría.
- Filtrado previo en pipelines de curación de datasets: para descartar automáticamente imágenes de rostros manipulados antes de entrenar otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card, todos sobre datos de test retenidos:

| Conjunto de evaluación | Nivel | Real / Fake | Accuracy | Precision | Recall | F1 | ROC-AUC | FPR | FNR |
|---|---|---|---|---|---|---|---|---|---|
| FF++ c23 test (4 métodos vistos) | fotograma | 4480 / 4480 | 0,904 | 0,917 | 0,887 | 0,902 | 0,963 | 0,080 | 0,113 |
| FF++ c23 test (4 métodos vistos) | vídeo | 140 / 560 | 0,863 | 0,996 | 0,832 | 0,907 | 0,979 | 0,014 | 0,168 |
| FF++ c40 test (compresión fuerte) | fotograma | 4480 / 4480 | 0,833 | 0,855 | 0,800 | 0,827 | 0,913 | 0,136 | 0,200 |
| FF++ c40 test (compresión fuerte) | vídeo | 140 / 560 | 0,760 | 0,985 | 0,711 | 0,826 | 0,955 | 0,043 | 0,289 |
| FF++ c23 test, reescalado 96 px + JPEG 60 | fotograma | 4480 / 4480 | 0,824 | 0,878 | 0,753 | 0,811 | 0,907 | 0,104 | 0,247 |
| FF++ c23 test, reescalado 96 px + JPEG 60 | vídeo | 140 / 560 | 0,746 | 0,995 | 0,686 | 0,812 | 0,939 | 0,014 | 0,314 |
| FF++ c23 test, reescalado 64 px + JPEG 60 | fotograma | 4480 / 4480 | 0,778 | 0,891 | 0,634 | 0,741 | 0,872 | 0,078 | 0,366 |
| FF++ c23 test, reescalado 64 px + JPEG 60 | vídeo | 140 / 560 | 0,630 | 1,000 | 0,537 | 0,699 | 0,914 | 0,000 | 0,463 |
| FF++ c23 test, reescalado 48 px + JPEG 60 | fotograma | 4480 / 4480 | 0,748 | 0,894 | 0,563 | 0,691 | 0,839 | 0,067 | 0,437 |
| FF++ c23 test, reescalado 48 px + JPEG 60 | vídeo | 140 / 560 | 0,587 | 0,993 | 0,487 | 0,654 | 0,885 | 0,014 | 0,512 |
| FaceShifter (método no visto) | fotograma | 4480 / 1120 | 0,773 | 0,365 | 0,184 | 0,245 | 0,686 | 0,080 | 0,816 |
| FaceShifter (método no visto) | vídeo | 140 / 140 | 0,529 | 0,833 | 0,071 | 0,132 | 0,708 | 0,014 | 0,929 |
| DeepFakeDetection (cross-dataset) | fotograma | 4460 / 4797 | 0,688 | 0,741 | 0,613 | 0,671 | 0,767 | 0,231 | 0,387 |
| DeepFakeDetection (cross-dataset) | vídeo | 300 / 300 | 0,672 | 0,828 | 0,433 | 0,569 | 0,792 | 0,090 | 0,567 |

Desglose por método de manipulación en el split de test de FF++ (vídeos reales frente a ese método):

| Método | Vídeos (fake) | AUC fotograma | AUC vídeo | Recall vídeo |
|---|---|---|---|---|
| Deepfakes | 140 | 0,982 | 0,993 | 0,914 |
| Face2Face | 140 | 0,977 | 0,989 | 0,886 |
| FaceSwap | 140 | 0,981 | 0,989 | 0,929 |
| NeuralTextures | 140 | 0,913 | 0,945 | 0,600 |

Tamaños de rostro detectados (lado mayor de la caja, en píxeles): en `ffpp_test_c23`, mediana de 167 px (percentiles 5 % y 95 %: 98 y 276 px); en `dfd`, mediana de 225 px (percentiles 5 % y 95 %: 104 y 293 px).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (4,05 M de parámetros, aproximadamente 16 MB de pesos), más el coste de los tensores de activación durante el forward pass de 224×224.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100, H100 y también en GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en modelos antiguos; también es viable en CPU.
- Opciones de despliegue: inferencia directa con `timm` y PyTorch; exportación a TorchScript u ONNX; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas frente a otros detectores de deepfakes. Como referencia estructural, el modelo comparte backbone con `efficientnet_b0.ra_in1k` (mismos 4,05 M de parámetros), pero no se dispone de métricas de este último en tarea de detección de deepfakes para establecer una comparación cuantitativa. Tampoco se dispone de datos de alternativas como XceptionNet ajustada en FaceForensics++ ni de detectores basados en ViT en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un único dataset de vídeos de YouTube comprimidos (FaceForensics++ c23); el rendimiento cae de forma notable en métodos no vistos (FaceShifter: recall de vídeo 0,071) y en otros datasets (DeepFakeDetection cross-dataset: AUC de vídeo 0,792, FPR 0,090).
- La precisión se degrada con compresión fuerte (c40) y con reescalados del rostro: a 48 px y JPEG 60 el recall de vídeo baja a 0,487.
- Riesgo de falsos positivos y falsos negativos no despreciable: FPR de 0,080 y FNR de 0,113 a nivel de fotograma en el escenario principal.
- No es adecuado como evidencia única en ninguna decisión; el propio autor lo advierte explícitamente.
- Depende de un preprocesado muy concreto (detección con YuNet, ampliación ×1,3, redimensionado a 256 px, recorte central de 224 px, normalización ImageNet); desviarse de este pipeline invalida las métricas publicadas.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado con vídeos de YouTube, es esperable un sesgo hacia las condiciones demográficas y de captura de ese corpus, aunque no se documenta.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metallurgical/deepfake-effnet-b0-ffpp-v2
- Matriz de confusión: https://huggingface.co/metallurgical/deepfake-effnet-b0-ffpp-v2/resolve/main/confusion_matrix.png
- Curvas ROC: https://huggingface.co/metallurgical/deepfake-effnet-b0-ffpp-v2/resolve/main/roc_curve.png
- Backbone base (`efficientnet_b0.ra_in1k` en `timm`): no se proporciona enlace directo en la información disponible.
- Paper de FaceForensics++: no se proporciona enlace en la información disponible.
- Repositorio del proyecto (código de preprocesado y evaluación): no se proporciona enlace en la información disponible.
