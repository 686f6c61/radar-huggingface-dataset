# HankYang428/UniMundi-H3

## Resumen

UniMundi-H3 es un LoRA (adaptador de bajo rango) sobre el modelo MiniMax-H3 Ref2VA, publicado por HankYang428. Su funcion es actuar como renderizador de mundo "de arcilla a video": recibe un video de geometria sin texturar (clay) renderizado desde la camara y el primer fotograma, y genera el video RGB correspondiente. El adaptador esta destilado para realizar 4 pasos de denoising por chunk, lo que reduce el coste de inferencia respecto al modelo base.

La relevancia de esta publicacion es doble: por un lado, demuestra una receta de adaptacion de un modelo de generacion de video de gran escala (el DiT Ref2VA de MiniMax-H3, acompanado de un VAE de video y del codificador de texto Qwen3-VL-32B) a un dominio especifico de world modeling; por otro, introduce un esquema de entrenamiento con atencion chunk-causal (diffusion forcing) y destilacion DMD que permite rollouts multi-chunk con reutilizacion de KV-cache.

El repositorio se limita a 1,2 GB, correspondientes al archivo `unimundi_h3_dmd4step_lora.safetensors` y a videos de demostracion. Los componentes base (DiT, VAE y text encoder) no se incluyen y deben descargarse de MiniMaxAI/MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MiniMax-H3 Ref2VA (DiT de generacion de video) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (17 fotogramas por chunk, con historial limpio y KV-cache) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license |
| Formato de pesos | safetensors (`unimundi_h3_dmd4step_lora.safetensors`, 1,2 GB) |

## Arquitectura y entrenamiento

UniMundi-H3 es un adaptador LoRA sobre el componente Ref2VA de MiniMax-H3, un DiT de generacion condicionada por imagen (y video) a video. La inferencia requiere tres piezas del modelo base que no estan incluidas en el repositorio: el DiT Ref2VA, el VAE de video y el codificador de texto Qwen3-VL-32B. El adaptador se entrena sobre el split de entrenamiento de UniMundi-Data, que cubre cuatro dominios.

El entrenamiento se estructura en tres etapas. La primera es un LoRA bidireccional de 2.000 pasos, inicializado a partir del LoRA de Streaming Code World Model (Luffuly/streaming-code-world-model). La segunda aplica diffusion forcing con atencion chunk-causal y niveles de ruido por chunk durante 8.203 pasos (2 epocas), con tasa de aprendizaje 2e-5 sobre 16 GPU. La tercera es una destilacion por emparejamiento de distribuciones (DMD) en modo self-forcing, con 4 pasos por chunk, reutilizacion de KV-cache, rollouts de entre 8 y 15 chunks y 100 iteraciones del generador.

El pipeline de inferencia usa 17 fotogramas por chunk, 4 pasos de denoising por chunk (regla x0, shift 5), KV-cache reutilizada entre chunks e historial limpio. El codigo de referencia emplea FlashAttention-3 sobre GPU Hopper.

## Capacidades

- Generacion de video RGB condicionada por un video clay (geometria sin textura) y el primer fotograma.
- Renderizacion de mundo (world modeling) multi-vista y multi-agente: el ejemplo de la model card muestra hasta 5 jugadores/agentes etiquetados por escena.
- Rollouts multi-chunk con reutilizacion de KV-cache, lo que permite videos de varios segundos (los showcases tienen entre 5 y 13 segundos).
- Generacion de dominios urbanos, interiores/plazas, entornos nevados, conduccion (CARLA Town02) y voxel (Minecraft).
- Inferencia destilada a 4 pasos por chunk, con latencia reducida respecto a un muestreo completo.
- Salida en MP4; genera automaticamente comparativas lado a lado frente al ground truth cuando se utiliza el script de evaluacion.
- No se documentan capacidades de texto, tool calling, agentes de texto ni multilingue.

## Casos de uso

- **Previsualizacion de render rapido en pipelines 3D**: dada una geometria de arcilla y el primer fotograma, generar un video RGB de previsualizacion sin pasar por el render final con materiales, para revisiones de arte o de animatica.
- **Investigacion en world models**: evaluar el modelo sobre vistas de UniMundi-Data o escenas propias de CARLA/Minecraft para medir coherencia temporal y fidelidad a la geometria, usando la salida lado a lado con el ground truth.
- **Data augmentation para conduccion autonoma simulada**: utilizar CARLA Town02 con 4 vehiculos para generar variantes de video texturizado a partir de trayectorias de geometria, utiles para entrenar detectores de percepcion.
- **Prototipado de escenas en motores voxel/estilo Minecraft**: convertir geometria de bloque en video texturizado para demos, contenido o validacion de gameplay antes de invertir en pipeline de render completo.
- **Generacion de contenido para escenas multijugador**: la model card muestra 5 vistas etiquetadas por jugador sobre una misma escena arcilla, util para sintetizar clips multi-camara consistentes desde una sola geometria.
- **Estudios de destilacion y diffusion forcing**: reutilizar el LoRA y los scripts de inferencia (`prepare_inputs.py`, `r008_preencode.py`, `train_h3s.py`) como base para reproducir la receta de 4 pasos con KV-cache en otros dominios.
- **Evaluacion comparativa de modelos de video**: emplear el formato de salida (`outputs/gen/<case>_<view>_stream_gen_vs_gt.mp4`) para comparaciones sistematicas con baseline y ground truth en benchmarks internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona unicamente videos cualitativos de demostracion sobre vistas held-out de UniMundi-Data (neon city, snow town, fantasy plaza, CARLA Town02 y Minecraft).

