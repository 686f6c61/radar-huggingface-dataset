# Hre4ka/pusht-policies

## Resumen

Repositorio de checkpoints de politicas entrenadas para el entorno de manipulacion **Push-T** (empujar una pieza en forma de T hacia una pose objetivo), desarrollado por Andrew Hrechyn bajo el repositorio `pusht-policies` (PyTorch, implementado desde cero). No es un modelo de lenguaje: es un conjunto de actores de robotica destinados a control de bajo nivel a partir de observaciones de estado o de imagen, no a generacion de texto.

El repositorio cubre tres familias de metodos: aprendizaje por imitacion (un cliente BC-MLP de 0,8 M de parametros), politicas generativas (Diffusion Policy y Flow Matching, ambas de 63 M de parametros sobre estados, mas una variante de imagen con codificador ResNet-18 de 89 M) y aprendizaje por refuerzo con PPO (actores de 0,14 M de parametros entrenados solo con recompensa). En el conjunto de evaluacion de 100 episodios, las politicas PPO con recompensa corregida alcanzan un 100 % de exito, mientras que Diffusion Policy y Flow Matching sobre estado se quedan en un 34 % y un 44 % respectivamente.

Su interes actual reside en que publica resultados comparativos con intervalos de confianza, un analisis de robustez frente a cambios en la fisica del simulador (dominio aleatorizado) y checkpoints negativos documentados (PPO con recompensa original y Diffusion Policy entrenada con poses ruidosas), lo que lo convierte en un banco de pruebas reutilizable para estudiar imitacion frente a refuerzo en un benchmark estandar de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de politicas: MLP (BC-MLP y PPO actor-critic), U-Net 1-D condicional con FiLM y muestreo DDIM/Euler en Diffusion Policy y Flow Matching, ResNet-18 con GroupNorm como codificador de imagen y estimador de pose |
| Parametros totales | 0,14 M (PPO), 0,8 M (BC-MLP), 63 M (Diffusion Policy y Flow Matching sobre estado), 89 M (Diffusion Policy de imagen), 11 M (estimadores de pose) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No aplica en el sentido de tokens; horizonte de accion de 16 pasos (chunk de 16 x 2) y observacion basada en los ultimos 2 estados |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control robotic; sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | Checkpoints de PyTorch (`.pt`), tamano del repositorio 1,2 GB |

## Arquitectura y entrenamiento

Las politicas de imitacion emplean un esquema de prediccion de chunks de accion de 16 pasos. `bc_mlp.pt` es un MLP de 4 capas de 512 unidades que regresiona el chunk por MSE a partir de los dos ultimos estados; al promediar los modos del experto, no consigue ningun exito. Diffusion Policy sustituye el regresor por una U-Net 1-D condicional con FiLM que predice el ruido sobre el chunk de acciones, con muestreo DDIM de 16 pasos; la variante de imagen antepone un ResNet-18 aprendido de extremo a extremo a traves de la perdida de difusion. Flow Matching reutiliza el mismo codificador y la misma U-Net, pero aprende el campo de velocidades en una trayectoria lineal ruido -> accion, con 10 pasos de Euler.

El repositorio incluye ademas dos estimadores de pose (ResNet-18 que lee posicion y orientacion de la pieza en un fotograma de 96x96): `pose.pt`, entrenado con unos 23 k fotogramas de demostraciones, y `pose_synth.pt`, entrenado con esos fotogramas mas 100 k renders sinteticos de estados aleatorios, lo que reduce los errores de lazo cerrado mayores de 10 px del 31 % al 0 % de los fotogramas. Las politicas PPO son un actor-critico de 2 x 256 unidades con tanh, entrenado solo con recompensa y sin datos de experto durante 30 M de pasos; `ppo_dr.pt` repite ese entrenamiento con aleatorizacion de dominio (friccion, ganancias del controlador PD, inercia, centro de gravedad). Un experimento adicional, `dp_state_noisy.pt`, entrena Diffusion Policy con poses corrompidas con ruido gaussiano y se documenta como resultado negativo.

## Capacidades

- Control de manipulacion Push-T a partir de observaciones de estado (pose de la pieza y del empujador).
- Control a partir de imagenes de 96x96 mediante el estimador de pose mas una politica sobre estado (arquitectura modular), o directamente con Diffusion Policy de imagen.
- Prediccion de chunks de accion de 16 pasos en dos dimensiones.
- Aprendizaje por imitacion con metodos generativos (difusion y flow matching) capaces de representar politicas multimodales.
- Aprendizaje por refuerzo con PPO sin datos de experto.
- Robustez a cambios de fisica mediante aleatorizacion de dominio en el caso `ppo_dr.pt`.
- No soporta generacion de texto, tool calling, uso de agentes ni capacidades multilingues.

