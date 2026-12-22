# g121370451/mario-ppo-1-1-to-2-4

## Resumen

Mario-PPO-1-1-to-2-4-v1.1 es una política de aprendizaje por refuerzo (PPO) entrenada para completar los mundos 1-1 a 2-4 de Super Mario Bros. (NES) en una sola vida y sin usar zonas de warp. Lo desarrolla el usuario g121370451 y se publica bajo licencia MIT. No es un modelo de lenguaje: es un agente de control que recibe píxeles en escala de grises (4 × 104 × 128, apilado de 4 fotogramas) y emite 8 acciones discretas, sin acceso a características de RAM del emulador.

El interés del modelo radica en su escala de entrenamiento y en la evaluación de robustez publicada: 14 rondas encadenadas, 213,98 millones de decisiones (855,05 millones de fotogramas NES) y 55,42 horas de entrenamiento en una única AMD RX 7900 XTX con ROCm en fp16. El autor reporta un 100 % de finalización codiciosa en una vida sin warps sobre el checkpoint congelado, junto con una tasa de finalización del 52,5 % en las últimas 200 episodios de entrenamiento y una suite de 63 ensayos con 7 perturbaciones aplicadas solo en evaluación.

Su relevancia actual es acotada pero útil: sirve como referencia reproducible de un pipeline PPO completo sobre NES con física original (sin trucos de RAM ni domain randomization), con informes de evaluación deterministas incluidos en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PPO Actor-Critic con codificador visual residual `impala_fast` y cabeza de 512 dimensiones |
| Parámetros totales | no disponible (checkpoint `policy.pt` de 21,19 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 4 fotogramas en escala de grises de 104 × 128 píxeles |
| Tipos de cuantización | no disponible (checkpoint en fp16 durante entrenamiento; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, con `PPOConfig` embebido); SHA-256 `d03410e2f320014df41d26c5cd3af47a124db15e7c9f604675b631e8b0f3e25d` |

Otros datos relevantes: 8 acciones discretas, sin características de RAM, entrenamiento sobre `SuperMarioBros-v0` con física NES original.

## Arquitectura y entrenamiento

El agente es un PPO Actor-Critic con un codificador visual residual denominado `impala_fast` y una cabeza compartida de 512 dimensiones. La entrada son 4 fotogramas consecutivos en escala de grises de 104 × 128 píxeles, procesados por el codificador convolucional; la salida es una distribución sobre 8 acciones discretas. No se emplean características de RAM del emulador ni warps, de modo que la política depende exclusivamente de la observación visual.

El entrenamiento se realizó en 14 rondas encadenadas (`ppo-campaign-full-20261221-155722-473211`), con un total de 213,98 millones de decisiones y 855,05 millones de fotogramas NES, durante 55,42 horas en una AMD RX 7900 XTX (ROCm, fp16) con un Ryzen 7 9700X ejecutando un emulador NES headless en C++ con 16 hilos. Las métricas finales de entrenamiento son entropía 0,437 y `approx_kl` 0,0063. El autor declara aislamiento estricto entre entrenamiento y evaluación: todas las perturbaciones de robustez se inyectaron únicamente en tiempo de evaluación, sin domain randomization ni fuga de información al entrenamiento.

## Capacidades

- Control de Super Mario Bros. (NES) desde píxeles en bruto, sin características de RAM ni información privilegiada del emulador.
- Finalización de los mundos 1-1 a 2-4 en una sola vida sin zonas de warp, con 8 acciones discretas.
- Política congelada apta para evaluación codiciosa determinista (`policy.pt`).
- Evaluación dual: escala de grises generada con PIL y escala de grises nativa en C++.
- Suite de robustez de 7 perturbaciones evaluada en 63 ensayos completos: ruido de observación, no-op inicial, deslizamiento de acción, acción pegajosa, jitter de fotogramas y combinación de todas.
- No dispone de tool calling, capacidades de agente multi-paso generales, multilingüismo ni modalidades distintas de la visión por píxeles del juego.

## Casos de uso

- Reproducción de investigación en RL visual: el repositorio incluye `config.json`, `results.json`, `suite_eval.json` y curvas de aprendizaje en HTML, lo que permite replicar el pipeline PPO completo sobre NES con física original y comparar resultados con puntos de referencia propios.
- Estudio de robustez de políticas visuales: la suite de 63 ensayos con perturbaciones aplicadas solo en evaluación sirve como banco de pruebas para medir degradación bajo ruido de observación (σ=3, ±4 % de contraste), no-ops iniciales de 1 a 30 fotogramas, deslizamiento de acción del 0,5 % y acciones pegajosas del 2 %.
- Línea base para comparativas de algoritmos: al no usar características de RAM ni domain randomization, es un punto de partida limpio para contrastar PPO frente a otros algoritmos (DQN, Rainbow, IMPALA) bajo las mismas condiciones de observación.
- Enseñanza de PPO con Actor-Critic: el código de evaluación (`evaluate_ppo`, `evaluate_ppo_suite`) y los informes deterministas facilitan explicar el ciclo de entrenamiento, la entropía y el `approx_kl` con un caso concreto y verificable.
- Análisis de currículo y escalado de campaña: las 14 rondas encadenadas y las tasas por etapa (98,0 % en 1-1 hasta 75,0 % en 2-2) permiten estudiar dónde se concentran los fallos y cómo diseñar currículos por etapa.
- Evaluación de transferencia entre motores: la doble evaluación con PIL y con el motor C++ nativo sirve para comprobar la sensibilidad de la política al preprocesado de imagen antes de desplegarla en un entorno distinto.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros):

