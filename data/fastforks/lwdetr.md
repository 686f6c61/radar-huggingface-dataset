# fastforks/lwdetr

## Resumen

LW-DETR es un detector de objetos de tipo DETR (Detection Transformer) desarrollado por investigadores de Baidu (Chen et al., 2024) que combina un codificador ViT plano con atención intercalada de ventana y global, un proyector C2f y un decodificador DETR deformable de 3 capas. El modelo realiza detección end-to-end sin necesidad de NMS (Non-Maximum Suppression), produciendo directamente cajas, puntuaciones y clases COCO a partir de una imagen de entrada redimensionada a 640x640. La arquitectura está pensada para detección en tiempo real, con variantes que van desde tiny hasta xlarge para adaptarse a distintos compromisos entre latencia y precisión.

El repositorio `fastforks/lwdetr` no aloja pesos propios: es una model card que referencia los pesos originales publicados por la autora (AnnaZhang) en Hugging Face y verifica su integridad mediante hashes SHA-256. La implementación portátil y los kernels optimizados provienen del proyecto fastforks, que ofrece backends `portable` y `kernels` sobre CUDA y PyTorch. El modelo está etiquetado como tier experimental y su licencia es Apache-2.0 tanto para el código como para los pesos.

La relevancia actual de LW-DETR radica en su capacidad de ofrecer detección en tiempo real con una arquitectura transformer simplificada, sin NMS y con buen rendimiento en memoria (hasta 0,7 GiB de pico en la variante xlarge para imágenes de 3000x4000). Las cinco variantes publicadas (tiny, small, medium, large, xlarge) permiten desplegar el modelo desde GPUs de consumo hasta aceleradores de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DETR: codificador ViT plano con atención intercalada de ventana y global, proyector C2f, decodificador DETR deformable de 3 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de cualquier H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp16 (probado en portable); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | safetensors (config.json + model.safetensors) |

## Arquitectura y entrenamiento

LW-DETR emplea un codificador ViT plano con atención intercalada de ventana y global, lo que reduce el coste computacional frente a atención global completa. Sobre el codificador se sitúa un proyector C2f y un decodificador DETR deformable de 3 capas que opera sobre las mejores propuestas del codificador, eliminando la necesidad de NMS. La red completa (`module()`) devuelve logits de clase y cajas normalizadas directamente a la resolución de entrada. Las imágenes se redimensionan a 640x640 ignorando la relación de aspecto durante el entrenamiento y la inferencia estándar.

El entrenamiento se realizó sobre COCO 2017 (anotaciones de instancia) y Objects365 (anotaciones de caja), con preentrenamiento de detección en Objects365 seguido de ajuste en COCO 2017 train. Los codificadores ViT parten de preentrenamiento autosupervisado CAEv2, según la sección 4 del paper arXiv:2406.03459. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO (no aplicable a un detector). La innovación técnica principal es la eliminación de NMS y el uso de atención intercalada de ventana/global en un ViT plano para detección en tiempo real.

## Capacidades

- Detección de objetos end-to-end: produce cajas, puntuaciones y etiquetas de clase COCO sin NMS.
- Segmentación de instancias: la model card indica salida de máscaras de instancia además de cajas y clases.
- Entrada de imagen flexible: cualquier resolución H x W >= 32, redondeada a múltiplo de 32; probado hasta 3000x4000 en fp16.
- Backends de inferencia: `portable` y `kernels` (este último con aceleración CUDA específica).
- Salidas estructuradas: `boxes`, `scores`, `labels` (y máscaras de instancia según la model card).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de visión puro).
- No tiene capacidades multilingües ni modo thinking (no aplica).

## Casos de uso

- Detección de objetos en tiempo real en vídeo: con latencias de 2,20 ms (tiny, kernels) a 9,39 ms (xlarge, kernels) para 800x1344, el modelo es adecuado para pipelines de videovigilancia o análisis de tráfico donde se requiere procesar muchos fotogramas por segundo sin NMS.
- Análisis de imágenes de alta resolución: al aceptar entradas de hasta 3000x4000 con solo 0,5-0,7 GiB de pico, se puede usar para inspección de imágenes satelitales, médicas o de documentos sin reescalar agresivamente.
- Automatización de anotación de datasets: el modelo puede preetiquetar imágenes COCO-like para acelerar el etiquetado humano, gracias a su salida directa de cajas y clases sin postprocesado NMS.
- Detección en dispositivos con GPU de consumo: la variante tiny cabe en GPUs consumer (RTX 5060 Ti 16 GB probada) con 92 MiB de memoria pico en portable, lo que permite desplegar en estaciones de trabajo modestas.
- Segmentación de instancias en producción: para tareas que requieren máscaras además de cajas (por ejemplo, conteo de objetos o medición de áreas), el modelo ofrece salida de instancia sin pipeline adicional.
- Integración en pipelines de visión con PyTorch/CUDA: al ser compatible con los backends `portable` y `kernels`, se puede integrar en servicios de inferencia existentes basados en PyTorch, con verificación de pesos por SHA-256 para garantizar integridad.
- Prototipado rápido en investigación: el tier experimental y la licencia Apache-2.0 permiten usar el modelo en experimentos académicos y comerciales sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, AP50, etc.) en la información disponible. La model card solo proporciona métricas de velocidad y memoria en inferencia sintética:

