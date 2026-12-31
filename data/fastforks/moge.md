# fastforks/moge

## Resumen

MoGe es una familia de modelos de estimacion de profundidad monoculo y geometria metrica desarrollada por Microsoft Research (Wang et al., Microsoft). A partir de una unica imagen RGB, el modelo predice un mapa de puntos afin, una mascara de validez, normales de superficie y una escala metrica, ademas de recuperar la longitud focal y el desplazamiento de la camara a partir de esos puntos. La arquitectura combina un backbone DINOv2 ViT con cabezales convolucionales; MoGe-3 incorpora ademas un refinador disperso en 3-D.

El repositorio `fastforks/moge` no distribuye pesos propios: es una model card que describe y verifica variantes oficiales de Microsoft (MoGe-2 y MoGe-3 en tamanos small, base y large), con comprobacion de integridad SHA-256 y kernels optimizados para los backends `portable` y `kernels` del proyecto fastforks. Es relevante porque proporciona una capa de inferencia estandarizada y mas rapida (hasta 2,5x frente a la implementacion original) sobre checkpoints de referencia para tareas de profundidad, con estimacion automatica de intrínsecos.

Las variantes abarcan desde `moge-2-vits-normal` hasta `moge-3-vitl`, todas con licencia CC-BY-NC-SA-4.0 en los pesos, lo que las restringe a uso no comercial. El contexto de la ficha es util para investigadores que necesiten evaluar rapidamente la familia MoGe y sus requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ViT (backbone DINOv2) con cabezales convolucionales; MoGe-3 añade refinador disperso 3-D |
| Parametros totales | No disponible (variantes ViT-s, ViT-b y ViT-l; cifra exacta no publicada en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen RGB unica H x W; ViT patch 14; entrada minima H x W >= 8 en ViT-l/ViT-s/MoGe-3 y >= 1 en ViT-b) |
| Tipos de cuantizacion | No disponible de forma explicita; el repositorio probo fp16 en la implementacion portable |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-NC-SA-4.0 para los pesos; MIT para el codigo fuente (segun Microsoft) |
| Formato de pesos | `model.pt` (PyTorch); verificado por SHA-256 en la model card |

## Arquitectura y entrenamiento

MoGe sigue un esquema de vision transformer: un backbone DINOv2 ViT procesa la imagen RGB con patch de 14 pixeles y cabezales convolucionales generan un point map afin, una mascara de validez, normales y una escala metrica. La longitud focal y el desplazamiento se recuperan a partir de los puntos predichos, lo que permite estimar intrínsecos de camara sin calibracion previa (si se proporcionan intrínsecos, se reemplaza `fx`). La variante MoGe-3 anade un refinador disperso en 3-D sobre la salida inicial.

Segun la model card, Microsoft indica como datos de entrenamiento el Waymo Open Dataset, Argoverse 2, ARKitScenes y otros datasets; los avisos de cada dataset aplican terminos adicionales. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de vision de este tipo). La model card tambien senala un cambio de licencia: versiones anteriores de las model cards de Ruicheng listaban MIT, mientras que Microsoft especifica ahora CC-BY-NC-SA-4.0 para los pesos y MIT para el codigo, con los hashes de los checkpoints sin cambios.

## Capacidades

- Estimacion de profundidad monoculo a partir de una imagen RGB, en escalas metricas o relativas segun la variante.
- Salidas: `depth`, `points` (point map afin), `intrinsics` (longitud focal y desplazamiento), `mask` (mascara de validez) y `normals` (vectores unitarios en marco de camara: x derecha, y abajo, z adelante).
- Recuperacion automatica de intrínsecos de camara (longitud focal y desplazamiento) a partir de los puntos; acepta `intrinsics=K` como `[3, 3]` en pixeles si se conocen.
- Prediccion de normales de superficie.
- Soporte de backend `portable` y backend `kernels` optimizado (aceleraciones de hasta 2,5x frente a la implementacion original).
- Entrada de cualquier resolucion (con resize o padding interno); probado hasta 3000x4000 en RTX 5060 Ti 16 GB en fp16.
- No es un modelo de lenguaje ni soporta tool calling, agentes o capacidades multilingues.

## Casos de uso

