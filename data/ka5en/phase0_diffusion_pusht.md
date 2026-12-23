# Ka5en/phase0_diffusion_pusht

## Resumen

Ka5en/phase0_diffusion_pusht es una política de imitación basada en Diffusion Policy para la tarea robótica PushT (empujar un bloque en forma de T hasta una zona objetivo), entrenada con la librería LeRobot v0.7.1 de Hugging Face sobre el dataset lerobot/pusht (206 demostraciones, 25.650 fotogramas). El modelo combina un backbone visual ResNet-18 preentrenado en ImageNet con un UNet condicional 1D y modulación FiLM, y suma 262,7 millones de parámetros en total.

Su principal aportación no es arquitectónica sino metodológica: el autor documenta un estudio de ablación controlado que demuestra que reducir `n_action_steps` de 32 (valor por defecto en LeRobot v0.7.1) a 8 en tiempo de inferencia, sin reentrenar, casi duplica la tasa de éxito estricta en 50 episodios (de 28,0 % a 54,0 %, McNemar p = 0,011). Es relevante para quien entrene políticas de difusión con LeRobot en tareas de control a 10 Hz, porque documenta tanto el efecto del horizonte de ejecución en bucle abierto como cuellos de botella prácticos de entrenamiento (decodificación de vídeo en CPU).