| Modelo | Entrada | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|---|
| lw-detr-large-coco | 800x1344 | 22,8 | 10,2 | 5,64 | 4,0x | 204 / 230 |
| lw-detr-medium-coco | 800x1344 | 23,3 | 8,75 | 3,78 | 6,2x | 131 / 156 |
| lw-detr-small-coco | 800x1344 | 19,9 | 8,82 | 2,80 | 7,1x | 97 / 116 |
| lw-detr-tiny-coco | 800x1344 | 16,4 | 7,45 | 2,20 | 7,5x | 92 / 112 |
| lw-detr-xlarge-coco | 800x1344 | 25,5 | 12,1 | 9,39 | 2,7x | 348 / 360 |

No se dispone de datos de mAP ni comparaciones de precisión con otros detectores en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 92-348 MiB de pico en backend portable para 800x1344 (tiny a xlarge); 0,5-0,7 GiB de pico para 3000x4000 en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor de la card); cualquier GPU CUDA con al menos 1-2 GB de VRAM libre para las variantes pequeñas; A100/H100 no documentadas explícitamente pero compatibles por ser CUDA/PyTorch.
- Cabe en GPU de consumo: sí, la variante tiny con 92 MiB de pico en portable es apta para GPUs consumer modestas.
- Opciones de despliegue: backends `portable` y `kernels` del proyecto fastforks (CUDA/PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de visión).
- Latencia y throughput: 2,20-9,39 ms por imagen de 800x1344 en backend kernels; 7,45-12,1 ms en portable; tiempo de carga 3,04-3,65 s y primera llamada 0,34-0,36 s (kernels) según la card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión ni de comparaciones directas con otros detectores en la información proporcionada. Como alternativas de la misma categoría (DETR en tiempo real) se podrían considerar RT-DETR o DINO-DETR, pero no se han proporcionado sus especificaciones en esta información, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| LW-DETR (este) | no disponible | imagen H x W >= 32 | Apache-2.0 | Hugging Face (pesos en repos de AnnaZhang) |
| RT-DETR | no disponible | no disponible | no disponible | no disponible |
| DINO-DETR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tier experimental: la model card etiqueta el modelo como "experimental", lo que implica que la API y los backends pueden cambiar sin aviso.
- Sin datos de precisión: no se han publicado métricas mAP en la información disponible, por lo que no se puede evaluar su calidad de detección frente a alternativas.
- Sesgos: al entrenarse en COCO 2017 y Objects365, hereda los sesgos de esas anotaciones (clases limitadas a COCO, posible infrarrepresentación de ciertas categorías y contextos).
- Riesgo de alucinación: en detección, se traduce en falsos positivos o cajas mal localizadas; sin NMS, el modelo puede producir detecciones duplicadas o solapadas en escenas densas.
- Limitaciones de entrada: ignora la relación de aspecto al redimensionar a 640x640 en el flujo estándar, lo que puede afectar a objetos muy alargados; la entrada debe ser múltiplo de 32.
- Licencia: Apache-2.0 permite uso comercial, pero la card advierte que las cadenas de código original se registran "as they are" (paquete de uso investigador) y deben revisarse antes de cualquier otro uso.
- Producción: al no alojar pesos el repositorio, la disponibilidad depende de los repos de AnnaZhang; se recomienda verificar los hashes SHA-256 antes de desplegar.
- Sin soporte de texto, audio ni agentes: es un modelo exclusivamente de visión; no debe usarse para tareas de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/lwdetr
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Paper: https://arxiv.org/abs/2406.03459
- Pesos originales (large): https://huggingface.co/AnnaZhang/lwdetr_large_60e_coco
- Pesos originales (medium): https://huggingface.co/AnnaZhang/lwdetr_medium_60e_coco
- Pesos originales (small): https://huggingface.co/AnnaZhang/lwdetr_small_60e_coco
- Pesos originales (tiny): https://huggingface.co/AnnaZhang/lwdetr_tiny_60e_coco
- Pesos originales (xlarge): https://huggingface.co/AnnaZhang/lwdetr_xlarge_60e_coco
- Código original (transformers, commit c4c4605f9618): https://github.com/huggingface/transformers
- Evidencia de licencia: https://huggingface.co/AnnaZhang/lwdetr_tiny_60e_coco/blob/4b636b514dcf623f6eafc9e1ab63b8ad5c513925/README.md
