# Mearman/photo-to-solid-weights

## Resumen
`Mearman/photo-to-solid-weights` es un repositorio de pesos para el proyecto `photo-to-solid` de Mearman, una herramienta que convierte una imagen (foto de un objeto) en un modelo de sólido 3D. Los pesos corresponden a la conversión del modelo `cgb/triposr-onnx-webgpu` al formato propio del proyecto, en precisión publicada (`int8`) y en media precisión (`fp16`), sin entrenamiento adicional. Se deriva de TripoSR de Stability AI y del codificador DINO ViT-B/16.

Es relevante porque permite ejecutar reconstrucción 3D de un solo paso (single image to 3D) en entornos web y de escritorio mediante ONNX/WebGPU, con un tamaño de repositorio de 1,4 GB y licencia MIT en la capa de pesos. El repositorio incluye un manifiesto con tamaños en bytes y hashes SHA-256 de cada archivo, lo que facilita la verificación de integridad en la carga. No es un modelo de lenguaje: no genera texto ni razona; su tarea es 3D.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | TripoSR: codificador de imagen DINO ViT-B/16 y decodificador de triplano (triplane) a 3D; conversión ONNX/WebGPU (`cgb/triposr-onnx-webgpu`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión a 3D, no de texto) |
| Tipos de cuantizacion | `int8` (precisión publicada) y `fp16` (media precisión) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT (repositorio); componentes derivados con licencias propias: TripoSR MIT, DINO ViT-B/16 Apache-2.0, Objaverse ODC-By 1.0 / CC BY-NC 4.0 / CC0, ImageNet-1k solo investigación educativa no comercial |
| Formato de pesos | Formato propio de `photo-to-solid` con manifiesto de chunks; no es safetensors ni GGUF; contiene blobs `triplane` y `decoder` |

## Arquitectura y entrenamiento
No se ha entrenado ningún modelo en este repositorio: es una conversión de pesos. El modelo subyacente es TripoSR, un sistema de reconstrucción 3D a partir de una sola imagen que usa un codificador de imagen DINO ViT-B/16 para extraer características y un decodificador de triple plano (triplane) que produce una representación 3D, con un decodificador liviano para consultar la geometría. La versión de partida es `cgb/triposr-onnx-webgpu`, ya convertida a ONNX para WebGPU.

El repositorio ofrece dos variantes de precisión: `int8` (triplane de 534.518.608 bytes y decoder de 93.704 bytes) y `fp16` (triplane de 845.158.736 bytes y decoder de 93.704 bytes). El decoder es idéntico en ambas (mismo SHA-256), lo que sugiere que la diferencia de precisión afecta al triplane. Los datos de entrenamiento originales de TripoSR proceden de Objaverse (con licencias mixtas) y de ImageNet-1k para el codificador DINO, con términos de uso no comercial para research/educación en este último. El autor no documenta técnicas adicionales como decodificación especulativa, RLHF o DPO.

## Capacidades
- Reconstrucción 3D a partir de una sola imagen (foto de un objeto) mediante neural rendering/triplane.
- Generación de mallas o representaciones 3D consultables desde el triplano.
- Ejecución en navegador o entorno web mediante ONNX/WebGPU (según el proyecto `photo-to-solid`).
- Doble precisión (`int8` para menor huella y `fp16` para mayor fidelidad numérica).
- Verificación de integridad por chunk mediante manifiesto y hashes SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No es multilingüe: no procesa lenguaje natural.

