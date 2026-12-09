# dronefreak/bdd100k-period-resnet18

## Resumen

El modelo `dronefreak/bdd100k-period-resnet18` es un clasificador de imágenes basado en ResNet-18, afinado por el usuario dronefreak para la tarea de clasificación del momento del día (period) en escenas de conducción del dataset BDD100K. Distingue cuatro clases: daytime (día), night (noche), dawn or dusk (amanecer o atardecer) y unknown (desconocido), a partir del atributo `attributes.timeofday` de BDD100K. Con 11,19 millones de parámetros, es un modelo compacto orientado a eficiencia, no a máxima precisión.

La relevancia práctica del modelo reside en su papel como componente auxiliar en pipelines de conducción autónoma: conocer la iluminación de la escena permite activar modelos especializados, ajustar umbrales de detección o condicionar la exposición de cámaras. El modelo forma parte del proyecto BDD100K-Toolkit, un conjunto de herramientas limpio de dependencias para preparar el dataset, entrenar y evaluar con las mismas métricas y particiones.

La tarea es no oficial: el autor indica que sigue el dataset de Kaggle del mismo nombre. El modelo se distribuye con licencia Apache 2.0, en formato safetensors y como checkpoint de PyTorch, y se integra en el ecosistema `timm` mediante `hf-hub`. Su tamaño de repositorio es de 0,1 GB, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales), base `timm/resnet18.a1_in1k` |
| Parametros totales | 11.188.164 (11,19 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser una CNN de 11 M, FP16/INT8 son viables con herramientas estándar) |
| Idiomas soportados | no aplica (clasificación de imágenes; las etiquetas están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos publicados); `best.pt` disponible vía `hf_hub_download` |
| Tarea | Clasificación de imágenes (4 clases de momento del día) |
| Framework | `timm` (PyTorch) |
| Tamaño del repositorio | 0,1 GB |
| Dataset de entrenamiento | `dronefreak/BDD100K-Period-Classification` |
| Entrada | Tamaño, media y desviación típica definidos en `config.json` (`pretrained_cfg`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estándar, una red neuronal convolucional con bloques residuales, tomada del checkpoint preentrenado en ImageNet-1k `timm/resnet18.a1_in1k` y afinada para la clasificación de cuatro clases. El modelo cuenta con 11,19 millones de parámetros y produce una salida de 4 logits que se normalizan con softmax para obtener probabilidades por clase. La configuración de preprocesado (tamaño de entrada, media y desviación típica) y los nombres de las etiquetas se leen desde `config.json` a través de `model.pretrained_cfg`.

El autor no detalla en la model card el número de tokens ni la composición exacta del dataset de entrenamiento, más allá de que deriva del campo `attributes.timeofday` de BDD100K. El checkpoint original de entrenamiento (`best.pt`) incluye pesos EMA (media móvil exponencial) y metadatos de entrenamiento, y está disponible mediante descarga directa desde el Hub. No se documentan técnicas de RLHF, DPO ni innovaciones arquitectónicas adicionales; se trata de un fine-tuning supervisado convencional sobre una CNN preentrenada.

## Capacidades

- Clasificación de imágenes en cuatro clases de momento del día: daytime, night, dawn or dusk y unknown.
- Salida de probabilidades por clase mediante softmax, lo que permite umbralizar la confianza y descartar predicciones dudosas.
- Integración directa con `timm` mediante `timm.create_model("hf-hub:dronefreak/bdd100k-period-resnet18", pretrained=True)`.
- Preprocesado autoconfigurado: tamaño de entrada, media, desviación típica y nombres de etiquetas se obtienen del `pretrained_cfg`.
- Inferencia sobre imágenes RGB individuales; no soporta vídeo nativo, aunque puede aplicarse fotograma a fotograma.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Preprocesado en pipelines de conducción autónoma: clasificar cada fotograma como día, noche o crepúsculo para enrutar la imagen a detectores especializados por iluminación (por ejemplo, un detector entrenado para escenas nocturnas) y mejorar la precisión global del sistema.
- Ajuste automático de exposición y parámetros de cámara: usar la predicción de periodo para modificar la ganancia, el tiempo de exposición o el balance de blancos en sistemas de captura embarcados, reduciendo imágenes sobreexpuestas o subexpuestas.
- Filtrado y curación de datasets: etiquetar automáticamente grandes volúmenes de imágenes de conducción con su momento del día para construir subconjuntos equilibrados de entrenamiento o validación, dado su bajo coste computacional (11 M de parámetros).
- Control de calidad en anotación: detectar discrepancias entre la etiqueta `timeofday` registrada y la predicción del modelo, señalando imágenes candidatas a revisión manual; la clase unknown, con solo 35 imágenes de test, es especialmente propensa a errores.
- Telemetría y análisis de flotas: procesar imágenes de vehículos conectados para generar estadísticas de operación por franja horaria (porcentaje de kilómetros nocturnos, distribución de condiciones de luz) sin enviar los datos a un servicio externo.
- Despliegue en dispositivos de borde: al ser una CNN de 11,19 M de parámetros y 0,1 GB de repositorio, cabe en GPUs de consumo, Jetson o incluso CPU, lo que permite clasificación en tiempo real a bordo sin conexión.
- Módulo auxiliar en sistemas de alerta: condicionar la activación de asistentes de visión nocturna o de advertencias de fatiga según el periodo detectado, usando la probabilidad de la clase como señal de confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` (10.000 imágenes) del dataset `dronefreak/BDD100K-Period-Classification`. No están verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 93,32 % |
| Macro F1 | 80,50 % |
| Balanced accuracy | 76,72 % |
| Macro precision | 85,87 % |
| Macro recall | 76,72 % |

Rendimiento por clase en el split de test:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| dawn or dusk | 64,77 % | 52,70 % | 58,11 % | 778 |
| daytime | 93,42 % | 95,63 % | 94,51 % | 5.258 |
| night | 97,78 % | 98,57 % | 98,17 % | 3.929 |
| unknown | 87,50 % | 60,00 % | 71,19 % | 35 (pocas) |

El autor publica además un model zoo con otros modelos evaluados sobre la misma partición; los más destacados por top-1 son TinyViT-21M (94,01 % top-1, 83,19 % macro F1) y EfficientViT-L1 (93,98 % top-1, 82,68 % macro F1). Este ResNet-18 no figura en esa tabla comparativa del model zoo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una sola imagen; en FP16, unos pocos cientos de MB. El checkpoint ocupa 0,1 GB en el repositorio.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, T4, L4 y GPUs integradas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1 GB de VRAM; también es viable en CPU y en dispositivos embebidos como Jetson Nano o Raspberry Pi con aceleración adecuada.
- Opciones de despliegue: `timm` + PyTorch (vía `hf-hub`), exportación a ONNX u OpenVINO para inferencia en CPU, TensorRT para GPU, y TorchScript. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo (11,19 M de parámetros), se espera una latencia de milisegundos por imagen en GPU moderna, pero el autor no publica mediciones.

## Comparativa con modelos similares

Comparación con alternativas del mismo model zoo del autor, evaluadas sobre el mismo split de test:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| EfficientViT-B2 | 93,92 % | 82,53 % | 78,88 % | 87,49 % |
| RepViT-M2.3 | 93,89 % | 82,35 % | 78,49 % | 87,72 % |
| Este modelo (ResNet-18) | 93,32 % | 80,50 % | 76,72 % | 85,87 % |

En términos de parámetros, este ResNet-18 (11,19 M) es más pequeño que TinyViT-21M (21 M) y EfficientViT-L1, pero rinde ligeramente por debajo en todas las métricas agregadas. La diferencia más notable está en la clase dawn or dusk, donde el modelo obtiene un F1 de 58,11 %, lo que sugiere que las arquitecturas ViT y los modelos más recientes manejan mejor la ambigüedad del crepúsculo. La licencia Apache 2.0 es común a la mayoría de alternativas; no se dispone de datos de licencia de todos los modelos del model zoo en la información proporcionada.

## Limitaciones y advertencias

- La tarea es no oficial y sigue el dataset de Kaggle del mismo nombre; no es una tarea canónica de BDD100K, lo que dificulta la comparación con literatura publicada.
- El rendimiento en la clase dawn or dusk es bajo (F1 de 58,11 %, recall de 52,70 %): el modelo confunde con frecuencia el crepúsculo con día o noche, lo que limita su uso en esa franja horaria.
- La clase unknown tiene solo 35 imágenes de test, por lo que sus métricas (F1 de 71,19 %) son estadísticamente poco fiables y el modelo probablemente no generalice bien a esa categoría.
- La accuracy global de 93,32 % está inflada por el desequilibrio de clases (daytime y night suman más del 90 % del test); conviene usar macro F1 o balanced accuracy como métrica principal.
- Los resultados no están verificados de forma independiente (`verified: false`); proceden del autor y del toolkit asociado.
- Riesgo de alucinación no aplica en el sentido de los modelos de lenguaje, pero sí existe riesgo de clasificación errónea en condiciones de iluminación mixta, túneles, sombras intensas o imágenes con poca visibilidad.
- No se documentan sesgos geográficos o demográficos del dataset BDD100K en la model card; BDD100K se recogió principalmente en Estados Unidos, lo que puede limitar la generalización a otras regiones.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda revisar las condiciones del dataset subyacente BDD100K, que tiene sus propias restricciones de uso.
- El modelo no incluye detección de objetos ni segmentación; es exclusivamente un clasificador de imagen completa, por lo que no debe usarse para localizar objetos en la escena.
- No se publican mediciones de latencia ni de robustez frente a perturbaciones (lluvia, nieve, desenfoque), lo que impide garantizar su comportamiento en producción sin una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-resnet18
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Modelo base: https://huggingface.co/timm/resnet18.a1_in1k
- Paper de ResNet (Deep Residual Learning for Image Recognition): https://arxiv.org/abs/1512.03385
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
- Demo (vídeo de predicciones): https://huggingface.co/dronefreak/bdd100k-period-resnet18/resolve/main/assets/demo_banner.mp4
