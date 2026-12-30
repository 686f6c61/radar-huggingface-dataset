# fastforks/stablenormal

## Resumen

StableNormal turbo es un modelo de estimación de normales de superficie (surface normals) en imagen única, presentado por Ye et al. en SIGGRAPH Asia 2024 y empaquetado aquí bajo el proyecto fastforks. Su funcionamiento se basa en un UNet de Stable Diffusion 2 que denoisa un latente de normales, condicionado por el latente de la imagen original introducido mediante un encoder ControlNet. El resultado es un mapa de normales en un solo paso, sin proceso iterativo de difusión.

El repositorio `fastforks/stablenormal` no aloja pesos: actúa como model card y punto de entrada para que la librería fastforks descargue los pesos originales del autor (repo `Stable-X/yoso-normal-v0-3`) y verifique su integridad mediante SHA-256. Está orientado a pipelines de visión por computador que necesitan reconstrucción geométrica o mapas de normales rápidos en CUDA/PyTorch, con backend portable y backend de kernels optimizados.

Su relevancia actual reside en que ofrece estimación de normales de alta resolución (probado hasta 3000x4000 píxeles) con latencias en el orden de 100-300 ms en una GPU de consumo (RTX 5060 Ti 16 GB), lo que lo hace apto para aplicaciones interactivas y pipelines de producción donde los métodos de depth-estimation iterativos son demasiado lentos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UNet de Stable Diffusion 2 para denoising de latente de normales + encoder ControlNet (condicionado por latente de imagen) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; cualquier H x W >= 1) |
| Tipos de cuantización | fp16 (pesos en safetensors fp16) |
| Idiomas soportados | No disponible (modelo de imagen, no textual) |
| Licencia | openrail++ (con restricciones de uso de CreativeML OpenRAIL++-M por derivar de Stable Diffusion 2); pesos del autor: Apache-2.0 |
| Formato de pesos | safetensors (fp16: UNet, VAE, ControlNet); no se alojan en este repo |
| Pipeline | depth-estimation |
| Entrada | Una imagen RGB |
| Salida | Mapa de normales `[B, H, W, 3]` (vectores unitarios en marco de cámara: x derecha, y abajo, z adelante) |
| Resolución de entrada | Cualquiera H x W >= 1; redimensionado o padding interno |
| Backends | portable, kernels |
| Librería | fastforks |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StableNormal: un UNet derivado de Stable Diffusion 2 que opera sobre un latente de normales de superficie. La imagen RGB de entrada pasa por un encoder ControlNet que genera condicionamiento que se inyecta en el UNet durante el proceso de denoising. Gracias al parámetro de variante `stablenormal-turbo`, el proceso se resuelve en un solo paso (YOSO, v0.3), lo que evita las múltiples iteraciones de un proceso de difusión estándar y reduce drásticamente la latencia de inferencia.

Los pesos provienen del modelo base `Stable-X/yoso-normal-v0-3` (commit `2202fcb69960d94b437e06c19c556a12ceeb57c0`). El entrenamiento parte de Stable Diffusion 2 (subconjuntos de LAION-5B) y se afina sobre datasets de normales sintéticos y reales, entre los que se citan Hypersim, Replica y ScanNet, según el paper de StableNormal (arXiv 2406.16864). No se dispone de datos sobre número exacto de tokens de entrenamiento ni de la composición detallada del dataset.

## Capacidades

