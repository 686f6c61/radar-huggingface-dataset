# mobilint/EfficientViT_L2

## Resumen
EfficientViT_L2 es un modelo de clasificacion de imagenes derivado de `timm/efficientvit_l2.r224_in1k`, publicado por Mobilint en formato MXQv7 (una variante de ONNX orientada a su stack de compilacion y despliegue en aceleradores y NPUs). El modelo original pertenece a la familia EfficientViT, una arquitectura de vision transformer disenada para reducir el coste computacional frente a ViT clasicos manteniendo precision competitiva en ImageNet. Mobilint redistribuye aqui una version cuantizada y empaquetada para su toolchain, con modos de ejecucion `single`, `multi`, `global4` y `global8`.

La relevancia practica de esta ficha es acotada: no es un modelo generativo ni un LLM, sino un clasificador de imagenes de 1000 clases de ImageNet pensado para inferencia en hardware de borde o aceleradores especificos. La model card reporta una accuracy top-1 de 0,8463 sobre las 50.000 muestras de validacion de ImageNet, con una retencion del 99,5 % respecto al modelo base, lo que indica una cuantizacion agresiva con perdida minima de precision. El repositorio ocupa 0,3 GB y el artefacto MXQ pesa 90.192.642 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer eficiente), variante L2 con resolucion de entrada 224x224 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (empaquetado en MXQv7; relacion base_model_relation: quantized) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (variante de ONNX); tamano de 90.192.642 bytes |
| Tarea | image-classification (ImageNet, 1000 clases) |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| SHA-256 del artefacto | 18977f37a32a49cee7573e177607667067252676ed5633362614300de198e022 |

## Arquitectura y entrenamiento
El modelo base `timm/efficientvit_l2.r224_in1k` es un EfficientViT de la familia propuesta por MIT Han Lab, caracterizada por usar atencion lineal con agregacion local-global en lugar de atencion softmax cuadratica, lo que reduce el coste de atencion y mejora el throughput en inferencia. La variante L2 corresponde al tamano grande dentro de la familia EfficientViT y opera a 224x224 píxeles sobre el dataset ImageNet-1k. El entrenamiento original se realizo sobre ImageNet-1k con las recetas de `pytorch-image-models` (timm); no se dispone de informacion detallada sobre numero de tokens, aumentos de datos ni uso de tecnicas de alineacion como RLHF o DPO, que no aplican a un clasificador supervisado.

La contribucion de Mobilint en este repositorio no es el entrenamiento, sino la conversion y cuantizacion del modelo base a su formato MXQv7 para su toolchain de compilacion (toolchain hash `2ce0bc8a4676`, release check 1.5.1). El artefacto se evalua con el protocolo `imagenet/imagenet-top1@1` sobre el conjunto completo de validacion de 50.000 muestras, y se reporta una retencion de precision del 99,5 % respecto al modelo de referencia, lo que sugiere una cuantizacion de 8 bits o similar, aunque el tipo exacto no se especifica en la informacion disponible.

## Capacidades
- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Inferencia optimizada para el stack de Mobilint (formato MXQv7, libreria `mobilint`).
- Soporte de cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) orientados a distintos esquemas de paralelismo o agrupacion en el acelerador.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion de imagen.

