# AirrStorm/ppo-Pyramids

## Resumen
`AirrStorm/ppo-Pyramids` es un agente entrenado con PPO (Proximal Policy Optimization) en el entorno Pyramid de Unity ML-Agents, entendiendo "Pyramid" como el entorno de la librería de Unity. El checkpoint lo publica el usuario AirrStorm en Hugging Face con la librería `ml-agents` y los ficheros habituales de un agente entrenado (`.nn` y `.onnx`). El modelo no es un modelo de lenguaje sino una política de aprendizaje por refuerzo entrenada para resolver el entorno Pyramids de ML-Agents.

No se ha publicado information sobre hiperparámetros (learning rate, tamaño de red, número de pasos de entrenamiento), configuración YAML, ni resultados de episodio. El repo pesa 0.0 GB y no tiene descargas (0) ni más de un like (1) en el momento de la consulta. La model card es la plantilla genérica de Hugging Face para agentes ML-Agents y no aporta detalles propios del entrenamiento.

El modelo es relevante únicamente como ejemplo reproducible de un agente RL entrenado en ML-Agents y como punto de partida para inspeccionar el formato `.onnx`/`.nn` que exporta Unity. Para evaluación seria se recomienda la documentación de ML-Agents y la posibilidad de reanudar el entrenamiento con `mlagents-learn ... --resume`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agente RL PPO de Unity ML-Agents, red neuronal no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | `.nn` (formato nativo de ML-Agents) y `.onnx` (exportación a ONNX) |

Otros metadatos: `pipeline_tag: reinforcement-learning`, `library_name: ml-agents`, repo size 0.0 GB, descargas 0, likes 1, fecha de creación 2026-12-31.

## Arquitectura y entrenamiento
El modelo es una política PPO entrenada con Unity ML-Agents contra un entorno de tipo Pyramids. PPO es un algoritmo on-policy que optimiza la política mediante clipped surrogate objective sobre rollouts, combinando actor y crítico (en ML-Agents por defecto se usa una red compartida o separada según configuración; aquí no se especifica). La arquitectura concreta (número de capas, anchura, funciones de activación, si hay red recurrente, etc.) viene definida por el fichero de configuración YAML empleado en el entrenamiento, que no está publicado en la model card.

No hay información sobre número de pasos de entrenamiento, tamaño de batch, hiperparámetros de PPO (gamma, lambda, epsilón de clipping), recompensa obtenida, ni si se usó currículo de aprendizaje, imitación, curiosidad o cualquier otra técnica. Tampoco se ha detallado la composición del entorno Pyramids (observaciones, acciones, época de recompensa). La model card únicamente indica cómo reanudar el entrenamiento (`mlagents-learn <yaml> --run-id=<id> --resume`) y remite a tutoriales de Hugging Face.

Como innovaciones técnicas destacables, solo cabe señalar el propio formato de exportación a ONNX, que permite ejecutar el agente en inferencia en el navegador o en el Unity Inference Engine. No hay evidencia de decodificación especulativa, atención lineal ni otras técnicas, porque no aplica a este tipo de modelo.

## Capacidades
- Política de control entrenada con PPO para un único entorno: Pyramids de ML-Agents (observación → acción).
- Exportación a `.onnx` para ejecución con Unity Inference Engine o en el navegador.
- Reproducción de episodios en el Hub: el botón "Watch the agent play" está disponible para modelos ML-Agents oficiales.
- Reanudación del entrenamiento con `mlagents-learn` y configuración YAML del usuario.
- No es un modelo de lenguaje: no genera texto, no tiene tool calling ni capacidades de razonamiento simbólico.
- No hay soporte multilingüe, visión, audio ni modo "thinking".

