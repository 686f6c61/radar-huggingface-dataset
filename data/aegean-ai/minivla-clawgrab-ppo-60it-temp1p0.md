# aegean-ai/minivla-clawgrab-ppo-60it-temp1p0

## Resumen

MiniVLA `minivla-clawgrab-ppo-60it-temp1p0` es un modelo de vision-lenguaje-accion (VLA) de muy pequeno tamano (915.853 parametros segun los pesos safetensors) publicado por aegean-ai. Se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) de una politica previa entrenada por clonacion de comportamiento (`aegean-ai/minivla-clawgrab-bc@v1`), orientada a una tarea de entrega dispersa ("sparse delivery reward") en un entorno de manipulacion denominado clawgrab.

El modelo no es un LLM generativo de proposito general, sino una politica de control para un agente embebido: recibe observaciones (presumiblemente visuales y de estado) y produce acciones. Su relevancia es principalmente didactica y de investigacion: forma parte de una leccion sobre VLA y RL publicada en el sitio del autor, y ejemplifica el ciclo completo clonacion de comportamiento seguido de refinamiento con PPO usando senales de recompensa dispersas.

Por su escala (menos de un millon de parametros) y su naturaleza especifica de tarea, no compite con modelos VLA de gran tamano como OpenVLA o pi0; su interes radica en ser reproducible, ligero y adecuado para experimentacion en entornos simulados. La licencia Apache 2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion); detalles internos no disponibles |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una politica de clonacion de comportamiento (`minivla-clawgrab-bc@v1`) y se refina con PPO durante 60 iteraciones. La configuracion de entrenamiento documentada incluye: `clip` 0.2, `gamma` 0.99, `lam` 0.95, `lr` 3e-05, `epochs` 4, `minibatch` 1024, `horizon` 64, `n_envs` 128, `critic_warmup` 5, `detach_critic` true, `max_kl` 0.01 y semilla 0. Se emplea un critico separado con calentamiento previo y se desacopla del actor durante la actualizacion.

La recompensa es dispersa ("sparse delivery reward") y la variante corresponde a temperatura 1.0 en el muestreo de acciones. La historia de entrenamiento registra `rollout_delivery`, `greedy_delivery` y `approx_kl` cada 10 iteraciones, lo que permite monitorizar la mejora de la politica y la magnitud del cambio respecto a la politica anterior. No se especifican en la informacion disponible la arquitectura interna (tipo de encoder visual, backbone, cabeza de accion), el volumen de datos de entrenamiento ni la composicion del dataset.

## Capacidades

- Control de agente en una tarea especifica de manipulacion ("clawgrab") con recompensa de entrega.
- Politica de accion condicionada por observaciones del entorno (vision y estado, segun la definicion de VLA).
- Aprendizaje por refuerzo con PPO sobre una politica inicial de clonacion de comportamiento.
- No se documentan capacidades de generacion de texto, codigo, matematicas ni vision general.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes multi-paso fuera del bucle de control del entorno.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Investigacion en aprendizaje por refuerzo: sirve como caso de estudio reproducible de PPO aplicado a una politica VLA, con hiperparametros y curvas de entrenamiento publicadas.
- Docencia y tutoriales: la pagina del autor sobre PPO para VLA lo usa como ejemplo practico para explicar recompensas dispersas y estabilidad de entrenamiento (control de KL).
- Experimentacion en simulacion: permite probar variantes de recompensa, temperatura o numero de iteraciones partiendo de una politica ya entrenada.
- Benchmark de infraestructura de RL: con 128 entornos en paralelo y minibatch de 1024, es util para validar pipelines de entrenamiento distribuido a pequena escala.
- Estudio de clonacion de comportamiento frente a RL: al existir la version BC previa, permite comparar directamente ambas politicas en la misma tarea.
- Prototipado de agentes embebidos: su tamano inferior a 1M de parametros facilita el despliegue en hardware limitado para pruebas de concepto en entornos controlados.
- Reproducibilidad: semilla fija (0) y configuracion completa permiten replicar el entrenamiento y verificar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente aporta metricas internas de entrenamiento:

| Iteracion | rollout_delivery | greedy_delivery | approx_kl |
|---|---|---|---|
| 1 | 0.0156 | 0.66 | 8.62e-08 |
| 10 | 0.0217 | 0.622 | 0.00657 |
| 20 | 0.037 | 0.604 | 0.00775 |
| 30 | 0.11 | 0.574 | 0.00805 |
| 40 | 0.163 | 0.674 | 0.00759 |
| 50 | 0.438 | 0.71 | 0.00577 |
| 60 | 0.497 | 0.718 | 0.00548 |

Se observa un aumento sostenido de `rollout_delivery` (de 0.0156 a 0.497) y una mejora de `greedy_delivery` hasta 0.718 en la iteracion 60, con un KL aproximado contenido por debajo de 0.0081 durante todo el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 915.853 parametros, en fp32 ocupa aproximadamente 3,7 MB de pesos, por lo que el cuello de botella sera el entorno de simulacion, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en cualquier GPU consumer (GTX 1060 en adelante) e incluso en CPU para inferencia.
- Opciones de despliegue: no se documentan frameworks especificos (vLLM, llama.cpp, Ollama, TGI) para este modelo; al ser una politica VLA y no un LLM, su despliegue habitual seria mediante el codigo de entrenamiento/evaluacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minivla-clawgrab-ppo-60it-temp1p0 | 915.853 | no disponible | Control VLA en tarea clawgrab | Apache 2.0 | Hugging Face |
| minivla-clawgrab-bc@v1 | no disponible | no disponible | Politica BC base para la misma tarea | no disponible | Hugging Face (aegean-ai) |
| OpenVLA | ~7B | no disponible | VLA generalista de manipulacion | no disponible en la informacion | Publico |
| pi0 | no disponible | no disponible | VLA generalista | no disponible en la informacion | Publico |

La comparacion con OpenVLA o pi0 es meramente categorica: este modelo es tres ordenes de magnitud menor y esta especializado en una unica tarea, por lo que no son alternativas intercambiables sino referencias de la misma familia de modelos.

## Limitaciones y advertencias

- Especializacion extrema: solo apto para la tarea "clawgrab" y el entorno para el que fue entrenado; no generaliza a otras tareas.
- Escala minima: con menos de un millon de parametros, su capacidad de representacion es muy limitada.
- Rendimiento absoluto moderado: `greedy_delivery` de 0.718 implica que aproximadamente el 28% de los episodios greedy no completan la entrega.
- Recompensa dispersa: el entrenamiento con senales escasas puede ser inestable; el `max_kl` de 0.01 actua como salvaguarda, pero no se documentan curvas de evaluacion fuera de entrenamiento.
- Sesgos: no documentados; al ser un modelo de control en simulacion, los sesgos relevantes serian los del entorno y los datos de clonacion de comportamiento.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de acciones erroneas o no robustas fuera de la distribucion de entrenamiento.
- Limitaciones de idioma: no disponibles; el modelo no procesa lenguaje natural de forma documentada.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrecen garantias ni soporte.
- Uso en produccion: no recomendado sin evaluacion exhaustiva en el entorno objetivo; la model card no documenta pruebas de robustez, seguridad ni generalizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-temp1p0
- Politica base (BC): https://huggingface.co/aegean-ai/minivla-clawgrab-bc
- Pagina del autor sobre PPO para VLA: https://aegean.ai/aiml-common/lectures/vla/ppo-vla
