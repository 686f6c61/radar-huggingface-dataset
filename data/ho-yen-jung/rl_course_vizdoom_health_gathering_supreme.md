# HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme

## Resumen

`HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario HO-YEN-JUNG en Hugging Face como artefacto de un curso de RL, usando la libreria Sample-Factory 2.0, el framework de alex-petrenko para entrenamiento distribuido de agentes.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una politica neuronal que controla al agente en el escenario de ViZDoom donde debe recoger objetos de salud mientras esquiva ataques. Su relevancia es practica para reproducir experimentos de RL en entornos 3D parcialmente observables y para servir de punto de partida (resume) en entrenamientos adicionales o en ejercicios docentes de comparacion de algoritmos.

El repositorio ocupa 0.4 GB y contiene los pesos y checkpoints del experimento. No se declaran idiomas, licencia ni detalles de arquitectura en la informacion disponible, por lo que varias especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de aprendizaje por refuerzo entrenada con APPO en Sample-Factory; no es un transformer de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entorno de observacion por pasos, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio Sample-Factory de 0.4 GB; pesos y checkpoints de entrenamiento) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory 2.0 (https://github.com/alex-petrenko/sample-factory). APPO combina la optimizacion de politica con proximidad (PPO) con recoleccion de rollouts en multiples workers paralelos, lo que permite escalar el numero de pasos por segundo en entornos como ViZDoom. La model card no detalla la red neuronal concreta (encoder convolucional para la observacion visual, capas recurrentes o fully connected) ni el numero de parametros.

El entorno de entrenamiento es `doom_health_gathering_supreme`, un escenario de ViZDoom en el que el agente debe recoger botiquines para mantener la salud mientras sobrevive al mayor tiempo posible. La model card no indica el numero de pasos de entorno consumidos, la composicion del dataset (en RL no aplica un dataset supervisado) ni si hubo fases adicionales de ajuste. Se dispone unicamente de la metrica final declarada: recompensa media de 9.84 +/- 5.09.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme` mediante politica entrenada con APPO.
- Toma de decisiones secuenciales a partir de observaciones del entorno en cada paso.
- Ejecucion de la politica cargada desde Hugging Face mediante la utilidad `sample_factory.huggingface.load_from_hub`.
- Reanudacion del entrenamiento con `--restart_behavior=resume` para continuar el experimento.
- Evaluacion con el script `enjoy` de Sample-Factory para medir recompensa en el entorno.
- Subida de nuevos checkpoints al Hub con el flag `--push_to_hub`.
- No dispone de generacion de texto, razonamiento sobre lenguaje natural, tool calling, capacidades de vision fuera del entorno de juego ni soporte multilingue.

## Casos de uso

- Reproduccion de experimentos docentes de RL: cargar el modelo con `load_from_hub` y ejecutar `enjoy` sobre `doom_health_gathering_supreme` para obtener una recompensa media comparable con la declarada (9.84 +/- 5.09).
- Punto de partida para ajuste fino en RL: reanudar el entrenamiento con `--restart_behavior=resume` y `--train_for_env_steps` alto para mejorar la politica en el mismo entorno.
- Comparacion de algoritmos en ViZDoom: usar este agente APPO como referencia frente a otros agentes entrenados con PPO o IMPALA en el mismo escenario.
- Validacion de pipelines de entrenamiento distribuido: servir como caso de prueba para verificar la instalacion de Sample-Factory 2.0 y la sincronizacion de workers asincronos.
- Ejercicios de evaluacion de robustez: ejecutar la politica bajo diferentes semillas y medir la varianza de la recompensa, util dados los 5.09 de desviacion declarados.
- Integracion en infraestructura de RL como servicio: almacenar el checkpoint en el Hub y descargarlo automaticamente en entornos de CI para pruebas de regresion de recompensa.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 9.84 +/- 5.09 | no |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.4 GB, por lo que el checkpoint cabe en GPUs consumer de gama media-baja, aunque no se detalla el reparto entre pesos y checkpoints.
- GPU recomendadas: no especificadas por el autor. Por el tamano del repositorio, es viable en GPU consumer como RTX 3060 o superiores, asi como en CPU para inferencia lenta.
- Entorno de ejecucion: ViZDoom requiere renderizado del juego, por lo que conviene un entorno con soporte grafico o modo headless configurado.
- Opciones de despliegue: Sample-Factory 2.0 (`python -m sample_factory.huggingface.load_from_hub`) y los scripts `enjoy` y `train` del propio framework. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | 9.84 +/- 5.09 | no disponible | Hugging Face, 0 descargas |
| Otros agentes ViZDoom de Sample-Factory | APPO / PPO | doom_health_gathering_supreme | no disponible | no disponible | no disponible |
| Implementaciones de referencia de APPO | APPO | ViZDoom | no disponible | no disponible | no disponible |

No se han encontrado modelos comparables con datos publicados en la informacion disponible para ofrecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo especifico de un unico entorno (`doom_health_gathering_supreme`): no generaliza a otros escenarios ni tareas.
- No es un modelo de lenguaje: no procesa ni genera texto, no soporta tool calling ni agentes conversacionales.
- Recompensa media baja y con alta varianza (9.84 +/- 5.09), lo que indica una politica inestable o insuficientemente entrenada.
- Resultados no verificados por el autor (`verified: false` en el model-index).
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas, arquitectura exacta y numero de parametros no disponibles, lo que dificulta auditar el modelo.
- Descargas y likes nulos: sin evidencia de uso o mantenimiento por parte de la comunidad.
- No hay informacion sobre sesgos, alucinacion ni seguridad, propios de un agente de RL en un entorno de juego.

## Enlaces

- Hugging Face: https://huggingface.co/HO-YEN-JUNG/rl_course_vizdoom_health_gathering_supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion Sample-Factory: https://www.samplefactory.dev/
- Guia de Hugging Face en Sample-Factory: https://www.samplefactory.dev/10-huggingface/huggingface/
- ViZDoom: https://vizdoom.cs.put.edu.pl/
