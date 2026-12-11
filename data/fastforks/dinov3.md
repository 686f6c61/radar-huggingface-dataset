# fastforks/dinov3

## Resumen

fastforks/dinov3 es un paquete de inferencia (no un modelo original) que distribuye y valida los pesos de los backbones DINOv3 ViT de Meta (2025), una familia de transformadores de visión auto-supervisados disenados para extracción de características densas y globales. El repositorio de Hugging Face es unicamente una model card: no aloja pesos. La libreria fastforks descarga los checkpoints originales de los repositorios de Meta, comprueba su SHA-256 y ofrece dos backends de ejecucion (`portable` y `kernels`) con kernels optimizados.

El modelo subyacente, DINOv3, es un ViT con 4 tokens de registro y embeddings posicionales rotatorios (RoPE), entrenado de forma auto-supervisada sobre LVD-1689M (1.689 millones de imagenes curadas a partir de 17.000 millones de imagenes publicas de Instagram). Proporciona características por parche (dense patch features) y una característica global agrupada (pooled image feature), lo que lo hace util como backbone para segmentacion, deteccion, recuperacion visual y clasificacion sin ajuste fino.

La relevancia de este paquete concreto reside en su capa de rendimiento: los kernels propios aceleran la inferencia entre 1,6x y 8,1x frente a la implementacion original en fp32 segun el variant, y el soporte de `torch.compile` y TensorRT reduce la latencia a 1,14 ms por imagen de 224x224 en el variant base. Esta pensado para pipelines de vision en produccion que necesitan extraer embeddings de forma rapida y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con 4 tokens de registro y RoPE; auto-supervisado (DINOv3) |
| Parametros totales | no disponible (4 variants: vits16, vitb16, vitl16, vith16plus) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de cualquier tamano H x W >= 1 |
| Tipos de cuantizacion | fp32 (original), fp16 (portable, kernels, TensorRT); otras no disponibles |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | DINOv3 License (LicenseRef-DINOv3-License); uso comercial permitido segun la tabla de variants, con atribucion y condiciones |
| Formato de pesos | safetensors (model.safetensors de los repositorios de Meta) |

## Arquitectura y entrenamiento

DINOv3 es un transformer de vision (ViT) auto-supervisado. Cada variant emplea parches de 16x16 y se diferencia en el tamano del modelo: `vits16` (small), `vitb16` (base), `vitl16` (large) y `vith16plus` (huge plus). La arquitectura incorpora 4 tokens de registro y embeddings posicionales rotatorios (RoPE), lo que permite procesar imagenes de resolucion arbitraria sin reentrenar y obtener caracteristicas densas por parche ademas de una representacion global agrupada.

El entrenamiento es auto-supervisado, sin etiquetas, sobre LVD-1689M: 1.689 millones de imagenes seleccionadas mediante recuperacion y agrupamiento a partir de 17.000 millones de imagenes publicas de Instagram. El dataset no se ha publicado. La model card no detalla el numero exacto de tokens de entrenamiento ni si hubo etapas de alineacion posteriores; esos datos no estan disponibles en la informacion proporcionada.

La innovacion practica del paquete fastforks es la capa de ejecucion: dos backends (`portable` y `kernels`) con kernels CUDA propios, verificacion de integridad SHA-256 de los pesos descargados y soporte de `torch.compile` y TensorRT. Los pesos no se alojan en el repositorio; se descargan de los repositorios de Meta previa aceptacion de la licencia.

## Capacidades

- Extraccion de caracteristicas de imagen: devuelve `last_hidden_state` (caracteristicas densas por parche), `pooler_output` (caracteristica global) y `hidden_states`.
- Procesamiento de imagenes de resolucion arbitraria: cualquier H x W >= 1, con redimensionado o padding interno.
- Backbone para tareas posteriores: clasificacion, segmentacion semantica, deteccion de objetos y recuperacion visual mediante ajuste ligero o zero-shot.
- Inferencia en fp16 y fp32.
- Aceleracion con `torch.compile` y TensorRT.
- Verificacion de integridad de pesos mediante SHA-256.
- No soporta generacion de texto, tool calling, agentes ni procesamiento de lenguaje.
- No soporta audio ni video de forma nativa segun la informacion disponible.

## Casos de uso

- Recuperacion visual de imagenes (image retrieval): extraer `pooler_output` de un catalogo y construir un indice vectorial; la caracteristica global de DINOv3 es adecuada para busqueda por similitud sin ajuste fino.
- Segmentacion semantica zero-shot: usar las caracteristicas densas por parche (`last_hidden_state`) como entrada a un cabezal ligero o a un clasificador de prototipos, aprovechando la resolucion arbitraria para mantener detalle en imagenes grandes.
- Control de calidad industrial: procesar imagenes de alta resolucion (probado hasta 3000x4000) para detectar defectos por comparacion de embeddings de parche contra una referencia.
- Moderacion de contenido visual: clasificar imagenes mediante un cabezal entrenado sobre los embeddings congelados; el bajo coste de inferencia (1,14 ms por imagen en vitb16 con TensorRT) permite procesar lotes grandes.
- Preprocesamiento para pipelines multimodales: generar embeddings de imagen que alimenten un modelo de lenguaje visual o un sistema de recomendacion.
- Deteccion de duplicados y near-duplicates: comparar `pooler_output` entre imagenes para deduplicar catalogos o datasets de entrenamiento.
- Anotacion asistida: generar caracteristicas densas para herramientas de etiquetado semiautomatico en datasets de segmentacion.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (ImageNet, COCO, ADE20K, etc.). Si incluye mediciones de latencia y memoria sobre GPU RTX 5060 Ti 16 GB con entradas sinteticas de 224x224:

