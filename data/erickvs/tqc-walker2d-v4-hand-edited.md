# erickvs/tqc-Walker2d-v4-hand-edited

## Resumen

`erickvs/tqc-Walker2d-v4-hand-edited` es un agente de aprendizaje por refuerzo para la tarea `Walker2d-v4` de MuJoCo, derivado del modelo `sb3/tqc-Walker2d-v3` del RL Baselines3 Zoo. No se ha reentrenado: un conjunto de agentes de IA editó directamente 1.540 pesos de la política mediante la herramienta WSP Lab, un prototipo que permite a agentes modificar pesos de modelos de forma verificable. El autor publica el resultado como una versión "hand-edited" (editada a mano, en este caso por agentes) del agente original.

El problema que resuelve es concreto: el walker original del zoo cae en aproximadamente el 29% de los episodios sobre MuJoCo actual, normalmente al final, cuando las rodillas se doblan progresivamente y el torso baja del límite de altura de 0,8 m. La versión editada reduce esa tasa de caídas al 0,6% y aumenta la recompensa media en unos 500 puntos, sin ningún paso de entrenamiento adicional.

Es relevante ahora porque demuestra una técnica emergente: la edición de pesos guiada por agentes de IA como alternativa al reentrenamiento o al fine-tuning, con un coste de 21 minutos en un único portátil (Apple M5 Max). El modelo tiene licencia MIT y se distribuye en formato de pesos de Stable-Baselines3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (actor-critic TQC, Stable-Baselines3) |
| Parametros totales | no disponible (se editaron 1.540 pesos de la política) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos float32; evaluación de referencia en float64) |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | pesos de Stable-Baselines3 (carga vía `sb3-contrib`); repo de 0.0 GB |

## Arquitectura y entrenamiento

El modelo es un agente TQC (Truncated Quantile Critics) implementado con Stable-Baselines3 y `sb3-contrib`, entrenado originalmente para el entorno `Walker2d-v4` de MuJoCo y publicado en el RL Baselines3 Zoo como `sb3/tqc-Walker2d-v3`. TQC combina un crítico basado en cuantiles truncados con una política actor; la edición afecta únicamente a los pesos de la política, no al crítico ni a los hiperparámetros.

No hubo reentrenamiento ni RLHF/DPO. La innovación técnica es el proceso de edición: doce agentes (Claude Haiku 5.5) analizaron el modelo en paralelo durante 1,5 minutos desde doce ángulos distintos; tres agentes editores (Claude Fable 5.1) trabajaron de forma independiente durante 15 minutos; un auditor (Claude Opus 5.5) eligió la mejor edición sobre 1.000 semillas reservadas y la puntuó sobre 2.000 semillas no vistas. La regla de selección se fijó antes de ejecutar. En total, 21 minutos desde el registro del modelo hasta la puntuación auditada, más 4 minutos de empaquetado y subida.

## Capacidades

- Control motor continuo: locomoción bípeda en `Walker2d-v4` con acciones deterministas.
- Política robusta a ruido inicial: soporta hasta 10 veces el ruido de arranque por defecto con una tasa de caídas del 5,4%.
- Episodios largos: mantiene la estabilidad en episodios de 3.000 pasos (1,0% de caídas), frente al 78% del modelo original.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni visión: es un agente de RL, no un modelo generativo.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en edición de pesos: sirve como caso de referencia reproducible para estudiar si la edición directa de pesos puede sustituir al reentrenamiento en tareas de control continuo.
- Benchmark de robustez en MuJoCo: permite comparar políticas editadas frente a políticas entrenadas (TD3, SAC, TQC) bajo ruido de arranque y horizontes largos.
- Docencia en aprendizaje por refuerzo: ejemplo práctico de cómo una política TQC falla por acumulación de error y cómo se corrige sin gradientes.
- Pruebas de herramientas de edición de modelos: WSP Lab lo usa como demostración de su flujo de investigación, edición y auditoría con agentes.
- Evaluación de estabilidad de controladores: útil para medir la sensibilidad de una política a la aritmética float32 frente a float64 en Stable-Baselines3.
- Reproducción de experimentos: las semillas (2.000.000 a 2.001.999) y los vídeos comparativos permiten replicar la comparación original frente a editado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 2.000 episodios de `Walker2d-v4`, semillas 2.000.000 a 2.001.999, acciones deterministas:

