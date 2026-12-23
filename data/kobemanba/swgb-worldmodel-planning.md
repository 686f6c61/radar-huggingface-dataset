# kobemanba/SWGB-WorldModel-Planning

## Resumen

SWGB (de *Bridging the Encoder–Predictor Gap for Training-Free World Model Planning*) es un paquete de investigación en código abierto publicado por el usuario kobemanba que agrupa checkpoints preentrenados de LeWorldModel (LeWM), parámetros de planificación calibrados sin entrenamiento (SWGB y SFA) y el código experimental completo para planificación basada en modelos en entornos robóticos. El núcleo técnico es un mecanismo de planificación *training-free*: en lugar de reentrenar el world model o ajustar el coste de planificación con gradientes, SWGB calibra de forma offline la relación entre el espacio latente del predictor y el del codificador, y aplica proyección sobre una hiperesfera y estimación de pendiente/intercepto (FWL) para corregir la brecha encoder–predictor durante la búsqueda con CEM/MPPI.

El paquete no es un modelo de lenguaje, sino un artefacto de investigación para *model-based reinforcement learning* y robótica: contiene cuatro checkpoints de LeWM (ViT-Tiny + Transformer JEPA) para los entornos PushT, TwoRoom, DMC-Reacher y 3D Cube, siete paquetes de parámetros calibrados (SWGB-Keep, SWGB-Drop, SWGB-CF, SFA y ActionScaler), 1.500 episodios de evaluación en cinco semillas con particiones estrictamente disjuntas y los scripts de reproducción de tablas y figuras del artículo.

