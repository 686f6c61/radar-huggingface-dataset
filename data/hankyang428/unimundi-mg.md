# HankYang428/UniMundi-MG

## Resumen

UniMundi-MG es un modelo generativo de vídeo de tipo world model desarrollado por HankYang428 (usuario de Hugging Face), que consiste en un fine-tune de parámetros completos del DiT en primera persona de Matrix-Game-3.5 (RiemannDynamics/Matrix-Game-3.5-Base) sobre el dataset UniMundi-Data. El modelo resuelve un problema concreto en la generación de mundos interactivos: renderizar vídeo de la vista del jugador a partir de un "clay video" (geometría sin texturas renderizada siguiendo la trayectoria de cámara objetivo) más un primer fotograma, de forma que varios jugadores que observan una escena compartida obtengan contenido consistente entre sus distintos puntos de vista.

Técnicamente es un Diffusion Transformer (DiT) de 20,0 GB en precisión float32, condicionado por cámara, prompt de texto y una secuencia de imágenes guía de arcilla que se introduce por el canal de memoria (mosaic) de Matrix-Game-3.5 bloque a bloque. No cambia el VAE ni el codificador de texto, que se toman de Matrix-Game-3.5-Base o de Wan2.2-TI2V-5B.

Su relevancia es acotada pero específica: publica el combo de pesos y pipeline de inferencia (un solo GPU, probado en una H200) para control de cámara multijugador y multi-vista en dominios como CARLA, Counter-Strike 2, Minecraft y escenas sintéticas, apenas publicado (29 de diciembre de 2026) y con 0 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) en primera persona, fine-tuned de Matrix-Game-3.5 con canal de memoria (mosaic) para condicionamiento por clay video |
| Parametros totales | No disponibles explícitamente; los pesos DiT ocupan 20,0 GB en fp32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en términos de tokens; en vídeo, bloques de 257 frames en generación y 1-2 bloques para `synthv` |
| Tipos de cuantizacion | No disponible; el repo distribuye únicamente `unimundi_mg_dit_fp32.safetensors` en float32 |
| Idiomas soportados | No disponible (el pipeline es image-to-video; el prompt de texto proviene de archivos por vista, sin lista de idiomas publicada) |
| Licencia | Apache-2.0 en los pesos y código; UniMundi-Data se publica aparte bajo CC BY-NC 4.0 |
| Formato de pesos | safetensors (`unimundi_mg_dit_fp32.safetensors`, float32), con los mismos nombres de tensor que `first-person.safetensors` en Matrix-Game-3.5-Base |

## Arquitectura y entrenamiento

El modelo parte de `RiemannDynamics/Matrix-Game-3.5-Base` (`first-person.safetensors`) y entrena todos los parámetros del DiT. La innovación clave es la condición por clay video: el render sin texturas de la trayectoria de cámara objetivo se introduce, bloque a bloque, a través del canal de memoria (mosaic) de Matrix-Game-3.5, junto con el primer fotograma, la cámara y el prompt. El VAE y el codificador de texto no se modifican y se reutilizan desde Matrix-Game-3.5-Base o Wan2.2-TI2V-5B.

El entrenamiento usa el split train de UniMundi-Data con los cuatro dominios (`synthv`, `mc`, `cs2`, `carla`), dejando el split test como held-out. El calendario fue de 4 épocas, 9.788 pasos, 32 GPUs, optimizador AdamW con lr 4e-5, cosine con 200 pasos de warmup hasta 0,1x, weight decay 0,01, grad clip 1,0 y cálculo en bf16 con pesos maestros en fp32. La inferencia usa 25 pasos de muestreo, CFG 5.0 y semilla 3407, generando `mc`, `cs2` y `carla` en 4 bloques de 257 frames y `synthv` en 1-2 bloques. No se describe en la información disponible un uso de RLHF o DPO.

## Capacidades

- Generación de vídeo en primera persona (image-to-video) condicionada por primer fotograma y clay video.
- Control de cámara: sigue la trayectoria objetivo representada en un `camera.npz` y en la geometría sin texturas del clay video.
- Consistencia multi-vista entre varios jugadores que observan la misma escena compartida.
- Condicionamiento por prompt de texto (los prompts del dataset se almacenan por vista y en `metadata/synthv_captions.jsonl`).
- Generación por bloques de 257 frames, lo que permite secuencias largas en los dominios `mc`, `cs2` y `carla`.
- Compatibilidad de tensor names con `first-person.safetensors` de Matrix-Game-3.5-Base, lo que permite reutilizar su VAE y codificador de texto.
- No se documentan capacidades de tool calling, uso de agentes, audio, visión general (más allá del pipeline de vídeo) ni multilingüismo explícito.

## Casos de uso

