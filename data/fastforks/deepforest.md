# fastforks/deepforest

## Resumen

DeepForest es un modelo de deteccion de objetos basado en RetinaNet (torchvision) con backbone ResNet-50 FPN, orientado a la deteccion de coronas de arboles y aves individuales en imagenes aereas RGB. Fue desarrollado originalmente por el grupo weecology (Weinstein et al.) y esta empaquetado en el repositorio `fastforks/deepforest`, una implementacion independiente del codigo de referencia (sin dependencia de `deepforest`).

El modelo resuelve el problema de la deteccion individual de objetos en imagenes de teledeteccion de alta resolucion: coronas de arboles en imagenes de la red NEON AOP y aves en proyectos de monitorizacion. Se distribuye en dos variantes (`deepforest-tree` y `deepforest-bird`) con pesos alojados por los autores originales y verificados mediante SHA-256.

Es relevante porque ofrece una implementacion con backends portables y acelerados por kernels, con soporte para imagenes de hasta 3000x4000 en GPU consumer (0.5 GiB de memoria pico) y una mejora de velocidad de hasta 4.2x respecto al codigo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (torchvision) con backbone ResNet-50 FPN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen H x W >= 32, redimensionada a borde corto 800, borde largo max 1333) |
| Tipos de cuantizacion | fp16, fp32 (precisión de ejecucion; cuantizacion no especificada) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos alojados en repositorios de weecology) |

## Arquitectura y entrenamiento

El modelo emplea RetinaNet de torchvision con backbone ResNet-50 FPN. Detecta objetos como cajas con una sola clase, 9 anchors por celda sobre niveles P3 a P7 y una cabeza de clasificacion con focal loss. Las imagenes se redimensionan a borde corto 800 (borde largo limitado a 1333) y se normalizan con la media y desviacion estandar de ImageNet, siguiendo `GeneralizedRCNNTransform`. Se aplica NMS por clase con IoU de 0.05. El modulo `module()` portable expone la red densa completa (logits de clase y deltas de caja de todos los anchors, antes de decodificacion y NMS).

En cuanto a datos de entrenamiento, el modelo de arboles se preentreno con millones de pseudo-etiquetas derivadas de LiDAR sobre imagenes NEON AOP RGB y se ajusto con anotaciones manuales (NeonTreeEvaluation). El modelo de aves se entreno con 250.000 anotaciones procedentes de 13 proyectos. Entre los datos de entrenamiento figuran NEON Airborne Observation Platform RGB y LiDAR, NeonTreeEvaluation, COCO 2017 (train, anotaciones de instancias) e ImageNet-1k. La inicializacion del backbone no esta documentada.

## Capacidades

- Deteccion de objetos en imagenes aereas RGB: coronas de arboles individuales y aves, devolviendo cajas (`boxes`), puntuaciones (`scores`), etiquetas (`labels`) y mascaras de instancia.
- Segmentacion de instancias (tag `instance-segmentation`).
- Soporte de dos backends: `portable` y `kernels`, con aceleracion hasta 4.2x respecto al codigo original.
- Compatibilidad con `torch.compile` y TensorRT (fp16) para optimizacion de inferencia.
- Entrada de una imagen RGB de cualquier tamano H x W >= 32, con padding a multiplo de 32.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes (es un modelo puramente de vision).

## Casos de uso

- Inventario forestal aereo: deteccion y conteo de coronas de arboles individuales en imagenes NEON AOP RGB, adecuado por su entrenamiento con pseudo-etiquetas LiDAR y anotaciones manuales.
- Monitorizacion de biodiversidad aviar: deteccion de aves en imagenes aereas de proyectos de observacion, con el modelo `deepforest-bird` entrenado con 250.000 anotaciones.
- Procesamiento de imagenes de gran tamano: inferencia sobre imagenes de hasta 3000x4000 en GPU consumer (0.5 GiB de memoria pico) gracias al backend portable en fp16.
- Pipelines de teledeteccion en produccion: integracion en flujos que requieren cajas, etiquetas y puntuaciones, con NMS por clase a IoU 0.05 ya incorporado.
- Despliegue acelerado en edge/consumer: uso de kernels y TensorRT para reducir latencia (6.95-8.84 ms por imagen 800x1344) en tareas de deteccion en tiempo cuasi-real.
- Analisis de cobertura vegetal: estimacion de densidad y localizacion de copas a partir de salidas de deteccion sobre tiles RGB, con soporte de mascaras de instancia.

## Benchmarks y rendimiento

Rendimiento medido en RTX 5060 Ti 16 GB (sm_120), entrada 800x1344:

