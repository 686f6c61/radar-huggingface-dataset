# bumie-e/PyramidsRND

## Resumen

PyramidsRND es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno Pyramids, un escenario de ejemplo incluido en la libreria Unity ML-Agents. Lo desarrolla el usuario bumie-e y se publica en Hugging Face como un artefacto de entrenamiento listo para reanudar o desplegar en el ecosistema ML-Agents. No es un modelo de lenguaje: es una politica neuronal que mapea observaciones del entorno a acciones discretas dentro de una simulacion Unity.

El modelo se distribuye con el formato de pesos propio de ML-Agents (archivos .nn y .onnx) y esta etiquetado con ml-agents, deep-reinforcement-learning y ML-Agents-Pyramids. Su relevancia es acotada: sirve como referencia reproducible de un entrenamiento PPO en Pyramids y como ejemplo didactico del flujo de trabajo de ML-Agents con publicacion en el Hub. No se dispone de informacion sobre tamano de red, hiperparametros, numero de pasos de entrenamiento ni recompensa alcanzada.

Al tratarse de un artefacto de reinforcement learning y no de un modelo fundacional, carece de contexto textual, vocabulario o capacidades generativas. Cualquier evaluacion debe hacerse contra el entorno Pyramids y con la version correspondiente de ML-Agents.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal PPO para ML-Agents (no disponible el detalle de capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de simulacion, no texto) |
| Tipos de cuantizacion | no disponible (pesos .nn y .onnx) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | .nn (ML-Agents) y .onnx |
| Libreria | ml-agents |
| Tamano del repositorio | 0,1 GB |
| Algoritmo | PPO |
| Entorno | Pyramids (Unity ML-Agents) |
| Pipeline HF | reinforcement-learning |

## Arquitectura y entrenamiento

El agente emplea PPO, un algoritmo de gradiente de politica con recorte de la relacion de probabilidades para limitar la magnitud de las actualizaciones. La politica y la funcion de valor se implementan como redes neuronales configuradas mediante el fichero YAML de ML-Agents, cuyo contenido no se detalla en la informacion disponible. El tag "RND" del identificador sugiere el uso de Random Network Distillation como mecanismo de recompensa intrinseca para fomentar la exploracion, aunque la model card no lo confirma explicitamente.

No se especifican el numero de pasos de entrenamiento, la composicion del dataset (generado por interaccion con el simulador), ni si se aplicaron tecnicas adicionales como curriculum learning, imitacion o self-play. Tampoco se documentan hiperparametros como learning rate, batch size, horizonte o numero de epocas por actualizacion. El repositorio incluye los pesos y, presumiblemente, los eventos de TensorBoard, pero no se detalla su contenido.

## Capacidades

- Control de politica en el entorno Pyramids de Unity ML-Agents: selecciona acciones discretas a partir de las observaciones del simulador.
- Ejecucion en navegador mediante el visor de Hugging Face para entornos oficiales de ML-Agents.
- Reanudacion del entrenamiento con `mlagents-learn --resume` usando el fichero de configuracion correspondiente.
- Exportacion a ONNX para inferencia fuera del runtime de ML-Agents.
- No soporta generacion de texto, codigo, vision, tool calling, agentes conversacionales ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Reproduccion de experimentos de RL: cargar el agente y reanudar el entrenamiento con `--resume` para continuar desde el checkpoint publicado y comparar curvas de recompensa.
- Docencia de ML-Agents: usar el modelo como ejemplo funcional en un curso introductorio sobre PPO y publicacion de agentes en el Hub.
- Evaluacion comparativa de algoritmos: servir de baseline PPO frente a otros algoritmos (SAC, PPO con RND, etc.) en el mismo entorno Pyramids.
- Demostracion interactiva en navegador: desplegar el agente en el visor de Hugging Face para mostrar el comportamiento aprendido sin infraestructura local.
- Integracion en pipelines de CI para RL: validar que un cambio en el codigo de entrenamiento no rompe la carga del checkpoint ni la exportacion a ONNX.
- Inferencia embebida con ONNX: exportar el grafo y ejecutarlo en un runtime ONNX dentro de una aplicacion Unity o en un servicio de simulacion.
- Estudio de recompensas intrinsecas: analizar el efecto de RND (si se confirma su uso) sobre la exploracion en un entorno con recompensa dispersa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye recompensa media, tasa de exito, numero de pasos hasta convergencia ni comparaciones con otros agentes.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio (0,1 GB) sugiere una red pequena que probablemente quepa en cualquier GPU consumer, pero no se confirma.
- GPU recomendadas: no disponible. Para entrenamiento continuado se recomienda una GPU con soporte CUDA; para inferencia basta CPU.
- Cabe en GPU consumer: muy probablemente si, dado el tamano del artefacto, aunque no hay datos oficiales.
- Despliegue: runtime de ML-Agents (Unity), ONNX Runtime para los pesos .onnx, visor web de Hugging Face para entornos oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bumie-e/PyramidsRND | Pyramids | PPO (posible RND) | .nn, .onnx | no disponible | Hugging Face |
| Agentes oficiales de Unity en HF (unity org) | Varios entornos ML-Agents | PPO | .nn, .onnx | segun cada repo | Hugging Face |
| Alternativas de la comunidad ML-Agents | Pyramids y otros | PPO, SAC, etc. | .nn, .onnx | segun cada repo | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Especifico del entorno Pyramids: no es transferible a otras tareas sin reentrenamiento.
- Sin informacion sobre licencia: no se puede garantizar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Sin datos de rendimiento: se desconoce la calidad de la politica entrenada (recompensa alcanzada, robustez, convergencia).
- Dependencia de la version de ML-Agents: cambios en la libreria o en el entorno pueden invalidar los pesos.
- No es un modelo de lenguaje: no debe evaluarse con metricas de NLP ni usarse para generacion de texto.
- Posible sobreajuste al escenario de entrenamiento y ausencia de garantias de generalizacion dentro del propio entorno.
- El tag RND no esta confirmado en la model card; la hipotesis sobre recompensa intrinseca debe verificarse con la configuracion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bumie-e/PyramidsRND
- Documentacion de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes de Unity en Hugging Face: https://huggingface.co/unity
