# kitkitlton/gr00t-n1.7-g1-sonic-blue-cube-v1

## Resumen

gr00t-n1.7-g1-sonic-blue-cube-v1 es un ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario kitkitlton en Hugging Face. Se trata de un modelo de visión-lenguaje-acción (VLA) especializado en una única tarea de manipulación sobre el embodiment Unitree G1 Sonic: recoger un cubo azul de una mesa y depositarlo en una bandeja negra. El modelo conserva la arquitectura y el tamaño del modelo base (3.144.016.000 parámetros) y se distribuye en formato safetensors con un tamaño de repositorio de 12,6 GB.

El interés de esta ficha es doble. Por un lado, documenta un caso concreto de reutilización de un modelo fundacional de robótica mediante ajuste fino supervisado sobre un embodiment específico, una práctica cada vez más habitual en investigación en manipulación. Por otro, permite evaluar con rigor qué significa un ajuste de este tipo: el propio autor advierte que las métricas publicadas son de evaluación en lazo abierto (open-loop) sobre episodios grabados, no tasas de éxito en robot real, y que el modelo aún no se ha validado físicamente.

La relevancia actual del modelo es limitada como producto: cuenta con cero descargas y cero likes, no se han publicado idiomas soportados y su licencia es la NVIDIA Open Model License, heredada del modelo base. Debe entenderse, por tanto, como un artefacto de investigación reproducible más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GR00T-N1.7-3B, familia VLA de NVIDIA) |
| Parámetros totales | 3.144.016.000 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 12,6 GB |
| Pipeline | robotics |
| Embodiment | UNITREE_G1_SONIC |
| Checkpoint | step 9000 de un schedule de 15000 pasos |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint nvidia/GR00T-N1.7-3B, un modelo de visión-lenguaje-acción de 3.144 millones de parámetros. La información disponible no detalla la arquitectura interna del modelo base (composición de visión, lenguaje y cabeza de acciones), por lo que este apartado debe considerarse incompleto: no se especifican el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo etapas de RLHF o DPO.

El ajuste fino se realizó sobre el embodiment etiquetado como UNITREE_G1_SONIC, con un prompt de tarea fijo ("Pick up the blue cube from table and place it in the black tray"), batch de 32 por dispositivo y un schedule de 15000 pasos del que se publica el paso 9000. La pérdida media de entrenamiento en los últimos pasos registrados es de 0,0539. El autor incluye la configuración completa en `experiment_cfg/` y la curva de pérdida en `trainer_state.json`. No se documentan innovaciones técnicas propias del ajuste (decodificación especulativa, atención lineal, etc.) más allá de la herencia del modelo base.

## Capacidades

- Generación de acciones de manipulación robótica condicionadas por un prompt de lenguaje y por observaciones visuales, dentro del paradigma VLA del modelo base.
- Ejecución de una tarea concreta de pick-and-place sobre el embodiment Unitree G1 Sonic: agarre de un cubo azul y liberación en una bandeja negra.
- Predicción de juntas de la mano derecha (right_hand_joints) y de estado de apertura/cierre de la mano, según las claves de acción evaluadas.
- Producción de motion tokens, evaluados con R² de 0,834 en held-out.
- Sincronización temporal de agarre y liberación: el modelo acierta el instante de agarre en 4 de 8 episodios held-out dentro de ±0,5 s, y la liberación en 6 de 8.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento (thinking) en la información disponible.

## Casos de uso

- Reproducción de experimentos de ajuste fino VLA: el repositorio incluye configuración de entrenamiento, estado del trainer y scripts de evaluación, lo que permite reproducir el ajuste sobre el modelo base GR00T-N1.7-3B con el mismo embodiment y comparar curvas de pérdida.
- Evaluación en lazo abierto de políticas de manipulación: el autor proporciona un protocolo de replay de episodios grabados que compara acciones predichas con acciones registradas mediante nMSE, útil para iterar sobre datos y prompts antes de tocar hardware.
- Servido como servidor de inferencia para un runner de robot: el comando `run_gr00t_server.py` con `--embodiment-tag UNITREE_G1_SONIC` y `--action-publish-rate 30` permite conectarlo a un runner compatible con Isaac-GR00T a 30 fps, la frecuencia del dataset.
- Estudio de transferencia entre embodiments: al estar etiquetado con un embodiment concreto, sirve como caso de comparación frente a otros ajustes del mismo modelo base sobre robots distintos.
- Docencia y divulgación en robótica: el modelo y su informe de evaluación (`eval/summary.md`) constituyen un ejemplo compacto de cómo se mide una política de manipulación en lazo abierto y de por qué esas métricas no equivalen a éxito real.
- Base para ajustes posteriores: al ser un fine-tuning sobre un modelo de 3B parámetros, puede reutilizarse como punto de partida para variantes de la misma tarea (otros objetos, otras bandejas) sin partir del modelo fundacional.