## Casos de uso
- Clasificacion de imagenes en produccion sobre aceleradores Mobilint: el modelo se carga en formato MXQv7 y se ejecuta con la libreria `mobilint` en los modos `single`, `multi`, `global4` o `global8` segun el reparto de carga en el hardware, obteniendo etiquetas ImageNet-1k con una precision top-1 de 0,8463.
- Filtrado y moderacion de contenido visual: como clasificador de 1000 categorias, puede usarse como primera etapa para descartar o etiquetar imagenes en pipelines de moderacion, aprovechando su bajo coste computacional frente a ViT clasicos.
- Etiquetado automatico de datasets: para pre-anotar grandes volumenes de imagenes con categorias ImageNet antes de una revision humana, reduciendo el trabajo manual en tareas de curacion de datos.
- Sistemas de vision en el borde (edge): al ser un EfficientViT cuantizado y empaquetado para NPU, es adecuado para dispositivos con recursos limitados donde no cabe un ViT de gran tamano.
- Clasificacion previa en pipelines de recuperacion de imagen: usar las etiquetas top-k como filtro grueso antes de un modelo de embedding o de un reranker mas costoso.
- Benchmarking y validacion de toolchains: el repositorio incluye el release check con SHA-256 y metricas, por lo que sirve como caso de prueba reproducible para verificar que una instalacion de la toolchain Mobilint produce los resultados esperados (top-1 0,8463, retencion 99,5 %).
- Integracion en aplicaciones de analisis de escenas: clasificacion de fotos de producto, control de calidad visual o catalogacion automatica en comercio electronico cuando las categorias de interes se mapean a clases ImageNet.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,8463 | val, 50.000 muestras | Release check 1.5.1, run `20261205T091501Z-ec2e47e3` |
| ImageNet-1k | retencion top-1 vs. base | 99,506 % | val, 50.000 muestras | Respecto a `timm/efficientvit_l2.r224_in1k` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa 90.192.642 bytes (aproximadamente 86 MiB), por lo que el peso en memoria es reducido.
- GPU recomendadas: no disponible. El modelo esta orientado al stack de Mobilint (formato MXQv7, libreria `mobilint`) y a aceleradores compatibles con su toolchain; no se especifican GPU concretas.
- Cabe en GPU consumer: no disponible. Al tratarse de un EfficientViT L2 cuantizado, el coste deberia ser bajo, pero la informacion proporcionada no confirma compatibilidad con GPU consumer ni con CUDA.
- Opciones de despliegue: libreria `mobilint` con el artefacto MXQv7 en `aries-rb/`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen de este formato).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/EfficientViT_L2 (este) | no disponible | imagen 224x224 | top-1 0,8463 en ImageNet val | Apache 2.0 | Hugging Face, formato MXQv7 |
| timm/efficientvit_l2.r224_in1k | no disponible | imagen 224x224 | no disponible en la informacion | Apache 2.0 | Hugging Face / timm, pesos PyTorch |
| Otras variantes EfficientViT (L0, L1, L3) | no disponible | imagen 224x224 | no disponible en la informacion | Apache 2.0 | timm / Hugging Face |

La comparativa se limita al modelo base y a otras variantes de la misma familia; no se dispone de datos de modelos alternativos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- Es un clasificador de imagenes con 1000 clases fijas de ImageNet; no genera texto ni responde a instrucciones, por lo que no debe usarse como modelo de lenguaje.
- La cuantizacion introduce una perdida de precision de aproximadamente 0,5 puntos porcentuales (retencion del 99,5 %), lo que puede afectar a clases minoritarias o imagenes dificiles.
- Sesgos conocidos: hereda los sesgos de ImageNet-1k en la distribucion de clases y en la representacion de personas, objetos y escenas; no se documenta ningun analisis de sesgo en la model card.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones de la toolchain y del hardware Mobilint para despliegue en produccion.
- Caveat importante: el formato MXQv7 y la libreria `mobilint` son especificos del ecosistema Mobilint; la portabilidad a otros runtimes (ONNX Runtime estandar, PyTorch, TensorRT) no esta garantizada por la informacion disponible.
- El modelo tiene un uso muy bajo en Hugging Face (4 descargas, 0 likes) y su model card es fundamentalmente un registro de release check, no una documentacion de uso extensa.

## Enlaces
- Hugging Face: https://huggingface.co/mobilint/EfficientViT_L2
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Repositorio de artefactos Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/EfficientViT_L2
- Modelo base en Hugging Face (referencia): https://huggingface.co/timm/efficientvit_l2.r224_in1k