- Estimación monocular de normales de superficie a partir de una única imagen RGB.
- Salida de normales unitarias en marco de cámara `[B, H, W, 3]` con orientación x derecha, y abajo, z adelante.
- Procesamiento en un solo paso de denoising (variante turbo), sin iteración difusiva.
- Soporte de resoluciones arbitrarias H x W >= 1 con redimensionado o padding interno; probado hasta 3000x4000 píxeles en fp16 sobre RTX 5060 Ti 16 GB (3.6 GiB de memoria pico asignada, 4.8 GiB reservada).
- Inferencia en GPU CUDA mediante PyTorch, con backend portable y backend de kernels optimizados (proyecto `fastforks/kernel-libs`).
- Compatible con `torch.compile` y TensorRT (datos de rendimiento en la model card).
- Verificación de integridad de pesos mediante SHA-256 antes de la carga.
- Nota: el modelo devuelve normales (`kind` = `none`), no mapas de profundidad métricos ni relativos; esta distinción es importante frente a otros modelos del catálogo de fastforks.

## Casos de uso

- Reconstrucción 3D y escaneado de interiores: a partir de fotos RGB de una estancia, el modelo genera mapas de normales que alimentan pipelines de reconstrucción de superficie (photogrammetry o integración de normales) para obtener geometría coherente. Es adecuado por su capacidad de resolver normales en un solo paso con resoluciones de hasta 12 MP.
- Realce de imagen y retoque: el mapa de normales permite aplicar efectos de iluminación relighting o corrección de sombreado en postproducción fotográfica y de vídeo, usando la orientación de superficie para recalcular iluminación.
- Preprocesado para modelos de generación condicionada: los mapas de normales son la entrada de ControlNet-style para generación de imagen guiada por geometría; este modelo actúa como extractor de la condición geométrica de una imagen real.
- Visión robótica y navegación: detección de orientación de superficies y planos en entornos controlados para robots móviles o manipuladores que necesitan estimar la geometría local a partir de la cámara onboard.
- Procesado de vídeo en tiempo real: con latencias de 109-139 ms en el backend de kernels para resoluciones 994x1482 y 480x640 respectivamente, puede procesar secuencias de vídeo en tiempo cuasi-real para seguimiento de superficie o realidad aumentada.
- Automatización de control de calidad en fabricación: inspección de orientación y planicidad de piezas en líneas de producción a partir de imágenes de cámara, comparando cada mapa de normales con la plantilla esperada.
- Generación de datasets sintéticos: uso del modelo para etiquetar automáticamente imágenes reales con normales como pseudo-ground-truth en pipelines de entrenamiento de otros modelos geométricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (métricas como angular error) en la información disponible. Los únicos datos numéricos publicados son de velocidad y memoria:

| Escenario | portable | kernels | original | TensorRT |
|---|---|---|---|---|
| 994x1482, tiempo (ms) | 273 | 109 | 299 | 118 |
| 994x1482, pico memoria (MiB, alloc/reserv) | 3356 / 3592 | 2886 / 3070 | 4156 / 4374 | 5587 / 5626 |
| 480x640, tiempo (ms) | 319.2 | 139.4 | — | — |
| 1080x1920, tiempo (ms) | 241.7 | 104.7 | — | — |
| 12 MP 3000x4000 | — | — | — | — |

| Medida | original | portable | kernels |
|---|---|---|---|
| Carga (s) | 6.36 | 0.82 | 1.09 |
| Primera llamada (s) | 1.13 | 0.56 | 0.32 |

Aceleraciones del backend kernels frente a original y portable: 2.8x y 2.5x respectivamente sobre 994x1482. `torch.compile` obtiene 238 ms (vs 273 portable); TensorRT 118 ms; kernels 109 ms. Preparación: compilación 76.3 s (primera llamada en frío); build ONNX + engine 198 s. Hardware de referencia: RTX 5060 Ti 16 GB (sm_120).

## Requisitos de hardware

