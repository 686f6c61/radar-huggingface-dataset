# fastforks/depth-anything-3-multiview

## Resumen

Depth Anything 3 (multi-view) es una variante del modelo Depth Anything 3, publicado por ByteDance (Lin et al., 2025), empaquetado por el proyecto fastforks para su uso con su librería homónima. A diferencia de los modelos de profundidad monocular, esta variante procesa varias imágenes de una misma escena (con o sin poses conocidas) y devuelve en una sola pasada directa mapas de profundidad, mapas de confianza, intrínsecos de cámara y la transformación cámara-mundo (cam_to_world) de cada vista.

La arquitectura se basa en un ViT único de tipo DINOv2 que alterna atención dentro de cada vista y atención entre todas las vistas, junto con una cabeza DPT dual que decodifica la profundidad y un decodificador pequeño para las cámaras. El repositorio de Hugging Face es únicamente una model card: no aloja pesos, sino que apunta a los repositorios oficiales del autor (DA3-SMALL, DA3-BASE, DA3-LARGE-1.1 y DA3-GIANT-1.1) y verifica su integridad mediante SHA-256.

Su relevancia actual radica en que unifica reconstrucción 3D multi-vista y estimación de poses de cámara sin necesidad de poses previas, con variantes que abarcan desde un modelo pequeño ejecutable en GPU de consumo hasta un modelo Giant con licencia no comercial. El pipeline declarado es `image-to-3d` y el estado del tier es "stable".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT tipo DINOv2 con atención alternada intra-vista e inter-vista; cabeza DPT dual para profundidad y decodificador pequeño para cámaras |
| Parametros totales | no disponible (el modelo se distribuye en cuatro variantes: small, base, large-1.1 y giant-1.1) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de varias vistas, tamaño estándar de velocidad 8x512x640 (vistas x alto x ancho), admite cualquier H x W >= 1 con redimensionado o padding interno |
| Tipos de cuantizacion | no disponible (los benchmarks citados usan fp16 y fp32 en el código original) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | Mixta: código Apache-2.0; pesos Small y Base Apache-2.0; pesos Large-1.1 y Giant-1.1 CC-BY-NC-4.0 (uso comercial no permitido) |
| Formato de pesos | safetensors (alojados en los repositorios del autor, no en este repo) |

## Arquitectura y entrenamiento

El modelo emplea un transformer de visión único (ViT tipo DINOv2) que procesa conjuntamente varias vistas de una escena. La atención alterna entre dos ámbitos: dentro de cada vista y sobre el conjunto de todas las vistas, lo que permite compartir información geométrica entre imágenes sin necesidad de poses conocidas. A la salida del tronco, una cabeza DPT dual decodifica los mapas de profundidad y de confianza, mientras que un decodificador pequeño predice los intrínsecos de cámara y la transformación cámara-mundo. La misma familia de checkpoints aplicada a una sola imagen corresponde a la familia `depth_anything_3`.

Según la model card, el entrenamiento se realizó únicamente con datasets académicos públicos, mediante entrenamiento profesor-alumno sobre datos multi-vista sintéticos y reales, conforme al artículo de Lin et al. (2025). No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplica a un modelo de visión). Tampoco se especifica la técnica de inicialización o destilación más allá de la mención profesor-alumno.

## Capacidades

- Estimación de profundidad multi-vista: genera un mapa de profundidad por cada imagen de entrada.
- Estimación de confianza: devuelve un mapa de confianza asociado a cada predicción de profundidad.
- Estimación de poses de cámara: predice intrínsecos y transformación cámara-mundo (cam_to_world) incluso con vistas sin posar.
- Reconstrucción 3D: produce puntos 3D a partir de las vistas cuando el modelo los predice.
- Procesamiento de escenas con poses conocidas y calibración (estereoscopía multi-vista) o sin poses ni calibración.
- Escalabilidad a muchas fotografías de una misma escena (benchmark hasta 96 fotos).
- Compatibilidad con imágenes de alta resolución (probado hasta 3000x4000 en fp16 con el backend portable).
- Dos backends de ejecución: `portable` y `kernels` (kernels CUDA optimizados hospedados en `fastforks/kernel-libs`).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües de texto.

## Casos de uso