## Requisitos de hardware

- Inferencia probada en una unica GPU H200 con FlashAttention-3 (arquitectura Hopper); el repositorio indica explicitamente "one Hopper GPU with FlashAttention-3".
- GPU Hopper requeridas en la practica: H100 o H200. No hay evidencia de soporte en Ampere (A100) ni en GPUs de consumo (RTX 4090) dado que el pipeline depende de FlashAttention-3.
- No es viable en GPU de consumo por el tamano combinado de los componentes base: DiT Ref2VA, VAE de video y Qwen3-VL-32B como text encoder, ademas del LoRA de 1,2 GB.
- No se proporcionan cifras de VRAM exactas; los requisitos de memoria de los componentes base no estan documentados en el repositorio.
- Opciones de despliegue: scripts de `inference/` sobre el entorno de Streaming Code World Model (commit `11aadd7`) con musubi-tuner parcheado; existe empaquetado para ComfyUI en Comfy-Org/MiniMax-H3. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; el script de salida reporta per-chunk timing por ejecucion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniMundi-H3 | LoRA sobre MiniMax-H3 Ref2VA | no disponible (LoRA 1,2 GB + base) | 17 fotogramas/chunk, rollouts 8-15 chunks, showcases 5-13 s | minimax-h3-community-license | Hugging Face (HankYang428) |
| Base MiniMax-H3 Ref2VA | DiT image/video-to-video | no disponible en la informacion | no disponible | MiniMax H3 Community License | Hugging Face / Comfy-Org |
| Streaming Code World Model LoRA | LoRA sobre MiniMax-H3 | no disponible | no disponible | no disponible | Luffuly/streaming-code-world-model |

No se dispone de datos de otros world models comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador: no funciona sin los componentes base de MiniMax-H3 (DiT Ref2VA, VAE y Qwen3-VL-32B), que consumen mucho mas que el LoRA de 1,2 GB.
- El modelo requiere FlashAttention-3 y GPU Hopper, lo que limita la portabilidad a entornos de investigacion con H100/H200.
- Los outputs son generados por maquina y la MiniMax H3 Acceptable Use Policy exige declararlo explicitamente al compartirlos.
- Licencia "other" bajo MiniMax H3 Community License Agreement; hay que revisar el Acuerdo y la Acceptable Use Policy para uso comercial, redistribucion y derivados.
- La model card no informa de sesgos, tasas de alucinacion ni evaluacion cuantitativa; cualquier uso en produccion deberia medirse con evaluaciones propias.
- Dominios de entrenamiento acotados (cuatro dominios de UniMundi-Data: escenas urbanas/plazas, nieve, CARLA, Minecraft); la generalizacion fuera de estos estilos no esta documentada.
- El adaptador esta destilado a 4 pasos por chunk; la fidelidad respecto a un muestreo completo no esta cuantificada en el repositorio.
- Los repositorios dependientes referenciados (Streaming Code World Model, Code World Model, musubi-tuner) fijan commits concretos; cambios posteriores pueden romper la reproducibilidad.
- El paper UniMundi aun no estaba publicado en el momento de la model card (citacion BibTeX pendiente).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HankYang428/UniMundi-H3
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Empaquetado ComfyUI: https://huggingface.co/Comfy-Org/MiniMax-H3
- Dataset UniMundi-Data: https://huggingface.co/datasets/HankYang428/UniMundi-Data
- LoRA de inicializacion (Streaming Code World Model): https://huggingface.co/Luffuly/streaming-code-world-model
- Codigo Streaming Code World Model: https://github.com/TingtingLiao/streaming-code-world-model
- Video de demostracion (neon city): https://huggingface.co/HankYang428/UniMundi-H3/resolve/main/assets/neon_city.mp4
- Video de demostracion (snow town): https://huggingface.co/HankYang428/UniMundi-H3/resolve/main/assets/snow_town.mp4
- Video de demostracion (fantasy plaza): https://huggingface.co/HankYang428/UniMundi-H3/resolve/main/assets/fantasy_plaza.mp4
- Video de demostracion (CARLA Town02): https://huggingface.co/HankYang428/UniMundi-H3/resolve/main/assets/carla_town02.mp4
- Video de demostracion (Minecraft): https://huggingface.co/HankYang428/UniMundi-H3/resolve/main/assets/minecraft.mp4
