# fastforks/tipsv2

## Resumen

TIPSv2 es una familia de codificadores de imagen basados en Vision Transformer (ViT-B y ViT-L con parche de 14 px) desarrollados por Google DeepMind y presentados en CVPR 2026. El modelo se entrena con preentrenamiento texto-imagen y alineamiento parche-texto, lo que le permite producir tanto tokens densos por parche como dos tokens globales (CLS y pooled) a cualquier resolucion de entrada, con un tamano nativo de 448 px. Su proposito es servir como backbone de extraccion de caracteristicas visuales de proposito general, apto para tareas downstream como clasificacion, recuperacion o segmentacion via kNN o cabezas ligeras.

El repositorio `fastforks/tipsv2` no aloja pesos: es una model card de integracion que permite a la libreria `fastforks` descargar los pesos originales de Google, verificarlos contra hashes SHA-256 y ejecutarlos con dos backends (`portable` en PyTorch puro y `kernels` con kernels optimizados). La relevancia actual radica en que ofrece una via reproducible y verificable para desplegar estos encoders con aceleraciones sustanciales (hasta 4,7x frente al codigo original en el caso de ViT-B/14) manteniendo la paridad numerica con la implementacion de referencia.

La licencia es Apache-2.0 tanto para el codigo como para los pesos, lo que permite uso comercial. El modelo esta marcado como "experimental" por el autor de la integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parche de 14 px, preentrenamiento texto-imagen con alineamiento parche-texto |
| Parametros totales | no disponible (variantes ViT-B/14 y ViT-L/14) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de cualquier H x W >= 1) |
| Tipos de cuantizacion | fp32, fp16 (soportados en los backends portable y kernels); no se documentan cuantizaciones enteras |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto en inferencia) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors (`model.safetensors` en los repos de autor) |

## Arquitectura y entrenamiento

TIPSv2 emplea un transformer de vision con parches de 14x14 px, en dos escalas: ViT-B/14 y ViT-L/14. La innovacion principal es el preentrenamiento texto-imagen con alineamiento a nivel de parche, que dota al modelo de representaciones densas (un token por parche) ademas de dos tokens globales (CLS y pooled). El modelo acepta imagenes de cualquier resolucion H x W >= 1, redimensionando o rellenando internamente, y tiene un tamano nativo de 448 px. Las salidas expuestas son `last_hidden_state`, `pooler_output` y `hidden_states`.

Los datos de entrenamiento consisten en pares imagen-texto, aunque el dataset concreto no se nombra en el README ni en las model cards de las revisiones fijadas. No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de ajuste. La integracion `fastforks` anade dos backends: `portable` (PyTorch puro, fp16 por defecto) y `kernels` (kernels optimizados), con verificacion de pesos por SHA-256 y comprobacion de paridad numerica frente al codigo original (diferencia maxima de 6,9e-05 en CPU fp32 y error medio <= 1,9 % en GPU fp16).

## Capacidades

- Extraccion de caracteristicas de imagen: genera tokens densos por parche y una representacion global pooled para una unica imagen RGB de entrada.
- Soporte de resoluciones arbitrarias: acepta cualquier H x W >= 1, con redimensionado o padding interno; probado hasta 3000x4000 px.
- Clasificacion via kNN: las caracteristicas CLS/pooled permiten clasificacion sin ajuste fino (kNN con voto ponderado por similitud).
- Recuperacion y similitud visual: las representaciones globales sirven para busqueda por similitud entre imagenes.
- Tareas densas: los tokens por parche habilitan segmentacion, deteccion o correspondencia densa con cabezas ligeras.
- Dos backends de ejecucion (`portable`, `kernels`) y compatibilidad con `torch.compile`, ONNX y TensorRT.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: es exclusivamente un encoder de vision.

## Casos de uso

- Busqueda visual por similitud: indexar las representaciones pooled de un catalogo de imagenes y recuperar las mas cercanas a una consulta mediante distancia coseno, aprovechando la ventana de entrada arbitraria para no perder detalle en imagenes grandes.
- Clasificacion de imagenes sin ajuste fino: usar kNN sobre las caracteristicas CLS con un conjunto etiquetado pequeno, adecuado cuando no hay presupuesto para entrenar una cabeza supervisada.
- Preprocesado de pipelines multimodales: servir como encoder visual congelado para un LLM o un sistema de retrieval-augmented generation sobre documentos escaneados.
- Segmentacion y deteccion con cabezas ligeras: explotar los tokens densos por parche para tareas densas con decodificadores pequenos, reduciendo el coste frente a entrenar un backbone desde cero.
- Moderacion de contenido visual: extraer embeddings de imagenes subidas por usuarios y compararlas contra un banco de referencias para detectar duplicados o contenido prohibido.
- Control de calidad industrial: comparar caracteristicas de imagenes de producto o de piezas frente a una referencia para detectar defectos o desviaciones.
- Despliegue en hardware de consumo: ejecutar ViT-B/14 en fp16 sobre una RTX 5060 Ti 16 GB con 204 MiB de memoria pico asignada a 224x224, lo que permite prototipado local sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados de exactitud (kNN top-1 sobre ImageNet-1k val, k = 20, 10000 imagenes etiquetadas / 5000 de test, recorte central 224, caracteristica CLS/pooled):

