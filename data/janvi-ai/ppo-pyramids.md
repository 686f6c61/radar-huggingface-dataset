# janvi-ai/ppo-Pyramids

## Resumen

`janvi-ai/ppo-Pyramids` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno ML-Agents-Pyramids, publicado por el usuario janvi-ai como parte de la Unidad 5 del Deep RL Course de Hugging Face. No es un modelo de lenguaje: se trata de una política neuronal exportada en formato ONNX que controla un agente dentro de un entorno de simulación 3D de ML-Agents, cuyo objetivo consiste en localizar y recoger una pirámide dorada evitando obstáculos.

El repositorio, de apenas 0,1 GB, contiene el checkpoint de entrenamiento y el fichero ONNX resultante de una ejecución de 3.000.068 pasos de entrenamiento (run `Pyramids1`). El único dato de rendimiento reportado es la recompensa media del log de entrenamiento de ML-Agents, 1,806, que el propio autor advierte que no constituye una evaluación independiente.

Su relevancia es, por tanto, formativa y de referencia: sirve como ejemplo reproducible de un pipeline completo de RL con ML-Agents (entrenamiento, exportación a ONNX e integración con TensorBoard), no como componente listo para producción ni como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (PPO) dentro de ML-Agents; topología de red no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX en precisión nativa |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | ONNX (`Pyramids1/Pyramids/Pyramids-3000068.onnx`) y checkpoint de ML-Agents |
| Entorno | ML-Agents-Pyramids |
| Algoritmo | PPO |
| Pasos de entrenamiento | 3.000.068 |
| Recompensa en log de entrenamiento | 1,806454521688548 |
| Libreria | ml-agents |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El agente se ha entrenado con PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidades que estabiliza las actualizaciones mediante una región de confianza implícita. La política y la función de valor se implementan con las redes por defecto de ML-Agents (perceptrón multicapa con observaciones vectoriales y, si el entorno lo requiere, codificador visual convolucional), aunque la model card no detalla capas, unidades ni hiperparámetros.

El entrenamiento se ejecutó durante 3.000.068 pasos en el entorno ML-Agents-Pyramids, con TensorBoard como herramienta de seguimiento. La recompensa final registrada en el log es de aproximadamente 1,806. No se documenta composición de datos (en RL no aplica en el sentido habitual), número de entornos paralelos, currículo, recompensas intrínsecas ni procesos de ajuste posteriores. La única innovación reseñable es la exportación del checkpoint a ONNX, que permite ejecutar la política fuera del entorno de entrenamiento mediante ONNX Runtime.

## Capacidades

- Control de un agente en el entorno ML-Agents-Pyramids: navegación y recogida de la pirámide objetivo.
- Toma de decisiones secuenciales a partir de observaciones del entorno (vectoriales y, si procede, visuales).
- Ejecución de la política exportada en ONNX mediante ONNX Runtime, sin dependencia del stack de entrenamiento.
- Compatibilidad con el ecosistema ML-Agents y con TensorBoard para inspección de curvas de entrenamiento.
- No soporta generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Docencia y prácticas de RL: reproducir el flujo completo de la Unidad 5 del Deep RL Course (definir entorno, lanzar `mlagents-learn`, monitorizar con TensorBoard y exportar a ONNX) usando este repositorio como referencia de resultados esperados.
- Integración en Unity: cargar el fichero ONNX en un proyecto de Unity con ML-Agents Inference Engine para observar la política entrenada dentro de una escena de Pyramids.
- Benchmark de pipelines de inferencia: emplear el ONNX como entrada de pruebas para medir latencia y throughput de ONNX Runtime en distintos backends (CPU, CUDA, DirectML).
- Comparación de algoritmos: servir de línea base PPO frente a otros algoritmos de ML-Agents (SAC, MA-POCA) en el mismo entorno para estudiar convergencia y recompensa final.
- Auditoría de reproducibilidad: el repositorio incluye el checkpoint y el número exacto de pasos, lo que permite verificar la curva de recompensa y detectar divergencias al reentrenar.
- Prototipado de entornos personalizados: reutilizar la configuración de entrenamiento como plantilla para nuevos entornos de ML-Agents antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico es la recompensa media del log de entrenamiento de ML-Agents, 1,806454521688548, que el autor indica explícitamente que no es una puntuación de evaluación independiente.

| Metrica | Valor | Nota |
|---|---|---|
| Recompensa en log de entrenamiento | 1,806454521688548 | Reportada por ML-Agents, no es evaluación independiente |
| Pasos de entrenamiento | 3.000.068 | Run `Pyramids1` |
| Evaluación independiente | No disponible | No se ha publicado |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el repositorio completo ocupa 0,1 GB y la política de ML-Agents para Pyramids es una red pequeña.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente y aporta latencias sub-milisegundo.
- Cabe en cualquier GPU consumer y en hardware integrado; también en Raspberry Pi y dispositivos edge.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, TensorRT), Unity ML-Agents Inference Engine, y el propio `mlagents-learn` para reevaluar el checkpoint.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño de la red se espera inferencia en el orden de microsegundos a milisegundos en CPU y de microsegundos en GPU.
- Para reentrenar: se recomienda GPU (por ejemplo, RTX 3060 o superior) para completar los 3 millones de pasos en un tiempo razonable; en CPU el entrenamiento es viable pero lento.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| janvi-ai/ppo-Pyramids | PPO (ML-Agents) | ML-Agents-Pyramids | 3.000.068 | No disponible | Hugging Face |
| Agentes PPO de referencia del Deep RL Course | PPO (ML-Agents) | ML-Agents-Pyramids | No disponible | No disponible | Hugging Face (varios autores) |
| Políticas SAC de ML-Agents | SAC (ML-Agents) | Varios entornos de ML-Agents | No disponible | No disponible | Repositorio oficial de ML-Agents |
| Políticas por defecto de Unity ML-Agents | PPO/SAC | Entornos de ejemplo de Unity | No disponible | Licencia de Unity ML-Agents | GitHub de Unity |

La comparación cuantitativa no está disponible: no se han publicado métricas independientes para este agente ni para las alternativas citadas en la información proporcionada.

## Limitaciones y advertencias

- La recompensa reportada (1,806) proviene del log de entrenamiento y no de una evaluación independiente; puede estar sesgada por la estocasticidad del entrenamiento y por la política de exploración.
- No hay información sobre sesgos, pero el agente está especializado exclusivamente en el entorno ML-Agents-Pyramids; fuera de él su comportamiento es impredecible.
- Riesgo de sobreajuste al entorno de entrenamiento: cambios en la configuración de la escena, en las recompensas o en las observaciones invalidan la política.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de reutilizarlo en producción.
- No se documentan hiperparámetros, arquitectura de red ni semillas, lo que dificulta la reproducibilidad exacta.
- El repositorio tiene 0 descargas y 0 likes, y no consta revisión por pares ni validación externa.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni utilizarse para tareas de texto, código o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/janvi-ai/ppo-Pyramids
- Deep RL Course de Hugging Face (Unidad 5, contexto del entrenamiento): https://huggingface.co/learn/deep-rl-course
- Documentación de ML-Agents: https://github.com/Unity-Technologies/ml-agents
- ONNX Runtime: https://onnxruntime.ai/
