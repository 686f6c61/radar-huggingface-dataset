# fastforks/romav2

## Resumen

RoMa v2 (fastforks) es un modelo de matching denso de caracteristicas entre pares de imagenes, publicado por el autor fastforks como empaquetado del modelo original RoMa v2 de Edstedt, Nordström, Wadenbäck y Felsberg (2025). Resuelve el problema de estimar, para cada pixel de una primera imagen, su posicion correspondiente en una segunda imagen tomada desde cualquier punto de vista, junto con una probabilidad de visibilidad en ambas. Es relevante porque los emparejadores densos permiten reconstruccion 3D, estructura a partir del movimiento (SfM) y registro de imagenes en escenarios de gran separacion de linea de base, donde los emparejadores dispersos basados en keypoints (LightGlue) pierden correspondencias.

El paquete no aloja pesos: fastforks descarga los pesos originales del autor (`romav2.0.1.pt`) y los verifica contra un SHA-256 declarado en la model card. La arquitectura combina un ViT-L/16 DINOv3 congelado como descriptor, un ViT multi-vista con atencion alterna y cabeza DPT para producir un warp grueso y un logit de solapamiento, y refinadores convolucionales sobre caracteristicas VGG19-BN con correlacion local en strides 4, 2 y 1, aplicados primero a resolucion gruesa y luego a resolucion fina. No se han publicado datos de parametros totales, longitud de contexto ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: ViT-L/16 DINOv3 congelado + ViT multi-vista con atencion alterna + cabeza DPT + refinadores convolucionales sobre VGG19-BN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de cualquier H x W >= 32, con padding a multiplo de 32 |
| Tipos de cuantizacion | no disponible; se reportan ejecuciones en fp32, fp16 y bf16 (portable y kernels) |
| Idiomas soportados | no aplica (procesa imagenes RGB) |
| Licencia | MIT AND LicenseRef-DINOv3-License (uso comercial permitido segun la tabla de variantes, con condiciones de atribucion de DINOv3) |
| Formato de pesos | checkpoint PyTorch (`romav2.0.1.pt`), alojado en el repositorio de releases del autor; el repo de Hugging Face no contiene pesos |

## Arquitectura y entrenamiento

RoMa v2 sigue un diseno en cascada. Un DINOv3 ViT-L/16 congelado describe ambas imagenes a un tamano cuadrado grueso; un ViT multi-vista con atencion alterna y una cabeza DPT convierten las coincidencias coseno globales en un warp grueso y un logit de solapamiento. Despues, refinadores convolucionales que operan sobre caracteristicas VGG19-BN con correlacion local en strides 4, 2 y 1 afinan el resultado, primero a resolucion gruesa y de nuevo a resolucion fina. La salida son dos tensores: `warp` (posicion x, y en pixeles de cada pixel de la primera imagen en la segunda) y `certainty` (probabilidad de que el pixel sea visible en ambas).

Los datos de entrenamiento son una mezcla de conjuntos de matching de gran linea de base siguiendo UFM y MapAnything (MegaDepth y otros, segun el paper). No se detalla el numero de tokens ni si hubo RLHF o DPO. El descriptor DINOv3 congelado fue preentrenado sobre LVD-1689M, dataset no liberado. No se dispone de informacion sobre tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Matching denso de caracteristicas entre dos imagenes de una misma escena desde cualquier punto de vista.
- Produccion de un mapa de warps por pixel (coordenadas x, y en pixeles) y un mapa de certeza o visibilidad.
- Robustez a cambios de iluminacion y a grandes diferencias de linea de base propios de los emparejadores densos entrenados con UFM.
- Integracion en pipelines de estructura a partir del movimiento (SfM) para reconstruccion de poses de camara y reconstruccion 3D.
- Ejecucion en dos backends (`portable` y `kernels`) con soporte de fp32, fp16 y bf16, y compatibilidad con `torch.compile` y TensorRT.
- No dispone de generacion de texto, codigo, tool calling, agentes ni capacidades multilingues: es estrictamente un modelo de matching de imagenes.

## Casos de uso

