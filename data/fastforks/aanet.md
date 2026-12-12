# fastforks/aanet

## Resumen

AANet (Adaptive Aggregation Network) es un modelo de estimación de disparidad estéreo presentado por Haofei Xu y Jiaming Zhang en 2020. Resuelve el problema del emparejamiento estéreo denso (stereo matching) sustituyendo las costosas convoluciones 3D que dominaban el estado del arte por un esquema de agregación de costes basado en muestreo deformable disperso sobre una pirámide de correlación 2D, primero intra-escala y después entre escalas. El resultado es un modelo mucho más ligero y rápido que mantiene una precisión competitiva.

El repositorio `fastforks/aanet` no contiene pesos: es una model card de integración que documenta cómo el framework fastforks descarga los checkpoints originales de los autores, los verifica mediante SHA-256 y los ejecuta a través de dos backends (`portable` en PyTorch puro y `kernels` con kernels CUDA optimizados). Incluye dos variantes: `aanet-sceneflow` y `aanet-plus-sceneflow`, ambas entrenadas sobre Freiburg SceneFlow.

Es relevante ahora porque ofrece una vía de despliegue reproducible y con mediciones detalladas de latencia y memoria en GPU de consumo (RTX 5060 Ti 16 GB), algo poco habitual en modelos estéreo de investigación. La entrada es un par de imágenes rectificadas izquierda/derecha y la salida es un mapa de disparidad en píxeles de la vista izquierda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con pirámide de correlación 2D y agregación de costes por muestreo deformable disperso (intra-escala e inter-escala); sin convoluciones 3D |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada H x W >= 96 (plus) o >= 48 (base), con padding a múltiplo de 96 o 48 respectivamente |
| Tipos de cuantizacion | fp32 y fp16 (los benchmarks comparan ambas); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de visión, sin entrada de texto) |
| Licencia | Código Apache-2.0; los autores no declaran licencia separada para los pesos. La model card la registra como "other / see-model-card" y asume Apache-2.0 para los pesos a partir del código |
| Formato de pesos | `.pth` (checkpoints PyTorch de los autores, no alojados en el repo) |
| Tarea | stereo / depth-estimation (salida: mapa de disparidad) |
| Backends | `portable` (PyTorch) y `kernels` (CUDA) |
| Datos de entrenamiento | Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa) |

## Arquitectura y entrenamiento

AANet construye una pirámide de correlación 2D a partir de las características extraídas de ambas imágenes y aplica agregación de costes mediante muestreo deformable disperso: en lugar de convoluciones 3D sobre un volumen de coste, aprende offsets de muestreo que recogen información de posiciones relevantes del vecindario. La agregación se realiza en dos fases, intra-escala (dentro de cada nivel de la pirámide) e inter-escala (combinando niveles), lo que permite capturar contexto amplio sin el coste computacional y de memoria de las convoluciones 3D. La variante `plus` añade módulos adicionales de refinamiento y opera con un padding mínimo de 96 píxeles frente a los 48 de la variante base.

El entrenamiento se realizó sobre el dataset sintético Freiburg SceneFlow, compuesto por FlyingThings3D, Driving y Monkaa. La información disponible no detalla el número de tokens ni de iteraciones, ni si hubo etapas de ajuste fino con datos reales en estas variantes concretas. La innovación técnica central es precisamente la eliminación de las convoluciones 3D, que en los benchmarks se traduce en una reducción de memoria de pico de 3652 MiB a 1142 MiB (portable) y 813 MiB (kernels) para `aanet-plus-sceneflow` a 994x1482, con una latencia de 88,9 ms frente a 263 ms del código original en fp32.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha, con salida en píxeles de la vista izquierda.
- Procesamiento de resoluciones variables: cualquier H x W por encima del mínimo, con padding automático a múltiplo de 96 (plus) o 48 (base).
- Ejecución en fp32 y fp16, con resultados de precisión prácticamente idénticos entre precisiones según la tabla de exactitud.
- Backend `portable` en PyTorch puro y backend `kernels` con kernels CUDA optimizados, con aceleraciones de 1,4x a 2,2x frente al código original.
- Compatibilidad con `torch.compile` y exportación a ONNX con construcción de motor TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola pasada.

