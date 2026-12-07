# litert-community/convnext_small

## Resumen

ConvNeXt Small es una red neuronal convolucional (CNN) pura de tipo backbone para clasificación de imágenes, publicada originalmente por Zhuang Liu, Hanzi Mao, Chao-Yuan Wu, Christoph Feichtenhofer, Trevor Darrell y Saining Xie en el paper "A ConvNet for the 2020s" (2022). Este repositorio concreto, `litert-community/convnext_small`, es una conversión del checkpoint original de PyTorch Vision al formato LiteRT/TFLite, mantenida por el colectivo litert-community, pensada para despliegue en dispositivos con recursos limitados.

El modelo resuelve el problema de clasificación de imágenes en 1.000 categorías de ImageNet-1K con un rendimiento cercano al de los Vision Transformers de su generación, pero manteniendo la eficiencia de una CNN. Con aproximadamente 50,2 millones de parámetros y 8,7 GFLOPs, se posiciona como una alternativa modernizada a ResNet que compite con Swin-T en precisión y throughput.

La relevancia actual de esta ficha reside en su formato: frente a los pesos PyTorch habituales, aquí se distribuye un artefacto `.tflite` ejecutable con `ai-edge-litert`, lo que facilita la inferencia en móviles, edge devices y entornos embebidos sin necesidad de un runtime de PyTorch. No es un modelo generativo ni multimodal: es un clasificador discriminativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ConvNeXt, familia de transformers modernizados con convoluciones) |
| Parametros totales | 50.223.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (se distribuye un `.tflite` de precisión completa; el ecosistema LiteRT admite cuantización post-entrenamiento, pero no se declara en la model card) |
| Idiomas soportados | no aplica (clasificación de imágenes, etiquetas en inglés de ImageNet-1K) |
| Licencia | no disponible (la model card remite a las licencias de PyTorch Vision y del dataset de entrenamiento) |
| Formato de pesos | TFLite (`.tflite`), ejecutable con `ai-edge-litert` |

## Arquitectura y entrenamiento

ConvNeXt Small adopta decisiones de diseño propias de los Vision Transformers trasladadas al dominio convolucional: convoluciones depthwise de 7x7, bottlenecks invertidos, menos capas de activación y normalización, y un macro-diseño en cuatro etapas con proporciones de canales 96/192/384/768. El resultado es una CNN pura que escala de forma más favorable que ResNet y que, según el paper original, alcanza precisión comparable a Swin-T con mayor throughput.

El entrenamiento se realizó sobre ImageNet-1K (split de validación para las métricas reportadas) siguiendo la receta del paper "A ConvNet for the 2020s". No se documenta en la model card el número exacto de tokens/imágenes vistas, la composición del dataset más allá de ImageNet-1K, ni si hubo etapas de RLHF/DPO (no aplicables a un clasificador). La conversión a LiteRT se hizo desde el checkpoint preentrenado de PyTorch Vision, por lo que el modelo hereda las limitaciones y sesgos de ese origen.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K (top-1 y top-5).
- Extracción de características visuales de propósito general (backbone reutilizable para tareas downstream como detección o segmentación, aunque este repo solo expone la cabeza de clasificación).
- Inferencia en dispositivos edge mediante LiteRT/TFLite, sin dependencia de PyTorch.
- Preprocesado documentado: redimensionado bilineal a lado corto 230 px, recorte central 224x224 y normalización con medias/desviaciones estándar de ImageNet.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente discriminativo.
- No soporta modo thinking, visión generativa, audio ni diálogo multilingüe.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el artefacto `.tflite` se integra con `ai-edge-litert` en Android/iOS, permitiendo etiquetar fotos en el propio dispositivo sin enviar datos a la nube, con un modelo de ~50 M de parámetros y 8,7 GFLOPs por inferencia.
- Moderación de contenido visual en edge: filtrado previo de imágenes en gateways o cámaras IP para descartar categorías irrelevantes antes de un análisis más costoso en servidor, aprovechando la baja latencia de una CNN pequeña.
- Etiquetado automático de catálogos de producto: clasificación de fotos de inventario en categorías genéricas de ImageNet como paso de triaje, combinable después con un clasificador específico del dominio.
- Preprocesado en pipelines de visión por computador: uso del backbone ConvNeXt Small como extractor de features congelado para tareas downstream (detección, recuperación por similitud) cuando se necesita un modelo ligero y bien validado.
- Prototipado rápido de sistemas de clasificación: al estar disponible en formato TFLite con un script de inferencia mínimo, sirve para validar la viabilidad de un producto de visión antes de invertir en un modelo propio.
- Investigación en eficiencia de modelos: referencia reproducible para comparar CNNs modernizadas frente a ViTs en términos de precisión/FLOPs y para estudiar el impacto de la conversión a LiteRT en la precisión final.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1K (validation) | Top-1 Accuracy (precisión completa) | 0,8356 |
| ImageNet-1K (validation) | Top-5 Accuracy (precisión completa) | 0,9666 |

