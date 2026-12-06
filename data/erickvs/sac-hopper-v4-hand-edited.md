# erickvs/sac-Hopper-v4-hand-edited

## Resumen

Este modelo es una política de aprendizaje por refuerzo (SAC, Soft Actor-Critic) para el entorno `Hopper-v4` de MuJoCo, publicada por el usuario erickvs. No se trata de un modelo de lenguaje, sino de una red neuronal de control entrenada con Stable-Baselines3 que aprende a hacer saltar y mantener en pie un robot bípedo simulado. Su particularidad es que no fue reentrenada: parte de `sb3/sac-Hopper-v3` del RL Baselines3 Zoo y sus pesos fueron editados directamente (weight editing) por agentes de IA para corregir un fallo de comportamiento.

El problema que resuelve es concreto: la política original del zoo cae en el 98,4% de los episodios sobre la versión actual de MuJoCo, casi siempre alrededor del paso 300, porque percibe su propia velocidad por debajo de la real y acelera hasta desestabilizarse. La versión editada modifica 809 números de la red para que perciba más velocidad y module su ritmo, logrando cero caídas en 2.000 episodios de prueba.

Es relevante como demostración de una técnica emergente: edición quirúrgica de pesos guiada por agentes de IA en lugar de reentrenamiento, con verificación sobre conjuntos de semillas retenidas. El repositorio ocupa 0,0 GB y se distribuye bajo licencia MIT, lo que facilita su inspección y reproducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política SAC (Stable-Baselines3), perceptrón multicapa |
| Parámetros totales | no disponible (el autor menciona 809 números modificados, no el total) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control con observaciones de estado, no texto) |
| Tipos de cuantización | no disponible (pesos de política RL; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de control, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos cargables vía Stable-Baselines3; el repo no detalla extensión) |

## Arquitectura y entrenamiento

La política es una red SAC estándar de Stable-Baselines3 para `Hopper-v4`, un entorno de control continuo con observaciones del estado del robot (posiciones, velocidades, contacto) y acciones de par articular. El modelo base `sb3/sac-Hopper-v3` procede del RL Baselines3 Zoo y fue entrenado originalmente para una versión anterior del entorno.

La innovación no está en el entrenamiento sino en la post-edición: agentes de IA (Claude Opus 5.5, Claude Fable 5.1 y Claude Haiku 5.5, según la model card) analizaron 15.000 episodios de referencia, identificaron que la red infravalora su velocidad y editaron directamente 809 pesos para incrementar la velocidad percibida en +0,3 m/s, entre otros ajustes. Todo el proceso se completó en 36 minutos en un portátil Apple M5 Max, sin reentrenamiento, y la edición se validó sobre 1.000 semillas retenidas y 2.000 semillas no vistas.

## Capacidades

- Control continuo de un robot bípedo simulado en `Hopper-v4`: locomoción hacia delante manteniendo el equilibrio.
- Estabilidad sostenida: cero caídas en 2.000 episodios con acciones deterministas.
- Robustez ante ruido de arranque: soporta 10 veces el ruido de inicio por defecto sin caer.
- Episodios largos: mantiene el equilibrio durante 3.000 pasos (frente a los 1.000 por defecto).
- Velocidad de avance de 2,66 m/s, ligeramente superior a la del modelo TD3 de referencia.
- No soporta tool calling, agentes multi-paso, multilingüismo ni modalidades de texto, visión o audio: es una política de control, no un modelo generativo.

## Casos de uso

- Investigación en aprendizaje por refuerzo: servir como política de referencia corregida para comparar algoritmos SAC, TD3 y TQC sobre `Hopper-v4` en versiones actuales de MuJoCo, donde el zoo original falla.
- Estudio de weight editing: caso reproducible de cómo editar pesos de una red RL sin reentrenar, útil para docencia y para validar herramientas como WSP Lab.
- Benchmark de robustez: emplear las pruebas con ruido de arranque multiplicado por 10 y episodios de 3.000 pasos como test estándar de estabilidad de políticas bípedas.
- Baseline en pipelines de evaluación: integrarse en scripts de Gymnasium/Stable-Baselines3 para medir retorno medio y tasa de caídas de nuevos agentes.
- Demostración de auditoría de modelos: el flujo de selección sobre semillas retenidas y puntuación final sobre semillas no vistas sirve como plantilla de validación estadística.
- Reproducción de resultados: cargar el modelo con Stable-Baselines3 y verificar el retorno de 3.654 sobre las semillas 2.000.000 a 2.000.499, tal como documenta el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 2.000 episodios de `Hopper-v4` (semillas 2.000.000 a 2.001.999, acciones deterministas):

