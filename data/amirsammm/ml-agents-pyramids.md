# Amirsammm/ml-agents-Pyramids

## Resumen

Pyramids — PPO es un agente de aprendizaje por refuerzo entrenado con Unity ML-Agents y el algoritmo Proximal Policy Optimization (PPO) para el entorno denominado Pyramids. Lo publica el usuario Amirsammm en Hugging Face bajo el identificador `Amirsammm/ml-agents-Pyramids`. No se trata de un modelo de lenguaje, sino de una politica neuronal exportada en formato ONNX que puede cargarse en un runtime de ML-Agents o en cualquier motor compatible con ONNX Runtime.

El artefacto resuelve un problema acotado: proporcionar un checkpoint de agente entrenado para un entorno concreto de ML-Agents, de forma que otros desarrolladores puedan reproducir el comportamiento o integrarlo en sus propios proyectos de Unity sin reentrenar. La relevancia es por tanto limitada y experimental: el propio autor registra una recompensa media final de -0,862 tras 200.000 pasos, lo que sugiere que la politica no ha convergido a un comportamiento especialmente competente.

La informacion disponible es muy escasa. No se declaran arquitectura de red, numero de parametros, contexto (no aplica), idiomas (no aplica) ni licencia. El repositorio ocupa 0,0 GB, lo que es coherente con un unico fichero ONNX de una red pequena. Esta ficha refleja exclusivamente lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para RL entrenada con PPO en Unity ML-Agents (topologia no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX; se podria cuantizar con herramientas ONNX, no documentado) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`Pyramids.onnx`) |

## Arquitectura y entrenamiento

La model card indica unicamente que el agente se entreno con Unity ML-Agents y Proximal Policy Optimization, un algoritmo actor-critic on-policy ampliamente usado en RL. El entorno es "Pyramids" y el entrenamiento se ejecuto durante 200.000 pasos, con una recompensa media registrada final de -0,862. No se detalla la topologia de la red (numero de capas, unidades por capa, tipo de observaciones, acciones discretas o continuas), ni la composicion del dataset (en RL no aplica en el sentido habitual), ni si hubo recompensas de conformacion, curriculum learning u otras tecnicas.

Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o mecanismos de memoria recurrente. El unico artefacto entregado es el fichero ONNX exportado, que encapsula la politica entrenada para inferencia. Cualquier detalle adicional sobre hiperparametros de PPO (learning rate, batch size, epochs, clip range) es no disponible.

## Capacidades

- Control de agente en el entorno Pyramids de Unity ML-Agents: la politica genera acciones a partir de observaciones del entorno.
- Inferencia via ONNX: el fichero `Pyramids.onnx` puede ejecutarse con ONNX Runtime o integrarse en Unity Barracuda/Sentis.
- Reproducibilidad de un entrenamiento PPO concreto: permite comparar o reutilizar el checkpoint sin reentrenar.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes multi-step basados en texto ni razonamiento simbolico.
- No tiene capacidades multilingues, de vision, audio ni modo thinking.
- No se documentan capacidades adicionales mas alla del control del entorno especifico.

## Casos de uso

- Reproduccion de experimentos de RL: cargar `Pyramids.onnx` en un proyecto Unity con ML-Agents para verificar el comportamiento reportado (recompensa media -0,862) y compararlo con nuevos entrenamientos.
- Baseline para comparativas de algoritmos: usar esta politica PPO como referencia frente a SAC, PPO con hiperparametros distintos u otros algoritmos en el mismo entorno Pyramids.
- Docencia y aprendizaje de ML-Agents: ejemplo minimo de pipeline completo (entrenamiento, exportacion a ONNX, despliegue) para cursos introductorios de RL.
- Pruebas de integracion de ONNX Runtime: validar que un runtime ONNX (Barracuda, Sentis, onnxruntime) carga y ejecuta correctamente una politica de RL pequena.
- Prototipado de entornos personalizados: servir como plantilla de exportacion ONNX para quien entrene sus propios agentes en ML-Agents.
- Analisis de convergencia: estudiar por que una recompensa media negativa tras 200.000 pasos puede indicar necesidad de mas entrenamiento, mejor diseno de recompensas o ajuste de hiperparametros.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Tarea | Dataset / entorno | Metrica | Valor |
|---|---|---|---|
| Reinforcement learning | ML-Agents-Pyramids | mean_reward | -0,862 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No hay comparacion con lineas base del entorno ni curvas de aprendizaje.

## Requisitos de hardware

- VRAM estimada: muy baja; el repositorio ocupa 0,0 GB y el artefacto es un unico ONNX de una red de politica pequena. La inferencia cabe holgadamente en cualquier GPU consumer (incluso en CPU).
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU moderna (RTX 3060 o superior) o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: si, en cualquier modelo; tambien en CPU y en dispositivos embebidos.
- Opciones de despliegue: Unity Barracuda o Sentis, ONNX Runtime (Python, C++, C#), y el propio runtime de ML-Agents para evaluacion.
- Latencia y throughput: no disponibles; al tratarse de una red pequena, la latencia por paso deberia ser de orden de microsegundos a milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Pasos de entrenamiento | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pyramids — PPO (este) | PPO / ONNX | Pyramids (ML-Agents) | 200.000 | -0,862 | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos publicados para el mismo entorno Pyramids ni sobre lineas base oficiales de ML-Agents con las que comparar directamente.

## Limitaciones y advertencias

- Rendimiento limitado: la recompensa media final es negativa (-0,862) tras 200.000 pasos, lo que sugiere una politica poco competente o un entorno con recompensas negativas por diseno; no se debe asumir un comportamiento optimo.
- Metrica no verificada: el resultado del model-index esta marcado como `verified: false`; procede unicamente del autor.
- Licencia no declarada: no consta licencia, por lo que el uso comercial o la redistribucion no estan autorizados de forma explicita; hay que contactar con el autor antes de reutilizarlo.
- Sin documentacion tecnica: no se describen arquitectura, observaciones, acciones ni hiperparametros, lo que dificulta la reproducibilidad y la integracion.
- Especifico de un entorno: la politica solo es valida para el entorno Pyramids tal como se definio en el entrenamiento; no generaliza a otras tareas.
- Sin garantias de mantenimiento: repositorio con 0 descargas y 0 likes, creado y actualizado en la misma fecha, sin senales de soporte.
- Riesgo de sobreajuste al entorno de entrenamiento: al no haber curvas de aprendizaje ni evaluacion independiente, no se puede descartar sobreajuste o inestabilidad de PPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amirsammm/ml-agents-Pyramids
- Unity ML-Agents (documentacion oficial): https://github.com/Unity-Technologies/ml-agents
- Proximal Policy Optimization (paper original): https://arxiv.org/abs/1707.06347
- ONNX Runtime: https://onnxruntime.ai/
- Unity Sentis: https://unity.com/products/sentis