- Reconstrucción 3D a partir de fotos de móvil: el usuario toma varias imágenes de un objeto o habitación sin conocer poses y el modelo devuelve profundidad, confianza y poses de cámara en una pasada, lo que permite inicializar un pipeline de reconstrucción de malla o nube de puntos sin un paso previo de SfM.
- Digitalización de interiores y arquitectura: con 8 a 96 fotos de una estancia, el modelo estima las cámaras y la profundidad de cada vista; la tabla de rendimiento indica 0,1 s y 1,5 GB para 8 fotos y 5,1 s y 6,0 GB para 96 con `da3-large-1.1-multiview`, lo que lo hace apto para procesado casi interactivo en GPU de consumo.
- Estéreo multi-vista en robótica o vehículos: con vistas posadas y calibradas, actúa como motor de estereoscopía multi-vista, devolviendo mapas de profundidad densos y confianza para evitar fusionar predicciones poco fiables.
- Aumento de datos para entrenamiento 3D: la salida de profundidad y poses sirve para generar pares sintéticos o pseudo-etiquetas en pipelines de percepción 3D, usando la variante Small o Base con licencia Apache-2.0.
- Inspección de patrimonio o ingeniería: captura de múltiples ángulos de una pieza o estructura y obtención de su geometría 3D y poses de captura; el soporte de imágenes hasta 3000x4000 permite preservar detalle fino.
- Prototipado en portátil con GPU RTX: la variante Small procesa 8 vistas a 512x640 en 22,9 ms con el backend `kernels` y un pico de 405 MiB asignados, lo que permite iterar en un portátil con 16 GB de VRAM sin servidor dedicado.
- Integración en servicios de imagen-a-3D (TripoSR y similares): la model card indica que TripoSR usa una imagen para reconstruir una malla; Depth Anything 3 multi-vista puede alimentar el paso de reconstrucción con profundidad y cámaras estimadas de varias vistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, DTU u otros) en la información disponible. La model card menciona que el test de profundidad DTU usa las mismas dimensiones (8x512x640) sobre escaneos reales, pero no incluye métricas de error.

Sí se proporcionan benchmarks de velocidad y memoria en una RTX 5060 Ti 16 GB (sm_120), para entrada sintética 8x512x640:

| Modelo | Backend portable (ms) | Backend kernels (ms) | Aceleración vs portable | Memoria pico asignada / reservada (MiB) |
|---|---|---|---|---|
| `da3-small-multiview` | 47,2 | 22,9 | 2,1x | 395 / 424 (portable); 405 / 464 (kernels) |
| `da3-base-multiview` | 108 | 55,8 | 1,9x | 688 / 834 (portable); 666 / 834 (kernels) |
| `da3-large-1.1-multiview` | 299 | 156 | 1,9x | 1421 / 1668 (portable); 1280 / 1528 (kernels) |
| `da3-giant-1.1-multiview` | 796 | 433 | 1,8x | 3203 / 3632 (portable); 2982 / 3148 (kernels) |

Arranque y primera llamada a 336x518 (carga / primera llamada en segundos):

| Modelo | Portable (carga / primera llamada) | Kernels (carga / primera llamada) |
|---|---|---|
| `da3-small-multiview` | 0,82 / 0,45 | 0,93 / 0,38 |
| `da3-base-multiview` | 0,87 / 0,47 | 0,95 / 0,38 |
| `da3-large-1.1-multiview` | 1,19 / 0,57 | 1,10 / 0,44 |
| `da3-giant-1.1-multiview` | 1,89 / 0,94 | 1,45 / 0,58 |

Escalado con número de fotos para `da3-large-1.1-multiview`:

| Fotos | Tiempo (s) | Memoria pico asignada / reservada (GiB) |
|---|---|---|
| 8 | 0,1 | 1,5 |
| 24 | 0,6 | 2,2 |
| 48 | 1,6 | 3,3 |
| 96 | 5,1 | 6,0 |

Entrada a resolución 3000x4000 en fp16 con backend portable (RTX 5060 Ti 16 GB): `da3-small` 3,6 GiB asignados / 5,7 reservados; `da3-base` 3,7 / 5,9; `da3-large-1.1` 4,2 / 6,4; `da3-giant-1.1` 5,8 / 8,1.

## Requisitos de hardware