## Casos de uso
- Digitalización rápida de objetos físicos: a partir de una foto de un objeto pequeño (juguete, pieza de repuesto, mobiliario), generar una representación 3D para visualización o impresión 3D preliminar.
- Prototipado en diseño de producto: crear un borrador 3D de un objeto a partir de una fotografía de referencia para iterar en herramientas de modelado.
- Catálogos de comercio electrónico: generar vistas 3D aproximadas de productos para visores web interactivos usando WebGPU, sin infraestructura de GPU en servidor.
- Educación y demostraciones: explicar conceptos de visión por computador y reconstrucción 3D ejecutando el modelo en el navegador.
- Repuestos y objetos únicos: obtener una malla base de una pieza dañada o sin CAD disponible para su posterior retoque manual.
- Integración en pipelines de creación de contenido: alimentar escenas 3D en motores de juego o visores AR con modelos generados desde fotos, cuando no se requiere alta fidelidad topológica.
- Verificación de integridad en despliegues: usar los hashes SHA-256 del manifiesto para comprobar que los chunks descargados no están corruptos antes de cargarlos en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de calidad de reconstrucción (por ejemplo, Chamfer distance o PSNR) ni comparativas con otros modelos de image-to-3D.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del triplane es de 534 MB (`int8`) o 845 MB (`fp16`), más el codificador DINO ViT-B/16 y las activaciones, por lo que se espera que quepa en GPUs consumer de 8 GB o menos, aunque el dato no está confirmado por el autor.
- GPU recomendadas: no disponible. Al ejecutarse vía ONNX/WebGPU, puede funcionar en GPUs con soporte WebGPU (incluidas integradas recientes), pero no hay datos de rendimiento.
- ¿Cabe en consumer GPU? No confirmado; el tamaño de pesos sugiere que sí en tarjetas con 6-8 GB, pero falta validación.
- Opciones de despliegue: `photo-to-solid` (https://github.com/Mearman/photo-to-solid), que carga los chunks y valida el manifiesto; la base `cgb/triposr-onnx-webgpu` está pensada para ONNX/WebGPU. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Precisión/formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mearman/photo-to-solid-weights | Pesos convertidos de TripoSR (ONNX/WebGPU) | no disponible | int8, fp16 (formato propio) | MIT (repo); componentes con licencias mixtas | Hugging Face, 0 descargas |
| cgb/triposr-onnx-webgpu | Base ONNX/WebGPU de TripoSR | no disponible | ONNX | no disponible | Hugging Face |
| stabilityai/TripoSR | Modelo original image-to-3D | no disponible | PyTorch | MIT | Hugging Face |
| facebook/dino-vitb16 | Codificador de imagen usado como backbone | ViT-B/16 (≈86 M, según arquitectura estándar) | PyTorch | Apache-2.0 | Hugging Face |

Nota: los datos de parámetros de TripoSR y de la conversión ONNX no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no tiene capacidades de razonamiento ni de chat.
- Licencias en cascada: aunque el repositorio es MIT, los componentes derivados incluyen Objaverse con objetos CC BY-NC 4.0 y CC BY-NC-SA 4.0, y el codificador DINO se entrenó con ImageNet-1k bajo términos de acceso solo para investigación y educación no comercial. El uso comercial puede requerir revisión legal.
- La calidad de la reconstrucción 3D depende de la imagen de entrada; no hay métricas publicadas que cuantifiquen el error geométrico.
- El formato de pesos es propio del proyecto `photo-to-solid`; no es interoperable con safetensors, GGUF ni con cargadores estándar de PyTorch.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- El decoder es idéntico en `int8` y `fp16`; si se espera una mejora de precisión en el decoder al cambiar de variante, no se producirá.
- Riesgo de alucinación geométrica: como todo modelo image-to-3D, puede inventar partes no visibles del objeto en la foto.
- No se documentan sesgos específicos, pero hereda los sesgos de Objaverse e ImageNet en la distribución de objetos representados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Mearman/photo-to-solid-weights
- Proyecto que consume los pesos: https://github.com/Mearman/photo-to-solid
- Modelo base ONNX/WebGPU: https://huggingface.co/cgb/triposr-onnx-webgpu/tree/6f63d20348a169e9a2f04bdd8c520816dd3200e0
- TripoSR upstream: https://huggingface.co/stabilityai/TripoSR/tree/5b521936b01fbe1890f6f9baed0254ab6351c04a
- Dataset Objaverse: https://huggingface.co/datasets/allenai/objaverse
- DINO ViT-B/16: https://huggingface.co/facebook/dino-vitb16/tree/f205d5d8e640a89a2b8ef0369670dfc37cc07fc2
- ImageNet-1k: https://www.image-net.org/