- VRAM estimada: pico de memoria asignada de ~2.9 GiB (kernels) o ~3.4 GiB (portable) a 994x1482 en fp16; ~3.2 GiB a 480x640; ~3.0 GiB a 1080x1920. Probado en 12 MP (3000x4000) con 3.6 GiB asignados y 4.8 GiB reservados. En resúmenes, 16 GB de VRAM son holgados.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU CUDA con >= 6 GB debería ser suficiente para resoluciones típicas en fp16.
- Cabida en GPU de consumo: sí, cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, RTX 5060 Ti 16 GB, etc.
- Opciones de despliegue: PyTorch + CUDA (backend portable o kernels de fastforks), `torch.compile`, TensorRT. No se menciona soporte de llama.cpp, vLLM, Ollama ni TGI (es un modelo de visión, no de texto).
- Latencia y throughput estimados: 109-299 ms por imagen a 994x1482 según backend; 105-319 ms en 1080x1920/480x640; ~0.3-0.6 s en la primera llamada; 0.82-1.09 s de carga del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/stablenormal (turbo) | UNet SD2 + ControlNet, 1 paso | Normales | openrail++ / Apache-2.0 (pesos) | Model card en HF; pesos en Stable-X/yoso-normal-v0-3 |
| Stable-X/yoso-normal-v0-3 | Modelo base original (YOSO v0.3) | Normales | Apache-2.0 (pesos) | HF |
| Otros modelos de normales/depth del catálogo fastforks (da3metric-large, unidepth-v2-vitl14, metric3d-vit-large, MoGe, zoedepth-nk, depth-pro) | Diversos | Profundidad (métrica o relativa) | Varias | No disponible en esta información |

Nota: la información disponible solo menciona los nombres de otros modelos del catálogo de fastforks y sus tipos de salida; no se proporcionan parámetros, contexto, rendimiento ni licencias comparables para esos modelos. Por tanto, la comparación cuantitativa detallada con alternativas no está disponible.

## Limitaciones y advertencias

- El repositorio no aloja pesos: es imprescindible que el usuario descargue los archivos originales de `Stable-X/yoso-normal-v0-3` y verifique los SHA-256 indicados en la model card.
- Licencia dual: la licencia del código es Apache-2.0, pero los pesos derivan de Stable Diffusion 2 y quedan sujetos a las restricciones de uso de CreativeML OpenRAIL++-M (Attachment A). Verificar antes de cualquier uso comercial o redistribución.
- El modelo devuelve normales, no profundidad; no debe emplearse como sustituto de un depth-estimation métrico si el pipeline espera metros.
- No se han publicado métricas de precisión (error angular de normales, etc.) en la información disponible; la calidad geométrica no está cuantificada en la model card.
- No hay información sobre sesgos del modelo; al derivar de Stable Diffusion 2 y entrenar sobre datasets como Hypersim, Replica y ScanNet, puede heredar los sesgos de esos datasets y de LAION-5B.
- Riesgo de artefactos en escenas con materiales especulares, superficies transparentes o iluminación adversa, como es habitual en métodos monofoto de normales; no hay evidencia documentada aquí, pero es una limitación estándar de la tarea.
- No hay datos sobre idiomas ni sobre sesgos multilingües; es un modelo de imagen sin componente textual.
- El tamaño de entrada es arbitrario, pero los benchmarks solo cubren un rango limitado de resoluciones; el rendimiento en resoluciones muy extremas o muy pequeñas no está documentado.
- En producción con TensorRT, la preparación inicial (build de engine) tarda ~198 s; tenerlo en cuenta para arranques en frío.
- Los benchmarks se realizaron en una sola GPU (RTX 5060 Ti 16 GB, sm_120); el rendimiento en otras arquitecturas puede variar.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/stablenormal
- Repo original de pesos: https://huggingface.co/Stable-X/yoso-normal-v0-3
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original StableNormal (commit 594b934630ab): https://github.com/Stable-X/StableNormal
- Paper StableNormal: https://arxiv.org/abs/2406.16864
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia de Stable Diffusion 2 (restricciones OpenRAIL++-M): https://huggingface.co/stabilityai/stable-diffusion-2/blob/main/LICENSE-MODEL
- Licencia del código original: https://github.com/Stable-X/StableNormal/blob/594b934630ab3bc71f35c77d14ec7feb98480cd0/LICENSE.txt
