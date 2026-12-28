# fastforks/mapanything

## Resumen

MapAnything es un modelo de reconstruccion 3D multi-vista desarrollado originalmente por Meta (Facebook Research) y empaquetado en este repositorio por el proyecto fastforks. Resuelve la reconstruccion metrica de una escena a partir de varias imagenes no posicionadas (sin poses de camara conocidas) en un unico forward pass, produciendo mapas de profundidad, puntos 3D del mundo, intrínsecos, matrices camara-mundo y un factor de escala metrica. El modelo base es `facebook/map-anything-apache`, la variante entrenada sobre el subconjunto de los 13 datasets del paper cuyas licencias permiten uso comercial.

Arquitectonicamente es un transformer de atencion alternante global / por vista: extrae caracteristicas DINOv2 ViT-g/14 por cada imagen, las procesa con 16 bloques de atencion alternante y decodifica con una cabeza DPT (direcciones de rayo, profundidad a lo largo del rayo, confianza y no-ambiguedad) mas cabezas de pose y escala. Es relevante porque, a diferencia de pipelines clasicos de fotogrametria como COLMAP, no necesita poses de camara previas y ofrece un coste de inferencia bajo (738 ms en portable y 424 ms con kernels para una entrada de 8x512x640 en una RTX 5060 Ti de 16 GB).

Este repositorio en concreto no aloja pesos: es unicamente una model card que apunta a los pesos del autor y verifica su SHA-256. La libreria de inferencia es `fastforks`, con backend `portable` sobre PyTorch/CUDA y backend `kernels` con kernels optimizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multi-vista con atencion alternante global / por vista (16 bloques), backbone DINOv2 ViT-g/14, cabeza DPT y cabezas de pose / escala |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (en la practica, numero de vistas procesadas conjuntamente; probado hasta 96 fotos de una misma escena) |
| Tipos de cuantizacion | no disponible (benchmarks en fp16 y fp32; exportacion a ONNX y TensorRT fp16) |
| Idiomas soportados | no aplica (modelo de vision; no se declaran idiomas) |
| Licencia | Apache-2.0 (codigo y pesos de la variante `map-anything-apache`); el checkpoint `facebook/map-anything` es CC-BY-NC y no esta empaquetado |
| Formato de pesos | safetensors (`model.safetensors`, descargado desde los repos del autor y verificado por SHA-256) |

## Arquitectura y entrenamiento

MapAnything (Keetha et al., 2025) sigue un esquema de transformer multi-vista para reconstruccion 3D: cada vista pasa por un backbone DINOv2 ViT-g/14 que extrae caracteristicas densas; a continuacion, 16 bloques de atencion alternan atencion global entre todas las vistas y atencion por vista, incorporando un token de escala metrica. La salida se decodifica mediante una cabeza DPT que predice direcciones de rayo, profundidad a lo largo del rayo, confianza y mapa de no-ambiguedad, junto con cabezas que estiman pose de camara y escala metrica. Los outputs declarados son `depth`, `confidence`, `mask`, `world_points`, `intrinsics`, `cam_to_world` y `metric_scale`.

La variante apache se entrena sobre el subconjunto de los 13 datasets del paper cuyas licencias permiten uso comercial (la lista exacta se detalla en el paper). Recibe exclusivamente imagenes: las entradas geometricas opcionales del codigo original no estan soportadas en este empaquetado. No se dispone de informacion publicada sobre numero total de tokens de entrenamiento, composicion exacta del dataset ni si se emplearon fases de RLHF o DPO. La inferencia admite imagenes de cualquier tamano H x W >= 1, que se redimensionan o rellenan internamente; se ha probado hasta 3000x4000 en fp16 con 7,1 GiB de memoria asignada pico.

## Capacidades

