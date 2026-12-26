# ITRolf/rl_course_vizdoom_health_gathering_supreme

## Resumen

`ITRolf/rl_course_vizdoom_health_gathering_supreme` es un modelo de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario ITRolf como artefacto de un curso de RL, y se distribuye a traves de Hugging Face Hub con la libreria Sample-Factory 2.0.

No es un modelo de lenguaje: no genera texto ni codigo. Su funcion es aprender una politica de control (agente) capaz de navegar el escenario de ViZDoom recogiendo botiquines de salud para maximizar la recompensa acumulada. El interes practico reside en que sirve como referencia reproducible de un pipeline completo de entrenamiento (entorno, algoritmo, checkpoint y evaluacion) en un problema de control visual con observaciones en forma de imagen.

El artefacto ocupa aproximadamente 0,1 GB en el repositorio y las unicas metricas publicadas son las declaradas por el autor en la model-index: una recompensa media de 11.30 +/- 5.64 (sin verificacion externa). No se documentan arquitectura de red, numero de parametros, ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica neuronal entrenada con APPO en Sample-Factory 2.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample-Factory (sin documentar en detalle); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El entrenamiento emplea APPO, una variante asincrona de PPO implementada en Sample-Factory 2.0. Los agentes APPO generan experiencias en paralelo en multiples instancias del entorno y sincronizan periodicamente con una politica central, lo que permite escalar el numero de pasos de entorno sin sacrificar la estabilidad de PPO. La politica recibe observaciones del entorno ViZDoom (`doom_health_gathering_supreme`), es decir, fotogramas del juego, típicamente procesados por una red convolucional, aunque la model card no especifica la topologia exacta ni el numero de capas y filtros.

No se documentan hiperparametros concretos, numero total de pasos de entorno, ni detalles de preprocesado. La recompensa reportada (11.30 +/- 5.64) es la metrica de evaluacion declarada por el autor, no verificada. No consta uso de RLHF, DPO ni tecnicas de alineacion, algo ajeno a este tipo de modelos de RL.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme` mediante politica aprendida por refuerzo.
- Procesamiento de observaciones visuales del juego como entrada de la politica.
- Maximizacion de recompensa orientada a recoger objetos de salud en el escenario.
- Compatibilidad con las utilidades de Sample-Factory (`enjoy`, `train`) para evaluar y reanudar el entrenamiento.
- Publicacion y descarga a traves del Hugging Face Hub via `sample_factory.huggingface.load_from_hub`.
- No ofrece generacion de texto, codigo, tool calling, agentes basados en lenguaje, vision general ni capacidades multilingues.

## Casos de uso

- Docencia en cursos de aprendizaje por refuerzo: el checkpoint permite reproducir y analizar la curva de aprendizaje de APPO en un entorno visual concreto sin necesidad de entrenar desde cero.
- Experimentacion con ViZDoom: investigadores pueden usar este modelo como baseline para comparar politicas en el escenario `health_gathering_supreme`.
- Reanudacion de entrenamiento: el script `train` con `--restart_behavior=resume` permite continuar la optimizacion desde este checkpoint para explorar hiperparametros o mejoras del entorno.
- Estudio de estabilidad de politicas: la varianza alta de recompensa (11.30 +/- 5.64) lo convierte en un caso util para analizar sensibilidad de la politica y calidad de la evaluacion.
- Integracion en pipelines de RL con Sample-Factory: sirve como ejemplo de descarga, carga y evaluacion remota mediante Hugging Face Hub.
- Comparacion de algoritmos: uso como referencia para contrastar APPO frente a PPO sincrono u otras variantes en el mismo entorno.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index (no verificados):

| Algoritmo | Entorno / Dataset | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 11.30 +/- 5.64 |

No se han publicado resultados adicionales ni comparativas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamano del repo es 0,1 GB, pero no se detalla la arquitectura de red ni el requisito exacto de inferencia).
- GPU recomendadas: no disponible en la informacion; la carga y evaluacion de un checkpoint de este tamano es viable en GPU de consumo tipo RTX 3060/4090, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: previsiblemente si por el tamano del artefacto (0,1 GB), sin datos oficiales.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), Hugging Face Hub para carga/descarga, integracion con TensorBoard segun los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de RL publicados para `doom_health_gathering_supreme` que permitan una comparativa contrastada.

## Limitaciones y advertencias

- No hay licencia declarada: no se puede asumir uso comercial permitido; hay que consultar con el autor antes de utilizarlo en produccion o distribucion.
- No es un modelo de lenguaje ni un modelo generativo general: su uso esta restringido al entorno ViZDoom para el que fue entrenado.
- La metrica publicada (11.30 +/- 5.64) es la declarada por el autor y no ha sido verificada externamente; la varianza considerable sugiere rendimiento inestable.
- No se documentan arquitectura, hiperparametros, pasos de entrenamiento ni composicion de datos, lo que limita la reproducibilidad.
- La recompensa es modesta y podria no representar una politica altamente competente en el entorno; no hay evidencia de convergencia optima.
- El idioma y los sesgos no son aplicables como en un LLM, pero no hay informes de evaluacion adicionales.
- Riesgo de que la carga falle o requiera ajustes por depender de la version concreta de Sample-Factory y del entorno ViZDoom.

## Enlaces

- Hugging Face: https://huggingface.co/ITRolf/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Documentacion de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- Documentacion de APPO en Sample-Factory: no disponible en la informacion proporcionada.