- Reconstruccion 3D y SfM: el modelo genera correspondencias densas que alimentan pipelines de estructura a partir del movimiento para estimar poses de camara y nubes de puntos, superando la cobertura limitada de LightGlue en pares con poca textura.
- Fotogrametria con drones: al emparejar imagenes aereas con solapamiento amplio, los mapas de warp y certeza permiten densificar la reconstruccion de terrenos y edificios en resoluciones de hasta 12 MP (3000x4000 probado en RTX 5060 Ti 16 GB).
- Registro de imagenes medicas o de satelite: la salida de warps densos permite alinear dos tomas de una misma zona o tejido y estimar deformaciones locales, con el campo de certeza para descartar zonas no visibles.
- Realidad aumentada y odometria visual: el matching denso entre fotogramas consecutivos aporta correspondencias fiables para el seguimiento de camara en tiempo real si se usa el backend `kernels` (168 ms a 768x1024 en RTX 5060 Ti).
- Control de calidad industrial: comparar imagenes de la misma pieza en inspecciones antes y despues permite detectar desplazamientos mediante el campo de warp y filtrar falsos positivos con la certeza.
- Fusion de nubes o mosaicos: la guerra densa entre imagenes solapadas facilita construir mosaicos emparejando la zona comun y descartando las zonas fuera de solapamiento gracias al logit de visibilidad.
- Investigacion en vision por computador: evaluacion de emparejadores densos frente a dispersos bajo el protocolo MegaDepth-1500 con AUC de pose relativa.

## Benchmarks y rendimiento

La model card publica datos de precision parciales y un benchmark de velocidad y memoria. Los valores de accuracy en MegaDepth-1500 aparecen truncados en la informacion disponible: solo se registra la fila de `romav2` con AUC@5 / @10 / @20 de pose relativa y el valor visible es `63.2 / 77.1 /` (cortado), por lo que no se completa la tabla de accuracy.

