# fastforks/megaflow

## Resumen

MegaFlow es un modelo de estimacion de flujo optico de gran desplazamiento en regimen zero-shot, desarrollado por Zhang, Wang, Pollefeys y Xu (ECCV 2026) y portado al framework fastforks por el usuario fastforks. Resuelve el problema de estimar el movimiento por pixel entre dos fotogramas consecutivos de un video, incluso cuando los desplazamientos son grandes y no existe solapamiento visual evidente entre regiones. La relevancia actual reside en que obtiene resultados state-of-the-art en los benchmarks publicos Sintel, KITTI y Spring sin ajuste especifico sobre ellos.

Arquitectura de tipo vision transformer: un backbone DINOv2 ViT-L/14 combinado con 24 bloques alternos de atencion entre fotogramas y atencion global (el agregador de VGGT). Una cabeza DPT fusiona cuatro capas del agregador con una CNN ResNet34 para producir caracteristicas de 128 canales, una correlacion global con softmax genera el flujo inicial y actualizaciones al estilo RAFT sobre correlaciones locales 9 x 9 refinan el resultado con un muestreo convexo 4x. El repositorio de fastforks es solo una tarjeta de modelo: no aloja pesos, sino que descarga los del autor original y los verifica con SHA-256.

El modelo se situa en una categoria experimental dentro de fastforks, con dos backends disponibles (`portable` y `kernels`) y soporte para imagenes de cualquier resolucion H x W >= 64 (con padding a multiplo de 8). Su licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer hibrido: DINOv2 ViT-L/14 + 24 bloques alternos de atencion frame/global (agregador VGGT), cabeza DPT + CNN ResNet34, correlacion global con softmax y refinamiento tipo RAFT |
| Parametros totales | no disponible (no se reportan en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por pares de imagenes; entrada H x W >= 64, padding a multiplo de 8) |
| Tipos de cuantizacion | fp16 (por defecto en GPU) y fp32 (CPU o cuando fp16 no es soportado); no se reportan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | safetensors (`megaflow-flow.safetensors`, alojado en Kristen-Z/MegaFlow) |

## Arquitectura y entrenamiento

El modelo parte de un DINOv2 ViT-L/14 como extractor visual y anade 24 bloques que alternan atencion entre los dos fotogramas (cross-frame) y atencion global, siguiendo el agregador de VGGT. La cabeza de prediccion es una DPT que fusiona cuatro capas del agregador con una ResNet34 para obtener caracteristicas de 128 canales. Sobre esas caracteristicas se calcula una correlacion global con softmax para el flujo inicial y, posteriormente, actualizaciones iterativas al estilo RAFT sobre correlaciones locales 9 x 9 de las caracteristicas 1/4 de la CNN, cerrandose con un muestreo convexo 4x. El input son dos imagenes RGB consecutivas y el output es el flujo por pixel (dx, dy en pixeles).

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni si se emplearon tecnicas de RLHF/DPO (no aplican a un modelo de vision). Los datasets de entrenamiento listados son FlyingChairs (Freiburg), TartanAir, Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa), MPI Sintel optical flow, KITTI stereo / optical flow 2012 / 2015 y HCI HD1K optical flow benchmark, combinados en un mix que incluye Sintel, KITTI 2015 y HD1K. La innovacion tecnica destacable es el uso del agregador VGGT para flujo optico de gran desplazamiento en regimen zero-shot, con resultados state-of-the-art en Sintel, KITTI y Spring segun el paper.

## Capacidades

- Estimacion de flujo optico denso entre dos fotogramas consecutivos (pares de imagenes RGB), devolviendo desplazamiento (dx, dy) por pixel.
- Manejo de grandes desplazamientos en regimen zero-shot, sin ajuste por escena.
- Procesamiento de resoluciones arbitrarias H x W >= 64 con padding a multiplo de 8; probado hasta 1080x1920.
- Backends de ejecucion: `portable` (PyTorch) y `kernels` (kernels optimizados de Hugging Face).
- Compatible con torch.compile y exportacion a TensorRT (fp16) segun las mediciones reportadas.
- Compatibilidad numerica verificada contra el codigo original: en CPU fp32, max |diff| <= 0.002 frente al original; en GPU fp16, mean |diff| <= 0.003 y p99 <= 0.008.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (modelo de vision).
- No expone clips multi-fotograma ni atencion temporal sobre mas de dos frames, ni checkpoints de point-tracking o chairs-things del upstream.

