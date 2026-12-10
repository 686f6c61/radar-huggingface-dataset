# 24jihoward/plwm-real-wm-30k

## Resumen

PLWM (point-latent world model) es un modelo de mundo para robótica desarrollado por el usuario 24jihoward y publicado como release de investigación en estado "work in progress". Se trata de un transformer de difusión de vídeo Wan2.2-TI2V-5B extendido con un flujo latente de nube de puntos 3D y un decodificador de acciones en bucle que consume únicamente los latentes de puntos predichos. El modelo genera predicciones de vídeo multi-vista y latentes geométricos futuros condicionados por una instrucción en lenguaje natural y la observación actual del robot.

El checkpoint publicado corresponde al paso 30.000 de entrenamiento sobre datos reales de un robot bimanual (134 episodios, 3 tareas) y contiene 5.040 millones de parámetros en el experto de vídeo. La relevancia actual reside en que combina generación de vídeo con difusión, modelado de mundo y control robótico en un único transformer, lo que permite planificar acciones a partir de representaciones geométricas latentes en lugar de píxeles, con 9 ventanas latentes (t0 + 8 futuros) a 10 Hz.

El modelo no usa historial de puntos (`hist_steps 0`): su única entrada es la observación en el instante t. El decodificador de acciones fue entrenado a posteriori sobre el world model congelado, por lo que el tronco principal no recibe gradiente de las acciones. Es un artefacto de investigación, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StackedLatentWM: DiT de difusión de vídeo Wan2.2-TI2V-5B + flujo latente de nube de puntos 3D + decodificador de acciones en bucle |
| Parametros totales | 5,04 B (experto de vídeo); total del repositorio no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 9 fotogramas latentes (t0 + 8 futuros), 32 pasos futuros a 0,1 s; sin historial de puntos |
| Tipos de cuantizacion | no disponible (checkpoint en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (instrucciones vía embeddings umt5-xxl, presumiblemente multilingüe pero no confirmado) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoint único con `model`, `ema`, `step`, `stage`, `config`, `ae_ckpt`); autoencoder en `real_ae_wmstats.pt` |

## Arquitectura y entrenamiento

El modelo se construye como `StackedLatentWM` a partir de la configuración `wm_real_final_geo_4v192.yaml` (que extiende `wm_real_final` -> `wm_real_raw` -> `wm_real_ft`) con la sección de modelo `wm_shared_v6b`. El experto de vídeo es el DiT de Wan2.2-TI2V-5B, inicializado desde Wan2.2 y entrenado por completo. La entrada de vídeo son 4 vistas (superior, lateral, muñeca izquierda, muñeca derecha) de 256x192 cada una, embaldosadas en un único fotograma de 1024x192; el latente de Wan2.2 es de 64x12, lo que da 32x6 = 192 tokens DiT por fotograma latente. El latente de puntos es puramente geométrico: 192 slots (24 tokens de eslabones del robot + 168 parches de escena) x 96 canales por fotograma latente, procedentes de un autoencoder congelado SE(3) de 192 slots x 96 canales. Con `slot_layout: token`, cada slot de punto ocupa un token DiT y sus 96 canales se reparten en 24 canales x 2 x 2 celdas latentes (`model.v6.k_channels=24`). No hay canales semánticos.

El entrenamiento usó grabaciones reales de mesa bimanual: 134 episodios en 3 tareas (simplesweep 52, hangmug 51, greycloth 31), con nubes de puntos construidas con la calibración de cámara del propio dataset. El split es por episodio completo (validación = episodios 9/19/29/39/49; para greycloth, 9/19/29), lo que da 45.586 ventanas de entrenamiento. Las instrucciones pasan por embeddings umt5-xxl. La optimización empleó DeepSpeed ZeRO-2 sobre 8x B200, batch global 64 (8 por GPU x 8), AdamW fusionado con lr 1e-4, weight decay 0,01, betas 0,9/0,95, grad clip 1,0, warm-up 500 y schedule coseno sobre 30.000 pasos (ratio mínimo de lr 0,01), en bf16 con gradient checkpointing y EMA 0,999 (sombra bf16 guardada). La ejecución se detuvo primero a 10.000 pasos y se reanudó desde su estado completo hasta 30.000 sobre la misma curva de lr. El decodificador de acciones (`pts_actdec`) lee solo los latentes de puntos predichos y emite acciones bimanuales de 2 x 12 dimensiones (`rc12`) por paso a 10 Hz; su pérdida entrena únicamente al decodificador, sin gradiente hacia el tronco. En el entrenamiento original el decodificador en bucle nunca se actualizó (la actualización `pts_actdec_update` requiere `n_hist >= 1` y esta ejecución usó `hist_steps 0`), por lo que los 87 tensores `pts_actdec.*` del checkpoint corresponden a un entrenamiento post-hoc sobre el world model congelado.

## Capacidades

- Generación de vídeo multi-vista condicionada por instrucción: 4 vistas (superior, lateral, muñeca izquierda, muñeca derecha) a 256x192, embaldosadas en un fotograma de 1024x192.
- Predicción de latentes geométricos de nube de puntos: 192 slots (24 de robot + 168 de escena) x 96 canales por fotograma latente.
- Decodificación de acciones bimanuales: 2 x 12 dimensiones de efector final (`rc12`) por paso a 10 Hz, a partir solo de los latentes de puntos.
- Modelado de mundo con horizonte de 9 fotogramas latentes (t0 + 8 futuros) y 32 pasos futuros a 0,1 s.
- Condicionamiento por lenguaje natural mediante embeddings umt5-xxl.
- Entrada de observación actual: nube de puntos cruda en t + puntos FK del robot + 4 imágenes de cámara + instrucción.
- Sin historial de puntos (`hist_steps 0`); el slot de historial del decodificador se rellena con el latente t0, leyendo `[t0, t0, f1..f8]`.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general, audio: no disponible (la visión es específica de las 4 cámaras del robot).

