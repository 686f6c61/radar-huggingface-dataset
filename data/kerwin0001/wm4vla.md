# Kerwin0001/WM4VLA

## Resumen

WM4VLA (Real-Time VLAs with World Model Foresight) es un conjunto de checkpoints oficiales para investigacion en robotica que combina un modelo del mundo (world model) destilado con una politica VLA (Vision-Language-Action) basada en pi0.5. Lo desarrolla el autor Kerwin0001 en el repositorio ky-ji/WM4VLA, y esta orientado a tareas de manipulacion robotica del benchmark Meta-World MT50.

La propuesta tecnica consiste en usar un modelo del mundo de Cosmos-Predict2.5-2B destilado en un solo paso mediante DMD2 (31,3 ms en una RTX 4090) para proporcionar "foresight" (prevision de futuros estados visuales) a una politica pi0.5 congelada o adaptada. El repositorio incluye tambien una variante con DreamDojo-2B como teacher multi-horizonte. El objetivo es reducir la latencia de inferencia de politicas VLA sin perder precision en tareas de control.

El repositorio ocupa 38,4 GB e incluye tokenizador LightVAE, checkpoints del world model en formato PyTorch (.pt), pesos de politicas pi0.5 en .pt, embeddings T5-XXL precalculados y ficheros de normalizacion. La licencia es mixta, heredada de los componentes upstream (Cosmos, DreamDojo, pi0.5, DMD2, LightVAE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model Cosmos-Predict2.5-2B o DreamDojo-2B destilado con DMD2 (1 paso) + politica VLA pi0.5 |
| Parametros totales | World model: 2B; politica pi0.5: no disponible (checkpoint de 8,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en bf16, `model_ema_bf16.pt`) |
| Idiomas soportados | no disponible (condicionamiento por embeddings T5-XXL de tareas Meta-World) |
| Licencia | mixed-upstream-licenses (other) |
| Formato de pesos | PyTorch (.pt) y safetensors (LightVAE) |

## Arquitectura y entrenamiento

WM4VLA acopla dos componentes principales. Por un lado, un modelo del mundo de difusion (Cosmos-Predict2.5-2B o DreamDojo-2B) destilado a un solo paso de inferencia mediante DMD2, con soporte multi-horizonte (`h=1..6`). Este world model predice estados visuales futuros a partir de observaciones actuales y embeddings de tarea T5-XXL. Por otro lado, una politica VLA pi0.5 que consume esas predicciones como "foresight" para mejorar la seleccion de acciones.

El entrenamiento se organiza en dos configuraciones. En la suite Cosmos, el world model se destila a partir de un checkpoint Cosmos-Predict2.5-2B (3,8 GB) y la politica pi0.5 se entrena con SFT durante 30k actualizaciones (version base congelada `pi05_base_sft_30k`) o se adapta con el world model (`pi05_wm4vla_plus_cosmos_30k`). En la suite DreamDojo, se parte de un teacher DreamDojo-2B entrenado 20k actualizaciones, se destila a 1 paso (1k iteraciones) y se adapta la politica durante 15k pasos con batch global 64 (960k muestras equivalentes). El tokenizador LightVAE (16 MB, 10k pasos) es compartido entre todas las configuraciones. Los checkpoints estan verificados bit a bit con SHA-256 contra los logs de evaluacion del paper.

## Capacidades

- Prediccion de futuros visuales en tareas de manipulacion robotica (world model).
- Generacion de acciones motoras mediante politica VLA pi0.5 condicionada por observaciones e instrucciones de tarea.
- Soporte de inferencia en un solo paso del world model (destilacion DMD2), con latencia de 31,3 ms en RTX 4090.
- Condicionamiento por texto mediante embeddings T5-XXL precalculados para las 50 tareas de Meta-World MT50.
- Evaluacion en horizonte multi-paso (`d=1..4`) con metricas de exito por tarea.
- Compatibilidad con el framework de evaluacion RLinf y con LightX2V para el world model.
- No se documentan capacidades de vision general, dialogo, tool calling ni agentes conversacionales; el modelo esta especializado en robotica.

## Casos de uso

- Evaluacion reproducible de investigacion en robotica: el repositorio incluye checkpoints verificados con SHA-256 contra las tablas del paper, lo que permite reproducir los resultados de Meta-World MT50 sin reentrenar.
- Control de manipulacion en tiempo real: el world model destilado a 1 paso (31,3 ms) permite integrar prevision de futuros en bucles de control a frecuencia compatible con politicas VLA en GPUs consumer.
- Benchmarking de tecnicas de destilacion: la comparativa entre Cosmos-Predict2.5-2B y DreamDojo-2B como teachers permite estudiar el impacto del modelo del mundo en el rendimiento de la politica.
- Investigacion en world models para robotica: los checkpoints multi-horizonte (`h=1..6`) permiten analizar como la profundidad de prevision afecta al exito en tareas largas.
- Transferencia entre dominios de world model: la suite DreamDojo demuestra transferencia de un teacher multi-horizonte a una politica adaptada, util para estudiar generalizacion.
- Base para fine-tuning en tareas propias: los pesos pi0.5 con `norm_stats.json` incluido permiten reentrenar sobre nuevos datasets LeRobot sin reconstruir la normalizacion.
- Integracion en pipelines RLinf: los scripts de evaluacion permiten lanzar politicas en entornos Meta-World MT50 con configuracion de GPU separada para politica y world model.

## Benchmarks y rendimiento

Resultados publicados en la model card para Meta-World MT50 (media macro, % de exito) en horizontes `d=1..4`:

| Configuracion | d=1 | d=2 | d=3 | d=4 | Media |
|---|---:|---:|---:|---:|---:|
| WM4VLA (pi0.5 base congelada + Cosmos) | 58,93 | 56,61 | 55,27 | 52,82 | 55,91 |
| WM4VLA+ (pi0.5 adaptada + Cosmos) | 67,06 | 65,65 | 60,99 | 58,95 | 63,16 |
| WM4VLA (pi0.5 base congelada + DreamDojo) | 62,27 | 56,13 | 57,45 | 57,86 | 58,43 |
| WM4VLA+ (pi0.5 adaptada + DreamDojo) | 67,95 | 62,77 | 59,78 | 60,60 | 62,78 |

Latencia del world model Cosmos destilado: 31,3 ms en 1x RTX 4090.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los checkpoints en bf16 ocupan 3,8-4,0 GB (world model) y 8,0 GB (politica pi0.5), por lo que se requiere al menos ~16 GB de VRAM para cargar world model y politica simultaneamente en bf16.
- GPU recomendadas: RTX 4090 (latencia medida de 31,3 ms para el world model); GPUs de datacenter (A100, H100) no estan documentadas en la informacion disponible.
- Cabe en GPU consumer: si, al menos en RTX 4090 segun la medicion publicada.
- Opciones de despliegue: scripts propios del repositorio ky-ji/WM4VLA sobre LightX2V (world model) y RLinf (evaluacion de politicas). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31,3 ms por paso del world model en RTX 4090; throughput de la politica no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| WM4VLA | 2B (world model) + pi0.5 | World model destilado + VLA pi0.5 | mixed-upstream-licenses | Hugging Face (Kerwin0001/WM4VLA) |
| Cosmos-Predict2.5-2B | 2B | World model de difusion (base) | licencia upstream NVIDIA | no disponible en esta ficha |
| DreamDojo-2B | 2B | World model multi-horizonte | licencia upstream | no disponible en esta ficha |
| pi0.5 | no disponible | Politica VLA | licencia upstream | no disponible en esta ficha |

No se dispone de comparativas cuantitativas con otros modelos VLA publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia mixta (`mixed-upstream-licenses`): las condiciones de uso comercial dependen de las licencias de Cosmos, DreamDojo, pi0.5, DMD2 y LightVAE, y deben revisarse en el enlace de licencia del repositorio.
- Evaluacion limitada a Meta-World MT50: no hay datos de generalizacion a robots reales ni a otros benchmarks.
- El condicionamiento por texto usa embeddings T5-XXL precalculados para las 50 tareas de Meta-World; no se documenta soporte para instrucciones arbitrarias en lenguaje natural.
- El repositorio ocupa 38,4 GB (36 GB sin DreamDojo), lo que exige espacio en disco considerable.
- El modelo depende de repositorios externos (ky-ji/WM4VLA, LightX2V, RLinf) y de configuracion manual de rutas para checkpoints, embeddings y normalizacion.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingue; el ambito es exclusivamente robotico.
- Los checkpoints estan verificados con SHA-256; cualquier modificacion invalida la reproducibilidad de las tablas del paper.

## Enlaces

- Hugging Face: https://huggingface.co/Kerwin0001/WM4VLA
- Paper: https://huggingface.co/papers/2612.17132
- Project page: https://wm4vla.github.io/
- Repositorio de codigo: https://github.com/ky-ji/WM4VLA
- Licencia: https://github.com/ky-ji/WM4VLA/blob/main/LICENSE
- Instrucciones Meta-World: https://github.com/ky-ji/WM4VLA/blob/main/metaworld/README.md