## Casos de uso

- Flujo optico para estabilizacion de video: estimar el movimiento entre fotogramas consecutivos y alimentar pipelines de warp para reducir vibraciones de camara; el modelo esta disenado especificamente para pares de fotogramas y entrega flujo denso en milisegundos.
- Analisis de movimiento en conduccion autonoma: estimar el flujo entre fotogramas de camara frontal para percepcion de escena y odometria visual; los resultados reportados en KITTI 2015 (EPE 1.714, Fl-all 6.69 %) muestran precision util en escenarios de conduccion, con la advertencia de que KITTI 2015 publico forma parte del entrenamiento.
- Extraccion de movimiento para tareas de video (segmentacion por movimiento, deteccion de objetos en movimiento, interpolacion): usar el flujo denso como feature de entrada junto a las imagenes originales.
- Interpolacion de fotogramas: el flujo entre pares de fotogramas sirve de base para warping bidireccional y sintesis de fotogramas intermedios en pipelines de post-produccion.
- Seguimiento de puntos y partículas: aunque el modelo no expone el checkpoint de point-tracking, el flujo denso permite derivar seguimiento por propagacion y validar en escenas de gran desplazamiento.
- Benchmarking y verificacion de modelos de flujo: util como referencia zero-shot en Sintel, KITTI y Spring, con la misma precision numerica del codigo original, para comparar implementaciones propias.
- Evaluacion en produccion con TensorRT: si se necesita baja latencia (677 ms en 1080x1920 en RTX 5060 Ti vs 1003 ms en portable), el modelo es exportable a TensorRT con una preparacion de ~214 s.

## Benchmarks y rendimiento

Precision reportada en dataset publico (frames _10 -> _11 a tamanio completo frente a ground truth de flow_occ; EPE = media del error de punto final medio por par, Fl-all = proporcion de pixeles validos con error > 3 px y > 5 % de la magnitud GT):

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels | Nota |
|---|---|---|---|---|---|---|---|
| megaflow | KITTI 2015 train, EPE / Fl-all % | 1.714 / 6.68 | 1.727 / 6.75 | 1.715 / 6.69 | 1.714 / 6.68 | 1.714 / 6.69 | El dataset publico forma parte del entrenamiento; no es zero-shot |

El paper reclama resultados state-of-the-art zero-shot en Sintel, KITTI y Spring, pero no se publican cifras de Sintel ni Spring en la informacion disponible.

Rendimiento y memoria (RTX 5060 Ti 16 GB, sm_120, entrada 1080x1920, flujo sintetico):

| Metrica | Original | Portable | Kernels |
|---|---|---|---|
| Tiempo de inferencia (ms) | 1588 | 1003 | 373 |
| Speed-up vs original | — | 1.58x | 4.3x |
| Speed-up vs portable | — | — | 2.7x |
| Memoria pico allocated / reserved (MiB) | 8230 / 8786 | 2664 / 2868 | 2603 / 2806 |
| Carga (s) | 9.56 | 1.98 (375x1242) | 2.03 (375x1242) |
| Primera llamada (s) | 6.77 | 0.53 (375x1242) | 0.17 (375x1242) |
| torch.compile (ms) | — | 917 (vs 1003 portable) | — |
| TensorRT fp16 (ms) | — | — | 373 (kernels) / 677 (TensorRT) |
| Preparacion compile / ONNX+engine (s) | — | — | — / 214 |

## Requisitos de hardware

