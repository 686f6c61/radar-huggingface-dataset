# fastforks/sam3dbody

## Resumen

SAM 3D Body es un modelo de recuperacion de malla corporal completa (full-body mesh recovery) a partir de una unica imagen RGB, desarrollado por Meta en 2025. Recibe como entrada una imagen y una caja delimitadora por persona (por ejemplo, generada por un detector como `fastforks.detection`) y devuelve, para cada persona, 70 keypoints en 2D y 3D, una malla del modelo corporal MHR con sus parametros de pose y forma, y la traslacion de camara.

El modelo emplea un backbone DINOv3 ViT-H+ junto con un decodificador transformer con prompting para el cuerpo y otro independiente para las manos. Esta ficha corresponde al repositorio `fastforks/sam3dbody`, que no aloja pesos: es unicamente una model card que apunta a los pesos originales de Meta, verificados mediante SHA-256.

Su relevancia actual radica en que combina estimacion de pose 2D/3D, reconstruccion de malla y parametros de camara en un solo pipeline, con implementaciones optimizadas (backend `kernels`) que reducen el tiempo de inferencia de 1017 ms a 110 ms en una RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ViT-H+ con decodificador transformer con prompting (cuerpo) y decodificador separado (manos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 (por defecto), fp32; no se mencionan otras |
| Idiomas soportados | No disponible (modelo de vision, independiente del idioma) |
| Licencia | SAM License (LicenseRef-SAM-License, 19 de noviembre de 2025); uso comercial permitido con condiciones |
| Formato de pesos | Checkpoint original (`model.ckpt`), `mhr_model.pt`; no se distribuyen GGUF ni safetensors en este repo |

## Arquitectura y entrenamiento

SAM 3D Body utiliza un backbone DINOv3 ViT-H+ que procesa la imagen de entrada. Sobre el, un decodificador transformer con prompting estima la pose y forma del cuerpo, mientras que un segundo decodificador dedicado procesa las manos. El modelo predice 70 keypoints 2D y 3D, vertices de la malla MHR, parametros de pose de cuerpo y manos, parametros de forma y expresion, traslacion de camara, rotacion global, focal y cajas de manos.

Los datos de entrenamiento consisten en imagenes con anotaciones de malla corporal generadas por el motor de datos del paper y por conjuntos de datos publicos; no se publican como un unico dataset. La model card no detalla el numero de tokens ni si hubo RLHF o DPO, dado que se trata de un modelo de vision y no de lenguaje.

La innovacion principal es la integracion de reconstruccion de malla corporal completa y de manos con parametros de camara en un solo modelo. Ademas, la implementacion `kernels` de fastforks reduce el tiempo de inferencia de 1017 ms (codigo original fp32) a 110 ms, con un pico de memoria de 2106 MiB asignados frente a 3492 MiB del original. Existe tambien soporte para `torch.compile` (329 ms) y TensorRT (29,6 ms para el encoder de imagen, con decodificadores fuera del motor).

## Capacidades

- Estimacion de pose humana: 70 keypoints en 2D y 3D con puntuaciones de confianza.
- Reconstruccion de malla corporal completa con el modelo MHR, incluyendo parametros de pose, forma y expresion.
- Estimacion de parametros de camara: traslacion, rotacion global y focal.
- Reconstruccion de manos con cajas dedicadas (`hand_boxes`, `hands_used`).
- Soporte de entrada con intrínsecos de camara (`intrinsics=K`) o camara por defecto.
- Entrada de tamano arbitrario H x W >= 32, con padding a multiplo de 32.
- Backends `portable` y `kernels` para inferencia optimizada.
- No soporta generacion de texto, tool calling ni agentes (es un modelo de vision por computador).
- Salidas adicionales: `joint_coords`, `joint_rotations`, `model_params`, `scale_params`, `shape_params`.

## Casos de uso

- Captura de movimiento desde video: a partir de fotogramas individuales y cajas de personas, el modelo recupera mallas cuerpo completo y parametros de pose que pueden alimentar animacion o reanimacion de avatares.
- Analisis biomecanico y ergonomia: los 70 keypoints 3D con confianza permiten medir angulos articulares y posturas en entornos de trabajo para evaluacion ergonomica.
- Generacion de avatares 3D: la malla MHR con parametros de forma y pose puede usarse como inicializacion para avatares personalizados a partir de una sola foto.
- Realidad aumentada y prueba virtual: el modelo entrega parametros de camara (focal, traslacion) que permiten superponer la malla alineada con la imagen para probadores virtuales de ropa o accesorios.
- Robotica y control de personajes: la combinacion de pose 3D y rotaciones articulares (`joint_rotations`) facilita el retargeting a esqueletos de robot o personaje.
- Deporte y rehabilitacion: con inferencia de 110 ms en GPU consumer, se puede procesar video en tiempo real para seguimiento de ejercicio y deteccion de posturas incorrectas.
- Seguridad y analitica de escenas: deteccion de comportamientos y posturas en camaras fijas, usando intrínsecos calibrados para estimar posiciones 3D reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (tipo MPJPE o PA-MPJPE) en la informacion disponible. La model card reporta datos de latencia, memoria y paridad numerica con el codigo original.

### Latencia y memoria (imagen 512x512, RTX 5060 Ti 16 GB, sm_120)

| Modo | Tiempo (ms) | Pico asignado (MiB) | Pico reservado (MiB) |
|---|---|---|---|
| Original fp32 | 1017 | 3492 | 3712 |
| Original fp16 | 576 | 3492 | 3712 |
| Portable fp16 | 285 | 2241 | 2278 |
| Kernels | 110 | 2106 | 2350 |
| torch.compile (encoder compilado) | 329 | 2864 | 2896 |
| TensorRT (solo encoder, fp16) | 29,6 | 4456 | 4486 |

### Latencia por resolucion (modo kernels)

| Resolucion | Tiempo (ms) | Pico asignado (MiB) | Pico reservado (MiB) |
|---|---|---|---|
| 480x640 | 495,0 | 2970 | 3074 |
| 1080x1920 | 1437,7 | 3351 | 3530 |

### Arranque y primera llamada (512x512)

| Metrica | Original | Portable | Kernels |
|---|---|---|---|
| Carga (s) | 11,89 | 1,15 | 1,53 |
| Primera llamada (s) | 2,01 | 0,48 | 0,37 |

### Paridad con el codigo original

- CPU, float32: max |diff| <= 0,002 frente al original.
- GPU, float16: portable y kernels verificados (dato de paridad media truncado en la model card).

## Requisitos de hardware

- VRAM estimada: la model card reporta picos de 2106-2350 MiB (modo kernels, 512x512), 2970-3074 MiB (480x640) y 3351-3530 MiB (1080x1920). Para TensorRT con encoder se requiere 4456 MiB.
- GPU recomendadas: la medicion de referencia se realizo en RTX 5060 Ti 16 GB (sm_120). No se publican mediciones en A100, H100, RTX 4090 ni otras GPUs.
- Cabe en GPU consumer: si, segun las mediciones en RTX 5060 Ti 16 GB; con resoluciones menores a 1080p el pico ronda 3 GiB, por lo que modelos con 6-8 GB podrian ser suficientes (no verificado en la documentacion).
- Opciones de despliegue: biblioteca `fastforks` con backends `portable` y `kernels`; soporte de `torch.compile` y TensorRT (solo encoder). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: 110 ms por imagen 512x512 en modo kernels; 495 ms a 480x640 y 1438 ms a 1080x1920. No se reporta throughput por lote.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de recuperacion de malla corporal (como HMR, SMPL-based models u otros). Los unicos modelos mencionados en la model card son las variantes del propio autor (`sam-3d-body-dinov3-h` y `gem-x-body`), no modelos de terceros.

## Limitaciones y advertencias

- Repositorio sin pesos: `fastforks/sam3dbody` es unicamente una model card; los pesos son descargados desde el repositorio de Meta y estan gated (requieren aceptar la licencia y autenticarse con `hf auth login`).
- Licencia restrictiva: la SAM License (19 de noviembre de 2025) es un paquete orientado a investigacion; aunque la tabla indica uso comercial permitido, el aviso de licencia recomienda leer las condiciones antes de cualquier uso comercial.
- Tier experimental: la model card clasifica el modelo como "experimental".
- No verificado a alta resolucion: las celdas de 720x1280 y 12 MP 3000x4000 aparecen sin medir ("-").
- Requiere cajas de personas: el modelo necesita una caja por persona como entrada; la calidad depende del detector previo.
- Sesgos: no se informa sobre sesgos de genero, edad, etnia o complexion corporal; los datasets publicos empleados pueden introducir sesgos de dominio.
- Riesgo de alucinacion geometrica: en poses extremas, oclusiones, posturas poco frecuentes o personas parcialmente visibles, la malla reconstruida puede ser geometricamente plausible pero incorrecta. Solo se reporta paridad numerica con el codigo original (<= 0,002 en CPU fp32), no precision absoluta frente a verdad de referencia.
- Dependencia de intrínsecos: sin `intrinsics=K` se asume una camara por defecto, lo que puede distorsionar la estimacion de profundidad y escala.
- Sin soporte de texto ni de idiomas: no aplica para tareas linguisticas.
- Herramientas de terceros: los benchmarks se realizaron con la implementacion `kernels` de fastforks; el codigo original tambien esta disponible en el repositorio de Meta.

## Enlaces

- Repositorio Hugging Face (model card): https://huggingface.co/fastforks/sam3dbody
- Pesos originales del autor: https://huggingface.co/facebook/sam-3d-body-dinov3
- Licencia SAM: https://huggingface.co/facebook/sam-3d-body-dinov3/blob/11aaa346c7204874a1cbafe3d39a979080b2c55a/LICENSE
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Codigo original de Meta: https://github.com/facebookresearch/sam-3d-body (commit `b5c765a0d89d`)
- Hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/sam3dbody/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