- Reconstruccion 3D multi-vista metrica a partir de imagenes sin poses ni calibracion previas.
- Prediccion de profundidad por vista y de confianza por pixel (incluye mapa de no-ambiguedad).
- Estimacion simultanea de intrínsecos, pose de camara (`cam_to_world`) y factor de escala metrica.
- Generacion de puntos 3D del mundo (`world_points`) de la escena.
- Procesa escenas con un numero variable de vistas: desde 8 hasta 96 fotografias de una misma escena en los benchmarks del empaquetador.
- Dos backends de ejecucion: `portable` (PyTorch/CUDA) y `kernels` (kernels optimizados, hasta 5,2x mas rapido que el codigo original).
- Exportacion a ONNX y TensorRT fp16 (hasta 421 ms para 8x512x640 con el modulo completo exportado).
- No soporta entradas geometricas opcionales (intrinsecos, profundidad o poses parciales) del codigo original.
- No es un modelo de texto, codigo ni lenguaje: no tiene capacidades de generacion de texto, tool calling ni modo de razonamiento.

## Casos de uso

- Fotogrametria sin poses de camara: a partir de 8 a 96 fotografias de una escena se obtiene profundidad, puntos 3D y poses en una sola pasada, sustituyendo el paso de estructura-por-movimiento de COLMAP cuando las poses no son fiables.
- Escaneo 3D de interiores: 96 fotos procesadas en 10,5 s con 8,5 GB pico permiten generar una nube de puntos metrica de una habitacion en un equipo de consumo, sin fase de calibracion.
- Escenarios con calibracion parcial: si las imagenes ya estan calibradas (caso de multi-view stereo), el modelo se usa para obtener profundidad densa por vista; si no lo estan, predice tambien la pose.
- Robotica y navegacion: `cam_to_world` mas `metric_scale` y `world_points` proporcionan una representacion 3D metrica del entorno a partir de varias camaras, adecuada para planificacion de trayectorias.
- Reconstruccion de objetos para AR/VR: combinado con un conversor a malla (el empaquetador cita TripoSR como referencia para reconstruccion desde una imagen), sirve de paso previo para texturizar y exportar mallas de producto.
- Procesado en servidor GPU de alta resolucion: con la exportacion TensorRT fp16, imagenes de 12 MP (3000x4000) se resuelven en 622 ms con 7,2 GiB asignados, viable para lotes de escaneo aereo o de inspeccion industrial.

## Benchmarks y rendimiento

Rendimiento en RTX 5060 Ti 16 GB (sm_120), entrada 8x512x640, segun el empaquetador fastforks:

| Metrica | Original fp32 | Original | Portable | Kernels |
|---|---|---|---|---|
| Tiempo (ms) | 3344 | 2203 | 738 | 424 |
| Memoria pico asignada (MiB) | 10609 | no disponible | 3488 | 3366 |
| Memoria pico reservada (MiB) | 11394 | no disponible | 3930 | 3888 |
| Aceleracion vs original | - | 1,0x | 3,0x | 5,2x |

Escalado por numero de fotos de una misma escena (`mapanything-apache`, portable):

| Fotos | Tiempo | Memoria pico |
|---|---|---|
| 8 | 0,4 s | 4,0 GB |
| 24 | 1,4 s | 4,8 GB |
| 48 | 3,7 s | 5,5 GB |
| 96 | 10,5 s | 8,5 GB |

Tiempo y memoria por resolucion (portable / kernels, ms / MiB asignados / MiB reservados):

| Resolucion | Portable | Kernels |
|---|---|---|
| 480x640 | 680,9 ms / 3914 / 5848 | 569,7 ms / 3914 / 5846 |
| 720x1280 | 493,1 ms / 3635 / 5196 | 415,3 ms / 3635 / 5196 |
| 1080x1920 | 498,1 ms / 3846 / 5442 | 419,9 ms / 3846 / 5442 |
| 12 MP 3000x4000 | 734,6 ms / 7240 / 9442 | 622,3 ms / 7240 / 9440 |

Arranque y primera llamada: carga de pesos 8,95 s (original), 0,90 s (portable) y 1,27 s (kernels); primera llamada 2,85 s (original), 1,07 s (portable) y 0,59 s (kernels) con entrada 336x518. `torch.compile` reduce a 596 ms y TensorRT fp16 a 367 ms para 336x518, con coste de preparacion de 46,2 s (compile en frio) y 137 s (build de ONNX + engine).

No se han publicado resultados numericos de exactitud de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la model card menciona una evaluacion de profundidad en DTU con recortes 640x512 y 7 vistas, pero la tabla aparece truncada.

## Requisitos de hardware