## Casos de uso

- Planificación de manipulación bimanual en mesa: el modelo predice latentes geométricos futuros y acciones de efector final a 10 Hz, lo que permite generar trayectorias de agarre y colocación en tareas de mesa con dos brazos a partir de una instrucción y la observación actual.
- Aprendizaje por imitación aumentado: dado que genera futuros latentes de puntos y vídeo, puede usarse para aumentar datasets de demostraciones reales con rollouts sintéticos geométricamente coherentes antes de entrenar políticas downstream.
- Evaluación offline de políticas: el world model permite simular la evolución de la escena bajo acciones candidatas y comparar su plausibilidad sin ejecutar en el robot físico, reduciendo coste y riesgo.
- Investigación en world models geométricos: su diseño con latentes puramente geométricos (sin canales semánticos) y autoencoder SE(3) congelado sirve como banco de pruebas para estudiar representaciones latentes de puntos frente a representaciones de píxeles.
- Predicción de vídeo multi-cámara para teleoperación asistida: las 4 vistas generadas pueden alimentar interfaces de operador o módulos de percepción que necesiten anticipar la escena a 0,1 s por paso.
- Estudio de decodificadores de acción post-hoc: el checkpoint incluye scripts de entrenamiento y evaluación del decodificador (`actdec_posthoc/`), útil para investigar cómo extraer control de un world model congelado sin reentrenar el tronco.
- Reproducibilidad de recetas de entrenamiento a escala: `train.sh`, los configs Hydra y el código `plwm` + `fastwam` permiten reproducir el pipeline con DeepSpeed ZeRO-2 en 8x B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint `step_030000.pt` ocupa parte de los 60,8 GB del repositorio; el entrenamiento se realizó en 8x B200 con DeepSpeed ZeRO-2, batch global 64 y gradient checkpointing.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del experto de vídeo (5,04 B parámetros en bf16) se requiere al menos una GPU de 24-40 GB para el tronco, más el VAE de Wan2.2 y el codificador de texto umt5-xxl, aunque no se documentan cifras oficiales.
- GPU recomendadas: no disponible; el autor solo documenta el hardware de entrenamiento (8x B200).
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del checkpoint (decenas de GB) y la necesidad de cargar VAE y umt5-xxl sugieren que no es trivial en GPUs de 24 GB o menos.
- Opciones de despliegue: el repositorio incluye `load_test.py` (test de carga en CPU con modelo en meta-device y pesos mmap) y código de inferencia basado en PyTorch, Hydra, OmegaConf, einops, imageio, rich, safetensors y transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Para inferencia se requieren además los ficheros públicos `Wan-AI/Wan2.2-TI2V-5B`: el VAE `Wan2.2_VAE.pth` (ruta `PLWM_VAE_PATH`) y el codificador de texto `google/umt5-xxl`. Los pesos DiT provienen de `step_030000.pt`; se debe construir con `model.init=scratch` para no necesitar los shards DiT de Wan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLWM (este) | 5,04 B (vídeo) | 9 fotogramas latentes, 32 pasos a 0,1 s | Nube de puntos + 4 vistas + instrucción | no disponible | Hugging Face (24jihoward/plwm-real-wm-30k) |
| Wan2.2-TI2V-5B | 5 B | no disponible en la información | Texto/imagen | no disponible en la información | Público (Wan-AI) |
| Otros world models robóticos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada; la comparativa con alternativas de la misma categoría (world models para manipulación bimanual) no está disponible.

## Limitaciones y advertencias

- Release de investigación "work in progress": no es un modelo listo para producción.
- No incluye datos de entrenamiento, demos, vídeos ni logs; solo código, configs, checkpoint y autoencoder congelado.
- El decodificador de acciones fue entrenado post-hoc sobre el world model congelado; el tronco nunca recibió gradiente de acciones, lo que puede limitar la coherencia acción-mundo.
- Sin historial de puntos (`hist_steps 0`): el modelo no modela dinámica temporal de la nube de puntos más allá de los futuros predichos, y el slot de historial del decodificador se rellena artificialmente con el latente t0.
- Entrenado solo con 134 episodios de 3 tareas concretas (simplesweep, hangmug, greycloth): riesgo alto de sobreajuste al dominio y baja generalización a otras tareas, objetos o configuraciones de cámara.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no disponibles: el condicionamiento es vía umt5-xxl, pero no se documenta el comportamiento multilingüe.
- Riesgo de alucinación en la generación de vídeo y en los latentes de puntos predichos; no se han publicado métricas de fidelidad geométrica ni de éxito en tareas.
- Requiere los ficheros públicos de Wan2.2 (VAE y umt5-xxl) además del checkpoint, lo que añade dependencias externas y consumo de memoria.
- No se documentan cuantizaciones ni soporte para motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que complica el despliegue eficiente.
- Fecha de creación del repositorio (2026-11-22) y actualización (2026-11-23) según los metadatos de Hugging Face; verificar la vigencia del checkpoint antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/24jihoward/plwm-real-wm-30k
- Wan2.2-TI2V-5B (VAE y DiT base): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Codificador de texto umt5-xxl: https://huggingface.co/google/umt5-xxl
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