## Casos de uso

- Reconstrucción 3D y nubes de puntos: el mapa de disparidad alimenta la triangulación estéreo para generar profundidad métrica en pipelines de fotogrametría o robótica, gracias a la salida densa por píxel y al soporte de resoluciones altas (hasta 12 MP con el backend `kernels`).
- Vehículos autónomos y ADAS en prototipado: un par estéreo rectificado de cámara frontal produce profundidad a 53,9 ms por frame a 720x1280 con `aanet-plus-sceneflow` en modo `kernels`, suficiente para experimentación en tiempo real sobre GPU de consumo.
- Robótica móvil y drones: el bajo consumo de memoria (178 MiB asignados a 480x640 con `kernels`) permite ejecutar el modelo junto a otros módulos de percepción en una sola GPU.
- Inspección industrial y metrología: la variante base procesa imágenes de 12 MP (3000x4000) en 967,9 ms con `kernels` y 3967 MiB de pico, adecuada para medición de profundidad en piezas de gran formato.
- Generación de datos sintéticos y aumento de dataset: el modelo puede producir mapas de disparidad de referencia sobre pares estéreo para preentrenar o validar otros sistemas de profundidad.
- Investigación en stereo matching: al ser una implementación de referencia con benchmarks reproducibles frente al código original, sirve como línea base para comparar nuevas técnicas de agregación de costes.
- Captura de profundidad en dispositivos de consumo: con `aanet-sceneflow` a 480x640 en 25,9 ms y 148 MiB, cabe en GPUs de gama media para aplicaciones interactivas.

## Benchmarks y rendimiento

Exactitud sobre datasets públicos (bad > 1 px % / EPE para ETH3D; bad > 2 px % / EPE para Middlebury 2014 trainingH):

| Variante | Dataset | Original fp32 | Portable | Kernels |
|---|---|---|---|---|
| `aanet-sceneflow` | ETH3D two-view train | 14,64 / 0,697 | 14,63 / 0,697 | 14,64 / 0,698 |
| `aanet-sceneflow` | Middlebury 2014 trainingH | 32,15 / 6,305 | 32,16 / 6,301 | 32,16 / 6,303 |
| `aanet-plus-sceneflow` | ETH3D two-view train | 18,48 / 0,811 | 18,50 / 0,811 | 18,50 / 0,812 |
| `aanet-plus-sceneflow` | Middlebury 2014 trainingH | no disponible en el extracto | no disponible | no disponible |

Latencia y memoria a 994x1482 (Middlebury 2014 half, RTX 5060 Ti 16 GB):

| Modelo | Original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | Pico MiB (kernels) |
|---|---|---|---|---|---|---|
| `aanet-plus-sceneflow` | 263 ms | 194 ms | 159 ms | 88,9 ms | 2,2x | 813 / 920 |
| `aanet-sceneflow` | 289 ms | 178 ms | 140 ms | 101 ms | 1,8x | 536 / 644 |

Rendimiento a tamaños fijos con backend `kernels` (tiempo / pico asignado / reservado en MiB):

| Modelo | 480x640 | 720x1280 | 1080x1920 | 12 MP (3000x4000) |
|---|---|---|---|---|
| `aanet-plus-sceneflow` | 28,8 ms / 178 / 244 | 53,9 ms / 501 / 696 | 128,5 ms / 1049 / 1430 | 793,2 ms / 5752 / 8230 |
| `aanet-sceneflow` | 25,9 ms / 148 / 196 | 59,2 ms / 344 / 602 | 152,4 ms / 728 / 1252 | 967,9 ms / 3967 / 6854 |

## Requisitos de hardware

