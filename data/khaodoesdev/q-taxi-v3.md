# KhaoDoesDev/q-Taxi-v3

## Resumen

`KhaoDoesDev/q-Taxi-v3` es un agente de aprendizaje por refuerzo basado en Q-learning tabular, entrenado para resolver el entorno `Taxi-v3` de Gymnasium. No es un modelo de lenguaje ni una red neuronal: se trata de una Q-table almacenada en un repositorio de Hugging Face con el pipeline `reinforcement-learning`, publicada por el usuario KhaoDoesDev.

El autor entrenó la Q-table en `Taxi-v4` y la evaluó sin modificaciones en el entorno heredado `Taxi-v3` de Gym, empleando 100 semillas fijas de evaluación. El resultado declarado en el entorno del corrector es de 7,56 ± 2,71 de recompensa media (media menos desviación típica: 4,85; objetivo: 4).

Su relevancia es limitada y de carácter didáctico: sirve como ejemplo mínimo de cómo empaquetar y evaluar un agente tabular en el Hub, y como referencia de compatibilidad entre versiones de entornos Gymnasium/Gym.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (Q-table) |
| Parametros totales | no disponible (Q-table discreta; no se declara su dimension) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de 500 estados y 6 acciones en Taxi-v3) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible; libreria `custom`, tamano del repo 0,0 GB |

## Arquitectura y entrenamiento

El agente emplea Q-learning tabular: una tabla Q que asigna a cada par (estado, accion) un valor de retorno esperado. El entorno `Taxi-v3`/`Taxi-v4` de Gymnasium tiene 500 estados discretos y 6 acciones, de modo que la Q-table resultante es pequena y no requiere red neuronal ni GPU.

Segun la model card, el entrenamiento se realizo en `Taxi-v4` y la evaluacion se hizo sin reentrenar ni ajustar en `Taxi-v3`, usando 100 semillas fijas de evaluacion. No se declaran hiperparametros (tasa de aprendizaje, factor de descuento, politica epsilon, numero de episodios) ni el algoritmo exacto de actualizacion. La innovacion destacable es la verificacion de compatibilidad cruzada entre versiones del entorno.

## Capacidades

- Resolucion del entorno discreto `Taxi-v3` mediante politica derivada de la Q-table.
- Seleccion de accion por estado segun los valores Q aprendidos.
- Evaluacion reproducible con 100 semillas fijas.
- Compatibilidad declarada entre `Taxi-v4` (entrenamiento) y `Taxi-v3` (evaluacion).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo minimo de Q-learning tabular y de evaluacion con semillas fijas en un curso introductorio.
- Verificacion de compatibilidad entre entornos: comprobar como se comporta una Q-table entrenada en `Taxi-v4` al evaluarse en `Taxi-v3`, util para auditar cambios entre versiones de Gymnasium y Gym.
- Pruebas de infraestructura de evaluacion: servir como caso de prueba para pipelines que cargan agentes `custom` desde el Hub y ejecutan rollouts con semillas deterministas.
- Baseline de referencia: comparar agentes tabulares propios frente a una recompensa media conocida (7,56 ± 2,71) antes de pasar a metodos con funcion de valor aproximada.
- Reproduccion de resultados: replicar la evaluacion declarada con las 100 semillas del cuaderno del autor para validar el pipeline de evaluacion.
- Ejemplo de publicacion en el Hub: plantilla para empaquetar un agente de RL con `model-index` y metricas declaradas en la model card.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados, `verified: false`):

| Evaluacion | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| Q-learning Taxi-v3 compatibility evaluation | Reinforcement Learning | Taxi-v3 | mean_reward | 7,56 ± 2,71 |

El autor indica ademas que la media menos la desviacion tipica es 4,85, frente a un objetivo de 4. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es una Q-table tabular que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier equipo, incluido hardware de consumo y microcontroladores, dado el tamano reducido del entorno (500 estados, 6 acciones).
- Opciones de despliegue: carga mediante la libreria `custom` del repositorio o reimplementando la Q-table en Python; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una consulta a tabla, la latencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KhaoDoesDev/q-Taxi-v3 | Q-learning tabular | Taxi-v3 | 7,56 ± 2,71 (declarado, no verificado) | no disponible | Hugging Face |
| Q-learning tabular estandar en Taxi-v3 | Q-learning tabular | Taxi-v3 | no disponible | no aplica | implementacion propia |
| SARSA tabular en Taxi-v3 | TD on-policy tabular | Taxi-v3 | no disponible | no aplica | implementacion propia |
| DQN en Taxi-v3 | Red neuronal (DQN) | Taxi-v3 | no disponible | no aplica | implementacion propia |

No se dispone de resultados publicados de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica declarada (7,56 ± 2,71) no esta verificada (`verified: false`) y la desviacion tipica es alta, lo que indica una politica inestable entre semillas.
- La media menos la desviacion (4,85) apenas supera el objetivo de 4, por lo que el margen de rendimiento es estrecho.
- El agente esta acoplado a la representacion discreta de `Taxi-v3`; no generaliza a otros entornos ni a variaciones del espacio de estados.
- No se declara licencia, por lo que el uso comercial queda sin marco legal explicito.
- No se documentan hiperparametros ni el proceso de entrenamiento, lo que dificulta la reproduccion completa.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB, lo que sugiere que los pesos pueden no estar incluidos o que el contenido es minimo.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, cuantizacion, idiomas).

## Enlaces

- Hugging Face: https://huggingface.co/KhaoDoesDev/q-Taxi-v3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
