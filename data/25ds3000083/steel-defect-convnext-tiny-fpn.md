# 25DS3000083/steel-defect-convnext-tiny-fpn

## Resumen

steel-defect-convnext-tiny-fpn es un modelo de segmentación semántica diseñado para detectar y delimitar defectos superficiales en tiras de acero. Lo desarrolla el usuario 25DS3000083 y se publica en Hugging Face bajo licencia MIT. El modelo resuelve un problema clásico de inspección industrial automatizada: dado un escaneo en escala de grises de una banda de acero, asignar a cada píxel una de cinco clases (fondo más cuatro tipos de defecto, defect_a a defect_d). Es relevante porque demuestra cómo una arquitectura moderna de visión (ConvNeXt-Tiny como encoder con un decodificador FPN) puede adaptarse a un dominio industrial muy específico con un presupuesto de parámetros contenido.

La arquitectura combina un encoder ConvNeXt-Tiny preentrenado de timm, adaptado a un stem de un solo canal (escala de grises), con un decodificador Feature Pyramid Network. La entrada tiene una geometría fija de 128x800 píxeles y la salida es un mapa de 5 canales con softmax por píxel. El modelo tiene 29.809.637 parámetros y un tamaño de repositorio de 0,1 GB, lo que lo hace muy ligero para despliegue en entornos de producción con recursos limitados.

El modelo se entrenó sobre el conjunto de datos de la competición industrial-surface-defect-detection de Kaggle, con máscaras codificadas en RLE y sin solapamiento entre defectos en entrenamiento. Declara un Macro Dice de validación de 0,6655 en la época 18. Está pensado para integrarse en pipelines de inspección visual con preprocesado y postprocesado específicos incluidos en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ConvNeXt-Tiny (encoder) + FPN (decoder), segmentación semántica |
| Parametros totales | 29.809.637 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada fija 128x800 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (library_name: pytorch) |

## Arquitectura y entrenamiento

El modelo es un segmentador semántico totalmente convolucional. El encoder es un ConvNeXt-Tiny de timm (identificador `tu-convnext_tiny`), integrado mediante segmentation-models-pytorch, con el stem modificado para aceptar una única canal de entrada en escala de grises. Sobre las características multiescala del encoder se monta un decodificador FPN que produce un mapa de 5 canales; el canal 0 corresponde al fondo y los canales 1 a 4 a los defectos defect_a, defect_b, defect_c y defect_d. La salida se normaliza con softmax por píxel.

El entrenamiento se realizó sobre el dataset de la competición industrial-surface-defect-detection de Kaggle: imágenes de tiras de acero en escala de grises de 128x800 píxeles, con máscaras RLE y cuatro clases de defecto sin solapamiento (cada píxel pertenece exactamente a una clase). Se aplicó aumento de datos compatible con flip TTA (test-time augmentation horizontal y vertical). No se especifican en la información disponible el número de tokens ni el volumen exacto del dataset, ni si hubo etapas de refinamiento tipo RLHF (no aplicable en visión). La innovación destacable es el pipeline de postprocesado "strip-gated" en dos etapas, que filtra las predicciones mediante un umbral de compuerta y un segundo umbral de etapa, incluido en el repositorio junto con el preprocesado alineado con el entrenamiento.

## Capacidades

