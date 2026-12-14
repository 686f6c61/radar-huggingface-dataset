# fastforks/tapnext

## Resumen

TAPNext es un modelo de seguimiento de puntos arbitrarios en vídeo (tracking any point, TAP) desarrollado por Google DeepMind y publicado en 2025. A diferencia de los enfoques clasicos de visión por computador, TAPNext formula el seguimiento de puntos como predicción de siguiente token: un transformer híbrido lee parches de 8 x 8 píxeles de fotogramas de 256 x 256 y predice, fotograma a fotograma, la posición de cada punto de consulta y su visibilidad. El modelo es online, es decir, cada fotograma solo ve el pasado, lo que lo hace apto para aplicaciones en tiempo real o de streaming.

La arquitectura es un TRecViT-B de 12 bloques, donde cada bloque combina una recurrencia lineal con compuertas sobre el eje temporal por token y una capa ViT sobre los tokens de un mismo fotograma. La predicción de posición se hace mediante clasificación en 512 bins con soft-argmax ventaneado, y la visibilidad se modela como una probabilidad por punto y fotograma.

Este repositorio concreto (fastforks/tapnext) no aloja pesos: es una model card que documenta cómo descargar los pesos originales de los autores, verificarlos con SHA-256 y ejecutarlos con el runtime fastforks. Existen dos variantes: tapnext (entrenada con MOVi-F sintético y BootsTAP) y tapnext-pp (TAPNext++, afinada además con PointOdyssey y Kubric-1024). Es relevante para quien necesite seguimiento de puntos de alta calidad con licencia Apache-2.0 y despliegue optimizado en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TRecViT-B (12 bloques; recurrencia lineal con compuertas por token en el eje temporal + capa ViT por fotograma) |
| Parametros totales | no disponible (no se especifica el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa vídeo online fotograma a fotograma; no se declara ventana numérica) |
| Tipos de cuantizacion | fp16 y fp32 soportados en los backends portable y kernels; no se documentan otros formatos (int8, int4) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (código y pesos de los autores) |
| Formato de pesos | `.npz` (tapnext) y `.pt` (tapnext-pp); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

TAPNext se construye sobre TRecViT-B, un transformer híbrido que alterna dos operaciones por bloque: una recurrencia lineal con compuertas aplicada a lo largo del tiempo para cada token, y una capa ViT que atiende entre los tokens de un mismo fotograma. La entrada son parches de 8 x 8 píxeles extraidos de fotogramas de 256 x 256, más un token por cada punto de consulta. La salida por fotograma es una distribución de 512 bins sobre la posición del punto (resuelta con soft-argmax ventaneado) y una probabilidad de visibilidad. El diseño es estrictamente causal en el tiempo: cada fotograma solo accede al pasado, lo que permite inferencia online.

El entrenamiento parte de secuencias sintéticas Kubric MOVi-F y se afina con autoentrenamiento BootsTAP sobre vídeo real sin etiquetar (no publicado). La variante TAPNext++ se afina adicionalmente con PointOdyssey y Kubric-1024 (secuencias sintéticas de 1024 fotogramas). No se documentan en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO (no aplicables a una tarea de visión pura). La innovación destacable es la formulación del tracking como predicción de siguiente token con clasificación discreta de posición, que evita regresión directa y estabiliza el entrenamiento.

## Capacidades

- Seguimiento de puntos arbitrarios (tracking any point) en vídeo, con salida de trayectoria por punto y fotograma.
- Predicción de visibilidad por punto y fotograma (probabilidad de oclusión).
- Inferencia online: cada fotograma solo ve el pasado, apto para streaming.
- Entrada de vídeo con resolución arbitraria H x W >= 32, con padding a múltiplo de 32; probado hasta 3000 x 4000.
- Consultas múltiples simultáneas: un token por punto de consulta (t, x, y).
- Backends de ejecución: portable (PyTorch) y kernels (kernels optimizados), con soporte de fp16 y fp32.
- Compatibilidad con torch.compile y TensorRT (fp16) para aceleración.
- No soporta tool calling, agentes, ni capacidades lingüísticas: es un modelo puramente visual.

## Casos de uso

- Seguimiento de objetos en vídeo de vigilancia: dado un punto inicial sobre un vehículo o persona, TAPNext produce su trayectoria fotograma a fotograma con visibilidad, útil para analítica de flujos y conteo.
- Edición de vídeo y postproducción: seguimiento de puntos de referencia para estabilización, rotoscopia o tracking de motion graphics, aprovechando la resolución de entrada hasta 3000 x 4000.
- Robótica y manipulación: seguimiento online de puntos clave en la escena para control visual en bucle cerrado, ya que la inferencia causal permite reaccionar sin esperar al clip completo.
- Realidad aumentada: anclaje de elementos virtuales a puntos de la escena en tiempo real, con la probabilidad de visibilidad para ocluir correctamente el overlay.
- Análisis deportivo: seguimiento de articulaciones o balón en secuencias de juego para métricas de movimiento y posesión.
- Bioimagen y vídeo microscópico: tracking de partículas o células en secuencias largas, donde la ventana online y el bajo consumo de memoria (aprox. 1,2 GiB en 480x854 con backend portable) facilitan procesar clips extensos.
- Evaluación de modelos de visión: uso como baseline de TAP en pipelines de investigación, con protocolo TAP-Vid documentado.

## Benchmarks y rendimiento

Precisión en TAP-Vid DAVIS (protocolo query-first, AJ / delta_avg / OA en %):