| Variante | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|
| `tipsv2-b14` | 59,34 % | 59,30 % | 59,36 % | 59,40 % | 59,16 % |
| `tipsv2-l14` | 63,48 % | 63,44 % | 63,42 % | 63,42 % | 63,42 % |

Rendimiento y memoria (features sinteticas 224x224, RTX 5060 Ti 16 GB):

| Modelo | Tiempo original fp32 | Original | Portable | Kernels | Aceleracion kernels vs original | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| `tipsv2-b14` | 7,03 ms | 7,21 ms | 2,93 ms | 1,49 ms | 4,7x | 204 / 224 | 206 / 226 |
| `tipsv2-l14` | 21,9 ms | 14,2 ms | 6,15 ms | 4,58 ms | 3,1x | 621 / 624 | 624 / 648 |

Con `torch.compile` y TensorRT (fp16): `tipsv2-b14` alcanza 1,33 ms con TensorRT y 2,18 ms con compile; `tipsv2-l14` alcanza 4,28 ms y 6,04 ms respectivamente. El coste de preparacion es de 9,18 s (compile en frio) y 41,5 s (ONNX + engine) para B/14, y 12,4 s / 47,9 s para L/14.

## Requisitos de hardware

- VRAM estimada: 204 MiB asignados (224 MiB reservados) para ViT-B/14 en portable a 224x224; 621 MiB (624 reservados) para ViT-L/14. Con TensorRT la reserva sube a 422 MiB y 1264 MiB respectivamente.
- Entradas grandes: probado hasta 3000x4000 px con 1,4 GiB de pico asignado (B/14) y 2,2 GiB (L/14) en fp16.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2-4 GB de VRAM para uso general; los benchmarks se midieron en una RTX 5060 Ti 16 GB (sm_120). Para lotes grandes o resoluciones altas, A100 o H100 aportan margen.
- Cabe en GPU de consumo: si, con holgura; una RTX 3060 de 12 GB o superior es suficiente para las variantes B/14 y L/14 a resoluciones tipicas.
- Opciones de despliegue: libreria `fastforks` (backends `portable` y `kernels`), `torch.compile`, exportacion a ONNX y TensorRT. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son para modelos generativos, no aplicables a este encoder).
- Latencia y throughput: 1,49 ms por imagen a 224x224 con kernels en B/14 y 4,58 ms en L/14; el tiempo de carga del modelo es de 0,20 s (portable) a 1,42 s (kernels) para B/14.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIPSv2 B/14 | no disponible | imagen arbitraria, nativo 448 px | 59,3 % kNN ImageNet-1k | Apache-2.0 | Hugging Face (pesos de Google) |
| TIPSv2 L/14 | no disponible | imagen arbitraria, nativo 448 px | 63,4 % kNN ImageNet-1k | Apache-2.0 | Hugging Face (pesos de Google) |
| CLIP ViT-B/14 | no disponible en la informacion | imagen + texto | no disponible | no disponible | no disponible |
| DINOv2 ViT-B/14 | no disponible en la informacion | imagen | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos comparables bajo el mismo protocolo, por lo que la comparativa cuantitativa con CLIP, DINOv2 u otros encoders queda como "no disponible".

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto ni genera lenguaje; no sirve para tareas de generacion, agentes o tool calling.
- Marcado como "experimental" por el autor de la integracion; no se garantiza estabilidad de API ni de resultados entre versiones.
- El repositorio no aloja pesos: depende de la disponibilidad de los repos de Google y de la verificacion por SHA-256; si los pesos cambian de revision, la integracion puede fallar.
- Riesgo de sesgo: al entrenarse con pares imagen-texto no documentados, puede heredar sesgos de representacion de ese corpus; el dataset no se nombra, lo que dificulta auditar su composicion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las caracteristicas pueden producir similitudes erroneas en dominios muy alejados de la distribucion de entrenamiento.
- Precision: en GPU fp16 el error medio frente a la referencia es de hasta 1,9 % y el p99 de hasta 6,9 %; para aplicaciones sensibles a la precision conviene usar fp32.
- Memoria en resoluciones extremas: devolver todos los hidden states de ViT-L/14 a 768x1024 reduce el pico de 1443 a 1113 MiB en portable (dato truncado en la model card).
- Licencia: Apache-2.0 permite uso comercial, pero el autor advierte que el paquete original es "research-use" y recomienda revisar las cadenas de licencia antes de otros usos.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/tipsv2
- Repositorio de codigo de la integracion: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Codigo original de Google DeepMind: https://github.com/google-deepmind/tips (commit `bf10a73`)
- Pesos ViT-B/14: https://huggingface.co/google/tipsv2-b14
- Pesos ViT-L/14: https://huggingface.co/google/tipsv2-l14
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Definicion de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/features/models/tipsv2/card.toml