| Metrica | deepforest-bird | deepforest-tree |
|---|---|---|
| Tiempo original fp32 (ms) | 141 | 142 |
| Tiempo original (ms) | 34.7 | 35.8 |
| Tiempo portable (ms) | 21.8 | 22.3 |
| Tiempo kernels (ms) | 8.35 | 8.84 |
| Aceleracion kernels vs original | 4.2x | 4.0x |
| Memoria pico portable (MiB alloc/reserved) | 222 / 278 | 222 / 278 |
| Memoria pico kernels (MiB alloc/reserved) | 179 / 220 | 173 / 198 |

Optimizaciones adicionales (800x1344):

| Modelo | portable | compile | TensorRT (fp16, solo red) | kernels | Compilacion (s, cold first call) | ONNX + build engine (s) |
|---|---|---|---|---|---|---|
| deepforest-bird | 21.8 ms | 14.0 ms | 6.95 ms | 8.35 ms | 14.6 | 23.5 |
| deepforest-tree | 22.3 ms | 14.3 ms | 6.99 ms | 8.84 ms | 16.0 | 23.4 |

Notas de paridad: en CPU float32, max |diff| <= 0.002 frente al original; en GPU float16, mean |diff| <= 1.0 y p99 <= 2.0 en cajas. No se han publicado resultados de benchmarks de precision (mAP u otras metricas de deteccion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0.5 GiB de memoria pico (asignada/reservada 0.5/0.6 GiB) para imagenes de 3000x4000 en fp16 con el backend portable; aproximadamente 173-222 MiB asignados para 800x1344.
- GPU recomendadas: RTX 5060 Ti 16 GB es la referencia de las pruebas; por el bajo consumo de memoria, cabe en GPUs consumer modestas con CUDA (el codigo original usa extensiones CUDA).
- Compatible con TensorRT fp16 y `torch.compile`.
- Backends de despliegue: `portable` y `kernels` (via kernels-libs); la libreria es `fastforks`.
- Latencia: hasta 6.95-6.99 ms por imagen 800x1344 con TensorRT fp16 (solo red); 8.35-8.84 ms con kernels; 21.8-22.3 ms con backend portable.
- Arranque: carga 0.18-0.19 s (portable/kernels); primera llamada 0.16-0.42 s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/deepforest (tree) | RetinaNet ResNet-50 FPN | no disponible | imagen HxW >= 32 (testeado hasta 3000x4000) | MIT | Hugging Face (repo de tarjeta sin pesos; pesos en weecology) |
| fastforks/deepforest (bird) | RetinaNet ResNet-50 FPN | no disponible | imagen HxW >= 32 (testeado hasta 3000x4000) | MIT | Hugging Face (repo de tarjeta sin pesos; pesos en weecology) |
| weecology/deepforest-tree | RetinaNet ResNet-50 FPN | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| weecology/deepforest-bird | RetinaNet ResNet-50 FPN | no disponible | no disponible en esta ficha | MIT | Hugging Face |

No se han identificado modelos comparables independientes con datos detallados en la informacion disponible.

## Limitaciones y advertencias

- Este repositorio contiene unicamente la model card y no aloja pesos: fastforks descarga los pesos de los autores y los verifica por SHA-256; sin acceso a los repositorios de weecology el modelo no es funcional.
- La inicializacion del backbone no esta documentada, lo que afecta a la reproducibilidad del entrenamiento.
- Nivel "experimental" segun la tarjeta; conviene validar el comportamiento en produccion.
- Es un modelo de unica clase: detecta arboles o aves (segun variante), no categorias multiples.
- Riesgo de alucinacion en el sentido de falsos positivos en deteccion de objetos pequenos o solapados, dado el umbral de NMS de IoU 0.05.
- Uso comercial permitido por licencia MIT, pero la tarjeta registra cadenas del codigo original como paquete de investigacion y recomienda verificar la licencia antes de otros usos.
- El rendimiento depende del hardware CUDA; fp16 es la precision por defecto en GPU y la paridad con el original se valida dentro de tolerancias (mean |diff| <= 1.0 en cajas).

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/fastforks/deepforest
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels backend: https://huggingface.co/fastforks/kernel-libs
- Codigo original (weecology/DeepForest, commit 9c063ecd712b): https://github.com/weecology/DeepForest
- Pesos modelo aves: https://huggingface.co/weecology/deepforest-bird
- Pesos modelo arboles: https://huggingface.co/weecology/deepforest-tree
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- card.toml del modelo: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/detection/models/deepforest/card.toml