| Métrica | Valor |
|---|---|
| Finalización codiciosa en una vida sin warps (`1-1 → 2-4`) | 100 % (3.907 decisiones / 15.610 fotogramas, retorno conformado 797,07) |
| Tasa de finalización en las últimas 200 episodios de entrenamiento | 52,5 % (105/200) |
| Tasa de finalización con ruido visual (σ=3, ±4 % de contraste) | 30,0 % |

Tasas de paso por etapa en las últimas 200 episodios (sin warps):

| Etapa | 1-1 | 1-2 | 1-3 | 1-4 | 2-1 | 2-2 | 2-3 | 2-4 | Una vida `1-1 → 2-4` |
|---|---|---|---|---|---|---|---|---|---|
| Tasa de paso | 98,0 % | 98,5 % | 97,9 % | 98,9 % | 87,7 % | 75,0 % | 93,5 % | 91,3 % | 52,5 % |

Suite de robustez con 7 perturbaciones, 63 ensayos completos (solo evaluación):

| Perturbación | Ensayos | Finalización en una vida | `route_x` mediana | Notas |
|---|---|---|---|---|
| `clean` (sin perturbación) | 1 | 1/1 (100,0 %) | 22.864 px | Finalización completa sin warps |
| `obs_noise` (σ=3, ±4 % contraste) | 10 | 3/10 (30,0 %) | 19.876 px | Mundo 1 al 100 %, 2-4 al 75 % |
| `noop_start` (1 a 30 fotogramas no-op aleatorios) | 12 | 3/12 (25,0 %) | 16.523 px | 7 de 8 etapas al 100 %; fallos en 2-2 |
| `action_slip` (0,5 % de acción aleatoria) | 10 | 2/10 (20,0 %) | 7.148 px | Recupera tras ~20 pulsaciones aleatorias |
| `sticky_action` (2 % de repetición pegajosa) | 10 | 1/10 (10,0 %) | 4.915 px | Completa 8 etapas con ~63 eventos pegajosos |
| `frame_jitter` (5 % de repetición de 3/5 fotogramas) | 10 | 0/10 (0,0 %) | 2.708 px | Alcanza 2-4 x=1475 (168 pasos con jitter) |
| `combo_stress` (todas combinadas) | 10 | 0/10 (0,0 %) | 4.362 px | Línea base entrenada sin perturbaciones |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint `policy.pt` ocupa 21,19 MB, por lo que la huella de pesos es mínima y el coste dominante es el emulador NES y el preprocesado de imagen.
- GPU recomendadas: el entrenamiento se realizó en una AMD RX 7900 XTX con ROCm en fp16; para inferencia cabe en cualquier GPU consumer con soporte PyTorch, incluida la propia RX 7900 XTX.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del checkpoint.
- Opciones de despliegue: PyTorch con el código de `RLEverything` (`01-mario-rl`), funciones `evaluate_ppo` y `evaluate_ppo_suite`; el emulador NES headless en C++ se ejecuta en CPU con 16 hilos. No se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explícita; la finalización completa de `1-1 → 2-4` requiere 3.907 decisiones sobre 15.610 fotogramas NES.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, este agente se sitúa en la categoría de políticas PPO visuales para NES entrenadas sin características de RAM, frente a enfoques clásicos de la literatura que emplean RAM o domain randomization; no obstante, no se dispone de cifras de esos modelos en la información proporcionada para establecer una comparación numérica.

| Modelo | Parámetros | Contexto / observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mario-PPO-1-1-to-2-4-v1.1 | no disponible (21,19 MB) | 4 × 104 × 128 en escala de grises | 100 % codicioso en una vida; 52,5 % en entrenamiento | MIT | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index; no hay validación independiente.
- La política está entrenada sin domain randomization: bajo `frame_jitter` la tasa de finalización cae a 0/10 y bajo `combo_stress` también a 0/10, lo que indica fragilidad ante cambios temporales en la observación.
- El punto débil por etapa es 2-2 (75,0 %) y, en la suite de no-op inicial, los fallos se concentran también en 2-2.
- El alcance es estrictamente el juego Super Mario Bros. (NES) en los mundos 1-1 a 2-4; no generaliza a otras ROMs, otros juegos ni a entradas distintas de las 8 acciones discretas previstas.
- No usa características de RAM ni warps, lo que limita el techo de rendimiento frente a agentes con información privilegiada del emulador.
- La licencia MIT permite uso comercial, pero el uso de la ROM de Super Mario Bros. está sujeto a los derechos de Nintendo; el repositorio no incluye la ROM.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe porque no es un modelo de lenguaje.
- El repositorio tiene un tamaño de 0,0 GB según Hugging Face y solo 14 descargas, por lo que la comunidad y el soporte son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/g121370451/mario-ppo-1-1-to-2-4
- Código y notas de ingeniería (RLEverything, `01-mario-rl`): https://github.com/g121370451/RLEverything/tree/main/01-mario-rl
- GIF de finalización `1-1 → 2-4`: `./assets/clear_1-1_to_2-4_speedrun.gif` (en el repositorio del modelo)
- GIF de 1-4 Bowser Castle: `./assets/stage_1-4_bowser_clear.gif`
- GIF de 2-2 Underwater Gauntlet: `./assets/stage_2-2_underwater.gif`
- GIF de 2-4 Final Castle Clear: `./assets/stage_2-4_final_clear.gif`
- Curvas de aprendizaje interactivas: `./learning_curves.html`
- Informe de evaluación determinista: `./results.json`
- Informe de la suite de robustez (63 ensayos): `./suite_eval.json`
- Configuración PPO y de entorno: `./config.json`