## Benchmarks y rendimiento

El autor publica únicamente evaluación en lazo abierto (replay de episodios grabados, nMSE normalizado donde 0 es perfecto y 1 es predecir la media del dataset). No es una tasa de éxito en robot.

| Métrica | Held-out (8 episodios) | Entrenamiento (3 episodios) |
|---|---:|---:|
| Score medio nMSE (sobre claves de acción) | 0,221 | 0,111 |
| motion_token nMSE | 0,166 | 0,081 |
| right_hand_joints nMSE | 0,275 | 0,142 |
| Estado abierto/cerrado de la mano coincide con la grabación | 94,5% | 97,0% |
| Agarre dentro de ±0,5 s | 4/8 | 3/3 |
| Liberación dentro de ±0,5 s | 6/8 | 1/3 |
| R² de motion-token | 0,834 | 0,919 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 3.144 millones de parámetros en safetensors (12,6 GB de repositorio), la inferencia en precisión completa requiere del orden de 12-13 GB solo para pesos, más memoria para activaciones y observaciones visuales; en cuantización de 8 bits o 4 bits bajaría sustancialmente, aunque no se documentan cuantizaciones publicadas.
- GPU recomendadas: no disponible en la información. El comando de ejemplo usa `--device cuda:0` sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? No confirmado. Por tamaño de pesos, una GPU con 24 GB (RTX 4090) podría alojar los pesos en precisión completa, pero la memoria para activaciones y el pipeline de visión no están documentados.
- Opciones de despliegue: servidor de inferencia de Isaac-GR00T (`gr00t/eval/run_gr00t_server.py`) con `--action-publish-rate 30`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se indica que el dataset y el runner operan a 30 fps.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de otros ajustes del mismo modelo base ni de modelos VLA comparables, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gr00t-n1.7-g1-sonic-blue-cube-v1 | 3.144.016.000 | no disponible | NVIDIA Open Model License | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3.144.016.000 (heredado) | no disponible | NVIDIA Open Model License | Hugging Face (referenciado) |
| Alternativas VLA | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas publicadas son de lazo abierto sobre episodios grabados y no equivalen a tasa de éxito en robot real. El propio autor indica que el modelo no se ha validado sobre el robot.
- El modelo está especializado en una única tarea y un único embodiment (UNITREE_G1_SONIC); no se espera generalización a otros objetos, escenas o robots sin reajuste.
- El checkpoint publicado corresponde al paso 9000 de 15000, por lo que el entrenamiento no está completado según el schedule del autor.
- El rendimiento en held-out es peor que en entrenamiento en todas las métricas (nMSE 0,221 frente a 0,111), lo que sugiere cierto sobreajuste a los episodios de entrenamiento.
- La liberación dentro de ±0,5 s es notablemente peor en entrenamiento (1/3) que en held-out (6/8), una inconsistencia que conviene tratar con cautela.
- No se documentan sesgos conocidos, riesgo de alucinación, limitaciones de contexto o de idioma, ni resultados de benchmarks estándar.
- La licencia NVIDIA Open Model License impone condiciones específicas para uso comercial; debe revisarse el enlace oficial antes de cualquier despliegue productivo.
- El modelo requiere la misma revisión (commit) de Isaac-GR00T que se usó en entrenamiento, lo que añade una dependencia de reproducibilidad.
- El repositorio tiene cero descargas y cero likes, sin validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kitkitlton/gr00t-n1.7-g1-sonic-blue-cube-v1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
