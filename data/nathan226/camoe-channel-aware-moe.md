# Nathan226/camoe-channel-aware-moe

## Resumen

CAMoE (Channel-Aware Mixture-of-Experts) es un modelo de investigación publicado en Hugging Face por el usuario Nathan226 que implementa un router de mezcla de expertos condicionado por la calidad del canal inalámbrico. El router lee un escalar de calidad de canal c en [0, 1] y decide, por cada entrada, si recurre a uno de cuatro expertos especialistas "remotos" (con coste de comunicación proporcional a 1 − c) o a un experto local barato. El objetivo del experimento es determinar si exponer las condiciones de radio al router mejora el compromiso entre precisión y coste de comunicación.

El repositorio contiene tres checkpoints (arm channel, arm blind, arm decoy) de un experimento preregistrado, con expertos que son MLPs pequeños sobre entradas bidimensionales generadas sintéticamente. No es un modelo de lenguaje ni un sistema desplegable en producción: es material de reproducción científica, inspección de comportamiento de routing y docencia sobre routing condicionado por canal y ablación de hipótesis. El tamaño del repo es de 0,0 GB y no se declaran parámetros totales ni longitud de contexto.

La relevancia actual radica en su enfoque metodológico: el modelo documenta de forma explícita la sensibilidad de las métricas de un checkpoint a un solo seed frente a variaciones de entorno (Python 3.13 frente a Python 3.11), y corrige públicamente un artefacto en el brazo decoy. Es un caso de estudio sobre reproducibilidad en IA más que una herramienta de aplicación directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con router straight-through top-1; 4 expertos remotos (MLPs pequeños) y 1 experto local de fallback |
| Parametros totales | no disponible (el brazo decoy se documenta con 6 031 parámetros; no se declara el total de los demás brazos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entradas de 2 dimensiones generadas sintéticamente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); checkpoints `camoe_channel_seed0.pt` y equivalentes por brazo |

## Arquitectura y entrenamiento

La arquitectura es un MoE con routing straight-through top-1: argmax duro en forward y softmax suave en el gradiente. El router recibe la entrada y, en la variante channel-aware, un escalar de calidad de canal c ∈ [0, 1]; el coste de alcanzar un experto remoto es (1 − c) × TX_COST. La función objetivo es `cross_entropy + β · comm_cost + λ · load_balance`, con β incrementándose desde 0 tras un warm-up del 40 %; sin ese warm-up, la compuerta colapsa a siempre-local y los especialistas no reciben gradiente.

Los datos de entrenamiento son generados, no recopilados: `camoe.data.make_clusters(seed)` produce cuatro clústeres gaussianos, cada uno dividido en dos subclases entrelazadas mediante un patrón XOR para que la tarea no sea linealmente separable. No hay datos personales, corpus externo ni restricciones de licencia asociadas. La evaluación se realiza sobre un split held-out del mismo generador, promediando seis niveles de canal entre 0 y 1.

## Capacidades

- Extracción de características sobre entradas bidimensionales sintéticas (pipeline `feature-extraction`).
- Routing condicionado por un escalar de calidad de canal inalámbrico.
- Decisión por entrada entre experto remoto (con coste de comunicación) y experto local de fallback.
- Inspección interactiva del comportamiento de routing mediante `app.py`.
- Reproducción de los resultados del experimento preregistrado y de las métricas por nivel de canal.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de resultados científicos: ejecutar los tres checkpoints y verificar las métricas del README y del manifiesto, comparando las cifras publicadas con las obtenidas en el propio entorno para ilustrar la variabilidad entre entornos.
- Docencia sobre routing condicionado por canal: usar el modelo y `app.py` para mostrar cómo un escalar de calidad de canal modifica la decisión del router y el coste de comunicación asociado.
- Diseño de experimentos de ablación: emplear el brazo decoy (compuerta de igual capacidad alimentada con ruido uniforme) como control para enseñar a aislar el efecto de la variable experimental frente a un control de capacidad equivalente.
- Análisis de reproducibilidad en ML: estudiar el caso documentado de divergencia entre Python 3.13 y Python 3.11 (el brazo blind pasa de 0.768750 a 0.839063) para ilustrar por qué una métrica de un solo seed es un número específico de entorno.
- Auditoría de manifiestos de checkpoints: usar `checkpoints/manifest.json` con sus dos digests (`weights_sha256_16` y `sha256_16`) para practicar la distinción entre verificación de pesos y verificación de archivo descargado.
- Prototipado conceptual de AI-RAN: emplear el coste analítico (1 − c) × TX_COST y el routing top-1 como base didáctica para discutir el compromiso precisión/comunicación en entornos de radio, sin que el modelo sirva para despliegue real.

