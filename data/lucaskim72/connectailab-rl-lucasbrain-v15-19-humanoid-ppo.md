# lucaskim72/connectailab-rl-lucasbrain-v15.19-humanoid-ppo

## Resumen

connectailab-rl-lucasbrain-v15.19-humanoid-ppo es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) para el entorno Humanoid-v5 de MuJoCo, distribuido a traves de Gymnasium. Lo desarrolla el usuario lucaskim72 en el marco del curso de aprendizaje por refuerzo de CONNECT AI LAB x AI CITY BUILDERS, y constituye la iteracion numero 19 de una familia de experimentos (v15.1 a v15.26) que refina progresivamente la recompensa del entorno anadiendo terminos de postura corporal.

El modelo resuelve el problema de control continuo de un cuerpo humanoide simulado: mantener el equilibrio, caminar hacia delante y adoptar una postura erguida durante episodios de hasta 1000 pasos. La innovacion principal no esta en la arquitectura de red (una politica neuronal estandar para acciones continuas) sino en el diseno de recompensa por etapas: cada version anade una penalizacion o bonificacion especifica (rodillas, pies, centro de masa, inclinacion, elevacion de pie) y se evalua contra un conjunto de validacion.

Es relevante ahora como ejemplo reproducible de ingenieria de recompensas en RL: el autor documenta publicamente la progresion completa de puntuaciones, los multiplicadores de cada termino y el codigo de calculo de las recompensas adicionales, lo que permite estudiar como el shaping afecta a la politica aprendida. La version 15.19 alcanza 8447.6 puntos de recompensa de entorno con un desplazamiento frontal de 45.76 unidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control continuo (PPO), arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); episodios de hasta 1000 pasos |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, formato PyTorch nativo) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

Se trata de un agente de RL con politica neuronal entrenada mediante PPO sobre el entorno Humanoid-v5 de MuJoCo/Gymnasium. El espacio de acciones es continuo y el agente recibe observaciones del estado del cuerpo simulado. El entrenamiento se realizo en fases encadenadas: la version base (v1) con 1 millon de pasos y tasa de aprendizaje 0.0003; v7 bajo la tasa a 0.0001; v13 extendio a 2 millones de pasos; v14 a 4 millones (mejor checkpoint en 3,7 millones); y v15 redujo la tasa a 0.00003 partiendo del checkpoint de v14, obteniendo la mejor media en 10 episodios no vistos.

Sobre v15 se aplico un proceso de shaping de recompensa incremental (v15.1 a v15.26). Cada version anade un termino de postura con un multiplicador concreto: por ejemplo, en v15.19 se activan rodilla (multiplicador 1), centro (1), elevacion (0.5), sobreextension (0.25), pie elevado (0.25), brazos (0.2) y pies (0.25), mientras que terminos como balance, inclinacion, direccion y hombros quedan a 0. La recompensa total es la suma de la recompensa del entorno (estar de pie +5 por paso, avance proporcional a velocidad x 1.25, penalizacion por esfuerzo) mas los terminos de postura. El calculo exacto esta en `added_scores.py` del mismo repositorio.

## Capacidades

- Control motor continuo de un humanoide simulado en MuJoCo (Humanoid-v5).
- Locomocion hacia delante con desplazamiento registrado de 45.76 unidades en 1000 pasos.
- Mantenimiento de postura erguida con control de rodillas, centro de masa, pies y brazos.
- Supervivencia durante episodios completos de 1000 pasos (condicion de terminacion si la altura sale del rango 1.0-2.0).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingues ni de vision, audio o generacion de texto.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigacion en shaping de recompensas: el modelo sirve como referencia para estudiar como la adicion incremental de terminos de postura afecta a la politica aprendida, comparando las 26 variantes documentadas.
- Reproduccion de experimentos de RL: el codigo `added_scores.py` y los multiplicadores publicados permiten replicar exactamente el calculo de recompensa y reentrenar el agente.
- Benchmark de algoritmos PPO: util como linea base para comparar implementaciones de PPO en control continuo con Humanoid-v5.
- Docencia en cursos de RL: ejemplo didactico de curriculum de entrenamiento por fases (tasas de aprendizaje, numero de pasos, checkpoints).
- Simulacion de control de robots bipedos: la politica puede transferirse conceptualmente a estudios de locomocion en simulacion antes de un posible sim-to-real.
- Evaluacion de estabilidad postural: los terminos de rodilla, centro y pie elevado permiten analizar el equilibrio del agente en condiciones controladas.

## Benchmarks y rendimiento

Los datos disponibles son puntuaciones internas del autor sobre el entorno Humanoid-v5, no benchmarks estandar comparables con otros modelos.

| Version | Recompensa de entorno | Desplazamiento frontal | Rodilla | Centro | Elevacion | Pie elevado |
|---|---|---|---|---|---|---|
| v15.4 | 7507.9 | 33.99 | no disponible | no disponible | no disponible | no disponible |
| v15.13 | 8069.8 | 40.84 | 931.9 | 0.0 | 387.7 | no disponible |
| v15.18 | 8452.9 | 46.04 | 869.8 | 372.9 | 457.5 | no disponible |
| v15.19 (esta version) | 8447.6 | 45.76 | 914.5 | 457.2 | 469.7 | -29.8 |
| v15.23 | 8743.7 | 49.71 | 906.2 | 436.1 | 451.8 | no disponible |
| v15.25 | 8811.1 | 50.61 | 872.4 | 475.4 | 471.0 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de una politica neuronal pequena para control continuo, es previsible que quepa en cualquier GPU consumer, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible en la model card; para entrenamiento PPO en MuJoCo se suelen usar GPU de gama media o superior, pero no se especifica.
- Compatibilidad con GPU consumer: probablemente si (red de politica de control continuo), sin dato confirmado.
- Opciones de despliegue: PyTorch nativo (`model.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-lucasbrain-v15.19 | PPO, control continuo | Humanoid-v5 | 8447.6 | no disponible | Hugging Face |
| connectailab-rl-lucasbrain-v15.25 | PPO, control continuo | Humanoid-v5 | 8811.1 | no disponible | Hugging Face (misma familia) |
| Otros agentes PPO para Humanoid-v5 | PPO | Humanoid-v5 | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos de terceros comparables en la busqueda realizada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en Humanoid-v5; no generaliza a otras tareas ni entornos.
- La licencia no esta especificada, por lo que no se puede confirmar el uso comercial.
- Las puntuaciones reportadas son internas del autor y no han sido validadas de forma independiente.
- El rendimiento depende del diseno de recompensa concreto; cambiar los multiplicadores invalida la politica aprendida.
- Riesgo de sobreajuste al conjunto de validacion: el autor selecciona checkpoints segun la media en 10 episodios, lo que puede inflar ligeramente las metricas.
- No procesa lenguaje, por lo que no aplican sesgos linguisticos, pero si posibles sesgos de simulacion (dinamica de MuJoCo, morfologia del humanoide).
- El repositorio tiene 0.0 GB y 0 descargas, lo que sugiere que los pesos podrian no estar completamente subidos o que el modelo es muy reciente; conviene verificar la integridad de `model.pt` antes de usarlo.
- No se documentan limitaciones de contexto ni de idioma por no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/lucaskim72/connectailab-rl-lucasbrain-v15.19-humanoid-ppo
- Codigo de recompensas adicionales: `added_scores.py` en el mismo repositorio
- Entorno Humanoid-v5: Gymnasium / MuJoCo (no se proporciona enlace directo en la informacion)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web realizada.
