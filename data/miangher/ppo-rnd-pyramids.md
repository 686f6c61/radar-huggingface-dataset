# miangher/ppo-rnd-Pyramids

## Resumen

`ppo-rnd-Pyramids` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) combinado con RND (Random Network Distillation) sobre el entorno Pyramids de Unity ML-Agents. Lo publica el usuario `miangher` como práctica de la unidad 5 del curso de aprendizaje por refuerzo de Hugging Face, con entrenamiento y evaluacion automatizados localmente y pesos entrenados desde cero.

El modelo se distribuye como archivo ONNX exportado con Unity ML-Agents 1.1.0 y se evalua con ONNX Runtime, usando acciones estocasticas en el simulador oficial del curso. Tras 240.073 pasos de entrenamiento y 30 episodios de evaluacion, la recompensa media registrada es de -1.0000 con desviacion estandar poblacional 0.0000, lo que indica que el agente no resuelve el escenario de forma fiable.

Su relevancia es puramente educativa y de trazabilidad: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento, evaluacion y exportacion a ONNX) con verificacion mediante suma SHA-256 de los pesos, no como un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica/valor para RL (PPO + RND), exportada a ONNX; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL sobre observaciones del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportado con Unity ML-Agents 1.1.0) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un metodo de gradiente de politica con recorte de la funcion objetivo, combinado con destilacion de redes aleatorias (RND) para fomentar la exploracion en entornos con recompensas dispersas. El entorno es `ML-Agents-Pyramids`, un escenario de Unity ML-Agents en el que el agente debe localizar una piramide y desplazarse hasta ella.

El entrenamiento se ejecuto desde cero durante 240.073 pasos, con automatizacion local asistida por OpenAI Codex. La evaluacion se realizo sobre 30 episodios con acciones estocasticas en el simulador oficial, obteniendo una recompensa media de -1.0000 y una desviacion estandar poblacional de 0.0000. El archivo `eval.json` del repositorio recoge los retornos individuales y la suma SHA-256 de los pesos. No se detallan hiperparametros, tamano de red, tasa de aprendizaje ni composicion del dataset, por lo que esos datos figuran como no disponibles.

## Capacidades

- Control de un agente en el entorno Pyramids de Unity ML-Agents mediante acciones discretas o continuas segun la configuracion del simulador (no detallada).
- Inferencia exportada a ONNX, ejecutable con ONNX Runtime sin dependencia del framework de entrenamiento.
- Exploracion asistida por RND durante el entrenamiento, orientada a entornos con recompensa dispersa.
- Evaluacion reproducible con retornos individuales y verificacion de integridad de pesos mediante SHA-256.
- No soporta generacion de texto, codigo, vision, tool calling, agentes multi-paso ni capacidades multilingues: es un agente de RL especifico de simulador.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Practica docente de RL: usar el repositorio como ejemplo completo de un ciclo de entrenamiento PPO + RND con evaluacion y exportacion a ONNX, util en cursos y talleres.
- Reproduccion de experimentos: el archivo `eval.json` con retornos individuales y SHA-256 permite verificar que una reejecucion produce los mismos pesos y resultados.
- Integracion en Unity: cargar el ONNX en un proyecto de Unity ML-Agents 1.1.0 para inspeccionar el comportamiento del agente en el simulador Pyramids.
- Benchmark de pipelines de evaluacion: servir como caso de prueba para validar herramientas de evaluacion estocastica en entornos ML-Agents.
- Estudio de RND: analizar el efecto de la destilacion de redes aleatorias en la exploracion comparando este agente con variantes sin RND.
- Pruebas de ONNX Runtime: validar la carga y ejecucion de un modelo ONNX de RL en distintos backends y versiones del runtime.
- Base para reentrenamiento: punto de partida para ajustar hiperparametros y aumentar los pasos de entrenamiento con el objetivo de mejorar la recompensa media.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card:

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Reinforcement Learning | ML-Agents-Pyramids | Mean reward | -1.0000 +/- 0.0000 | No |

El autor indica que los resultados corresponden a esa ejecucion concreta y pueden variar con otras semillas. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es de 0.0 GB y no se detalla el numero de parametros, aunque por la naturaleza del entorno (Pyramids) el modelo es pequeno y cabe en cualquier GPU consumer.
- GPU recomendadas: no disponible; cualquier GPU con soporte de ONNX Runtime es suficiente, incluida CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU moderna e incluso en CPU, dado el reducido tamano del artefacto.
- Opciones de despliegue: ONNX Runtime (evaluacion oficial), Unity ML-Agents 1.1.0 para integracion en el simulador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, otros agentes PPO de ML-Agents publicados en Hugging Face comparten el mismo formato ONNX y pipeline de evaluacion, pero no se han encontrado cifras verificables para comparar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- El agente no resuelve el escenario de forma fiable: la recompensa media de -1.0000 con desviacion 0.0000 sugiere un comportamiento degenerado o sin aprendizaje efectivo en la evaluacion.
- Los resultados pueden variar con otras semillas; no se ha demostrado robustez estadistica.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Modelo educativo para un simulador concreto; no se incluyen los recursos del entorno, por lo que no es ejecutable de forma autonoma sin el proyecto Unity correspondiente.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision ni multilingues.
- No se detallan hiperparametros ni arquitectura de red, lo que dificulta la reproduccion exacta del entrenamiento.
- Riesgo de sobreajuste al entorno Pyramids: no hay evidencia de generalizacion a otros escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/ppo-rnd-Pyramids
- Curso de aprendizaje por refuerzo de Hugging Face: https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