- VRAM estimada para inferencia a 8x512x640: entre 405 MiB y ~464 MiB (Small), 666-834 MiB (Base), 1,28-1,67 GiB (Large-1.1) y 2,98-3,63 GiB (Giant-1.1), según backend y memoria asignada o reservada.
- VRAM a alta resolución (3000x4000, fp16, portable): de 3,6 GiB (Small) a 5,8 GiB (Giant-1.1) de pico asignado, con hasta 8,1 GiB reservados en Giant-1.1.
- GPU recomendadas: los benchmarks se tomaron en una RTX 5060 Ti de 16 GB (sm_120); el modelo cabe en GPU de consumo con al menos 8 GB para las variantes Small y Base en configuraciones habituales, y con 16 GB para Giant-1.1 a alta resolución.
- Cabe en GPU de consumo: sí, todas las variantes a 8x512x640, incluida Giant-1.1 con menos de 4 GiB de pico.
- Opciones de despliegue: librería fastforks (backends `portable` y `kernels`), con kernels CUDA propios en `fastforks/kernel-libs`; requiere CUDA y PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 22,9 ms (Small) a 433 ms (Giant-1.1) por pasada de 8 vistas a 512x640 con backend `kernels`; el escalado a 96 fotos con Large-1.1 es de 5,1 s.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Poses de cámara | Licencia de pesos | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything 3 multi-view (Small/Base) | ViT DINOv2 multi-vista + DPT dual | Varias vistas (generalmente sin posar) | Sí (intrínsecos y cam_to_world) | Apache-2.0 | Pesos en repositorios del autor vía fastforks |
| Depth Anything 3 multi-view (Large-1.1/Giant-1.1) | Igual, mayor tamaño | Varias vistas | Sí | CC-BY-NC-4.0 | Pesos en repositorios del autor |
| Depth Anything 3 monocular (`depth_anything_3`) | Mismos checkpoints sobre una imagen | Una imagen | No | Según variante | Repositorios del autor |
| TripoSR | Reconstrucción de malla a partir de imagen | Una imagen | No aplica | No disponible en la información | Mencionado en la model card como referencia de tarea |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia mixta y restrictiva: los pesos Large-1.1 y Giant-1.1 son CC-BY-NC-4.0, por lo que su uso comercial no está permitido; solo Small y Base son Apache-2.0. Existe una discrepancia documentada: la model card de DA3-LARGE-1.1 indica Apache 2.0 mientras que la tabla del repositorio oficial indica CC BY-NC 4.0, y fastforks registra la tabla.
- Los términos de los datos de entrenamiento de los pesos Small y Base están sin verificar, según la propia model card ("a note only").
- El repositorio no aloja pesos: la disponibilidad y la integridad dependen de los repositorios del autor y de la verificación SHA-256 de fastforks.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling, agentes ni soporte multilingüe.
- La calidad de la reconstrucción con vistas sin posar y la del mapa de confianza no están cuantificadas en la información disponible; no hay métricas de precisión publicadas.
- Los benchmarks de velocidad se tomaron en una única GPU (RTX 5060 Ti, sm_120); el rendimiento en otras arquitecturas CUDA puede variar.
- El backend `kernels` requiere los binarios CUDA de `fastforks/kernel-libs`; el backend `portable` está más probado en resoluciones altas.
- El modelo puede redimensionar o aplicar padding internamente a las imágenes, lo que puede alterar la escala de la profundidad devuelta si no se controla el preprocesado.
- Estado "stable" según fastforks, pero con 0 descargas y 0 likes en el momento de la ficha: la adopción comunitaria es nula.

## Enlaces

- Hugging Face (model card de fastforks): https://huggingface.co/fastforks/depth-anything-3-multiview
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels CUDA de fastforks: https://huggingface.co/fastforks/kernel-libs
- Código original Depth Anything 3 (ByteDance, commit `3d835ec`): https://github.com/ByteDance-Seed/Depth-Anything-3
- Licencia y tabla de model cards: https://github.com/ByteDance-Seed/Depth-Anything-3/blob/main/README.md
- Card TOML con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/depth_anything_3_multiview/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Pesos DA3-SMALL: https://huggingface.co/depth-anything/DA3-SMALL
- Pesos DA3-BASE: https://huggingface.co/depth-anything/DA3-BASE
- Pesos DA3-LARGE-1.1: https://huggingface.co/depth-anything/DA3-LARGE-1.1
- Pesos DA3-GIANT-1.1: https://huggingface.co/depth-anything/DA3-GIANT-1.1