| Modelo | Retorno medio | Caídas | Velocidad de avance |
|---|---|---|---|
| Este modelo | 3.654 | 0% | 2,66 m/s |
| `sb3/td3-Hopper-v3` | 3.535 | 0% | 2,54 m/s |
| `sb3/tqc-Hopper-v3` | 3.328 | 34,6% | 2,67 m/s |
| `sb3/sac-Hopper-v3` sin editar | 1.171 | 98,4% | 2,68 m/s |

Diferencias pareadas con intervalos bootstrap del 95%: +2.483 frente al SAC sin editar (+2.467 a +2.497) y +119 frente a TD3 (+118 a +119), ganando en los 2.000 episodios.

Pruebas de robustez sobre 500 semillas no usadas durante la edición:

| Prueba | Este modelo | TD3 | SAC sin editar |
|---|---|---|---|
| Ruido de arranque x10 | 3.645, sin caídas | 3.530, sin caídas | 1.376, 93% caídas |
| Episodios de 3.000 pasos | 11.273, sin caídas | 10.902, sin caídas | 1.314, 98% caídas |

El model-index declara `mean_reward` de 3.654,03 +/- 4,45, marcado como no verificado (`verified: false`).

## Requisitos de hardware

- VRAM estimada: mínima; la política es una red pequeña de control, ejecutable en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. El autor completó todo el proceso de edición en un Apple M5 Max.
- Cabe en cualquier GPU de consumo y en la mayoría de entornos sin acelerador.
- Opciones de despliegue: Stable-Baselines3 (carga directa de la política), Gymnasium para el entorno `Hopper-v4` y MuJoCo como simulador físico.
- Latencia y throughput: no documentados; al ser una política de inferencia por paso, la latencia por acción es de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Retorno medio | Caídas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | SAC editado | 3.654 | 0% | MIT | Hugging Face |
| `sb3/td3-Hopper-v3` | TD3 | 3.535 | 0% | MIT (zoo) | Hugging Face |
| `sb3/tqc-Hopper-v3` | TQC | 3.328 | 34,6% | MIT (zoo) | Hugging Face |
| `sb3/sac-Hopper-v3` | SAC | 1.171 | 98,4% | MIT (zoo) | Hugging Face |

## Limitaciones y advertencias

- Específico del entorno `Hopper-v4`: no generaliza a otras tareas de control ni a versiones distintas de MuJoCo sin reevaluación.
- Los resultados son declarados por el autor y el campo `verified` del model-index es `false`; no hay revisión independiente publicada.
- La edición de pesos puede introducir comportamientos frágiles fuera del rango de semillas y condiciones probadas; el autor solo valida sobre 500 semillas retenidas y 2.000 no vistas.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico.
- Riesgo de sobreajuste a las condiciones del simulador: el rendimiento en un robot físico no está evaluado.
- La licencia MIT permite uso comercial, pero la model card advierte que es una versión no oficial del modelo del zoo y que la herramienta WSP Lab está en fase de prototipo.
- El repositorio ocupa 0,0 GB, lo que sugiere que los pesos pueden no estar incluidos o son de tamaño despreciable; conviene verificar la integridad de los archivos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erickvs/sac-Hopper-v4-hand-edited
- Modelo base: https://huggingface.co/sb3/sac-Hopper-v3
- WSP Lab (herramienta de edición de pesos): https://wsp-lab.ai/
- Vídeo explicativo: https://huggingface.co/erickvs/sac-Hopper-v4-hand-edited/resolve/main/videos/explainer.mp4
- Vídeo comparativo semilla 2.000.000: https://huggingface.co/erickvs/sac-Hopper-v4-hand-edited/resolve/main/videos/original_vs_edited_seed_2000000.mp4
- Vídeo comparativo con TD3 semilla 2.000.001: https://huggingface.co/erickvs/sac-Hopper-v4-hand-edited/resolve/main/videos/original_edited_td3_seed_2000001.mp4