| Variante | Dataset | original fp32 | original fp16 | portable | portable fp32 | kernels |
|---|---|---|---|---|---|---|
| tapnext | TAP-Vid DAVIS (cada 3er vídeo) | 71,01 / 82,01 / 95,18 | 71,02 / 82,02 / 95,19 | 71,02 / 82,02 / 95,19 | 71,01 / 82,01 / 95,18 | 71,02 / 82,03 / 95,23 |
| tapnext | TAP-Vid DAVIS (completo) | 66,55 / 79,48 / 92,16 | 66,55 / 79,49 / 92,17 | 66,55 / 79,49 / 92,17 | 66,55 / 79,48 / 92,16 | 66,56 / 79,50 / 92,18 |
| tapnext-pp | TAP-Vid DAVIS (cada 3er vídeo) | 71,48 / 82,43 / 94,96 | 71,50 / 82,43 / 94,96 | 71,50 / 82,43 / 94,96 | 71,48 / 82,43 / 94,96 | 71,47 / 82,41 / 94,98 |

Rendimiento y memoria (sintético 480x854, RTX 5060 Ti 16 GB, sm_120):

| Modelo | Tiempo original | portable | kernels | Aceleración kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|
| tapnext | 909 ms | 528 ms | 381 ms | 2,4x | 1220 / 1294 |
| tapnext-pp | 1493 ms | 529 ms | 382 ms | 3,9x | 1028 / 1094 |

Con TensorRT (fp16) sobre 480x854, tapnext baja a 69,4 ms y tapnext-pp a 69,5 ms, con un coste de preparación de aprox. 366 s (ONNX + build del engine). Carga del modelo: 2,37 s (portable) y 3,01 s (kernels) para tapnext; 1,34 s y 1,28 s para tapnext-pp. No se han publicado en la información disponible resultados comparativos frente a otros modelos TAP (TAPIR, LocoTrack, AllTracker) más allá de la mención en el protocolo.

## Requisitos de hardware

- VRAM estimada: aprox. 1,2 GiB de memoria pico asignada en 480x854 con backend portable (tapnext); aprox. 1,0 GiB para tapnext-pp. En 3000 x 4000, aprox. 4,3 GiB pico asignado y 4,5 GiB reservado.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada oficialmente), así como cualquier GPU con soporte CUDA sm_120 o superior; A100/H100 no se documentan explícitamente pero deberían ser compatibles al ser CUDA estándar.
- Cabe en GPU de consumo: sí, incluso en tarjetas de 8-16 GB, dado el bajo consumo de memoria.
- Opciones de despliegue: runtime fastforks (backends portable y kernels), PyTorch con torch.compile, y TensorRT vía exportación ONNX. No se documenta soporte de vLLM, llama.cpp ni Ollama (no aplicables a un modelo de visión).
- Latencia y throughput: 381 ms (kernels) y 528 ms (portable) por clip de 480x854 en RTX 5060 Ti; 69,4 ms con TensorRT fp16. Primera llamada: 0,54 s (kernels) y 0,67 s (portable) para tapnext.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Precisión TAP-Vid DAVIS (AJ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAPNext (este) | no disponible | online, fotograma a fotograma | 66,55 (completo) / 71,02 (subconjunto) | Apache-2.0 | pesos en storage.googleapis.com, runtime fastforks |
| TAPNext++ | no disponible | online, fotograma a fotograma | 71,48 (subconjunto) | Apache-2.0 | pesos en storage.googleapis.com |
| TAPIR | no disponible | offline, clip completo | no disponible en la informacion | no disponible | no disponible |
| LocoTrack | no disponible | offline, clip completo | no disponible en la informacion | no disponible | no disponible |
| AllTracker | no disponible | offline, clip completo | no disponible en la informacion | no disponible | no disponible |

No se dispone en la información proporcionada de cifras de precisión de TAPIR, LocoTrack o AllTracker bajo el mismo protocolo, por lo que la comparación cuantitativa queda limitada a la mención de que estos operan sobre el clip completo (offline) frente al modo online de TAPNext.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo una model card; la descarga y verificación SHA-256 corren a cargo del usuario.
- El modelo es puramente visual: no procesa texto ni lenguaje, por lo que no sirve para tareas de NLP.
- Al ser online, cada fotograma solo ve el pasado; puede perder precisión en oclusiones largas o reapariciones respecto a modelos offline que ven el clip completo.
- Riesgo de deriva (drift) en secuencias muy largas, inherente al tracking online.
- Los datos de entrenamiento incluyen vídeo real sin etiquetar (BootsTAP) no publicado, lo que impide auditar sesgos de dominio; puede degradarse en dominios muy distintos (médico, satelital, etc.).
- La licencia es Apache-2.0 según la model card, pero el aviso de licencia del código original se marca como "research-use package" y debe revisarse antes de uso comercial.
- No se documentan cuantizaciones int8/int4; el despliegue en fp16 puede no ser numéricamente estable en algunos kernels (se indica fp32 donde fp16 no es finito).
- El tamaño de entrada debe ser múltiplo de 32 tras el padding; resoluciones muy altas incrementan memoria y latencia de forma no lineal.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/tapnext
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernels
- Código original TapNet (Google DeepMind): https://github.com/google-deepmind/tapnet
- Pesos tapnext: https://storage.googleapis.com/dm-tapnet/tapnext/bootstapnext_ckpt.npz
- Pesos tapnext-pp: https://storage.googleapis.com/dm-tapnet/tapnextpp/tapnextpp_ckpt.pt
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Ficha de variantes (card.toml): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/tracking/models/tapnext/card.toml
- Licencia del código original: https://github.com/google-deepmind/tapnet/blob/ceedd60bb9f6c9f7c74796e4445aff6c6ddf7c9b/README.md#license-and-disclaimer