## Casos de uso

- Investigacion comparativa de imitacion frente a refuerzo: los checkpoints permiten reproducir la tabla comparativa sobre 100 episodios con semillas 100000-100099 para evaluar politicas BC, difusion, flow matching y PPO en condiciones identicas.
- Estudio de estimacion de estado desde imagen: usar `pose_synth.pt` junto con `dp_state.pt` como pipeline modular para medir cuanto pierde el control al sustituir el estado verdadero por una pose estimada.
- Analisis de robustez y sim-a-real: `ppo_dr.pt` frente a `ppo_fixed.pt` sirve para cuantificar el coste de no aleatorizar la fisica; en la caja de fisica aleatorizada el primero mantiene un 95 % de exito y el segundo cae al 31 %, y en la caja ampliada 71 % frente a 18 %.
- Banco de pruebas de politicas generativas: `dp_state.pt` y `fm_state.pt` comparten codificador y U-Net, por lo que permiten aislar el efecto del objetivo de entrenamiento (prediccion de ruido frente a flow matching) manteniendo constante el resto de la arquitectura.
- Docencia y practicas de robotica: implementaciones desde cero y de baja dimension (0,14 M a 89 M de parametros) que caben en una GPU de consumo y se entrenan en tiempos razonables.
- Estudio de fallos de diseÃ±o de recompensas: `ppo_original.pt` frente a `ppo_fixed.pt` muestra como una recompensa que premia permanecer cerca del umbral de exito puede producir politicas que no completan la tarea (1 % frente a 100 % de exito).
- Generacion de datos sinteticos de entrenamiento: la receta de `pose_synth.pt` (100 k renders de estados aleatorios) es replicable para mejorar estimadores de pose en otros entornos con simulador.

## Benchmarks y rendimiento

100 episodios retenidos por metodo (semillas 100000-100099, no vistas en entrenamiento), maximo 300 pasos de entorno. Score = maxima cobertura / 0,95 a lo largo del episodio, truncado a 1; exito = cobertura > 95 %.

| Fichero | Metodo | Observacion | Parametros | Score medio [IC 95 %] | Exito [IC 95 %] |
|---|---|---|---|---|---|
| `bc_mlp.pt` | BC-MLP | estado | 0,8 M | 0,430 [0,372, 0,489] | 0 % [0, 4] |
| `dp_state.pt` | Diffusion Policy | estado | 63 M | 0,939 [0,898, 0,971] | 34 % [26, 44] |
| `dp_image.pt` | Diffusion Policy | imagen | 89 M | 0,733 [0,683, 0,783] | 6 % [2, 16] (50 episodios) |
| `fm_state.pt` | Flow Matching | estado | 63 M | 0,909 [0,855, 0,956] | 44 % [35, 54] |
| `pose.pt` + `dp_state.pt` | Estimador de pose y Diffusion Policy (modular) | imagen | 11 M + 63 M | 0,833 [0,769, 0,894] | 39 % [30, 49] |
| `pose_synth.pt` + `dp_state.pt` | Estimador v2 y Diffusion Policy | imagen | 11 M + 63 M | 0,934 [0,890, 0,969] | 37 % [28, 47] |
| `dp_state_noisy.pt` | Diffusion Policy con poses ruidosas | estado | 63 M | 0,890 [0,847, 0,926] | 15 % [9, 23] |
| `ppo_original.pt` | PPO, recompensa original | estado | 0,14 M | 0,886 [0,872, 0,897] | 1 % [0, 5] |
| `ppo_fixed.pt` | PPO, recompensa corregida | estado | 0,14 M | 1,000 [1,000, 1,000] | 100 % [96, 100] |
| `ppo_dr.pt` | PPO, recompensa corregida y aleatorizacion de dominio | estado | 0,14 M | 1,000 [1,000, 1,000] | 100 % [96, 100] |

Robustez frente a cambios de la fisica del simulador (100 episodios por caja):

| Exito | Nominal | Aleatorizada | Caja ampliada |
|---|---|---|---|
| `ppo_dr.pt` | 100 % | 95 % | 71 % |
| `ppo_fixed.pt` | 100 % | 31 % | 18 % |
| `fm_state.pt` | 44 % | 43 % | 29 % |
| `dp_state.pt` | 34 % | 36 % | 29 % |
| `bc_mlp.pt` | 0 % | 1 % | 0 % |