- Reconstruccion 3-D a partir de una unica foto: el modelo genera un point map y normales con escala metrica, util para escaneo rapido de objetos o escenas sin multiples vistas.
- Realidad aumentada en movil: el modelo estima los intrínsecos de camara automaticamente, lo que simplifica integrar objetos virtuales en imagenes de una camara sin calibrar.
- Navegacion y robotica de bajo coste: la profundidad metrica y la mascara de validez permiten obtener distancias aproximadas en escenarios como interiores (ARKitScenes) y conduccion (Waymo, Argoverse 2).
- Evaluacion comparativa de profundidad: gracias a la verificacion SHA-256 y a los kernels, se puede usar como referencia reproducible para comparar metodos de profundidad monoculo.
- Efectos de postproceso (desenfoque de fondo, sustituccion de fondo): los mapas de profundidad y normales permiten segmentar primer plano y fondo en imagenes individuales.
- Pipelines de investigacion con alta resolucion: con capacidad de procesar 3000x4000 a 1,2-2,6 GiB de memoria pico, sirve para analisis de detalle en imagenes de gran tamano.
- Benchmark de infraestructura de inferencia: las tablas de tiempo y memoria del repositorio facilitan dimensionar despliegues en GPU consumer y comparar backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (como MMLU, HumanEval o GSM8K, no aplicables) en la informacion disponible. Si se incluyen mediciones de velocidad y memoria del repositorio fastforks:

| Variante | Entrada | Tiempo (ms) portable | Tiempo (ms) kernels | Aceleracion kernels vs portable | Memoria pico (MiB, alloc/reserved) portable | Memoria pico kernels |
|---|---|---|---|---|---|---|
| `moge-2-vitb-normal` | 994x1482 (sintetico) | 74,3 | 34,1 | 2,2x | 681 / 774 | 636 / 708 |
| `moge-2-vitl-normal` | 518x770 (sintetico) | 136 | 68,1 | 2,0x | 1113 / 1272 | 1063 / 1170 |
| `moge-2-vits-normal` | 994x1482 (sintetico) | 56,2 | 23,5 | 2,4x | 530 / 612 | 492 / 588 |
| `moge-3-vitl` | 994x1482 (sintetico) | 323 | 128 | 2,5x | 1315 / 1404 | 1150 / 1262 |

| Variante | Entrada Middlebury 2014 half 994x1482 | Tiempo original fp32 (ms) | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleracion kernels vs original | Memoria pico original (MiB) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| `moge-2-vitb-normal` | 994x1482 | 237 | 102 | – | – | – | 1469 / 1596 | – | – |
| `moge-2-vitl-normal` | 994x1482 | 501 | 171 | 137 | 68,5 | 2,5x | 2339 / 2438 | 1130 / 1292 | 1079 / 1130 |
| `moge-2-vits-normal` | 994x1482 | 162 | 82,6 | – | – | – | 1193 / 1268 | – | – |
| `moge-3-vitl` | 994x1482 | 843 | 486 | – | – | – | 2505 / 2630 | – | – |

No se publican metricas de error de profundidad (AbsRel, delta1, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria pico en fp16 en GPU RTX 5060 Ti 16 GB: `moge-2-vits-normal` 1,2 GiB (1,4 reservado), `moge-2-vitb-normal` 1,3 GiB (1,4 reservado), `moge-2-vitl-normal` 2,4 GiB (2,5 reservado), `moge-3-vitl` 2,6 GiB (3,0 reservado), todos a 3000x4000.
- En Middlebury 2014 a 994x1482, la memoria pico de la implementacion original va de 1193 MiB (`moge-2-vits-normal`) a 2505 MiB (`moge-3-vitl`); la portable/kernels reduce el consumo (por ejemplo, 1079 MiB para `moge-2-vitl-normal` con kernels).
- Cabe en GPU consumer: el repositorio probo con una RTX 5060 Ti de 16 GB; por consumo de memoria, variantes ViT-s y ViT-b son aptas para GPUs de 8-16 GB en fp16, mientras que ViT-l requiere en torno a 2,5-3 GiB pico a resolucion alta.
- Backends de despliegue: implementacion `portable` (PyTorch) y backend `kernels` con librerias precompiladas en `fastforks/kernel-libs`; la libreria es `fastforks` con soporte CUDA. No se menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo en la informacion disponible).
- Latencia: entre 23,5 ms (`moge-2-vits-normal` con kernels) y 128 ms (`moge-3-vitl` con kernels) a 994x1482 en entrada sintetica; en Middlebury 2014 994x1482, `moge-2-vitl-normal` con kernels 68,5 ms. Se miden el tiempo de carga y de primera llamada, pero los valores no quedaron completos en la informacion disponible.
- Rendimiento relativo: los kernels logran hasta 2,5x frente a la implementacion original fp32 de Microsoft y 2,0-2,5x frente al backend portable.

