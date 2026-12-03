# Hanbaike/doom-health-gathering-supreme

## Resumen

`Hanbaike/doom-health-gathering-supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de navegacion y recogida de botiquines en primera persona. Lo publica el usuario Hanbaike en Hugging Face y se distribuye como un experimento de Sample-Factory 2.0, la libreria de RL asincrona de Alex Petrenko. No es un modelo de lenguaje: no procesa ni genera texto, sino que aprende una politica de acciones a partir de observaciones visuales del juego.

El interes de la ficha es acotado: se trata de una politica entrenada para un unico entorno de benchmark, con un resultado declarado de recompensa media de 12,85 (desviacion de 5,85) sobre `doom_health_gathering_supreme`. No hay informacion sobre arquitectura de red, numero de parametros, contexto, idiomas ni licencia, y el repositorio ocupa 0,0 GB, lo que sugiere que los pesos pueden no estar realmente subidos o que el artefacto es minimo.

Por su naturaleza, este modelo es relevante para quien quiera reproducir o continuar un entrenamiento de RL con Sample-Factory en ViZDoom, no para aplicaciones de NLP, vision general o agentes conversacionales. Cualquier uso fuera de ese entorno requiere reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de RL entrenada con APPO; arquitectura de red no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observaciones por paso del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,0 GB; se carga via `sample_factory.huggingface.load_from_hub`) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asincrona de PPO implementada en Sample-Factory 2.0 que desacopla la recoleccion de experiencia (workers) del calculo de gradientes (learner). La politica consume observaciones del entorno ViZDoom `doom_health_gathering_supreme`, un escenario en el que el agente debe navegar por un mapa y recoger botiquines para sobrevivir; la red suele combinar un extractor convolucional para el frame y una cabeza de politica/valor, aunque la model card no detalla la configuracion concreta (capas, canales, tamaños de frame, recompensa conformada).

No se especifican en la informacion disponible el numero de pasos de entorno, la composicion del dataset (aqui la experiencia se genera por interaccion, no hay corpus), ni si se aplicaron tecnicas adicionales como reward shaping, curiosidad o normalizacion de observaciones. La model card solo indica que el modelo puede reanudarse con `--restart_behavior=resume` y un `--train_for_env_steps` alto, lo que sugiere que el entrenamiento puede continuar desde el checkpoint publicado.

## Capacidades

- Control de agente en el entorno `doom_health_gathering_supreme` de ViZDoom: seleccion de acciones discretas a partir de observaciones visuales.
- Aprendizaje por refuerzo asincrono con APPO: soporta reanudacion de entrenamiento y despliegue con el script `enjoy` de Sample-Factory.
- Navegacion y recogida de objetos en un escenario 3D en primera persona (segun el nombre del entorno).
- Integracion con el ecosistema Sample-Factory 2.0 y carga desde Hugging Face Hub mediante `load_from_hub`.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural, vision general fuera del entorno ni capacidades multilingues.
- No dispone de modo thinking, audio ni generacion de texto.

## Casos de uso

- Reproduccion de benchmarks de RL: cargar el checkpoint y ejecutar `enjoy` para verificar la recompensa media declarada (12,85) en `doom_health_gathering_supreme` y comparar con otras politicas APPO.
- Entrenamiento continuado: reanudar el entrenamiento con `--restart_behavior=resume` para explorar variaciones de hiperparametros o mayor numero de pasos de entorno, partiendo de una politica ya entrenada.
- Investigacion en ViZDoom: usar el agente como linea base en estudios de navegacion y recogida de objetos en entornos 3D en primera persona.
- Docencia y practicas de RL: ejemplo minimo de flujo completo (descarga desde Hub, evaluacion, reentrenamiento) con Sample-Factory 2.0 para quienes aprenden RL profundo.
- Pruebas de infraestructura de entrenamiento asincrono: validar pipelines de workers/learner de Sample-Factory con un entorno ligero y una politica ya entrenada.
- Comparacion de algoritmos: servir como referencia APPO frente a otras variantes (PPO, IMPALA) en el mismo entorno, midiendo recompensa media y varianza.
- No es adecuado para atencion al cliente, generacion de codigo, analisis de documentos ni ninguna tarea de NLP, ya que no procesa lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,85 +/- 5,85 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no conocerse la arquitectura ni el tamaño de los pesos, no puede estimarse. El repo ocupa 0,0 GB, lo que impide calcular requisitos.
- GPU recomendadas: no disponible. Para RL en ViZDoom con Sample-Factory, una GPU consumer moderna (RTX 3060 o superior) suele bastar para inferencia, pero no hay dato confirmado para este checkpoint.
- Cabe en GPU consumer: probablemente si, dado el tamaño tipico de politicas para ViZDoom, pero no confirmado por la informacion disponible.
- Opciones de despliegue: Sample-Factory 2.0 (`sample_factory.huggingface.load_from_hub` para descarga y scripts `enjoy`/`train`). No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Metrica declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hanbaike/doom-health-gathering-supreme | APPO (Sample-Factory) | doom_health_gathering_supreme | mean_reward 12,85 +/- 5,85 | no disponible | Hugging Face |
| Otras politicas APPO en Sample-Factory | APPO | mismos entornos ViZDoom | no disponible en esta busqueda | segun repositorio | Hugging Face / GitHub |
| Politicas PPO/IMPALA en ViZDoom | PPO / IMPALA | doom_health_gathering_supreme | no disponible en esta busqueda | segun repositorio | literatura y repos publicos |

No se dispone de datos comparativos verificados en la informacion proporcionada; la comparativa queda limitada a la categoria (agentes RL para ViZDoom con Sample-Factory).

## Limitaciones y advertencias

- Especifico de un unico entorno: la politica solo es valida para `doom_health_gathering_supreme`; no generaliza a otros mapas, juegos o tareas sin reentrenamiento.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; hay que contactar con el autor o consultar el repositorio antes de un uso productivo.
- Resultado no verificado: el model-index marca `verified: false`; la recompensa media de 12,85 con desviacion 5,85 indica alta varianza y conviene reproducirla antes de tomarla como referencia.
- Repositorio de 0,0 GB: existe riesgo de que los pesos no esten efectivamente subidos o de que la carga falle; verificar tras la descarga.
- Sin informacion sobre sesgos: al no procesar lenguaje ni datos humanos, no aplican sesgos de NLP, pero si puede heredar sesgos del entorno y de la distribucion de entrenamiento (por ejemplo, sobreajuste a posiciones iniciales).
- Riesgo de sobreajuste al escenario: la politica puede colapsar ante pequenas variaciones de texturas, iluminacion o dinamica del juego.
- Sin soporte de texto, vision general, tool calling ni agentes conversacionales: no debe evaluarse como modelo de lenguaje.
- Caveat de produccion: no hay datos de latencia, throughput ni estabilidad en despliegue; para uso real seria necesario medir el rendimiento en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanbaike/doom-health-gathering-supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- Entorno ViZDoom: https://github.com/mwydmuch/ViZDoom
