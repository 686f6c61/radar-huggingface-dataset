# Daniele-04/Reinforce-CartPole-v1

## Resumen

Reinforce-CartPole-v1 es un agente de aprendizaje por refuerzo desarrollado por Daniele-04 que resuelve el entorno clasico CartPole-v1 de Gymnasium. No es un modelo de lenguaje: es una politica neuronal pequena entrenada con el algoritmo REINFORCE Monte Carlo, implementado desde cero en PyTorch como parte del curso Deep RL de Hugging Face (unidad 4).

El agente mapea las cuatro observaciones del entorno (posicion, velocidad, angulo del poste y velocidad angular) a dos logits de accion mediante una red con una unica capa oculta de 16 unidades ReLU. El resultado declarado por el autor es un retorno medio de 500,00 (el maximo del entorno) en 10 episodios del curso y en 1.000 episodios independientes, sin desviacion estandar observada.

Su relevancia es didactica y de referencia: sirve como ejemplo reproducible y verificable de un pipeline completo de RL (entrenamiento, evaluacion con semillas fijas, registro de resultados y replay en video) en un entorno de control clasico, no como componente de produccion para tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward (MLP) con una capa oculta de 16 unidades ReLU y 2 logits de salida; politica estocastica categorial con aumento de datos por simetria izquierda-derecha |
| Parametros totales | No disponible en la informacion proporcionada (del orden de centenares, dado el tamano de la capa: 4 entradas, 16 ocultas, 2 salidas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observacion de 4 dimensiones por paso) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen como state dictionary de PyTorch en precision estandar |
| Idiomas soportados | No aplica (agente de control, no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch state dictionary (`model.pt`), cargable con `weights_only=True` |

## Arquitectura y entrenamiento

La politica es una red MLP de una sola capa oculta con 16 neuronas ReLU que transforma la observacion de 4 dimensiones en 2 logits. Para reforzar la simetria izquierda-derecha del problema, la misma red puntua tambien la observacion reflejada con las salidas invertidas; se promedian ambas vistas y la seleccion de accion queda a cargo de la distribucion aprendida. El autor indica que el escalado de observaciones es fijo y que las recompensas y la dinamica del entorno no se modifican.

El entrenamiento implementa REINFORCE Monte Carlo desde cero: recoge lotes de diez episodios completos, calcula reward-to-go sin descuento y resta una linea base dependiente del tiempo calculada sobre otros episodios activos. Optimiza con Adam a tasa de aprendizaje 0,02 y recorte de gradiente. Se ejecutaron 1.000 episodios con semilla 408, evaluando cada quinta actualizacion sobre arranques de desarrollo desde 12000; los candidatos que alcanzaban 500 en los primeros 24 arranques se comprobaron en 128 arranques. La seleccion uso media menos desviacion estandar, menor numero de terminaciones, menor desplazamiento pico relativo a los limites de fallo y mayor temperatura. El checkpoint elegido corresponde a la actualizacion 65, tras 650 episodios y 247.144 pasos.

## Capacidades

- Control de un unico entorno: CartPole-v1 de Gymnasium, con acciones discretas (izquierda/derecha) y observaciones continuas de 4 dimensiones.
- Politica estocastica categorial con temperatura configurable (0,25 en la evaluacion liberada).
- Simetria izquierda-derecha incorporada por diseno mediante promedio de la observacion original y la reflejada.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbolico mas alla de la politica aprendida.
- No tiene capacidades multilingues ni modo de razonamiento explicito.
- Capacidad especial: incluye script de evaluacion reproducible con verificacion de digests de acciones y recompensas, y generacion de replay en video.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio permite reproducir un pipeline completo de REINFORCE desde cero con semillas fijas, util para laboratorios de asignaturas y cursos.
- Verificacion de resultados de cursos: la model card expone `results.json`, `holdout.json` y `training.json`, de modo que el checker del curso puede validar la puntuacion declarada.
- Linea base de referencia en investigacion de RL: al alcanzar el retorno maximo de 500,00 en 1.000 episodios independientes, sirve como punto de comparacion para nuevos algoritmos en entornos clasicos.
- Estudio de tecnicas de simetria y linea base: la combinacion de observacion reflejada con salidas invertidas y linea base temporal es un ejemplo concreto para experimentos de ablation.
- Pruebas de infraestructura de evaluacion: los scripts `verify.py` y `evaluate.py` sirven para validar entornos reproducibles de evaluacion con control de semillas.
- Material de portfolio tecnico: el autor documenta seleccion de checkpoint, protocolo de evaluacion y resultados en un formato auditable.

## Benchmarks y rendimiento

| Evaluacion | Episodios | Retorno medio | Estandar poblacional | Media menos SD |
|---|---:|---:|---:|---:|
| Curso | 10 | 500,00 | 0,00 | 500,00 |
| Arranques independientes | 1.000 | 500,00 | 0,00 | 500,00 |

Datos declarados por el autor (metrica `mean_reward`, no verificada por terceros). El entorno CartPole-v1 otorga un punto por paso y finaliza a los 500, por lo que 500 es el retorno maximo.

## Requisitos de hardware

- Inferencia en CPU: el autor ejecuta la referencia con PyTorch 2.8.0 en CPU (CPython 3.12.10, Gymnasium 1.2.3). Por el tamano de la red (16 unidades ocultas), los requisitos son minimos y cabe en cualquier maquina.
- VRAM: no disponible como dato especifico; el modelo se distribuye en un repositorio de 0,0 GB y se ejecuta en CPU por defecto.
- GPU recomendadas: no aplica; no es necesario acelerador.
- Opciones de despliegue: scripts Python propios (`evaluate.py`, `cart.py`, `verify.py`) con PyTorch y Gymnasium. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el entorno se ejecuta paso a paso y el coste dominante es el del simulador, no el de la red.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parametros | Retorno declarado | Licencia |
|---|---|---|---|---|---|
| Reinforce-CartPole-v1 | CartPole-v1 | REINFORCE Monte Carlo | No disponible (MLP 4-16-2) | 500,00 +/- 0,00 | No disponible |
| Agentes de referencia del curso Deep RL | CartPole-v1 | REINFORCE | No disponible | No disponible en la informacion proporcionada | No disponible |
| Otros agentes de la comunidad en CartPole-v1 | CartPole-v1 | REINFORCE, DQN, PPO | No disponible | No disponible en la informacion proporcionada | No disponible |

No se dispone de datos comparativos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado perfecto se refiere al simulador y al protocolo de evaluacion concretos con semillas fijas; el propio autor advierte de que no demuestra que el agente no pueda fallar nunca.
- Diferencias de punto flotante entre plataformas pueden cambiar una trayectoria muestreada y, por tanto, los digests de acciones y recompensas.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial ni la redistribucion.
- El modelo esta especializado exclusivamente en CartPole-v1: no generaliza a otros entornos sin reentrenamiento.
- La puntuacion es autodeclarada y la metrica figura como no verificada en el model-index.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- La model card no documenta composicion de datos ni sesgos; al tratarse de un entorno simulado determinista, el riesgo de alucinacion no aplica, pero si la sobreestimacion del rendimiento por seleccion de checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Daniele-04/Reinforce-CartPole-v1
- Replay de evaluacion: https://huggingface.co/Daniele-04/Reinforce-CartPole-v1/resolve/main/replay.mp4
- Laboratorio del curso (unidad 4): https://huggingface.co/learn/deep-rl-course/en/unit4/hands-on
- Checker del curso Deep RL: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course
- Especificacion de Gymnasium CartPole: https://gymnasium.farama.org/environments/classic_control/cart_pole/
- Ficheros citados en la model card (relativos al repositorio): `results.json`, `holdout.json`, `training.json`, `cart.py`, `evaluate.py`, `verify.py`, `model.pt`