Intervalos de score por bootstrap y de exito por Wilson. Una semilla de entrenamiento por metodo.

## Requisitos de hardware

- Los modelos no son de lenguaje: el presupuesto de memoria es pequeno. El mayor checkpoint (`dp_image.pt`, 89 M de parametros) ocupa del orden de 350 MB en fp32 y la mitad en fp16; el repositorio completo pesa 1,2 GB.
- El checkpoint mas ligero (`ppo_original.pt`, 0,14 M de parametros) es de unos 0,6 MB, por lo que la inferencia es trivial en CPU.
- Cualquier GPU de consumo reciente (GTX 1650, RTX 3060, RTX 4090) puede ejecutar inferencia y entrenamiento de estos modelos; Diffusion Policy requiere 16 pasos DDIM y Flow Matching 10 pasos Euler por accion, lo que domina el coste de inferencia frente al reenvio de la red.
- No se han publicado datos de latencia ni de throughput en la informacion disponible.
- Opciones de despliegue: los checkpoints son de PyTorch y el codigo de referencia vive en el repositorio de GitHub; no se mencionan exportaciones a ONNX, llama.cpp, vLLM ni similares (no aplicables a este tipo de modelo).

## Comparativa con modelos similares

| Modelo | Parametros | Observacion | Exito en Push-T (100 episodios) | Licencia |
|---|---|---|---|---|
| PPO (este repo, `ppo_fixed.pt`) | 0,14 M | estado | 100 % | MIT |
| Flow Matching (este repo, `fm_state.pt`) | 63 M | estado | 44 % | MIT |
| Diffusion Policy (este repo, `dp_state.pt`) | 63 M | estado | 34 % | MIT |
| BC-MLP (este repo, `bc_mlp.pt`) | 0,8 M | estado | 0 % | MIT |

No se dispone de datos de benchmarks de Diffusion Policy oficial ni de otros repositorios comparables en la informacion proporcionada, por lo que la comparativa se limita a los checkpoints del propio repositorio.

## Limitaciones y advertencias

- Dominio muy restringido: las politicas solo actuan en el entorno Push-T; no generalizan a otras tareas ni a otros robots sin reentrenamiento.
- Una sola semilla de entrenamiento por metodo: los intervalos de confianza recogen la variabilidad de la evaluacion, no la de la semilla de entrenamiento.
- `ppo_fixed.pt` sobreajusta al simulador: cae al 31 % de exito con fisica aleatorizada y al 18 % en la caja ampliada.
- `ppo_dr.pt` generaliza dentro de su rango de entrenamiento (95 %) pero no extrapola a la caja ampliada (71 %).
- `dp_image.pt` se evaluo solo con 50 episodios y su intervalo de exito es amplio [2, 16] %.
- Los metodos basados en imitacion tienen un techo bajo en exito estricto (34-44 %) pese a obtener scores medios cercanos a 0,9: consiguen acercarse al objetivo sin superar el umbral del 95 % de cobertura.
- `dp_state_noisy.pt` no cumple su hipotesis: la augmentacion con ruido reduce la precision (15 % de exito frente a 34 % con pose verdadera).
- Riesgo de alucinacion no aplica: no es un modelo generativo de lenguaje. El riesgo analogo es la deriva en lazo cerrado por errores acumulados del estimador de pose.
- La licencia MIT permite uso comercial y modificacion, pero el modelo depende del simulador Push-T, cuyas condiciones de uso deben revisarse por separado.
- La model card no especifica sesgos, idiomas ni cuantizaciones, y el contenido de la documentacion de fisica y evaluacion queda parcialmente cortado en la ultima seccion de robustez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hre4ka/pusht-policies
- Codigo y documentacion de entrenamiento: https://github.com/AndrewHrechyn/pusht-policies
- Seccion de experimentos de seguimiento (mas datos para el estimador, ruido para la politica): https://github.com/AndrewHrechyn/pusht-policies#follow-up-more-data-for-the-estimator-noise-for-the-policy
- Explicacion del fallo de PPO con la recompensa original: https://github.com/AndrewHrechyn/pusht-policies#why-the-original-ppo-failed
- Fisica del simulador: https://github.com/AndrewHrechyn/pusht-policies/blob/main/src/pusht_policies/physics.py
- Script de evaluacion con fisica modificada: https://github.com/AndrewHrechyn/pusht-policies/blob/main/scripts/eval_physics.py
- Figura de robustez: https://huggingface.co/Hre4ka/pusht-policies/resolve/main/assets/physics_robustness.png
