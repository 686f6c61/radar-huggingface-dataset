# fastforks/fast-acvnet

## Resumen

Fast-ACVNet es una familia de modelos de emparejamiento estéreo (stereo matching) para estimación de disparidad y profundidad a partir de un par de imágenes rectificadas izquierda/derecha. El trabajo original es de Xu et al. (2022) y esta implementación la distribuye el proyecto fastforks, que no aloja pesos propios: descarga los checkpoints de los autores originales (gangweix/Fast-ACVNet) y los verifica mediante SHA-256. El repositorio de Hugging Face es únicamente una model card, sin pesos.

La arquitectura emplea MobileNetV2 como extractor de características y un mecanismo de atención basado en un volumen de correlación (agrupado a 1/8 y propagado a 1/4; en la variante Fast-ACVNet+ directamente a 1/4) que selecciona las 24 disparidades más probables de un volumen de concatenación. A continuación aplica un hourglass 3D, un soft-argmax top-2 y un upsampling por superpíxeles, con disparidad máxima de 192 píxeles. El resultado es un mapa de disparidad en píxeles de la vista izquierda.

Su relevancia actual radica en el rendimiento computacional: en resolución 994x1482 procesa un par estéreo en torno a 38-70 ms según backend y variante, con un pico de memoria de aproximadamente 650-1450 MiB. Se ofrecen ocho variantes de pesos (generalization, KITTI 2012, KITTI 2015 y SceneFlow, en versiones base y plus) y dos backends de ejecución (`portable` y `kernels`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con extractor MobileNetV2, volumen de correlación con atención, hourglass 3D, soft-argmax top-2 y upsampling por superpíxeles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de cualquier H x W >= 32, con padding a múltiplo de 32 |
| Tipos de cuantizacion | fp32 (original) y fp16 (portable y kernels) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Código MIT; pesos sin licencia explícita de los autores ("MIT assumed from code"); licencia del repo: other / see-model-card |
| Formato de pesos | checkpoints `.ckpt` de PyTorch (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Fast-ACVNet sigue un diseño de dos etapas. Primero extrae características con MobileNetV2 y construye un volumen de correlación agrupado a resolución 1/8, del que deriva pesos de atención que se propagan a 1/4 (en Fast-ACVNet+ la atención se calcula directamente a 1/4). Esos pesos seleccionan las top-24 disparidades de un volumen de concatenación, lo que reduce drásticamente el coste frente a los métodos que procesan el volumen completo. Después, un hourglass 3D refina las coincidencias, un soft-argmax top-2 produce la disparidad subpíxel y un módulo de upsampling por superpíxeles recupera la resolución completa. La disparidad máxima soportada es de 192 píxeles.

El entrenamiento se realizó sobre el dataset Freiburg SceneFlow, compuesto por FlyingThings3D, Driving y Monkaa. No se documenta en la información disponible el número exacto de tokens ni de pares de entrenamiento, ni si hubo etapas de refinamiento específicas más allá del entrenamiento supervisado con ground truth sintético. Las variantes KITTI 2012 y KITTI 2015 corresponden a ajuste fino sobre esos conjuntos de datos reales.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad derivados de la disparidad (pipeline `depth-estimation`).
- Procesamiento de resoluciones arbitrarias con H y W múltiplos de 32; probado hasta 3000x4000 píxeles.
- Ocho variantes de pesos especializadas: generalization (escenas generales), KITTI 2012, KITTI 2015 y SceneFlow, en versiones base y plus.
- Dos backends de ejecución: `portable` (compatible, fp16) y `kernels` (kernels CUDA optimizados, mayor velocidad).
- Verificación de integridad de pesos mediante SHA-256 antes de la carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- **Reconstrucción 3D y nubes de puntos**: a partir del mapa de disparidad se puede triangular la profundidad y generar nubes de puntos para escenas de interior o exterior; el modelo es adecuado por su bajo coste de memoria (unos 650 MiB en backend portable a 994x1482).
- **Vehículos autónomos y ADAS**: las variantes KITTI 2012 y KITTI 2015 están ajustadas sobre datos de conducción real, por lo que sirven para estimar distancia a obstáculos y peatones en tiempo casi real (38-70 ms por par).
- **Robótica de manipulación**: la variante generalization permite obtener profundidad densa en escenas no estructuradas con una cámara estéreo, sin necesidad de calibración distinta a la rectificación estándar.
- **Drones y navegación aérea**: el soporte de resoluciones de hasta 3000x4000 píxeles con unos 5 GiB de pico permite procesar imágenes de alta resolución de cámaras aéreas para mapeo y evitación de obstáculos.
- **Realidad aumentada y captura volumétrica**: la rapidez del backend `kernels` (38-46 ms a 994x1482) facilita la reconstrucción de profundidad por fotograma en aplicaciones interactivas.
- **Inspección industrial y metrología**: la disparidad subpíxel mediante soft-argmax top-2 permite medir distancias y deformaciones en piezas con precisión de fracción de píxel.
- **Procesamiento por lotes de pares estéreo**: la API portable permite ejecutar en GPU consumer (probado en RTX 5060 Ti de 16 GB) para tareas offline de generación de mapas de profundidad a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (EPE, D1, etc.) en la información disponible. Los únicos datos cuantitativos son de velocidad y memoria:

| Modelo | Resolución | Backend | Tiempo (ms) | Memoria pico (MiB) |
|---|---|---|---|---|
| fast-acvnet-generalization | 994x1482 | original fp32 | 101 | 1421 / 1506 |
| fast-acvnet-generalization | 994x1482 | portable fp16 | 54.7 | 653 / 756 |
| fast-acvnet-generalization | 994x1482 | kernels | 38.1 | 654 / 716 |
| fast-acvnet-plus-generalization | 994x1482 | original fp32 | 138 | 1441 / 1522 |
| fast-acvnet-plus-generalization | 994x1482 | portable fp16 | 70.5 | 651 / 756 |
| fast-acvnet-plus-generalization | 994x1482 | kernels | 46.5 | 651 / 716 |
| fast-acvnet-plus-kitti12 | 994x1482 | portable fp16 | 70.6 | 651 / 756 |
| fast-acvnet-plus-kitti12 | 994x1482 | kernels | 46.5 | 651 / 716 |

El backend `kernels` ofrece una aceleración de 1.4x a 1.5x frente a `portable`. En resolución 3000x4000 el pico asignado es de 4.9-5.0 GiB y el reservado de 7.9 GiB (fp16, RTX 5060 Ti 16 GB). El tiempo de carga es de 0.18-0.68 s y la primera llamada de 0.62-1.73 s según backend.

## Requisitos de hardware

- **VRAM estimada**: unos 650 MiB asignados (756 MiB reservados) a 994x1482 en fp16; unos 4.9-5.0 GiB asignados (7.9 GiB reservados) a 3000x4000.
- **GPU probada**: RTX 5060 Ti de 16 GB (backend portable y kernels, fp16).
- **GPU recomendadas**: cualquier GPU CUDA con al menos 8 GB para resoluciones medias; 16 GB o más para resoluciones de 3000x4000. No se documentan pruebas en A100 ni H100.
- **Cabe en GPU consumer**: sí, en tarjetas de gama media-alta con 8-16 GB.
- **Opciones de despliegue**: librería `fastforks` con backends `portable` y `kernels`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- **Latencia y throughput**: 38-101 ms por par a 994x1482 según backend y variante; la primera llamada tarda entre 0.62 y 1.73 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión de Fast-ACVNet en la información proporcionada, por lo que no es posible comparar su calidad frente a alternativas como ACVNet, CREStereo, RAFT-Stereo o IGEV-Stereo. A continuación se indican únicamente los datos estructurales conocidos de este modelo:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Fast-ACVNet | no disponible | H x W >= 32, hasta 3000x4000 probado | Código MIT; pesos sin licencia explícita | Pesos vía enlaces de los autores, verificados por SHA-256 |
| ACVNet (original) | no disponible | no disponible | no disponible | Repo de los autores |
| Alternativas estéreo (CREStereo, RAFT-Stereo, IGEV-Stereo) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos**: al entrenarse principalmente sobre SceneFlow (sintético) y ajustarse sobre KITTI, puede degradarse en dominios muy distintos (interiores, escenas nocturnas, texturas repetitivas).
- **Alucinación**: en zonas ocluidas, sin textura o con reflejos, el mapa de disparidad puede contener errores que no son evidentes visualmente; conviene validar con métricas de confianza.
- **Limitaciones de contexto**: requiere pares de imágenes rectificadas; la disparidad máxima está limitada a 192 píxeles, lo que restringe la profundidad mínima alcanzable según la línea base estéreo.
- **Idioma**: no aplica, es un modelo de visión.
- **Licencia**: el código es MIT, pero los autores no declaran una licencia separada para los pesos; la model card indica "MIT assumed from code" y califica el paquete como de uso en investigación. Es necesario revisar los términos antes de un uso comercial.
- **Producción**: el repositorio de Hugging Face no contiene pesos; la descarga depende de enlaces de Google Drive de los autores, lo que puede afectar a la reproducibilidad y a la disponibilidad a largo plazo. La verificación SHA-256 mitiga el riesgo de integridad, pero no el de disponibilidad.
- **Formato**: los pesos están en `.ckpt` de PyTorch, no en safetensors, lo que implica riesgos de seguridad en la carga si no se verifica la procedencia.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/fast-acvnet
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de Fast-ACVNet: https://github.com/gangweix/Fast-ACVNet (commit `61d5375e1816`)
- Licencia del código original: https://github.com/gangweix/Fast-ACVNet/blob/61d5375e1816f124f4417cea506eeaddac1504e4/LICENSE.md
- Fichero `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/fast_acvnet/card.toml
