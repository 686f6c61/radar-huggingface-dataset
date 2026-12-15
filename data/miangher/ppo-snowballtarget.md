# miangher/ppo-SnowballTarget

## Resumen

`miangher/ppo-SnowballTarget` es un modelo de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) sobre el entorno SnowballTarget del curso de Deep Reinforcement Learning de Hugging Face, implementado con Unity ML-Agents. No es un modelo de lenguaje ni tiene arquitectura transformer: se trata de una política neuronal que controla un agente en un simulador de Unity, exportada en formato ONNX para su ejecución con ONNX Runtime.

El modelo se entrenó desde cero durante 151.008 pasos y se evaluó en 30 episodios, obteniendo una recompensa media de 20,8667 con una desviación estándar poblacional de 2,4998. Es un artefacto educativo y de práctica, no un modelo de producción: el autor lo publica como entrega de la unidad 5 del curso, sin un objetivo mínimo de rendimiento exigido.

Su relevancia es acotada: sirve como ejemplo reproducible de un flujo completo de entrenamiento y exportación con ML-Agents, y como referencia para quienes siguen el mismo curso y quieren comparar resultados en el mismo entorno. No tiene uso fuera del simulador SnowballTarget.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (PPO) sobre ML-Agents; detalles de capas no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de RL, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una política entrenada con el algoritmo PPO dentro del framework Unity ML-Agents, versión 1.1.0 según la model card. Los pesos se entrenaron desde cero, sin inicialización desde un modelo preexistente, durante 151.008 pasos de entrenamiento. La model card no detalla el número de capas, el tamaño de las capas ocultas ni la composición de observaciones y acciones del entorno.

El entrenamiento y la evaluación se automatizaron localmente con asistencia de OpenAI Codex, según indica el autor. La evaluación se realizó con acciones estocásticas en el simulador oficial del curso, con 30 episodios registrados. El archivo `eval.json` del repositorio contiene los retornos individuales y la suma SHA-256 de los pesos, lo que permite verificar la integridad del artefacto. El autor advierte que los resultados corresponden a esa ejecución concreta y pueden variar con otras semillas.

## Capacidades

- Control de agente en el entorno SnowballTarget de Unity ML-Agents mediante política PPO.
- Inferencia exportada a ONNX, ejecutable con ONNX Runtime.
- Evaluación con acciones estocásticas en el simulador oficial del curso.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no soporta tool calling ni agentes multi-paso.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento.
- Solo es funcional dentro del simulador SnowballTarget; no se incluyen los recursos del entorno en el repositorio.

## Casos de uso

- Reproducción de la práctica de la unidad 5 del curso de Deep RL de Hugging Face: el modelo sirve como entrega de referencia y permite verificar el flujo completo de entrenamiento, exportación a ONNX y evaluación.
- Comparación de resultados entre estudiantes del mismo curso: al estar entrenado sobre el mismo entorno y con la misma versión de ML-Agents (1.1.0), permite contrastar recompensas medias y desviaciones con otras ejecuciones.
- Integración en pipelines de Unity ML-Agents: el archivo ONNX se puede cargar con ONNX Runtime para ejecutar la política sin depender del framework de entrenamiento.
- Docencia de PPO y ML-Agents: como ejemplo mínimo de un modelo entrenado desde cero con PPO y exportado a un formato portable.
- Verificación de integridad de artefactos de RL: el `eval.json` con la suma SHA-256 de los pesos sirve como plantilla para auditar que un modelo publicado corresponde a la ejecución declarada.
- Punto de partida para experimentos de ajuste fino o cambio de semilla en el mismo entorno: el autor indica que los resultados pueden variar con otras semillas, lo que invita a repetir el entrenamiento y comparar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Reinforcement Learning | ML-Agents-SnowballTarget | Mean reward | 20,8667 +/- 2,4998 |

Datos adicionales de la model card: 151.008 pasos de entrenamiento, 30 episodios evaluados, desviación estándar poblacional de 2,4998. El autor señala que la práctica no fija un objetivo mínimo de rendimiento y que los resultados pueden variar con otras semillas. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros de la política.
- GPU recomendadas: no disponible. Al ser un modelo de RL de tamaño no especificado y exportado a ONNX, es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: no confirmado por falta de datos de tamaño.
- Opciones de despliegue: ONNX Runtime (evaluado por el autor con esta herramienta) y Unity ML-Agents 1.1.0 para el entorno de simulación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de RL.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (políticas PPO para el entorno SnowballTarget de ML-Agents) en la información disponible.

## Limitaciones y advertencias

- Modelo educativo: el autor lo describe explícitamente como un modelo para este simulador y no incluye los recursos del entorno.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- Resultados dependientes de la semilla: el autor advierte que las recompensas pueden variar con otras semillas.
- Evaluación no verificada: el model-index marca el resultado como `verified: false`.
- Sin licencia declarada: no hay información sobre permisos de uso comercial o redistribución.
- Sin idiomas declarados: no aplica, pero el campo está vacío en los metadatos.
- Tamaño del repositorio de 0,0 GB: no se detalla el tamaño real de los pesos ni el número de parámetros.
- Dependencia de versión: el ONNX se exportó con Unity ML-Agents 1.1.0; otras versiones pueden requerir reexportación.
- Sin datos de sesgos, alucinación o limitaciones de contexto, porque no aplican a un modelo de RL de este tipo.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/ppo-SnowballTarget
- Curso de Deep Reinforcement Learning de Hugging Face (unidad 5): https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