- Segmentación semántica densa de defectos superficiales en tiras de acero, con cinco clases por píxel.
- Detección y delimitación de cuatro tipos de defecto (defect_a a defect_d) más la clase fondo.
- Preprocesado integrado: normalización con media 0,346981 y desviación típica 0,188422, y redimensionado a 128x800.
- Test-time augmentation (TTA) por volteo horizontal y vertical (`tta="hv"`), integrada en la función `predict_probs`.
- Postprocesado "strip-gated" en dos etapas con umbrales configurables (gate_threshold, stage2_threshold, min_area).
- Salida de probabilidades por píxel (tensor de forma 5 x H x W) y máscaras binarias por defecto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Inspección visual en línea de producción de acero: el modelo procesa escaneos de banda en escala de grises y devuelve máscaras por píxel de cada defecto, lo que permite señalizar tramos defectuosos en tiempo real con un coste computacional bajo (29,8 M de parámetros).
- Control de calidad automatizado en laminación en frío: integrado en una cámara lineal que captura tiras de 128x800, el modelo clasifica cada píxel y el postprocesado strip-gated descarta falsos positivos antes de activar alarmas.
- Clasificación y trazabilidad de defectos por tipo: al separar defect_a a defect_d, permite registrar estadísticas por categoría de defecto y correlacionarlas con parámetros del proceso (temperatura, velocidad de laminación).
- Preetiquetado asistido para anotadores humanos: las máscaras generadas sirven como propuesta inicial que los operarios revisan, reduciendo el coste de crear nuevos datasets etiquetados en dominio industrial.
- Detección de defectos en materiales similares tras fine-tuning: al ser un modelo ligero con licencia MIT, se puede reentrenar el decoder o el encoder completo sobre otras superficies metálicas con presupuesto de GPU consumer.
- Despliegue en el borde (edge): con 0,1 GB de pesos y entrada fija de 128x800, cabe en GPUs de gama baja o en dispositivos con acelerador integrado para inspección in situ sin conexión a la nube.
- Monitorización de deriva del proceso: al ejecutarse por lotes sobre imágenes históricas, permite comparar la tasa de defectos entre turnos o líneas y detectar cambios en la calidad de producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Metrica | Valor | Conjunto | Verificado |
|---|---|---|---|---|
| Segmentación de imágenes | Macro Dice | 0,6654659038690922 | Validación (época 18) | No |

No se han publicado resultados de benchmarks adicionales (mIoU, precisión por clase, latencia o throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una imagen de 128x800 (29,8 M de parámetros, unos 120 MB de pesos); en FP16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, RTX 3050 o superior es suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por imagen.
- Opciones de despliegue: PyTorch nativo con el `hf_model.py` incluido en el repositorio; exportación a TorchScript u ONNX no documentada pero viable al ser una CNN estándar. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Macro Dice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| steel-defect-convnext-tiny-fpn | 29,8 M | 128x800 px, 5 clases | 0,6655 | MIT | Hugging Face |
| ConvNeXt-Tiny + U-Net (baseline típico) | ~30 M | variable | no disponible | MIT (timm) | timm / smp |
| Segment Anything (SAM) ViT-B | 91 M | 1024x1024 px, prompt-based | no disponible (no específico de defectos) | Apache 2.0 | Meta AI |
| DeepLabv3+ con ResNet-50 | ~26 M | variable | no disponible | MIT (torchvision) | torchvision |

La comparación directa con alternativas genéricas no es posible porque no hay resultados publicados de Macro Dice para los otros modelos en este dominio concreto. SAM requiere prompts y no está especializado en defectos de acero; DeepLabv3+ y U-Net son alternativas de arquitectura pero sin pesos entrenados para este dataset.

## Limitaciones y advertencias

- Geometría de entrada fija: el modelo está entrenado para 128x800 píxeles; otras relaciones de aspecto se redimensionan y pueden degradar las predicciones.
- Dominio único: solo se ha entrenado con tiras de acero; no está calibrado para otros materiales (aluminio, textiles, plásticos) sin fine-tuning.
- Riesgo de alucinación visual: como cualquier segmentador, puede generar máscaras espurias en regiones sin defecto; el postprocesado strip-gated mitiga pero no elimina este riesgo.
- Sesgos desconocidos: no se documentan análisis de sesgo por tipo de acero, iluminación o cámara; el rendimiento puede variar entre líneas de producción.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin datos de benchmarks independientes: el Macro Dice de 0,6655 es declarado por el autor y no ha sido verificado por terceros.
- Sin información sobre cuantización ni despliegue en formatos optimizados (ONNX, TensorRT), lo que puede requerir trabajo adicional para producción a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en producción por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/25DS3000083/steel-defect-convnext-tiny-fpn
- Dataset de entrenamiento (Kaggle): https://www.kaggle.com/competitions/industrial-surface-defect-detection
- segmentation-models-pytorch: https://github.com/qubvel/segmentation_models_pytorch
- timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- ConvNeXt (paper original): https://arxiv.org/abs/2201.03545