Es relevante ahora porque demuestra que es posible mejorar la planificación con world models sin coste de entrenamiento adicional y con resultados verificables (por ejemplo, +12,0 puntos porcentuales en DMC-Reacher H=5 y 100,0% en TwoRoom H=5 con SFA+SWGB-Keep), además de liberar el código y los datos necesarios para reproducir el análisis estadístico (McNemar exacto y corrección de Holm). El repositorio ocupa 0,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model JEPA: codificador ViT-Tiny + predictor Transformer (LeWorldModel, LeWM) con planificador CEM/MPPI externo |
| Parametros totales | No disponible (los checkpoints son ViT-Tiny + Transformer; no se publica el recuento exacto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (se evalúan horizontes de planificación H=5 y H=8 pasos) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `weights.pt` sin cuantización declarada) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; interfaz y documentación en inglés y chino) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt` + `config.json`); parámetros calibrados en `.pt` y resúmenes `.json`; paquetes de evaluación en `.npz` |

## Arquitectura y entrenamiento

El sistema se compone de dos capas. Por un lado, los world models LeWM preentrenados, con arquitectura JEPA (Joint Embedding Predictive Architecture): un codificador visual ViT-Tiny que proyecta observaciones a un espacio latente y un predictor Transformer que modela la dinámica latente condicionada por acciones. Los checkpoints incluidos corresponden a cuatro entornos (`lewm-pusht`, `lewm-tworooms`, `lewm-reacher`, `lewm-cube`) y provienen del autor `quentinll`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF/DPO (no aplica a un world model).

Por otro lado, SWGB es un método de planificación *training-free* que actúa en tiempo de inferencia: estima offline, sobre trayectorias disjuntas, la pendiente e intercepto de la relación entre el estado latente codificado y el predicho (regresión FWL), aplica proyección sobre una hiperesfera y variantes de corrección (SWGB-Keep con γ=1, SWGB-Drop con γ=0, SWGB-CF con contrafactuales) y combina opcionalmente con SFA (Slow Feature Analysis) para obtener un subespacio de rasgos lentos. Sobre esa función de coste corregida se ejecuta búsqueda con CEM o MPPI (presupuesto 160×16 en los experimentos principales). El repositorio incluye además auditorías de subespacio Jacobiano (768 grupos) y 36.864 comparaciones de ordenación causal en simuladores clonados, así como el código de reconciliación entre ventanas activas de 200 y 65 pasos y backends de renderizado (EGL/OSMesa).

## Capacidades

- Planificación basada en modelos (MPC) con CEM y MPPI sobre representaciones latentes, sin reentrenamiento del world model.
- Corrección de la brecha encoder–predictor mediante calibración offline (SWGB-Keep, SWGB-Drop, SWGB-CF) y proyección sobre hiperesfera.
- Combinación con SFA para obtener subespacios de rasgos lentos y mejorar la señal de coste en tareas de navegación.
- Evaluación reproducible con particiones de episodios estrictamente disjuntas en cinco semillas y horizontes H=5 y H=8.
- Auditoría de alcanzabilidad en subespacios Jacobianos y ordenación causal en simuladores clonados.
- Soporte de cuatro entornos de control robótico: PushT, TwoRoom, DMC-Reacher y 3D Cube.
- No es un modelo de lenguaje: no ofrece generación de texto, tool calling, agentes conversacionales, visión general ni capacidades multilingües.

## Casos de uso

- Planificación de manipulación en PushT: usar los checkpoints `lewm-pusht` y los paquetes `swgb_pusht_H5.pt` / `swgb_pusht_H8.pt` para planificar secuencias de acciones que lleven el bloque a la pose objetivo con CEM (160×16), obteniendo hasta 86,0% de éxito a H=5 y 44,0% a H=8.
- Navegación en TwoRoom: emplear `sfa_plus_swgb_keep` con `swgb_tworoom_H5.pt` para tareas de navegación entre habitaciones, donde la combinación SFA+SWGB-Keep alcanza 100,0% de éxito a H=5.
- Control de brazo robótico en DMC-Reacher: usar `swgb_reacher_p200_H5.pt` para tareas de alcance con horizonte corto, donde SWGB-Keep mejora 12,0 puntos porcentuales sobre GoalMSE (49,2% frente a 25,6%).
- Manipulación 3D en Cube: aplicar `swgb_cube_active65_H5.pt` o `swgb_cube_p200_H5.pt` en ventanas activas de 65 pasos para tareas de reorientación de cubo, con 20,8% de éxito.
- Investigación en model-based RL: reutilizar los paquetes de evaluación (`eval_packs/`) y los manifiestos SHA-256 para comparar nuevos planificadores o funciones de coste bajo condiciones de cero solapamiento de episodios.
- Reproducción de resultados y auditoría estadística: ejecutar `compute_v2_master_statistics.py` para recalcular medias de cinco semillas, pruebas de McNemar exactas y corrección de Holm sobre los 1.500 episodios agregados.
- Integración en pipelines de robótica simulada: cargar el planificador en tres líneas con `load_swgb_planner(setting=..., variant=...)` y sustituir el coste por defecto en un bucle MPC existente.
- Análisis de causalidad en simuladores clonados: usar `run_v2_causal_ranking_and_jacobian.py` para auditar qué dimensiones latentes son realmente alcanzables y ordenar intervenciones.

## Benchmarks y rendimiento

Resultados de éxito (%) con CEM 160×16, media ± desviación estándar sobre cinco semillas y 0% de solapamiento de episodios:

| Benchmark | GoalMSE (α=1.0) | SWGB-Term (α=1.0) | Uncal. Any (α=0.5) | SWGB-Drop (γ=0) | SWGB-Keep (γ=1) | SFA (α=0.5) | SFA + SWGB-Keep |
|---|---:|---:|---:|---:|---:|---:|---:|
| PushT (H=5) | 82,8 ± 6,3 | 80,0 ± 7,1 | 84,0 ± 4,5 | 84,8 ± 7,8 | 86,0 ± 5,8 (87,2 CF) | 80,8 ± 7,6 | 82,4 ± 5,4 (84,4 Term) |
| TwoRoom (H=5) | 80,0 ± 4,2 | 80,8 ± 2,3 | 82,0 ± 2,5 | 84,0 ± 2,5 | 84,4 ± 3,3 | 98,0 ± 0,0 | 100,0 ± 0,0 |
| DMC-Reacher (H=5) | 25,6 ± 3,6 | 36,0 ± 6,2 | 37,2 ± 3,4 | 47,2 ± 3,0 | 49,2 ± 5,8 (+12,0 pp) | 6,0 ± 1,4 | 43,2 ± 2,7 (+37,2 pp) |
| 3D Cube (H=5, active 65) | 20,0 ± 4,2 | 19,2 ± 4,6 | 20,8 ± 4,2 | 19,6 ± 2,6 | 20,8 ± 5,8 | 16,4 ± 3,6 | 20,8 ± 4,2 (+4,4 pp) |
| PushT (H=8) | 20,4 ± 3,9 | 26,0 ± 7,1 | 36,0 ± 5,1 | 42,0 ± 11,3 | 44,0 ± 13,0 (+8,0 pp) | — | — |
| TwoRoom (H=8) | 55,6 ± 3,3 | 54,0 ± 3,2 | 72,0 ± 4,2 | 70,0 ± 5,7 | 70,4 ± 3,9 (70,8 CF) | — | — |
| Agregado (1.500 eps) | 47,40 (711) | 49,33 (740) | 55,33 (830) | 57,93 (869) | 59,13 (887, p=7,0×10⁻⁵) | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,3 GB, por lo que los checkpoints ViT-Tiny + Transformer y los paquetes calibrados caben con holgura en GPUs de consumo (8-16 GB) para inferencia del world model y búsqueda CEM.
- GPU recomendadas: el notebook incluido está pensado para Google Colab con A100; en la práctica, cualquier GPU NVIDIA con soporte EGL (por ejemplo RTX 3090/4090 o A100/H100) puede ejecutar la planificación. Para servidores sin cabeza se documenta `MUJOCO_GL=egl` (GPU) y `MUJOCO_GL=osmesa` (CPU).
- Cabe en GPU de consumo: sí, dado el tamaño del repositorio (0,3 GB) y la naturaleza ViT-Tiny del codificador; no se publican requisitos mínimos exactos.
- Opciones de despliegue: PyTorch nativo con los paquetes incluidos `stable-worldmodel` y `le-wm` (instalados con `pip install -e third_party/stable-worldmodel`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un world model).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SWGB-WorldModel-Planning (este) | World model JEPA + planificador CEM/MPPI training-free | No disponible (ViT-Tiny + Transformer) | H=5 y H=8 pasos | 59,13% agregado en 1.500 episodios | MIT | Hugging Face, repo de 0,3 GB |
| LeWorldModel (LeWM, `quentinll`) | World model JEPA base | No disponible | Igual (H=5/H=8) | Base sobre la que se aplica SWGB; sin corrección, 47,40% con GoalMSE | No disponible | Checkpoints incluidos en el repo |
| Planificación con coste MSE sobre latentes (GoalMSE) | Baseline de coste | No aplica | H=5/H=8 | 47,40% agregado | No disponible | Implementado en `code_v2/` |

No se dispone de datos de otros world models comparables (por ejemplo, DINO-WM o similares) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un asistente general: no genera texto, no soporta tool calling ni capacidades multilingües.
- Los resultados están acotados a cuatro entornos simulados (PushT, TwoRoom, DMC-Reacher, 3D Cube) y a horizontes cortos (H=5 y H=8); la generalización a entornos reales o a horizontes mayores no está demostrada en la información disponible.
- En 3D Cube el éxito es bajo (20,8%) y las diferencias entre variantes son pequeñas, con desviaciones estándar de hasta 5,8 puntos.
- En PushT H=8 la varianza es alta (44,0 ± 13,0), lo que indica sensibilidad al muestreo de CEM.
- Los paquetes calibrados están ajustados offline para cada entorno y horizonte concreto; usarlos fuera de esa configuración invalida la calibración.
- El repositorio no publica recuento de parámetros, requisitos de VRAM ni latencias; cualquier estimación de despliegue debe medirse localmente.
- La documentación mezcla inglés y chino, y el README está parcialmente truncado en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrecen garantías ni soporte; los checkpoints LeWM provienen de un tercero (`quentinll`) y su licencia específica no se detalla en la información disponible.
- Riesgo de sobreajuste a los benchmarks publicados: las cifras de éxito provienen de evaluaciones con semillas y episodios fijos incluidos en el propio repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/kobemanba/SWGB-WorldModel-Planning
- Checkpoints LeWM referenciados en el repo: `models--quentinll--lewm-pusht`, `models--quentinll--lewm-tworooms`, `models--quentinll--lewm-reacher`, `models--quentinll--lewm-cube` (incluidos en `checkpoints/`)
- Paquetes de terceros incluidos: `third_party/stable-worldmodel`, `third_party/le-wm`
- Paper y material de reproducción: carpeta `paper/` del repositorio (PDF de preimpresión y LaTeX); no se proporciona URL externa en la información disponible.