- Investigación en world models interactivos: usar UniMundi-MG sobre vistas held-out de UniMundi-Data para comparar la fidelidad de la generación frente al ground truth (`gt_vs_gen.mp4`) y estudiar la influencia de la guía de arcilla.
- Simulación multijugador en entornos sintéticos: en dominios tipo CARLA, CS2 o Minecraft, generar la vista de cada jugador a partir de un clay render compartido para producir contenido consistente entre cámaras.
- Data augmentation para robótica o conducción autónoma en simulación: dado un mapa/clay render de una trayectoria en CARLA, sintetizar vídeo en primera persona para entrenar policy networks con estilos y viewpoints adicionales.
- Prototipado de cinemáticas y previsualizaciones: renderizar la cámara en arcilla y usar UniMundi-MG para obtener vídeo texturizado con control preciso de trayectoria antes de la producción final.
- Generación de gameplay de prueba en `mc` y `cs2` para pipelines de investigación en agentes jugadores: servir vídeo coherente con la trayectoria a un agente que consuma observaciones visuales.
- Benchmarking de modelos de generación de vídeo con control fino de cámara: usar la comparación gt/gen por vista y el prompt asociado para evaluar métricas temporales y de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos DiT en fp32 ocupan 20,0 GB, además del VAE y el codificador de texto de Wan2.2-TI2V-5B y el depth model DA3NESTED-GIANT-LARGE-1.1 que requiere `prepare_inputs.py`.
- Inferencia probada con una sola GPU tipo H200 (según la model card). No hay VRAM mínima publicada, pero 20,0 GB solo de DiT en fp32 implican presumiblemente ≥40 GB de VRAM en carga fp32 y holgura para activaciones, VAE y encoder.
- No hay datos publicados de que el modelo se ejecute en GPUs de consumo; a 20,0 GB en fp32, una RTX 4090 (24 GB) no tiene margen suficiente sin cuantización, y no se ha preparado cuantización ni convertido a GGUF en el repo.
- Despliegue: el repo incluye `inference/run_infer.sh` con `prepare_inputs.py` y la copia modificada de Matrix-Game-3.5 en `inference/Matrix-Game-3.5/` (Apache-2.0, con `NOTICE-MODIFICATIONS`). Requiere `inference/requirements.lock.txt` para versiones exactas. No hay integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no publicados; la model card solo señala 25 pasos de muestreo, CFG 5.0, 4 bloques de 257 frames en dominios tipo juego y 1-2 bloques en `synthv`.

## Comparativa con modelos similares

| Modelo | Base | Contexto de vídeo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniMundi-MG (HankYang428) | Matrix-Game-3.5-Base (DiT primero persona) | 257 frames por bloque (hasta 4 bloques en mc/cs2/carla) | Image-to-video con clay video y control de cámara multi-vista | Apache-2.0 (pesos); datos CC BY-NC 4.0 | Hugging Face, 0 descargas |
| Matrix-Game-3.5-Base (RiemannDynamics) | Wan2.2-TI2V-5B | No disponible en esta ficha | World model DiT en primera persona | Apache-2.0 | Referenciado como base |
| Wan2.2-TI2V-5B (Wan-AI) | Wan | No disponible en esta ficha | Texto/imagen a vídeo genérico | Según el repositorio (no consultado aquí) | Usado por UniMundi-MG para VAE y encoder de texto |

No hay datos de benchmarks comparativos publicados en la información disponible.

## Limitaciones y advertencias

- No hay datos de benchmarks ni métricas de calidad publicadas; no se puede verificar el rendimiento frente a Matrix-Game-3.5-Base o Wan2.2-TI2V-5B.
- Repositorio recién creado (29 de diciembre de 2026) con 0 descargas y 0 likes; el autor no tiene historial verificable en la información suministrada.
- Los pesos están únicamente en fp32 (20,0 GB), lo que limita el despliegue en GPUs de consumo y no hay cuantizaciones oficiales.
- La licencia de los pesos es Apache-2.0, pero UniMundi-Data se publica separadamente bajo CC BY-NC 4.0; cualquier uso comercial del modelo entrenado debe revisar la compatibilidad con esa restricción de no uso comercial sobre los datos de entrenamiento.
- El modelo requiere archivos auxiliares (clay.mp4, camera.npz, prompt.txt por vista; depth-anything DA3NESTED-GIANT-LARGE-1.1; VAE y encoder de Wan2.2-TI2V-5B), por lo que no es autónomo y solo funciona con el pipeline de inferencia preparado.
- La condición es específica de dominios de UniMundi-Data (`synthv`, `mc`, `cs2`, `carla`); no se documenta generalización fuera de esos dominios ni a otros estilos visuales.
- No hay información sobre sesgos, idiomas del prompt de texto, o riesgos de alucinación (en un modelo de generación de vídeo, el equivalente serían artefactos temporales y de texturas).
- No hay integración con servidores de inferencia (vLLM, TGI, Ollama) ni soporte batch documentado; la única ruta probada es single-GPU (H200).
- El contenido citado en la model card es material de referencia; el repo debe revisarse para verificar exactitud de los pasos de instalación y dependencias.

## Enlaces

- Modelo: https://huggingface.co/HankYang428/UniMundi-MG
- Dataset: https://huggingface.co/datasets/HankYang428/UniMundi-Data
- Modelo base: https://huggingface.co/RiemannDynamics/Matrix-Game-3.5-Base
- VAE / encoder de texto: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Depth model auxiliar: https://huggingface.co/depth-anything/DA3NESTED-GIANT-LARGE-1.1
- Vídeo de demostración: https://huggingface.co/HankYang428/UniMundi-MG/resolve/main/assets/demo.mp4