## Casos de uso
- Reproducir el agente localmente con Unity: descargar el `.onnx` del repo y cargarlo en el Inference Engine de Unity para ver la política en acción sobre el entorno Pyramids. Es adecuado porque ese es exactamente el formato exportado por ML-Agents.
- Comparar políticas PPO sobre Pyramids: usar este checkpoint como baseline frente a otros agentes PPO/SAC/PPO-MT publicados en el Hub, midiendo recompensa media por episodio con la misma configuración.
- Reanudar entrenamiento: emplear `mlagents-learn <yaml> --run-id=<id> --resume` para continuar desde estos pesos y prolongar el entrenamiento con hiperparámetros propios. Como el repo incluye el `.nn`, no hace falta reentrenar desde cero.
- Ejecución en el navegador: si el entorno Pyramids está registrado como entorno oficial de ML-Agents, se puede usar el botón "Watch the agent play" del Hub para inspección rápida sin instalar Unity.
- Estudio del formato de exportación `.nn ↔ .onnx` de ML-Agents: el par de ficheros del repo permite inspeccionar cómo se serializa una política PPO en el formato de Unity.
- Docencia de RL: este agente sirve como ejemplo de un entrenamiento PPO reproducible e inspeccionable con TensorBoard (`events.out.tfevents` no están incluidos, así que solo se puede analizar el modelo exportado, no las curvas de entrenamiento).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay recompensa media por episodio, tasa de éxito, ni curvas de training publicadas en la model card ni en los metadatos accesibles del repo.

## Requisitos de hardware
- No requiere GPU para inferencia: es un agente RL pequeño, probablemente con una red de unos pocos millones de parámetros (no confirmado), cuya inferencia en forma de ONNX se ejecuta en CPU sin problemas.
- Si se integra en Unity con Inference Engine puede correr en CPU o GPU local; no hay requisitos publicados.
- Para reentrenar con `mlagents-learn`, ML-Agents recomienda GPU (RTX 2080 o superior para entornos 3D con imágenes; cualquier GPU reciente para entornos de observaciones vectoriales como Pyramids).
- Despliegue: Unity + ML-Agents vía `mlagents-environments`, Unity Inference Engine con el `.onnx` descargado, o el propio visor web del Hub ("Watch the agent play") si el entorno está registrado.
- Latencia y throughput: no disponible. Al ser una política de RL de tamaño pequeño, se espera baja latencia (<1 ms por paso en CPU), pero no hay mediciones publicadas en el repo.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| AirrStorm/ppo-Pyramids | PPO (ML-Agents) | Pyramids | no disponible | Este repo (0 descargas) |
| Agentes publicados en huggingface.co/unity | PPO/SAC (ML-Agents) | Entornos oficiales (Pyramids, Basic, Walker, etc.) | normalmente MIT/Apache-2.0 | repositorios oficiales de Unity |
| No disponible | — | — | — | — |

La categoría exacta es "agente RL en ML-Agents". No se dispone de comparativa numérica con otros checkpoints porque no hay métricas publicadas.

## Limitaciones y advertencias
- No hay licencia declarada en la model card: no se puede asumir permiso de uso comercial y el repo queda en una zona legal ambigua. Advertencia importante para producción.
- No hay información de hiperparámetros ni del YAML de entrenamiento: reproduce solo si el entorno Pyramids y la configuración del entorno coinciden; si no, la política no funcionará.
- Sin recompensa media ni tasa de éxito publicadas: imposible saber si el entrenamiento convergió.
- Repo vacío en cuanto a tamaño (0.0 GB) y sin descargas: el enlace puede contener solo los ficheros `.nn`/`.onnx` sin más documentación.
- El término "Pyramids" puede corresponder a un entorno no estándar creado por el autor del repo, en cuyo caso no existe esa escena en la librería oficial de ML-Agents y el agente no será reproducible por terceros.
- No hay garantía de que el `.onnx` exportado se corresponda con la mejor política del entrenamiento (checkpoint posiblemente intermedio).
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje); el riesgo real es sobreajuste al entorno concreto y baja generalización a variaciones del mismo.
- No hay soporte multilingüe, no hay idiomas (no aplica).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AirrStorm/ppo-Pyramids
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo (ML-Agents): https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Repositorio con modelos ML-Agents en el Hub: https://huggingface.co/unity