| Modelo | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico kernels (MiB, alloc/reserved) |
|---|---|---|---|---|---|
| dinov3-vitb16 | 6,95 | 4,76 | 1,36 | 4,9x | 167 / 210 |
| dinov3-vith16plus | 48,0 | 14,1 | 8,85 | 1,8x | 1643 / 1670 |
| dinov3-vitl16 | 19,2 | 10,2 | 3,26 | 3,4x | 615 / 628 |
| dinov3-vits16 | 6,47 | 5,19 | 0,799 | 8,1x | 44 / 68 |

Con `torch.compile` y TensorRT en `dinov3-vitb16` a 224x224: 2,85 ms (compile) y 1,14 ms (TensorRT fp16), frente a 4,76 ms en portable. El coste de preparacion es de 16,4 s (compile en frio) y 25,0 s (build de ONNX y engine).

Memoria en imagenes de 3000x4000 (portable, fp16): vitb16 1,6 GiB pico asignado; vith16plus 4,2 GiB; vitl16 2,4 GiB; vits16 1,0 GiB.

## Requisitos de hardware

- VRAM estimada: desde 44 MiB (vits16, kernels, 224x224) hasta 1,6 GiB (vith16plus, kernels, 224x224); en 3000x4000, entre 1,0 y 4,2 GiB segun variant.
- GPU probada: RTX 5060 Ti 16 GB (consumer). Los variants caben en GPUs consumer con al menos 8 GB para imagenes de alta resolucion.
- GPU recomendadas para produccion: RTX 4090, A100, H100 para lotes grandes o resoluciones muy altas; vith16plus es el mas exigente en memoria.
- Despliegue: libreria fastforks (backends `portable` y `kernels`), `torch.compile`, TensorRT (via ONNX). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un modelo de vision.
- Latencia: 0,8-8,9 ms por imagen de 224x224 con kernels segun variant; 1,14 ms con TensorRT en vitb16.
- Carga del modelo: entre 0,06 s (vits16, kernels) y 2,02 s (vith16plus, portable).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/dinov3 (vits16-vith16plus) | ViT auto-supervisado | no disponible | imagen arbitraria | DINOv3 License | pesos en repos de Meta, gateados |
| DINOv2 (Meta) | ViT auto-supervisado | no disponible en la informacion | imagen fija (518x518 tipico) | Apache 2.0 (segun version) | publico |
| CLIP ViT (OpenAI) | ViT + texto | no disponible en la informacion | imagen + texto | MIT (segun version) | publico |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a tipo, licencia y disponibilidad. Para una evaluacion cuantitativa habria que consultar el paper de DINOv3, no incluido aqui.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card. La descarga de pesos requiere aceptar la licencia DINOv3 en cada repositorio de Meta y colocar el archivo en `FASTFORKS_WEIGHTS_PATH`; fastforks no envia el token de Hugging Face.
- Licencia DINOv3: uso comercial permitido segun la tabla de variants, pero con condiciones y atribucion; es imprescindible leer `LICENSE.md` antes de cualquier uso en produccion.
- Modelo exclusivamente de vision: no procesa texto, audio ni video; no soporta tool calling ni agentes.
- Riesgo de sesgo: el dataset LVD-1689M proviene de imagenes publicas de Instagram, con posibles sesgos demograficos y geograficos no cuantificados en la informacion disponible.
- No se han publicado datos de robustez, calibracion ni tasas de error en tareas downstream en la informacion proporcionada.
- Las mediciones de rendimiento se han realizado en una unica GPU (RTX 5060 Ti) con entradas sinteticas; el rendimiento real puede variar con el hardware y el contenido de las imagenes.
- El backend `kernels` requiere CUDA; el backend `portable` es la alternativa sin kernels optimizados.
- Los hashes SHA-256 de la tabla estan truncados a 12 digitos hexadecimales; los completos estan en `card.toml` del repositorio de codigo.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/dinov3
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original (transformers v5.19.0): https://github.com/huggingface/transformers
- Pesos dinov3-vitb16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Pesos dinov3-vith16plus: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Pesos dinov3-vitl16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Pesos dinov3-vits16: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Licencia DINOv3: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m/blob/114c1379950215c8b35dfcd4e90a5c251dde0d32/LICENSE.md
