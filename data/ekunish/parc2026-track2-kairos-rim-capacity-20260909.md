# ekunish/parc2026-track2-kairos-rim-capacity-20260909

## Resumen

Kairos normal-rim capacity experiment (2026-09-09) es un conjunto de checkpoints de ajuste fino experimental derivados de ACERobotics/kairos-4B-robot-LIBERO-plus, un modelo de robotica de 4.000 millones de parametros orientado a tareas de manipulacion en el benchmark LIBERO. Lo publica el usuario ekunish, no los autores originales, y se distribuye con licencia Apache-2.0. El objetivo del experimento es evaluar si un ajuste fino con trayectorias de agarre scriptadas mejora la capacidad del modelo para ejecutar tareas concretas de grasping.

El ajuste se realizo sobre 100 trayectorias scriptadas de agarre en el borde normal (50 por tarea, indices de tarea LIBERO 23 y 34, 21.290 fotogramas en total). Se actualizaron los parametros del DiT de video y de accion, mientras que el VAE y el codificador de lenguaje permanecieron congelados. El autor califica explicitamente los checkpoints como artefactos de investigacion no validados, sin mejoras demostradas y no listos para enviarse como ZIP de competicion.

La relevancia de esta ficha es acotada: se trata de un experimento de ablacion reproducible mas que de un modelo desplegable. Los resultados publicados en la propia model card muestran un rendimiento inferior al modelo base en las mismas condiciones de GPU, lo que convierte este repositorio en material de referencia para estudiar el efecto del ajuste fino en politicas roboticas, no en una opcion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para video y accion sobre modelo base de robotica; VAE y codificador de lenguaje congelados durante el ajuste |
| Parametros totales | 4B (heredados del modelo base kairos-4B-robot-LIBERO-plus) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos de evaluacion en BF16; estado de entrenamiento en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, BF16) y PyTorch pickle (training_state.pt, FP32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ACERobotics/kairos-4B-robot-LIBERO-plus, que combina un DiT de video y un DiT de accion con un VAE y un codificador de lenguaje. En este experimento solo se actualizaron los parametros de los dos DiT (video y accion); el VAE y el codificador de lenguaje se mantuvieron congelados. El ajuste se realizo con 100 trayectorias scriptadas de agarre normal-rim, 50 por cada una de las tareas LIBERO con indices 23 y 34, sumando 21.290 fotogramas.

Los hiperparametros documentados son: batch efectivo de 80, optimizador AdamW, learning rates de 3e-5 para accion y 7.5e-6 para video, y semilla 20260909. La revision del modelo base empleada es 0acc24a753e005683e35cf73c3d33f7e3fd4723a. No se documentan tecnicas adicionales de RLHF, DPO ni decodificacion especulativa. El repositorio incluye training_state.pt con pesos exactos de reanudacion en FP32, estado del optimizador, scheduler, sampler y estados RNG, lo que permite reproducir el entrenamiento.

## Capacidades

- Generacion de acciones roboticas para tareas de manipulacion del benchmark LIBERO, en concreto las tareas 23 y 34.
- Generacion de video condicionado (DiT de video) como parte del pipeline del modelo base.
- Ejecucion de agarres en el borde normal (normal-rim grasp) sobre estados iniciales de entrenamiento y controles limpios de tarea.
- Reanudacion exacta de entrenamiento gracias al estado FP32 incluido en training_state.pt.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue.
- No se documentan capacidades de vision general, audio ni modo thinking.

## Casos de uso

- Reproduccion de experimentos de ajuste fino en robotica: el repositorio incluye el estado completo de entrenamiento (optimizador, scheduler, sampler, RNG), lo que permite reanudar exactamente el proceso y comparar variantes de hiperparametros.
- Estudio de transferencia en tareas de grasping: sirve para analizar como 100 trayectorias scriptadas afectan a la politica de agarre en las tareas LIBERO 23 y 34, comparando con el modelo base.
- Ablacion de congelacion de modulos: al mantener VAE y codificador de lenguaje congelados, el checkpoint permite aislar el efecto del ajuste exclusivo de los DiT de video y accion.
- Referencia metodologica para competiciones de robotica: el autor documenta explicitamente que no es un ZIP listo para competicion, por lo que es util como ejemplo de que artefactos publicar y cuales no en un envio.
- Analisis de degradacion por sobreajuste: los resultados (1/20 frente a 3/20 en estados de entrenamiento) permiten estudiar como un ajuste con pocos datos puede reducir el rendimiento respecto al base.
- Verificacion de integridad de artefactos: FILES.json con hashes permite validar la cadena de custodia de pesos y estados en pipelines de investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los del primer paso equivalente en datos, comparados con el modelo base en la misma GPU:

| Metrica | Checkpoint ajustado | Modelo base |
|---|---|---|
| Exito sin colision en estados iniciales de entrenamiento | 1/20 | 3/20 |
| Exito en controles limpios de tarea | 5/8 | 6/8 |

El autor indica que los checkpoints posteriores deben evaluarse por separado y que estas cifras no son puntuaciones oficiales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4B parametros en BF16 el peso ronda los 8 GB, mas el VAE y el codificador de lenguaje del pipeline completo.
- GPU recomendadas: no disponible; el autor solo menciona comparaciones realizadas "en la misma GPU" sin especificar modelo.
- Cabe en GPU de consumo: probablemente si en tarjetas con 16-24 GB para los pesos en BF16, aunque el pipeline completo de video y accion puede requerir mas memoria; no confirmado por el autor.
- Opciones de despliegue: no documentadas; al ser un modelo de robotica con DiT de accion, no es compatible directamente con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ekunish/parc2026-track2-kairos-rim-capacity-20260909 | 4B | no disponible | 1/20 y 5/8 en las pruebas del autor | Apache-2.0 | Publico en HF, 0 descargas |
| ACERobotics/kairos-4B-robot-LIBERO-plus (base) | 4B | no disponible | 3/20 y 6/8 en las mismas pruebas | Apache-2.0 | Publico en HF |
| Otros modelos de robotica LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es contra el propio modelo base, que supera al checkpoint ajustado en ambas metricas publicadas. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que estos checkpoints son artefactos de investigacion, no mejoras validadas y no estan listos para enviarse como ZIP de competicion.
- El rendimiento medido es inferior al modelo base: 1/20 frente a 3/20 en estados iniciales de entrenamiento y 5/8 frente a 6/8 en controles limpios.
- Los resultados corresponden solo al primer paso equivalente en datos; los checkpoints posteriores no han sido evaluados y no deben asumirse mejores.
- El ajuste se limita a dos tareas LIBERO (indices 23 y 34) y a 100 trayectorias scriptadas, por lo que la generalizacion a otras tareas no esta demostrada.
- training_state.pt es un pickle de PyTorch y solo debe cargarse desde una revision de confianza; implica riesgo de ejecucion de codigo arbitrario si se obtiene de fuentes no verificadas.
- No se documentan sesgos, comportamiento multilingue ni limites de contexto; al ser un modelo de robotica, estas categorias no aplican de forma directa.
- La licencia Apache-2.0 permite uso comercial, pero el estado no validado del checkpoint desaconseja cualquier despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekunish/parc2026-track2-kairos-rim-capacity-20260909
- Modelo base: https://huggingface.co/ACERobotics/kairos-4B-robot-LIBERO-plus
- Revision del modelo base: 0acc24a753e005683e35cf73c3d33f7e3fd4723a
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
