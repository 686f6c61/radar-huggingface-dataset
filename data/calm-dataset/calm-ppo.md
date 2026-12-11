# CALM-Dataset/CALM-PPO

## Resumen

CALM-PPO es un agente de aprendizaje por refuerzo entrenado con el algoritmo Proximal Policy Optimization (PPO) mediante la librería Stable-Baselines3, publicado por el colectivo CALM-Dataset en Hugging Face. El modelo está orientado al control de dinámica vehicular, con especial énfasis en la comodidad de marcha (ride comfort) y el comportamiento del vehículo ante badenes y resaltos (speed bumps). No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una política entrenada para un entorno de simulación de dinámica vehicular.

El repositorio tiene un tamaño de 0.0 GB, cero descargas y cero likes en el momento de la consulta, y el acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de poder descargarlo. La licencia es CC-BY-NC-4.0, lo que restringe el uso comercial. La información disponible sobre arquitectura de red, datos de entrenamiento y resultados es muy limitada, por lo que numerosos campos de esta ficha se marcan como "no disponible".

La relevancia de este modelo es acotada: se trata de un artefacto de investigación ligado a un dataset concreto (CALM) y a un paper identificado con el identificador arXiv 2605.05014, sin métricas públicas de rendimiento ni documentación técnica detallada en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO) sobre Stable-Baselines3; topología de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | no disponible (artefacto de Stable-Baselines3, probablemente .zip de política; no confirmado) |

## Arquitectura y entrenamiento

El modelo se distribuye a través de la librería Stable-Baselines3 y está etiquetado como un agente PPO (Proximal Policy Optimization) para el dominio de dinámica vehicular, comodidad de marcha y badenes. PPO es un algoritmo de gradiente de política con recorte de la ratio de probabilidades (clipped surrogate objective) que entrena una política estocástica y una función de valor de forma conjunta. La topología concreta de la red (número de capas, unidades, funciones de activación), el espacio de observación y el espacio de acción no están disponibles en la información proporcionada.

No se dispone de datos sobre el número de pasos de entrenamiento, la composición del entorno de simulación, la función de recompensa empleada (que en este dominio suele combinar aceleración vertical, confort y velocidad de paso) ni sobre técnicas adicionales como normalización de observaciones o currículum de entrenamiento. El paper asociado aparece referenciado con el identificador arXiv 2605.05014, pero su contenido no se ha podido consultar.

## Capacidades

- Control de política para dinámica vehicular: el agente está entrenado para tomar decisiones de control en un entorno de simulación de vehículo.
- Optimización de comodidad de marcha (ride comfort): la temática del repositorio sugiere que la recompensa incorpora métricas de confort, aunque no se detalla.
- Gestión de badenes y resaltos (speed bumps): el modelo está etiquetado explícitamente para este escenario.
- Integración con Stable-Baselines3: puede cargarse mediante las utilidades de dicha librería para evaluación o fine-tuning.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes multi-paso ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en control de vehículos: usar la política como baseline PPO en experimentos de dinámica vehicular y comparar con otros algoritmos (SAC, TD3, DDPG) en el mismo entorno.
- Evaluación de confort en simuladores: desplegar el agente en un simulador de suspensión para medir aceleración vertical y confort al paso por badenes.
- Fine-tuning con Stable-Baselines3: cargar los pesos y continuar el entrenamiento con variaciones del entorno o de la función de recompensa.
- Generación de datos sintéticos de trayectorias: ejecutar la política para producir rollouts que alimenten análisis posteriores o entrenamiento de modelos supervisados.
- Benchmarking de algoritmos de RL: emplear el agente como referencia en estudios comparativos de PPO frente a otros métodos en dominios de control continuo.
- Docencia y formación: utilizar el artefacto como ejemplo práctico de entrenamiento PPO con Stable-Baselines3 en un dominio de ingeniería aplicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de una política de RL de tamaño presumiblemente pequeño, la inferencia probablemente cabe en CPU, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; previsiblemente sí para inferencia, dado el reducido tamaño del repositorio (0.0 GB), pero sin datos oficiales.
- Opciones de despliegue: carga mediante Stable-Baselines3 (`.load()`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CALM-PPO | Política PPO (RL) | no disponible | no aplica | CC-BY-NC-4.0 | Gated en Hugging Face |
| Políticas PPO de Stable-Baselines3 (referencia) | Política PPO (RL) | según configuración | no aplica | MIT (librería) | Pública |
| Alternativas SAC/TD3 en Stable-Baselines3 | Política RL off-policy | según configuración | no aplica | MIT (librería) | Pública |

No se dispone de información suficiente para comparar rendimiento con alternativas específicas del mismo dominio (dinámica vehicular y confort).

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de su descarga.
- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; cualquier aplicación en producción con ánimo de lucro queda excluida.
- Documentación muy escasa: no se detallan arquitectura de red, espacio de observación/acción, recompensa ni datos de entrenamiento.
- Sin métricas públicas: no hay benchmarks que permitan evaluar su calidad frente a alternativas.
- Especificidad de dominio: la política está entrenada para un entorno concreto de dinámica vehicular; su transferencia a otros vehículos, condiciones o simuladores no está validada.
- Riesgo de sobreajuste al simulador: como todo agente RL entrenado en simulación, el rendimiento en el mundo real (sim-to-real gap) no está garantizado.
- Sin soporte de lenguaje ni multilingüismo: no debe confundirse con un modelo generativo pese al nombre "CALM".
- Cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CALM-Dataset/CALM-PPO
- Paper referenciado (identificador): arXiv 2605.05014
- Stable-Baselines3 (librería): https://github.com/DLR-RM/stable-baselines3
- Documentación de PPO en Stable-Baselines3: https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html