## Comparativa con modelos similares

La model card menciona otros modelos de profundidad con los que fastforks trabaja, aunque no ofrece tablas comparativas de precision:

| Modelo | Tipo de salida | Intrinsicos | Licencia / uso comercial | Disponibilidad |
|---|---|---|---|---|
| MoGe-2 / MoGe-3 | Profundidad metrica o relativa, points, normals, mask | Estimacion automatica | CC-BY-NC-SA-4.0 (pesos), MIT (codigo); sin uso comercial | Pesos en repos de Microsoft; wrapper fastforks |
| `metric3d-vit-large` | Profundidad metrica (kind metric) | Requiere `intrinsics=K` para metros correctos | No disponible | No disponible |
| `da3metric-large` | Profundidad metrica (metros = salida x focal / 300) | Requiere `intrinsics=K`; asume focal 300 px si no se da | No disponible | No disponible |
| `unidepth-v2-vitl14` | Profundidad relativa/metrica segun variante | Estima la camara | No disponible | No disponible |
| `depth-pro` | Profundidad | Estima la camara | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos de precision en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos estan bajo CC-BY-NC-SA-4.0, lo que prohibe el uso comercial; el codigo fuente de Microsoft es MIT, pero la licencia de los checkpoints limita el uso en produccion comercial.
- Cambio de licencia: las model cards antiguas de Ruicheng indicaban MIT; el propietario actual (Microsoft) especifica CC-BY-NC-SA-4.0 para los pesos con hashes sin cambios, lo que puede generar confusion. Verificar siempre antes de usar en produccion.
- El repositorio `fastforks/moge` no contiene pesos: solo es una model card con verificacion de integridad; la disponibilidad depende de que los enlaces de Microsoft sigan activos.
- La escala metrica depende de la variante (`kind` metric) y de una correcta estimacion de intrínsecos; con modelos que requieren `intrinsics=K`, omitirlo produce profundidades incorrectas.
- Las variantes relativas (`scale_invariant`, `affine_invariant`, `affine_invariant_log`, `affine_invariant_inverse`) no devuelven metros y requieren calibracion posterior.
- Riesgo de alucinacion geometrica en escenas con oclusiones, texturas repetitivas, superficies transparentes o reflectantes; la mascara de validez debe revisarse.
- Datos de entrenamiento bajo terminos de datasets como Waymo Open Dataset, Argoverse 2 y ARKitScenes, cuyos avisos aplican de forma adicional.
- Entrada minima H x W >= 8 para ViT-l, ViT-s y MoGe-3, y >= 1 para ViT-b; el redimensionado o padding interno a patch 14 puede afectar la precision en imágenes muy pequenas o con aspecto extremo.
- No hay datos publicados de cuantizacion ni de error de profundidad (AbsRel, delta) en la informacion disponible, lo que limita la evaluacion cuantitativa previa al despliegue.
- El backend `kernels` requiere CUDA y las librerias de `fastforks/kernel-libs`; en entornos sin CUDA solo esta disponible el backend `portable`.

## Enlaces

- Hugging Face (repositorio de la model card): https://huggingface.co/fastforks/moge
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original de Microsoft (commit `74fbce0`): https://github.com/microsoft/MoGe
- Pesos `moge-2-vitb-normal`: https://huggingface.co/microsoft/moge-2-vitb-normal
- Pesos `moge-2-vitl-normal`: https://huggingface.co/microsoft/moge-2-vitl-normal
- Pesos `moge-2-vits-normal`: https://huggingface.co/microsoft/moge-2-vits-normal
- Pesos `moge-3-vitl`: https://huggingface.co/microsoft/moge-3-vitl
- Licencia (Microsoft MoGe): https://github.com/microsoft/MoGe#license
- Licencia y uso (moge-2-vitb-normal): https://huggingface.co/microsoft/moge-2-vitb-normal#license-and-usage
- Card TOML con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/depth/models/moge/card.toml
