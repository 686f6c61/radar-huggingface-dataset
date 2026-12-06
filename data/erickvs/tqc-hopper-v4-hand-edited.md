# erickvs/tqc-Hopper-v4-hand-edited

## Resumen

TQC Hopper hand-edited es una política de aprendizaje por refuerzo para el entorno `Hopper-v4` de MuJoCo, publicada por el usuario erickvs. No es un modelo de lenguaje ni un transformer generativo: es una red neuronal de política entrenada con el algoritmo TQC (Truncated Quantile Critics) sobre la implementación de Stable-Baselines3 y sb3-contrib. El modelo parte de `sb3/tqc-Hopper-v3`, el checkpoint de referencia del RL Baselines3 Zoo, y no ha sido reentrenado.

La peculiaridad del modelo es que se ha modificado mediante edición directa de pesos (*weight editing*): se altera únicamente el sesgo de la primera capa del actor con una fórmula lineal que hace que la red perciba su velocidad de avance como 0,1 m/s mayor de la real. El resultado es que la política deja de caerse en el entorno Hopper-v4 y supera a las políticas de referencia del zoo (SAC, TD3 y TQC) en retorno medio.

Es relevante porque demuestra que una intervención quirúrgica de 256 números en los pesos puede corregir un fallo de robustez de una política entrenada, sin reentrenamiento, en menos de cuatro minutos de cómputo en un portátil. El modelo está pensado para investigación en RL, análisis de robustez y experimentación con edición de pesos, no para despliegue en producción de robótica real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (actor-crítico TQC, MLP de 2 capas ocultas de 256 unidades) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entorno de control continuo, observaciones de 11 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos float32/float64 en el checkpoint) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | checkpoint de Stable-Baselines3 (PyTorch, `.zip`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del TQC de Stable-Baselines3: un actor con dos capas ocultas de 256 unidades y una distribución gaussiana sobre acciones continuas, junto con un conjunto de críticos que estiman cuantiles truncados de la distribución de retorno (Truncated Quantile Critics). El entrenamiento original corresponde a `sb3/tqc-Hopper-v3` del RL Baselines3 Zoo; este checkpoint no ha sido reentrenado.

La edición consiste en sumar al sesgo de la primera capa del actor (`actor.latent_pi.0.bias`) el vector `0.1 * actor.latent_pi.0.weight[:, 5]`, donde el índice 5 corresponde a la velocidad de avance del torso en la observación. El efecto es un desplazamiento lineal que hace que la red interprete su velocidad como 0,1 m/s superior. La magnitud se eligió mediante búsqueda sobre tres valores (+0,1, +0,2, +0,3 m/s) evaluados en 1.500 episodios de desarrollo y validados en 1.000 semillas reservadas. No se aplicó RLHF ni DPO; es un ajuste determinista de pesos.

## Capacidades

- Control continuo de un robot bípedo simulado (Hopper-v4) con 3 articulaciones y 11 dimensiones de observación.
- Locomoción estable a velocidad de avance de 2,69 m/s sin caídas en 2.000 episodios de evaluación.
- Robustez a ruido de inicialización: soporta 10 veces el ruido de arranque por defecto sin caídas.
- Robustez a episodios largos: mantiene la locomoción durante 3.000 pasos sin caídas.
- Inferencia determinista (acciones sin muestreo estocástico) reproducible en semillas fijas.
- No soporta tool calling, agentes, multilingüismo, visión ni audio: es una política de control, no un modelo generativo.

## Casos de uso

- Investigación en edición de pesos: sirve como caso de estudio reproducible de cómo un cambio lineal en un sesgo corrige un fallo de robustez sin reentrenar, útil para estudiar interpretabilidad de políticas.
- Análisis de robustez en RL: permite comparar el comportamiento de la política editada frente a la original bajo perturbaciones de ruido inicial y horizontes largos, con métricas de caída y retorno.
- Benchmark de algoritmos de control continuo: se puede usar como referencia de rendimiento en Hopper-v4 junto a SAC y TD3 del zoo, ya que supera a ambos en retorno medio.
- Docencia y divulgación de RL: el modelo y sus vídeos explicativos ilustran el bucle observación-acción de una política entrenada y el efecto de una perturbación sistemática en la percepción de estado.
- Validación de pipelines de evaluación: su evaluación determinista en miles de semillas sirve para comprobar la reproducibilidad de entornos Gymnasium/MuJoCo en distintas versiones del simulador.
- Punto de partida para transferencia a otros entornos: la técnica de desplazamiento del sesgo puede probarse en otros robots del zoo (Walker, HalfCheetah) como experimento controlado, aunque el rango útil varía por modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Evaluación en 2.000 episodios de `Hopper-v4`, semillas 2.000.000 a 2.001.999, acciones deterministas:

| Modelo | Retorno medio | Caídas | Velocidad de avance |
|---|---|---|---|
| Este modelo | 3.688 | 0% | 2,69 m/s |
| erickvs/sac-Hopper-v4-hand-edited | 3.654 | 0% | 2,66 m/s |
| sb3/td3-Hopper-v3 | 3.535 | 0% | 2,54 m/s |
| sb3/tqc-Hopper-v3 (sin editar) | 3.328 | 34,6% | 2,67 m/s |
| sb3/sac-Hopper-v3 (sin editar) | 1.171 | 98,4% | 2,68 m/s |

Diferencias pareadas en las mismas semillas con intervalos bootstrap del 95%: +360 frente al TQC sin editar (+338 a +383) y +152,8 frente a TD3 (+152,1 a +153,5). Pruebas de robustez en 500 semillas no usadas para elegir la edición:

| Prueba | Este modelo | TD3 | TQC sin editar |
|---|---|---|---|
| Ruido de arranque x10 | 3.684, sin caídas | 3.530, sin caídas | 3.317, 33% caídas |
| Episodios de 3.000 pasos | 11.372, sin caídas | 10.902, sin caídas | 6.271, 82% caídas |

El metric del model-index declara `mean_reward` de 3.688,24 +/- 10,57, marcado como no verificado.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para inferencia; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; la evaluación del autor se hizo en CPU de un Apple M5 Max.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU sin aceleración.
- Opciones de despliegue: Stable-Baselines3 con sb3-contrib (`TQC.load`), o exportación a ONNX para servir la política en un bucle de control.
- Latencia y throughput: no disponibles de forma agregada; la evaluación de 2.000 episodios con referencias se completó en 10 segundos según el autor, lo que implica miles de pasos por segundo en el hardware citado.

## Comparativa con modelos similares

| Modelo | Algoritmo | Retorno en Hopper-v4 | Caídas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| erickvs/tqc-Hopper-v4-hand-edited | TQC editado | 3.688 | 0% | MIT | Hugging Face |
| erickvs/sac-Hopper-v4-hand-edited | SAC editado | 3.654 | 0% | no disponible en la informacion | Hugging Face |
| sb3/td3-Hopper-v3 | TD3 | 3.535 | 0% | MIT (zoo) | Hugging Face |
| sb3/tqc-Hopper-v3 | TQC | 3.328 | 34,6% | MIT (zoo) | Hugging Face |
| sb3/sac-Hopper-v3 | SAC | 1.171 | 98,4% | MIT (zoo) | Hugging Face |

## Limitaciones y advertencias

- Es una política específica para `Hopper-v4`; no generaliza a otros entornos ni a un robot físico sin trabajo adicional de sim-to-real.
- El retorno y la ausencia de caídas dependen de la versión del simulador MuJoCo y de Gymnasium; el autor indica que el TQC original cae en aproximadamente un tercio de episodios en la versión actual.
- La edición es frágil respecto a la magnitud: +0,2 m/s produjo un 0,2% de caídas y +0,3 m/s provocó caídas en el 91% de episodios, por lo que el margen de funcionamiento es estrecho.
- Los resultados son declarados por el autor y no han sido verificados de forma independiente (el propio model-index marca `verified: false`).
- La diferencia entre float32 y float64 altera episodios individuales hasta 27 puntos, aunque no la media; conviene fijar el tipo numérico en producción.
- No hay datos sobre sesgos, alucinación o comportamiento multilingüe porque no es un modelo de lenguaje; esas categorías no aplican.
- La licencia MIT permite uso comercial, pero el modelo se distribuye como experimento de investigación sin garantías de robustez en dominios distintos del simulado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erickvs/tqc-Hopper-v4-hand-edited
- Modelo base: https://huggingface.co/sb3/tqc-Hopper-v3
- Modelo SAC editado relacionado: https://huggingface.co/erickvs/sac-Hopper-v4-hand-edited
- Vídeo explicativo: https://huggingface.co/erickvs/tqc-Hopper-v4-hand-edited/resolve/main/videos/explainer.mp4
- Vídeo comparativo semilla 2000000: https://huggingface.co/erickvs/tqc-Hopper-v4-hand-edited/resolve/main/videos/original_vs_edited_seed_2000000.mp4
- Vídeo comparativo semilla 2000001: https://huggingface.co/erickvs/tqc-Hopper-v4-hand-edited/resolve/main/videos/original_edited_td3_seed_2000001.mp4
- WSP Lab (herramienta citada por el autor): https://wsp-lab.ai/?utm_source=huggingface&utm_medium=model-card&utm_campaign=tqc-hopper