- VRAM estimada: desde unos 148 MiB de pico asignado a 480x640 con `aanet-sceneflow` en `kernels`, hasta 5752 MiB a 12 MP con `aanet-plus-sceneflow` en `kernels`. En modo `portable` el consumo es notablemente mayor (9603 MiB a 12 MP con la variante base).
- GPU recomendadas: RTX 5060 Ti 16 GB es la plataforma de referencia de los benchmarks (sm_120). Cualquier GPU NVIDIA con suficiente VRAM sirve; para 12 MP conviene 12 GB o más.
- Cabe en GPU de consumo: sí, holgadamente a resoluciones habituales (480p a 1080p) y con margen incluso en GPUs de 8 GB para la variante base.
- Opciones de despliegue: framework fastforks con backends `portable` y `kernels`; exportación a ONNX y motor TensorRT (fp16); `torch.compile` como alternativa de aceleración.
- Latencia y throughput: a 720x1280, 53,9 ms por par con `aanet-plus-sceneflow` en `kernels` (aproximadamente 18,5 pares por segundo); a 1080x1920, 128,5 ms (aproximadamente 7,8 pares por segundo). La primera llamada con `kernels` tarda 0,09 s (plus) y 0,10 s (base); la compilación con `torch.compile` requiere 89,3 s en frío y la construcción de motor TensorRT 145 s.

## Comparativa con modelos similares

| Modelo | Enfoque | Agregación de costes | Precisión ETH3D (bad > 1 px %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AANet `aanet-sceneflow` | CNN 2D | Muestreo deformable disperso | 14,64 | Apache-2.0 (código) | Pesos vía enlace del autor |
| AANet `aanet-plus-sceneflow` | CNN 2D | Muestreo deformable disperso | 18,50 | Apache-2.0 (código) | Pesos vía enlace del autor |
| Modelos con convoluciones 3D (referencia del paper) | CNN 3D | Volumen de coste 3D | no disponible en la información | no disponible | no disponible |
| RAFT-Stereo y similares | Redes recurrentes | Correlación + GRU | no disponible en la información | no disponible | no disponible |

La información proporcionada no incluye resultados de modelos competidores sobre los mismos datasets, por lo que la comparación cuantitativa con alternativas como RAFT-Stereo, PSMNet o GA-Net no puede completarse sin inventar datos. Lo que sí se documenta es la comparación frente al código original de los propios autores: el backend `kernels` reduce la latencia entre 1,8x y 2,2x y la memoria de pico hasta un 78 % en `aanet-plus-sceneflow` a 994x1482.

## Limitaciones y advertencias

- Requiere pares de imágenes rectificadas; no realiza rectificación ni calibración por sí mismo.
- Entrenado únicamente sobre datos sintéticos de SceneFlow: el dominio de aplicación puede degradar la precisión en escenas reales sin ajuste fino, como refleja el EPE de 6,305 en Middlebury 2014 trainingH.
- La licencia de los pesos no está declarada explícitamente por los autores; la model card asume Apache-2.0 a partir del código, pero recomienda verificar antes de cualquier uso comercial.
- El repositorio no aloja pesos: depende de enlaces externos de Google Drive y de la verificación SHA-256 del framework fastforks, lo que introduce un punto de fallo en la cadena de suministro.
- No procesa texto ni dispone de capacidades de razonamiento, tool calling o agentes; cualquier uso en pipelines conversacionales exige un modelo adicional.
- El backend `portable` consume mucha más memoria que `kernels` a resoluciones altas (9603 MiB frente a 3967 MiB a 12 MP en la variante base), lo que puede provocar OOM en GPUs de 8 GB.
- La compilación con `torch.compile` y la construcción de motores TensorRT añaden entre 80 y 210 segundos de preparación en frío, poco adecuados para despliegues efímeros.
- No se documentan sesgos específicos ni tasas de alucinación por tratarse de una tarea de regresión densa, pero los mapas de disparidad pueden presentar artefactos en regiones ocluidas, superficies sin textura y bordes de objetos.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/aanet
- Código del framework fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original de AANet: https://github.com/haofeixu/aanet
- Licencia del código original: https://github.com/haofeixu/aanet/blob/8d0d747e69bbdba43e2578b60ad7df63ba7fdac2/LICENSE
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Definición de variantes y hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/aanet/card.toml
- Pesos `aanet+_sceneflow.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1m3Wo2k7w3OlVaDYdIm-x9K8_frQ4Vq9u
- Pesos `aanet_sceneflow.pth`: https://drive.usercontent.google.com/download?export=download&confirm=t&id=1_OuMEE5v5DcSUuKUZeCBZ17TZgxi4--h