| Modelo | Retorno medio | Caídas | Velocidad |
|---|---|---|---|
| `sb3/td3-Walker2d-v3` | 4.714 | 0% | 3,72 m/s |
| Este modelo | 4.591 | 0,6% | 3,61 m/s |
| `sb3/tqc-Walker2d-v3` sin editar | 4.092 | 29,0% | 3,39 m/s |
| `sb3/sac-Walker2d-v3` | 3.772 | 10,2% | 2,87 m/s |

Diferencias pareadas con intervalos bootstrap del 95%: +499 frente al TQC sin editar (+469 a +528), +819 frente a SAC (+800 a +839) y −124 frente a TD3 (−135 a −114).

Robustez sobre 500 semillas no usadas durante la edición:

| Prueba | Este modelo | TD3 | TQC sin editar |
|---|---|---|---|
| Ruido de arranque ×10 | 4.350, 5,4% caídas | 4.083, 13% caídas | 3.988, 30% caídas |
| Episodios de 3.000 pasos | 14.761, 1,0% caídas | 15.027, 0% caídas | 8.168, 78% caídas |

El model-index declara `mean_reward` de 4.590,90 ± 239,35 sobre `Walker2d-v4`, marcado como no verificado.

## Requisitos de hardware

- VRAM estimada: mínima (política de red pequeña con 1.540 pesos editados); cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; cualquier RTX o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: sí, en todas; también en CPU.
- Despliegue: Stable-Baselines3 con `sb3-contrib`, cargando los pesos del repositorio; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una política de control, la latencia por paso es del orden de microsegundos en CPU.
- Nota: el autor advierte que la aritmética float32 de Stable-Baselines3 puede alterar episodios individuales frente a la evaluación float64 de WSP Lab, aunque no las medias.

## Comparativa con modelos similares

| Modelo | Retorno medio | Caídas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo | 4.591 | 0,6% | MIT | Hugging Face |
| `sb3/td3-Walker2d-v3` | 4.714 | 0% | no disponible | Hugging Face |
| `sb3/tqc-Walker2d-v3` | 4.092 | 29,0% | no disponible | Hugging Face |
| `sb3/sac-Walker2d-v3` | 3.772 | 10,2% | no disponible | Hugging Face |

TD3 sigue por delante en retorno medio y velocidad, pero este modelo supera a TD3 bajo ruido de arranque ×10 (4.350 frente a 4.083).

## Limitaciones y advertencias

- Los resultados son declarados por el autor y están marcados como no verificados en el model-index.
- El modelo solo funciona en `Walker2d-v4`; no es transferible a otras tareas ni entornos.
- La edición se realizó con un prototipo de WSP Lab; el proceso no está publicado como metodología formal.
- La sensibilidad a la aritmética float32 puede producir variaciones en episodios individuales en producción.
- No hay datos sobre sesgos, alucinación ni idiomas porque no es un modelo generativo.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento fuera de las semillas evaluadas.
- La edición se validó sobre 2.000 semillas; no hay evidencia sobre distribuciones de estado distintas a las del entorno estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erickvs/tqc-Walker2d-v4-hand-edited
- Modelo base: https://huggingface.co/sb3/tqc-Walker2d-v3
- WSP Lab (lista de espera): https://wsp-lab.ai/?utm_source=huggingface&utm_medium=model-card&utm_campaign=tqc-walker
- Vídeo explicativo: https://huggingface.co/erickvs/tqc-Walker2d-v4-hand-edited/resolve/main/videos/explainer.mp4
- Vídeo comparativo (semilla 2000011): https://huggingface.co/erickvs/tqc-Walker2d-v4-hand-edited/resolve/main/videos/original_vs_edited_seed_2000011.mp4
- Vídeo comparativo (semilla 2000012): https://huggingface.co/erickvs/tqc-Walker2d-v4-hand-edited/resolve/main/videos/original_edited_td3_seed_2000012.mp4
