# miangher/ppo-SnowballTarget

## Resumen

`ppo-SnowballTarget` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno SnowballTarget del framework Unity ML-Agents. Lo publica el desarrollador Miguel Angel Hernandez Martinez (usuario `miangher`) como practica de la unidad 5 del curso de aprendizaje por refuerzo de Hugging Face, con el entrenamiento y la evaluacion automatizados localmente con asistencia de OpenAI Codex.

No es un modelo de lenguaje: es una politica neuronal exportada en formato ONNX que controla un agente dentro de un simulador de Unity. Los pesos se entrenaron desde cero durante 151.008 pasos de entrenamiento y se evaluaron sobre 30 episodios, obteniendo una recompensa media de 20,8667 con una desviacion estandar poblacional de 2,4998.

Su relevancia es exclusivamente educativa y de demostracion: sirve como ejemplo reproducible de un flujo completo de entrenamiento y exportacion en ML-Agents, no como componente para produccion. El repositorio de Hugging Face ocupa 0,0 GB y acumula 17 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (PPO) para ML-Agents; topologia exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es un ONNX sin cuantizar segun la informacion disponible |
| Idiomas soportados | no disponible (no aplica; no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportado con Unity ML-Agents 1.1.0) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de politica con recorte de la funcion objetivo, implementado en Unity ML-Agents. La model card no detalla la topologia de la red (numero de capas, unidades ocultas ni funciones de activacion), por lo que esos datos figuran como no disponibles. El entorno es SnowballTarget, un simulador de Unity incluido en el curso de deep RL de Hugging Face, en el que el agente debe lanzar bolas de nieve contra un objetivo.

El entrenamiento partio de pesos inicializados desde cero y se ejecuto durante 151.008 pasos. La evaluacion se realizo con acciones estocasticas en el simulador oficial y con ONNX Runtime como motor de inferencia. El archivo `eval.json` del repositorio contiene los retornos individuales de los 30 episodios evaluados junto con la suma SHA-256 de los pesos. No se documenta el uso de tecnicas adicionales como reward shaping, curricula, imitacion o ajuste fino con preferencias.

## Capacidades

- Control de politica en el entorno SnowballTarget de Unity ML-Agents mediante acciones estocasticas.
- Inferencia portable a traves de ONNX Runtime, sin dependencia del runtime de Python de ML-Agents.
- Exportacion compatible con Unity ML-Agents 1.1.0.
- Reproducibilidad parcial: el repositorio incluye los retornos individuales de evaluacion y el hash de los pesos.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, tool calling, capacidades de agente multi-paso ni soporte multilingue.

## Casos de uso

- Practica docente de aprendizaje por refuerzo: el modelo sirve como referencia para estudiantes que completan la unidad 5 del curso de deep RL de Hugging Face y necesitan comparar su recompensa media con una ejecucion publicada.
- Verificacion de un pipeline de entrenamiento y exportacion: permite comprobar de extremo a extremo el flujo entrenamiento en ML-Agents, exportacion a ONNX y evaluacion con ONNX Runtime antes de aplicarlo a entornos propios.
- Integracion en Unity como politica de inferencia: el archivo ONNX puede cargarse en un proyecto de Unity con ML-Agents 1.1.0 para reproducir el comportamiento del agente en el simulador SnowballTarget.
- Benchmark de referencia para entornos de juguete: la recompensa media de 20,8667 +/- 2,4998 sobre 30 episodios sirve como linea base al comparar variantes de hiperparametros de PPO en el mismo entorno.
- Automatizacion de evaluaciones locales: el patron de evaluacion con `eval.json`, retornos individuales y hash SHA-256 de los pesos puede reutilizarse como plantilla para registrar experimentos propios.
- Pruebas de despliegue con ONNX Runtime: permite validar la carga de politicas exportadas en un runtime ligero y medir latencia de inferencia en el entorno del simulador.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Entorno | Episodios | Verificado |
|---|---|---|---|---|
| Mean reward | 20,8667 +/- 2,4998 | ML-Agents-SnowballTarget | 30 | No |
| Puntuacion neta (media - desviacion) | 18,3669 | ML-Agents-SnowballTarget | 30 | No |

El autor indica que la practica exige publicar un modelo entrenado y no fija un objetivo minimo de rendimiento. Los resultados corresponden a una unica ejecucion y pueden variar con otras semillas. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,0 GB y la topologia de la red no se documenta, por lo que la huella de memoria es previsiblemente muy reducida.
- GPU recomendadas: no disponibles. Por el tipo de artefacto (politica ONNX para un simulador de Unity), la inferencia es viable en CPU y en GPU de gama baja.
- Compatibilidad con GPU de consumo: no hay datos especificos, pero el formato ONNX y el reducido tamano del repositorio hacen esperable que quepa en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (metodo de evaluacion empleado por el autor), Unity ML-Agents 1.1.0 y el propio simulador SnowballTarget del curso. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppo-SnowballTarget (miangher) | PPO / ONNX | SnowballTarget | 20,8667 +/- 2,4998 (30 episodios) | no disponible | Hugging Face, 17 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos publicados para el mismo entorno SnowballTarget ni sobre politicas comparables del curso de Hugging Face, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo educativo y de un unico entorno: no generaliza fuera del simulador SnowballTarget y no se incluyen los recursos del entorno.
- Sesgos conocidos: no disponibles. Al no operar sobre datos de lenguaje o vision, no aplican los sesgos tipicos de los modelos generativos, pero la politica puede heredar sesgos del diseno de recompensas del simulador.
- Riesgo de alucinacion: no aplica en el sentido habitual; el riesgo relevante es de sobreajuste al entorno y de degradacion del rendimiento con otras semillas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse su uso comercial sin consultar al autor.
- Caveats para produccion: los resultados provienen de 30 episodios en una unica ejecucion y no estan verificados; la topologia de la red no se documenta, lo que dificulta auditar el modelo; el autor advierte de que los resultados pueden variar con otras semillas.
- Dependencia de version: la exportacion se realizo con Unity ML-Agents 1.1.0 y la evaluacion con ONNX Runtime, por lo que la compatibilidad con otras versiones no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/ppo-SnowballTarget
- Perfil de Hugging Face del autor: https://huggingface.co/miangher
- GitHub del autor: https://github.com/miangher
- LinkedIn del autor: https://www.linkedin.com/in/miangher
- Curso de aprendizaje por refuerzo de Hugging Face: https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