Rendimiento en matching sintetico a 768x1024 (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo fp32 original | Tiempo original | Tiempo portable | Tiempo kernels | Aceleracion kernels vs original | Memoria pico (MiB, alloc/reserved) portable | Memoria pico kernels |
|---|---|---|---|---|---|---|---|
| `romav2` | 1412 ms | 741 ms | 532 ms | 168 ms | 4,4x | 1990 / 2394 | 1455 / 1636 |

Arranque y primera llamada:

| Modelo | Carga (s) original / portable / kernels | Primera llamada (s) original / portable / kernels |
|---|---|---|
| `romav2` | 5,45 / 1,16 / 1,36 | 2,09 / 0,93 / 0,30 |

Rendimiento con `torch.compile` y TensorRT (768x1024):

| Modelo | portable | compile | TensorRT fp16 | kernels | Preparacion compile (cold) | Preparacion ONNX + engine |
|---|---|---|---|---|---|---|
| `romav2` | 532 ms | 723 ms | 353 ms | 168 ms | 360 s | 185 s |

Memoria pico (MiB, alloc/reserved) en esas configuraciones: portable 1990 / 2394, compile 3030 / 3144, kernels 1455 / 1636, TensorRT (engine + torch) 6694 / 6740.

Velocidad y memoria a tamanos fijos (tiempo ms / pico allocated / pico reserved en MiB):

| Modelo | Modo | 480x640 | 1080x1920 |
|---|---|---|---|
| `romav2` | portable | 544,4 / 1993 / 3370 | 546,3 / 2034 / 3404 |
| `romav2` | kernels | 343,6 / 1592 / 2524 | 344,4 / 1632 / 2558 |

Los valores de 720x1280 y 12 MP 3000x4000 no estan completos en la informacion disponible (marcados con guion en la tabla original). Existe un limite de precision documentado: la precision y el detalle del protocolo de accuracy completo estan en la documentacion de benchmarks del repositorio de fastforks.

## Requisitos de hardware

- VRAM estimada: 1455 MiB disponibles en modo `kernels` y 1990 MiB en `portable` a 768x1024; hasta 2,9 GiB de memoria asignada en 3000x4000 con bf16 en `portable` (RTX 5060 Ti 16 GB).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA sm_120 o compatible; el benchmark publicado se ejecuto en RTX 5060 Ti 16 GB. En TensorRT fp16 el uso de memoria sube a 6694 MiB, por lo que se necesita al menos 8 GB para esa ruta.
- Cabe en GPU de consumo: si, por ejemplo una RTX 5060 Ti 16 GB con 2,9 GiB de pico en 12 MP, y una RTX 4090 o RTX 3090 con amplio margen.
- Opciones de despliegue: los backends `portable` y `kernels` del paquete fastforks, `torch.compile` y TensorRT. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (son motores de LLM, no aplicables a este modelo).
- Latencia y throughput: 168 ms por par a 768x1024 en `kernels`; 343,6 ms a 480x640 y 344,4 ms a 1080x1920 en `kernels`. La primera llamada en `kernels` es de 0,30 s y la carga de pesos de 1,36 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RoMa v2 (fastforks) | Matching denso | no disponible | H x W >= 32, multiplo de 32 | 168 ms por par 768x1024 en kernels; accuracy AUC de pose relativa parcial en la ficha | MIT AND LicenseRef-DINOv3-License | Pesos en releases del autor; paquete en Hugging Face `fastforks/romav2` |
| LightGlue | Matching disperso basado en keypoints | no disponible | Imagenes de tamanos variables | Devuelve keypoints y pares indexados | Segun repositorio original (no disponible en la ficha) | Repositorio publico |
| LoFTR | Matching denso | no disponible | Imagenes de tamanos variables | No disponible | Segun repositorio original (no disponible en la ficha) | Repositorio publico |
| DeDoDe | Matching denso | no disponible | Imagenes de tamanos variables | No disponible | Segun repositorio original (no disponible en la ficha) | Repositorio publico |

Los modelos comparables elegidos son los emparejadores usados como referencia en la protocolizacion de accuracy de la model card (LightGlue, LoFTR, DeDoDe). No se dispone de sus datos numericos de parametros y rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere imagenes RGB de una misma escena; no esta disenado para texto, codigo ni tareas generativas.
- El paquete descargado incluye pesos DINOv3 ViT-L/16 con la licencia DINOv3 de Meta: la licencia combinada (MIT AND LicenseRef-DINOv3-License) impone condiciones de atribucion y restricciones que deben revisarse antes de un uso comercial, aunque la tabla declara uso comercial permitido segun la licencia compuesta.
- Tier experimental segun la model card: no garantiza estabilidad de API ni de resultados entre versiones.
- No se han publicado datos de parametros, dataset de entrenamiento completo, composicion ni tecnicas de ajuste (RLHF/DPO), lo que dificulta auditar el modelo.
- No dispone de contexto textual ni capacidades multilingues: los campos de idioma y contexto no aplican.
- El repositorio Hugging Face no contiene los pesos; la descarga depende de los enlaces del autor y de la verificacion SHA-256, por lo que cualquier cambio en dichos enlaces puede romper la carga.
- La precision reportada en MegaDepth-1500 esta truncada en la informacion disponible y no permite comparar directamente con los matchers de referencia.
- El rendimiento en TensorRT exige 185 s de preparacion y 6,7 GB de memoria, poco practico en entornos con poca VRAM o requisitos de latencia de arranque.
- El protocolo de matching a 768x1024 usa RANSAC con umbral de 0,5 px y 5000 correspondencias muestreadas por certeza; resultados distintos pueden aparecer con otros protocolos.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/romav2
- Repositorio de codigo fastforks: https://github.com/kleinicke/fastforks
- Libreria de kernels: https://huggingface.co/fastforks/kernel-libs
- Codigo original RoMa v2 (commit 95c9968145c8): https://github.com/Parskatt/romav2
- Licencia original: https://github.com/Parskatt/romav2/blob/95c9968145c8906b7b59383258e9f73b02853d89/README.md#license
- Pesos (release v2.0.1): https://github.com/Parskatt/RoMaV2/releases/download/v2.0.1/romav2.0.1.pt
- Card / hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matching/models/romav2/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