- VRAM estimada: 3,4-3,9 GiB (asignada/reservada) para 8x512x640 en portable y kernels; 3,5-4,0 GB para 8 fotos; hasta 8,5 GB para 96 fotos; 7,1 GiB pico asignado con 12 MP en fp16.
- GPU recomendada segun los datos disponibles: RTX 5060 Ti 16 GB (sm_120) es la unica verificada en los benchmarks; se requiere CUDA.
- Cabe en GPU de consumo: si, con al menos 10-16 GB de VRAM para entradas grandes (12 MP) o 96 vistas; con 336x518 el consumo baja a 3,2-3,6 GiB.
- Opciones de despliegue: libreria `fastforks` con backends `portable` (PyTorch/CUDA) y `kernels`; exportacion a ONNX y a TensorRT fp16. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput: 424 ms por inferencia de 8x512x640 con kernels; 0,4 s para 8 fotos y 10,5 s para 96 fotos; la exportacion TensorRT fp16 baja a 367-421 ms segun resolucion.
- La version original en fp32 necesita 10,6-11,4 GiB, por lo que excede una GPU de 12 GB comodamente.

## Comparativa con modelos similares

| Modelo | Tipo de entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|
| MapAnything (fastforks, `map-anything-apache`) | Multi-vista sin poses | Profundidad, puntos 3D, intrínsecos, pose, escala | Apache-2.0 | Pesos en HF (facebook/map-anything-apache); empaquetado en fastforks |
| `facebook/map-anything` | Multi-vista sin poses | Las mismas (original) | CC-BY-NC | Repositorio del autor; no empaquetado en fastforks |
| TripoSR | Una sola imagen | Malla 3D | no disponible | Citado por el empaquetador como referencia para reconstruccion monocular |
| COLMAP / MVS clasico | Multi-vista (requiere calibracion o la estima por SfM) | Poses, nube de puntos, profundidad | no disponible | Open source |

No se dispone de datos de rendimiento ni de parametros de los modelos comparados en la informacion proporcionada, por lo que la comparativa es cualitativa.

## Limitaciones y advertencias

- Entradas de imagen exclusivamente: las entradas geometricas opcionales (intrinsecos, profundidad, poses) del codigo original no estan soportadas en este empaquetado.
- Licencia de entrenamiento ambigua: los pesos son Apache-2.0, pero el repositorio no lista los datasets concretos con los que se entreno (el paper nombra el subconjunto comercialmente usable); conviene revisar los terminos de los datos antes de un uso comercial.
- El checkpoint `facebook/map-anything` es CC-BY-NC y no esta empaquetado; no debe usarse en produccion comercial.
- Sin datos publicados de exactitud de reconstruccion en la model card (la tabla DTU esta truncada); no se pueden confirmar cotas de error metrico.
- Riesgo de alucinacion geometrica: en vistas con baja co-observacion o texturas repetitivas la reconstruccion y las poses pueden ser inconsistentes; el modelo emite `confidence` y `mask` para detectarlo, pero no se proporciona umbral calibrado.
- El factor de escala metrica puede ser impreciso en escenas sin referencias de escala.
- Dependencia de CUDA: no se documentan rutas de CPU; el backend `kernels` requiere hardware sm_120 o compatible.
- Requisitos de memoria crecientes con el numero de vistas: 96 fotos exigen 8,5 GB pico, cerca del limite de GPUs de 12 GB si se combinan con otras reservas de memoria.
- No es un modelo de lenguaje: no aplica soporte multilingue, de texto ni de agentes.
- Uso en produccion: pendiente de validacion en datos propios; el empaquetado se marca como tier `stable`, pero con solo 28 descargas y sin reportes de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/mapanything
- Pesos del autor: https://huggingface.co/facebook/map-anything-apache
- README del autor (evidencia de licencia): https://huggingface.co/facebook/map-anything-apache/blob/00f9c245bbcb60522d1ed7f9e9d88462c6e3f38a/README.md
- Modelo original CC-BY-NC: https://huggingface.co/facebook/map-anything
- Codigo original (commit `3d10cf7`): https://github.com/facebookresearch/map-anything
- Licencia original: https://github.com/facebookresearch/map-anything/blob/3d10cf7/LICENSE
- Codigo fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Ficha de variantes y hashes (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/multiview/models/mapanything/card.toml
- Protocolo y caveats de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