La model card original de PyTorch Vision reporta acc@1 de 83,616 % y acc@5 de 96,65 %, coherentes con los valores anteriores. No se han publicado en la información disponible resultados comparativos adicionales (por ejemplo, throughput medido en LiteRT ni precisión tras cuantización).

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de ~50 M de parámetros, los pesos en FP32 ocupan aproximadamente 200 MB; en FP16, unos 100 MB; una cuantización INT8 (no distribuida en este repo) reduciría a ~50 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes se recomienda A100 o H100, aunque el modelo está pensado para CPU/NPU en edge.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series 20xx en adelante) y en iGPUs; también en móviles y SBCs compatibles con LiteRT.
- Opciones de despliegue: `ai-edge-litert` (documentado en la model card), TFLite runtime, y conversión a otros runtimes si se dispone del grafo. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del hardware y del backend LiteRT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Top-1 ImageNet-1K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt Small (este repo) | ~50,2 M | 224x224 px | 83,56 % (declarado) | no disponible | Hugging Face (TFLite) |
| ConvNeXt Tiny | ~28,6 M | 224x224 px | ~82,1 % (paper original) | no disponible | Hugging Face / PyTorch Vision |
| Swin-T | ~28,3 M | 224x224 px | ~81,3 % (paper original) | no disponible | Hugging Face / timm |
| ResNet-50 | ~25,6 M | 224x224 px | ~76,1 % (referencia clásica) | no disponible | Hugging Face / PyTorch Vision |

Los valores de los modelos alternativos provienen de sus respectivos papers y pueden variar según la receta de entrenamiento; se incluyen como referencia orientativa. No se dispone de comparativas de throughput en LiteRT en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente discriminativo: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Restringido a las 1.000 clases de ImageNet-1K; cualquier uso fuera de ese vocabulario requiere reentrenamiento o adaptación de la cabeza.
- Riesgo de sesgos heredados de ImageNet-1K: desequilibrios de representación por clase, geografía y demografía que pueden traducirse en errores sistemáticos.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia no está declarada explícitamente en el repositorio; la model card remite a las licencias de PyTorch Vision y del dataset, por lo que el uso comercial requiere verificación legal por parte del usuario.
- El artefacto es un `.tflite` de precisión completa; no se documenta si la conversión introduce degradación respecto al checkpoint original, aunque las métricas declaradas coinciden con las de PyTorch Vision.
- No se documentan limitaciones específicas de idioma porque el modelo no procesa texto; las etiquetas de salida están en inglés.
- Para producción en edge conviene validar el rendimiento real en el hardware objetivo, ya que no se publican cifras de latencia ni throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/convnext_small
- Paper original "A ConvNet for the 2020s": https://arxiv.org/abs/2201.03545
- PyTorch Vision (origen del checkpoint): https://github.com/pytorch/vision
- LiteRT / ai-edge-litert: https://github.com/google-ai-edge/LiteRT
- Etiquetas ImageNet-1K: https://huggingface.co/datasets/huggingface/label-files
- Dataset ImageNet-1K: https://huggingface.co/datasets/imagenet-1k
