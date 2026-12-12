# AMIR9080/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente de aprendizaje por refuerzo entrenado con Unity ML-Agents (version 0.30.0) para el entorno SoccerTwos, un escenario de futbol 2 contra 2 dentro del ecosistema ML-Agents. Lo publica el usuario AMIR9080 en Hugging Face como parte de un ejercicio del curso Deep RL, y se distribuye como un unico fichero ONNX exportado directamente por el entrenador.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una politica neuronal entrenada mediante PPO (Proximal Policy Optimization, el algoritmo por defecto de ML-Agents) que mapea observaciones del entorno a acciones de los agentes. Su relevancia es acotada: sirve como artefacto reproducible de un ejercicio academico y como ejemplo de exportacion ONNX desde ML-Agents, no como componente listo para produccion.

El reward medio declarado en el ultimo resumen de entrenamiento (paso 200000) es de 0,0163, un valor muy bajo que refleja un entrenamiento incompleto o un entorno con recompensa dispersa. El autor indica explicitamente que la metrica procede del TensorBoard del entrenador y no de una evaluacion independiente, y que el ejercicio no exige un reward minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de reinforcement learning (ML-Agents, PPO), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye ONNX en precision original) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportado por el entrenador de ML-Agents 0.30.0) |

## Arquitectura y entrenamiento

Se trata de una politica de aprendizaje por refuerzo profundo entrenada con Unity ML-Agents 0.30.0 sobre el entorno SoccerTwos. ML-Agents emplea por defecto PPO con una red neuronal de politica y valor compartida o separada, cuyas dimensiones dependen de la configuracion del fichero YAML de entrenamiento, que no se detalla en la informacion disponible. El artefacto publicado es el ONNX resultante de la exportacion del entrenador, pensado para ser consumido por el motor de inferencia de ML-Agents (Unity Barracuda o Sentis).

No se especifican el numero de pasos totales mas alla del paso 200000 mencionado, la composicion del dataset (aqui el "dataset" es la propia simulacion), ni si hubo tecnicas adicionales como self-play, curriculum learning o recompensas moldeadas. El reward medio registrado en el ultimo resumen de entrenamiento es 0,0163, lo que sugiere que la politica no ha convergido a un comportamiento competitivo estable.

## Capacidades

- Control de agentes en el entorno SoccerTwos de ML-Agents (futbol 2 contra 2).
- Inferencia en tiempo real dentro de Unity mediante el runtime ONNX.
- Aprendizaje por refuerzo multiagente en escenarios de cooperacion y competicion.
- No soporta generacion de texto, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades multilingues (no procesa lenguaje).

## Casos de uso

- Reproduccion de ejercicios del curso Deep RL: sirve para cargar el ONNX en Unity y verificar el flujo de entrenamiento y exportacion de ML-Agents.
- Experimentacion con self-play en SoccerTwos: punto de partida para comparar configuraciones de hiperparametros y recompensas.
- Docencia de reinforcement learning: ejemplo tangible de politica entrenada con PPO y exportada a ONNX para inspeccion.
- Pruebas de integracion de ML-Agents en pipelines de Unity: validar la carga de modelos ONNX y el bucle de inferencia.
- Benchmark interno de infraestructura de entrenamiento: medir tiempos de entrenamiento y throughput de ML-Agents 0.30.0.
- Base para fine-tuning o continuacion del entrenamiento con mas pasos o curriculo, dado que el reward actual es bajo.

## Benchmarks y rendimiento

| Metrica | Valor | Verificada |
|---|---|---|
| Training mean reward (ultimo resumen, paso 200000) | 0,016307689249515533 | No (declarada por el autor) |

No se han publicado resultados de benchmarks independientes en la informacion disponible. El autor advierte que la metrica es el resumen genuino del TensorBoard del entrenador y no una evaluacion externa.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una politica pequena exportada a ONNX, la huella es minima (tipicamente decenas de MB o menos).
- GPU recomendadas: no se especifican; cualquier GPU compatible con el runtime ONNX de Unity es suficiente.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Unity con Barracuda o Sentis, ONNX Runtime, o el propio entrenador de ML-Agents.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada otros agentes comparables de SoccerTwos publicados con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El reward medio de 0,0163 indica un entrenamiento poco convergido; el agente probablemente no juega de forma competitiva.
- La metrica no ha sido verificada de forma independiente y corresponde al resumen del entrenador, no a una evaluacion.
- No se especifica la licencia, por lo que el uso comercial queda sin garantias juridicas.
- No hay informacion sobre sesgos, pero al ser un agente de simulacion, su comportamiento esta limitado al entorno SoccerTwos.
- El modelo solo funciona con la version y configuracion de ML-Agents indicadas (0.30.0); cambios de version pueden romper la compatibilidad del ONNX.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (MMLU, HumanEval, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/AMIR9080/poca-SoccerTwos
- Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentacion de ML-Agents 0.30.0: https://github.com/Unity-Technologies/ml-agents/tree/release_21