El modelo se publica bajo licencia Apache 2.0 y está pensado exclusivamente como política de control robótico, no como modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy: UNet condicional 1D con FiLM (`down_dims=[512, 1024, 2048]`) + backbone visual ResNet-18 con SpatialSoftmax (32 keypoints) |
| Parametros totales | 262.718.644 (~263 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; observación de `n_obs_steps = 2`, `horizon = 64`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

La política es una Diffusion Policy condicional: un UNet 1D con modulación FiLM que predice el ruido épsilon de un proceso DDPM de 100 pasos (`squaredcos_cap_v2`). La observación consiste en una imagen RGB de 96×96 píxeles procesada por un ResNet-18 preentrenado en ImageNet (`ResNet18_Weights.IMAGENET1K_V1`) con SpatialSoftmax de 32 keypoints, más el estado 2D del agente, con `n_obs_steps = 2`. El horizonte de entrenamiento es `horizon = 64` y el autor recomienda sobrescribir `n_action_steps = 8` en inferencia.

El entrenamiento se realizó durante 15.000 pasos (~37,4 épocas) con `batch_size = 64`, optimizador AdamW con `lr = 1e-4`, warmup lineal de 500 pasos y Cosine Annealing, semilla 1000, sobre una RTX 4080 SUPER de 32 GB. El estudio de ablación compara tres configuraciones con las mismas semillas (1000–1049): el valor por defecto `n_action_steps=32` (28,0 % de éxito estricto), el mismo checkpoint con `n_action_steps=8` (54,0 %) y una variante desde cero con GroupNorm ResNet + recorte `[84,84]` + EMA (20,0 %). El autor documenta además que sustituir la decodificación de vídeo en CPU por `torchcodec` con `--num_workers=12` reduce `data_s` de 0,328 s a 0,002 s (~164× de aceleración de E/S) y el tiempo total de entrenamiento de ~110 min a 22,5 min.

## Capacidades

- Control robótico por imitación para la tarea PushT: genera secuencias de acciones 2D a partir de observaciones de imagen y estado del agente.
- Planificación por difusión: muestreo DDPM de 100 pasos para producir chunks de acciones.
- Replanificación en bucle cerrado al reducir `n_action_steps` a 8 (0,8 s a 10 Hz), lo que evita el sobreimpulso del bloque T.
- Percepción visual integrada mediante ResNet-18 con SpatialSoftmax (32 keypoints).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento: es una política de control, no un modelo generativo de texto.

## Casos de uso

- Evaluación de referencia en PushT: usar el checkpoint como línea base reproducible con `lerobot-eval --policy.path=Ka5en/phase0_diffusion_pusht --policy.n_action_steps=8 --env.type=pusht --eval.n_episodes=50 --seed=1000` para comparar nuevas políticas de imitación bajo las mismas semillas.
- Estudio de ablación de hiperparámetros de inferencia: sirve para demostrar empíricamente el efecto de `n_action_steps` en tareas de control a 10 Hz, con un caso documentado de +26 puntos de éxito sin reentrenar.
- Prototipado de políticas de difusión en robótica de manipulación: el modelo se puede cargar con `DiffusionPolicy.from_pretrained("Ka5en/phase0_diffusion_pusht")` en Python para integrarlo en pipelines de LeRobot.
- Docencia e investigación en imitación robótica: el repositorio incluye comparativas visuales por semilla (por ejemplo, la semilla 1003 con y sin replanificación) que ilustran el fallo por ejecución en bucle abierto.
- Optimización de pipelines de entrenamiento: las notas del autor sobre `torchcodec` y `--num_workers=12` son directamente aplicables a entrenamientos de LeRobot con datos de vídeo.
- Validación de infraestructura de simulación: al ser un modelo pequeño (263 M de parámetros, 1,1 GB) y con evaluación determinista por semillas, es adecuado para probar entornos de evaluación y reproducibilidad en CI.

## Benchmarks y rendimiento

| Configuracion | Exito estricto en 50 episodios (`pc_success`) | IC 95 % Wilson | Solapamiento maximo medio | Episodios >= 0,95 | Tiempo de entrenamiento (15k pasos) |
|---|---|---|---|---|---|
| `v1_default32` (por defecto en LeRobot 0.7.1, `n_action_steps=32`) | 28,0 % (14/50) | [17,5 %, 41,7 %] | 0,894 | 38/50 | ~110 min (`pyav`, 4 workers) |
| `v1_replan8` (mismos pesos, inferencia `n_action_steps=8`) | 54,0 % (27/50) | [40,4 %, 67,0 %] | 0,874 | 39/50 | 0 pasos extra |
| `v2_ema15k` (GroupNorm ResNet desde cero + recorte `[84,84]` + EMA) | 20,0 % (10/50) | [11,2 %, 33,0 %] | 0,811 | 17/50 | 22,5 min (`torchcodec`, 12 workers) |

Todas las configuraciones se entrenaron con 15.000 pasos, `batch_size = 64`, semilla 1000, AdamW `lr = 1e-4`, warmup de 500 pasos + Cosine Annealing y DDPM de 100 pasos, y se evaluaron con las mismas 50 semillas (1000–1049). La diferencia entre `v1_default32` y `v1_replan8` es significativa según la prueba de McNemar (p = 0,011): 18 episodios fallidos rescatados frente a 5 regresiones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 262,7 M de parámetros y pesos en safetensors (repo de 1,1 GB), la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor entrenó en una RTX 4080 SUPER de 32 GB; no se documentan requisitos mínimos de inferencia.
- Cabe en GPU de consumo: sí, por tamaño de modelo (263 M de parámetros); no se especifican modelos concretos mínimos.
- Opciones de despliegue: librería LeRobot (`lerobot.policies.diffusion.modeling_diffusion.DiffusionPolicy` y CLI `lerobot-eval`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de entrenamiento (~110 min con `pyav` y 4 workers; 22,5 min con `torchcodec` y 12 workers en RTX 4080 SUPER).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento PushT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ka5en/phase0_diffusion_pusht (`n_action_steps=8`) | ~263 M | `horizon=64`, `n_obs_steps=2` | 54,0 % éxito estricto (50 episodios) | Apache 2.0 | Hugging Face (53 descargas, 1 like) |
| Ka5en/phase0_diffusion_pusht (`n_action_steps=32`) | ~263 M | `horizon=64`, `n_obs_steps=2` | 28,0 % éxito estricto (50 episodios) | Apache 2.0 | Hugging Face |
| Variante `v2_ema15k` del mismo estudio | ~263 M (no confirmado) | `horizon=64` | 20,0 % éxito estricto (50 episodios) | Apache 2.0 | No publicada como checkpoint independiente en la información disponible |
| Otras políticas de LeRobot para PushT | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otras políticas PushT en la información proporcionada, por lo que la comparativa se limita a las configuraciones del propio estudio de ablación.

## Limitaciones y advertencias

- Ámbito muy restringido: el modelo solo está entrenado para la tarea PushT con el dataset lerobot/pusht; no generaliza a otras tareas ni entornos sin reentrenamiento.
- Riesgo de fallo por ejecución en bucle abierto: con el valor por defecto `n_action_steps=32` (3,2 s a 10 Hz) el bloque T puede desalinearse durante el posicionamiento fino; es imprescindible sobrescribir `n_action_steps=8` en inferencia.
- Sensibilidad al presupuesto de entrenamiento: desactivar los pesos preentrenados de ResNet-18 y añadir recorte aleatorio `[84,84]` con solo 15.000 pasos provoca infraajuste (pérdida 0,023 frente a 0,014; éxito 20,0 %).
- Evaluación limitada a 50 episodios y a un único entorno simulado; los intervalos de confianza de Wilson son amplios (por ejemplo, [40,4 %, 67,0 %] para la mejor configuración).
- Sin capacidades lingüísticas, de razonamiento ni multilingües; no debe usarse como modelo de texto.
- No se documentan sesgos, riesgos de alucinación ni restricciones adicionales de licencia más allá de Apache 2.0; el uso comercial está permitido por la licencia, pero la validez en robots reales no está verificada en la información disponible.
- El repositorio tiene un historial mínimo (53 descargas, 1 like) y no consta validación por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Ka5en/phase0_diffusion_pusht
- Dataset: https://huggingface.co/datasets/lerobot/pusht
- Repositorio LeRobot: https://github.com/huggingface/lerobot