- VRAM estimada en inferencia a 1080x1920: 2,6 GiB pico allocated / 2,8 GiB reserved en backends portable y kernels; 8,2 GiB / 8,8 GiB en el codigo original; 9,3 GiB en TensorRT (motor + torch).
- Probado en una NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120); el modelo cabe con holgura en GPUs consumer de 8-16 GB con los backends portable/kernels.
- GPUs recomendadas: RTX 4090, RTX 5090, RTX 5060 Ti 16 GB, A100 o H100 para escenarios de mayor resolucion o procesamiento en streaming.
- Opciones de despliegue: fastforks (backends portable y kernels), PyTorch, torch.compile, exportacion a TensorRT (ONNX + engine, fp16). No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI (modelo de vision, no LLM).
- Latencia y throughput: 373 ms por par a 1080x1920 en kernels (4,3x sobre original); 677 ms con TensorRT; 1003 ms en portable; ~2,5 pares/segundo por GPU en resolucion Full HD con kernels.
- Tiempo de arranque: ~2 s de carga en portable/kernels; primera llamada 0,17 s (kernels) a 0,53 s (portable) a 375x1242.
- Preparacion costosa para TensorRT: 214 s para construir ONNX + engine.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Resultados | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MegaFlow (este) | Vision transformer hibrido para flujo optico | no disponible | Imagenes H x W >= 64, probado hasta 1080x1920 | KITTI 2015 train: EPE 1.714 / Fl-all 6.69 % (portable/kernels); SOTA zero-shot en Sintel, KITTI, Spring (segun paper) | Apache-2.0 | Hugging Face (fastforks/megaflow como tarjeta; pesos en Kristen-Z/MegaFlow) |
| RAFT | Estimacion de flujo optico | no disponible | Pares de imagenes | No disponible en esta informacion | no disponible | Codigo en GitHub |
| VGGT (agregador base) | Vision transformer multi-vista | no disponible | Multiples imagenes | No disponible en esta informacion | no disponible | Investigacion |
| DINOv2 ViT-L/14 (backbone) | Vision transformer | no disponible | Imagenes | No aplica (extractor de caracteristicas) | no disponible | Hugging Face |

No se dispone de datos comparativos de benchmarks de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo pares de fotogramas: los clips multi-fotograma del upstream (atencion temporal sobre mas de dos frames) no estan expuestos, lo que impide aprovechar el modelo para video de mas de dos frames sin procesar par a par.
- Los checkpoints de point-tracking y chairs-things del upstream no estan disponibles.
- El resultado en KITTI 2015 train no es zero-shot: ese dataset forma parte del entrenamiento, por lo que la cifra de 1.714 EPE no debe interpretarse como generalizacion pura.
- Riesgo de artefactos en escenas con oclusiones complejas, movimientos no rigidos o texturas repetitivas: no se documentan metricas especificas de robustez en la informacion disponible.
- Licencia Apache-2.0 en pesos y codigo, pero la model card advierte que el codigo original registra strings de investigacion que deben revisarse antes de cualquier otro uso comercial.
- El repositorio fastforks/megaflow no aloja los pesos: depende de descargas externas (Kristen-Z/MegaFlow) y de la verificacion SHA-256 para integridad; si los enlaces externos cambian, el modelo podria dejar de estar disponible.
- En TensorRT el consumo de memoria sube a ~9,3 GiB, considerablemente superior a los backends portable/kernels (~2,6-2,8 GiB), lo que puede impedir su uso en GPUs de 8 GB.
- No dispone de capacidades linguisticas, tool calling ni agentes; cualquier pipeline que lo use debe tratar su salida (flujo por pixel) como dato numerico, no como texto.
- El codigo original tiene un commit fijado (`2328f8bb2690`); cambios posteriores del upstream no estan cubiertos por la verificacion de paridad.

## Enlaces

- [Hugging Face: fastforks/megaflow](https://huggingface.co/fastforks/megaflow)
- [Pesos del autor: Kristen-Z/MegaFlow](https://huggingface.co/Kristen-Z/MegaFlow)
- [Pesos directos: megaflow-flow.safetensors](https://huggingface.co/Kristen-Z/MegaFlow/resolve/b4c5c33800b8fa88e047d2eb70ae74b0feca606d/megaflow-flow.safetensors)
- [Repositorio fastforks](https://github.com/kleinicke/fastforks)
- [Kernels para el backend `kernels`](https://huggingface.co/fastforks/kernel-libs)
- [Codigo original: cvg/megaflow](https://github.com/cvg/megaflow)
- [Documentacion de benchmarks y protocolo](https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md)
- [card.toml con hashes SHA-256 completos](https://github.com/kleinicke/fastforks/blob/main/src/fastforks/flow/models/megaflow/card.toml)
- [Evidencia de licencia en el README del autor](https://huggingface.co/Kristen-Z/MegaFlow/blob/b4c5c33800b8fa88e047d2eb70ae74b0feca606d/README.md)
- Paper: Zhang, Wang, Pollefeys, Xu, ECCV 2026 (enlace no disponible en la informacion proporcionada)
