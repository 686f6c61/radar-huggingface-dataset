# mobilint/mixer_b16_224_goog_in21k_ft_in1k

## Resumen

`mobilint/mixer_b16_224_goog_in21k_ft_in1k` es una conversión al formato MXQ (formato propietario de Mobilint, esquema MXQv7) del conocido modelo de clasificación de imágenes MLP-Mixer B/16 de timm, preentrenado en ImageNet-21k y afinado en ImageNet-1k. Lo publica la empresa Mobilint dentro de su repositorio de modelos para su acelerador NPU Aries-RB, y no se trata de un modelo nuevo: es una redistribución empaquetada del checkpoint original de timm orientada a la inferencia en hardware de Mobilint.

El modelo resuelve la tarea clásica de clasificación de imágenes en 1.000 clases de ImageNet, con una precisión top-1 de 0,76242 medida sobre las 50.000 imágenes de validación de ImageNet en la release check 1.5.1. Su relevancia es acotada: interesa a quienes despliegan modelos de visión sobre la NPU Aries-RB de Mobilint o necesitan una referencia empaquetada en MXQ, no a quienes buscan el estado del arte en visión por computador.

Arquitectura MLP-Mixer (sin atención ni convoluciones, basada íntegramente en perceptrones multicapa), entrada de 224x224 píxeles, parcheado de 16x16 (B/16). El repositorio ocupa 0,1 GB y el fichero MXQ pesa 66.479.163 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP-Mixer (B/16): mezcla de tokens y mezcla de canales mediante MLPs, sin atención ni convoluciones |
| Parametros totales | no disponible (la arquitectura Mixer-B/16 de timm ronda los 60 M, pero no se declara en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no aplica / no disponible |
| Licencia | apache-2.0 (checkpoint); codigo timm Apache-2.0 |
| Formato de pesos | MXQ (MXQv7), fichero de 66.479.163 bytes; SHA-256 `20952b1c00786d96c7397db4b3bd4516d4539d1466f3e47b189d2b6292bf6695` |

## Arquitectura y entrenamiento

El modelo subyacente es un MLP-Mixer B/16 de la librería `pytorch-image-models` (timm). En lugar de self-attention o convoluciones, la red divide la imagen en parches de 16x16, proyecta cada parche a una dimensión de embedding y alterna bloques de token-mixing (MLP aplicado a lo largo de la dimensión espacial) y channel-mixing (MLP aplicado a lo largo de la dimensión de canales), con normalización LayerNorm y conexiones residuales. Es una arquitectura puramente MLP pensada para demostrar que la atención no es imprescindible en visión.

Según la model card, el entrenamiento consistió en preentrenamiento en ImageNet-21k seguido de fine-tuning en ImageNet-1k. No se detallan el número de tokens, la composición exacta del dataset, ni si hubo técnicas de regularización específicas más allá de las del recetario estándar de timm. La model card tampoco documenta innovaciones técnicas propias de Mobilint: la aportación de esta publicación es el empaquetado y la verificación de release en el formato MXQv7 para la NPU Aries-RB, con soporte de los modos de ejecución `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k (entrada 224x224).
- Extracción de características visuales intermedias (representaciones de parches), útil para tareas downstream de visión.
- Inferencia optimizada para el acelerador NPU Aries-RB de Mobilint mediante el formato MXQv7.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión generativa; solo etiquetado/clasificación.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el modelo se carga en formato MXQv7 y se ejecuta en la NPU Aries-RB con los modos `single`, `multi`, `global4` o `global8`, ofreciendo una alternativa de bajo consumo frente a GPU para tareas de etiquetado.
- Moderación de contenido visual: clasificación rápida de imágenes en categorías ImageNet como filtro de primera pasada en pipelines de subida de contenido.
- Etiquetado automático de catálogos: generación de etiquetas a nivel de objeto/escena para bases de datos de imágenes de producto o archivos fotográficos.
- Extracción de características para búsqueda visual: usar las representaciones intermedias del Mixer como embedding para indexación y recuperación de imágenes similares.
- Benchmarking y validación de toolchains: el modelo sirve como referencia reproducible (top-1 0,76242 sobre 50.000 muestras de ImageNet) para verificar la corrección de compiladores y cuantizaciones en el stack de Mobilint.
- Prototipado de visión en entornos embebidos: aplicaciones de inspección visual o clasificación de escenas donde no se requiere estado del arte y sí un modelo compacto y verificado en NPU.
- Fine-tuning como backbone: al estar bajo licencia Apache-2.0 y provenir de timm, puede reutilizarse como punto de partida para tareas de clasificación específicas de dominio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | top-1 accuracy | 0,76242 | Release check 1.5.1, run `20261205T111608Z-0069ba47`, toolchain `2ce0bc8a4676` |
| ImageNet (val) | retención top-1 | 99,4989 % | Retención respecto al modelo de referencia tras la conversión a MXQ |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, ImageNet-21k, CIFAR o tareas downstream). La evaluación se realizó sobre el conjunto `imagenet/val/all-50000` con protocolo `imagenet/imagenet-top1@1`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero MXQ ocupa 66,5 MB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer (incluso en menos de 1 GB de VRAM en FP16/INT8).
- GPU recomendadas: no se declara un objetivo GPU; el destino principal es la NPU Aries-RB de Mobilint. En GPU convencional podría ejecutarse la versión original de timm, no el artefacto MXQ.
- Cabe en GPU consumer: sí, por tamaño (66,5 MB de pesos); la ejecución del formato MXQ requiere el runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint para MXQv7 sobre Aries-RB; para la versión timm original, PyTorch/timm, ONNX Runtime o TensorRT.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/Entrada | Rendimiento ImageNet top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mixer_b16_224_goog_in21k_ft_in1k (este) | MLP-Mixer B/16 | no disponible (~60 M en timm) | 224x224 | 0,76242 (medido en release check) | Apache-2.0 | MXQ en HF (Mobilint) |
| timm/mixer_b16_224.goog_in21k_ft_in1k | MLP-Mixer B/16 | ~60 M (según timm) | 224x224 | ~0,766 (referencia timm, no verificado aquí) | Apache-2.0 | Pesos PyTorch en HF |
| ViT-B/16 (ImageNet-21k → 1k) | Vision Transformer | ~86 M | 224x224 | ~0,84 (referencia pública, no verificado aquí) | Apache-2.0 (timm) | Pesos PyTorch en HF |
| ResNet-50 | CNN | ~25 M | 224x224 | ~0,76 (referencia pública, no verificado aquí) | Apache-2.0 (timm) | Pesos PyTorch en HF |

Nota: los valores de los modelos comparables son referencias aproximadas de la literatura y no se han verificado en la información disponible; únicamente el 0,76242 de este modelo está respaldado por la release check documentada.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet: no genera texto ni responde a instrucciones; cualquier uso fuera de clasificación requiere fine-tuning.
- Riesgo de sesgo heredado de ImageNet-21k/1k: las etiquetas y la distribución del dataset introducen sesgos de dominio y de representación.
- Riesgo de alucinación en el sentido de falsos positivos: el modelo siempre asigna una de las 1.000 clases, incluso ante imágenes fuera de distribución.
- El formato MXQv7 es propietario de Mobilint; la inferencia requiere su toolchain/runtime y la NPU Aries-RB, lo que limita la portabilidad frente a los pesos PyTorch originales de timm.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que no se registró un análisis de términos del dataset de entrenamiento (ImageNet-21k/1k), por lo que conviene revisar las condiciones de uso de esos datasets antes de un despliegue comercial.
- No se documentan métricas de robustez, calibración ni rendimiento fuera de ImageNet; la única métrica disponible es la top-1 sobre validación de ImageNet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada (2026-12-15) es posterior a la fecha habitual de publicación; conviene verificar la vigencia y el soporte del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mixer_b16_224_goog_in21k_ft_in1k
- Repositorio de modelos Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mixer_b16_224_goog_in21k_ft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/mixer_b16_224.goog_in21k_ft_in1k
- Repositorio pytorch-image-models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
