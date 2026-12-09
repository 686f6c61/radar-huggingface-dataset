# afterglow-sh/nsfw-classifier-vision-mini

## Resumen

Afterglow NSFW Classifier Vision Mini es un clasificador de imágenes binario (SFW/NSFW) desarrollado por Afterglow, una comunidad independiente de creadores. Está construido sobre el encoder TinyViT-5M preentrenado en ImageNet-22k y afinado para moderación de contenido, con un total de 5.003.740 parámetros. Su función es discriminar entre imágenes seguras y contenido nudista o sexualmente explícito en fotografías, ilustraciones, anime, renders 3D y otros formatos estáticos.

El modelo destaca por su tamaño extremadamente reducido: 9,57 MiB en SafeTensors FP16 y 10,10 MiB en ONNX con batch dinámico, lo que permite desplegarlo en CPU, dispositivos de borde o entornos con restricciones severas de memoria. Se distribuye con licencia Apache-2.0 y es compatible con el pipeline `image-classification` de Transformers, además de ofrecer una ruta de inferencia vía ONNX Runtime.

Es relevante para pipelines de moderación a gran escala donde el coste por inferencia y la latencia importan más que la precisión absoluta. No obstante, el autor advierte de que el entrenamiento se hizo con solo 20.000 imágenes y de que el rendimiento varía según la distribución de entrada, por lo que debe tratarse como un filtro de primera pasada más que como un sistema de moderación definitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT-5M (transformer jerárquico con pooling global average + max) |
| Parametros totales | 5.003.740 (4.993.884 en el encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 224 × 224 RGB) |
| Tipos de cuantizacion | FP16 en SafeTensors; ONNX con pesos FP16 y cómputo FP32 |
| Idiomas soportados | no disponible (clasificación visual, sin procesamiento de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (9,57 MiB), ONNX (10,10 MiB) |

## Arquitectura y entrenamiento

El modelo emplea un encoder TinyViT-5M, una arquitectura de transformer jerárquico diseñada para eficiencia computacional, preentrenada en ImageNet-22k y afinada en ImageNet-1k (`timm/tiny_vit_5m_224.dist_in22k_ft_in1k`). Sobre el encoder se aplica un pooling combinado de media global y máximo global, seguido de una cabeza de clasificación binaria. La entrada es de 224 × 224 píxeles en RGB, con redimensionado bicúbico y normalización ImageNet.

El ajuste se realizó sobre 20.000 imágenes etiquetadas: 15.405 SFW y 4.595 NSFW. El conjunto cubre fotografías, anime y manga, ilustraciones, dibujos y cómics, renders 3D y otros formatos. La model card menciona un proceso de calibración posterior: se publica un fichero `calibration.json` con un offset de logit (`calibrated_nsfw_logit_offset`) y un umbral calibrado (`calibrated_nsfw_threshold`) para recuperar la probabilidad ajustada. No se detalla si hubo RLHF, DPO ni el número exacto de tokens o épocas de entrenamiento.

## Capacidades

- Clasificación binaria de imágenes en SFW o NSFW con puntuaciones de probabilidad por clase.
- Procesamiento de fotografías, ilustraciones, anime y manga, dibujos y cómics, renders 3D y capturas de pantalla.
- Inferencia por lotes (`batch_size`) tanto en el pipeline de Transformers como en ONNX Runtime con batch dinámico.
- Ejecución en CPU o GPU (CUDA) mediante `device=0` en el pipeline o `CUDAExecutionProvider` en ONNX Runtime.
- Umbral NSFW por defecto de 0,5, personalizable usando la puntuación `nsfw` devuelta.
- Calibración opcional de probabilidades mediante el offset de logit publicado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Moderación de subidas en plataformas UGC: el modelo actúa como primer filtro sobre cada imagen subida, descartando o marcando para revisión humana las que superen el umbral NSFW, con un coste de inferencia mínimo gracias a sus 5M de parámetros.
- Pre-filtrado en pipelines de curación de datasets: se puede ejecutar sobre lotes grandes de imágenes antes de un clasificador más pesado, reduciendo el volumen que llega a la segunda etapa.
- Moderación en dispositivos de borde o navegador: los 10,10 MiB del ONNX permiten ejecutarlo en clientes con recursos limitados antes de enviar la imagen al servidor.
- Protección de comunidades de fan art y anime: útil como capa inicial en foros o galerías, aunque el autor advierte de falsos positivos en anime e ilustraciones benignas o sugerentes.
- Filtrado en herramientas de scraping y monitorización: clasificación rápida de imágenes recolectadas para separar contenido seguro del que requiere revisión.
- Servicios de mensajería con compartición de imágenes: verificación en tiempo real de adjuntos con latencia baja en CPU, sin necesidad de GPU dedicada.
- Enriquecimiento de metadatos en CDNs o almacenamiento: etiquetado automático de imágenes al ingerirlas para políticas de acceso y cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, F1, AUC ni comparaciones cuantitativas con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16; el modelo pesa 9,57 MiB en SafeTensors y 10,10 MiB en ONNX.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no requiere A100, H100 ni RTX 4090. Una GTX 1650 o integrada moderna basta.
- Cabe holgadamente en cualquier GPU de consumo e incluso en CPU y dispositivos de borde.
- Opciones de despliegue: pipeline `image-classification` de Transformers (>=5.25.1, <6) con `timm==1.0.31`, ONNX Runtime (`onnxruntime` o `onnxruntime-gpu`), y servidores de inferencia compatibles con el pipeline.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera alta velocidad en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Afterglow NSFW Classifier Vision Mini | 5,0 M | 224 × 224 RGB | Clasificación SFW/NSFW | Apache-2.0 | Hugging Face |
| TinyViT-5M base (`timm/tiny_vit_5m_224.dist_in22k_ft_in1k`) | 5,0 M | 224 × 224 RGB | Clasificación ImageNet | Apache-2.0 (timm) | Hugging Face / timm |
| Clasificadores NSFW de mayor tamaño | no disponible | no disponible | Clasificación SFW/NSFW | variable | no disponible |

No se dispone de datos de rendimiento comparativo con otros clasificadores NSFW en la información proporcionada. El modelo base TinyViT-5M es la referencia arquitectónica directa, pero no es un clasificador de moderación.

## Limitaciones y advertencias

- Entrenamiento con solo 20.000 imágenes; el autor indica que las pruebas han sido limitadas y que el rendimiento varía según la mezcla de imágenes de entrada.
- Falsos positivos en anime e ilustraciones benignas o sugerentes, que pueden marcarse como NSFW.
- Puede pasar por alto nudismo o contenido explícito en renders 3D; la fotografía NSFW del mundo real está infrarrepresentada en los datos de entrenamiento.
- Puede perder detalles pequeños en capturas de pantalla, miniaturas e imágenes muy comprimidas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza; se recomienda revisión humana en decisiones sensibles.
- Sin soporte multilingüe ni de texto: solo procesa imágenes.
- Licencia Apache-2.0 permite uso comercial, pero el autor remite a los avisos upstream (TinyViT y timm) en el fichero NOTICE.
- El modelo está marcado como `not-for-all-audiences` en Hugging Face por la naturaleza del contenido que clasifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afterglow-sh/nsfw-classifier-vision-mini
- Configuración de calibración: https://huggingface.co/afterglow-sh/nsfw-classifier-vision-mini/blob/main/calibration.json
- Licencia: https://huggingface.co/afterglow-sh/nsfw-classifier-vision-mini/blob/main/LICENSE
- Avisos upstream: https://huggingface.co/afterglow-sh/nsfw-classifier-vision-mini/blob/main/NOTICE
- Paper de TinyViT: https://arxiv.org/abs/2207.10666
- Modelo base en timm: https://huggingface.co/timm/tiny_vit_5m_224.dist_in22k_ft_in1k
- Documentación de ONNX Runtime CUDA: https://onnxruntime.ai/docs/execution-providers/CUDA-ExecutionProvider.html
- Comunidad Afterglow: https://afterglow.sh
- Instalación de PyTorch: https://pytorch.org/get-started/locally/