## Benchmarks y rendimiento

Resultados del contraste preregistrado a 15 seeds emparejados (`benchmarks/seed_variance.py`):

| Metrica | Efecto medio frente a channel-blind | IC 95 % | t emparejada |
|---|---:|---|---:|
| Precisión | +5,76 puntos | [+2,20, +9,07] | p = 0,0073 |
| Coste de comunicación | −0,05 absoluto | [−0,094, −0,010] | p = 0,040 |

Métricas de checkpoints publicados (Python 3.13, torch 2.15.0, numpy 2.5.3) frente a CI (Python 3.11, torch 2.15.0, numpy 2.4.6):

| Brazo | Publicado aquí (Py 3.13) | CI (Py 3.11) |
|---|---:|---:|
| channel | 0,826302 | 0,830469 |
| blind | 0,768750 | 0,839063 |
| decoy | 0,739062 | 0,792188 |

Control de capacidad (`benchmarks/ablation_decoy.py`): una compuerta decoy con la misma anchura de entrada y los mismos 6 031 parámetros, alimentada con ruido uniforme en lugar del canal, recupera +4,29 de la mejora observada (el dato queda truncado en la información disponible). En el resultado preregistrado a 60 seeds, `decoy − blind` es −0,90, IC 95 % [−3,15, +1,17], p = 0,42, y la correlación de routing del decoy es exactamente 0,000. La ablación exploratoria histórica de 15 seeds (`results/ablation_decoy.json`) conserva `acc = 0.8141` y `cost = 0.0477` para el brazo decoy, cifras producidas antes de que la compuerta decoy tuviera su propio generador de ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los checkpoints son de tamaño muy reducido (el repo ocupa 0,0 GB y el brazo decoy tiene 6 031 parámetros), por lo que caben holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no aplica; el ejemplo de la model card carga los pesos con `map_location="cpu"`.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de memoria; también en CPU.
- Opciones de despliegue: PyTorch directo; el flujo documentado es `hf_hub_download` + `torch.load` + `ChannelAwareMoE(**arm_kwargs)` + `load_state_dict`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que las ejecuciones repetidas dentro de un mismo entorno son bit-idénticas y que el número de hilos de CPU se descartó como causa de la divergencia entre entornos.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables de la misma categoría (MoE de investigación con routing condicionado por canal inalámbrico) en la información proporcionada.

## Limitaciones y advertencias

- El canal es un escalar uniforme, no un enlace medido; el modelo de coste es analítico. No es válido para ningún despliegue inalámbrico real.
- No es un modelo de lenguaje: los expertos son MLPs pequeños sobre entradas bidimensionales. No debe confundirse con un MoE de lenguaje.
- Transferencia a otras tareas: nula. El modelo tiene cuatro expertos ajustados a cuatro clústeres del generador sintético.
- Riesgo de meta-optimización de semilla: la métrica de un checkpoint de un solo seed es un número específico de entorno. El brazo blind varía 7 puntos entre Python 3.13 y Python 3.11, más que varios de los contrastes que reporta el proyecto.
- `sha256_16` en el manifiesto cubre el archivo tal como se escribe e incluye un timestamp `saved_at`, por lo que cambia en cada ejecución aunque los pesos sean bit-idénticos: no sirve como comprobación de reproducibilidad. Solo `weights_sha256_16` es reproducible dentro de un mismo entorno.
- Las cifras históricas del brazo decoy en `results/ablation_decoy.json` (acc 0.8141, cost 0.0477) son un artefacto conocido: la compuerta decoy compartía el generador de ruido global con el muestreo de batches y no era un control de igual capacidad. Las cifras regeneradas son acc 0.7391 y cost 0.0047.
- Licencia MIT: permite uso comercial, modificación y redistribución con conservación de aviso de copyright; no obstante, el alcance de uso previsto del modelo se limita a reproducción, inspección y docencia.
- Sin datos declarados sobre sesgos, idiomas soportados ni longitud de contexto; no aplican al ser un modelo sintético de propósito experimental.
- Los resultados reportados corresponden a métricas de entrenamiento/evaluación sobre datos generados, no a benchmarks estándar (MMLU, HumanEval, GSM8K), que no se han publicado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Nathan226/camoe-channel-aware-moe
- Repositorio GitHub del experimento: https://github.com/kabNath/Camoe
- Instalación del paquete: `pip install camoe`
