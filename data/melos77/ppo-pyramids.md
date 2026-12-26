# melos77/ppo-Pyramids

## Resumen

`melos77/ppo-Pyramids` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) en el entorno Pyramids de Unity ML-Agents. Lo publica el usuario melos77 como parte de la Unidad 5 del curso de Deep Reinforcement Learning de Hugging Face, y no es un modelo de lenguaje: es una politica neuronal en formato ONNX pensada para controlar un agente dentro de una simulacion Unity.

La tarea del agente consiste en pulsar un boton para que aparezca una piramide, derribarla y tocar el ladrillo dorado de la cima. El entrenamiento se realizo con la libreria `ml-agents` (PPO con normalizacion de recompensas, observaciones vectoriales y una red oculta de 512 unidades) durante 2.000.000 de pasos maximos.

Su relevancia es limitada fuera del ambito educativo: se trata de un artefacto de demostracion con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada ni datos de idiomas, y con un unico resultado declarado por el autor (recompensa media de 1,75 +/- 0,30) no verificado. Resulta util como ejemplo reproducible de un flujo completo de entrenamiento e integracion ML-Agents -> ONNX -> demo web en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal (MLP) entrenada con PPO en Unity ML-Agents; red oculta de 512 unidades (hidden_units = 512) |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB; no se declara el numero de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; las observaciones son vectores por paso de la simulacion) |
| Tipos de cuantizacion | no disponible (exportacion a ONNX; no se declara cuantizacion) |
| Idiomas soportados | no disponible (modelo de control para un entorno de simulacion, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`Pyramids.onnx`) |

Hiperparametros declarados por el autor:

| Ajuste | Valor |
|---|---|
| max_steps | 2.000.000 |
| learning_rate | 0.0003 |
| gamma | 0.99 |
| epsilon | 0.2 |
| beta | 0.01 |
| hidden_units | 512 |
| rnd strength | 0.01 |

## Arquitectura y entrenamiento

El agente es una politica neuronal de tipo MLP que mapea las observaciones del entorno Pyramids a acciones discretas, entrenada con PPO dentro del framework Unity ML-Agents. La configuracion indica una capa oculta de 512 unidades, factor de descuento gamma de 0.99, coeficiente de entropia beta de 0.01, epsilon de 0.2 y regularizacion por Random Network Distillation con intensidad 0.01 (lo que sugiere que el autor activo el modulo de curiosidad intrínseca de ML-Agents). El entrenamiento se ejecuto con un presupuesto maximo de 2.000.000 de pasos.

No se dispone de informacion sobre el numero de entornos paralelos, la composicion de episodios, el uso de curricula o de imitacion, ni sobre tecnicas adicionales de optimizacion. El artefacto distribuido es unicamente el fichero ONNX exportado para inferencia, sin informacion sobre checkpoints intermedios ni sobre el pipeline de entrenamiento reproducible.

## Capacidades

- Control de un agente en el entorno Pyramids de Unity ML-Agents: pulsar el boton, derribar la piramide y tocar el ladrillo dorado superior.
- Inferencia en navegador mediante ONNX Runtime dentro del Space de demostracion `unity/ML-Agents-Pyramids`.
- Seleccion de acciones de forma estocastica por sus probabilidades, segun describe el autor.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio ni capacidades multilingues.
- No soporta tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional de PPO en ML-Agents dentro de la Unidad 5 del curso de Deep RL de Hugging Face, reproduciendo el flujo de entrenamiento y exportacion a ONNX.
- Validacion de pipelines de exportacion ONNX: comprobar que un modelo entrenado con ML-Agents se carga y ejecuta correctamente en ONNX Runtime antes de escalar a entornos mas complejos.
- Demostraciones interactivas en navegador: integrar `Pyramids.onnx` en el Space de Unity para mostrar en vivo el comportamiento de una politica entrenada sin instalar Unity ni Python.
- Pruebas de integracion en Unity: cargar el fichero ONNX como modelo de inferencia dentro del simulador para verificar el bucle de decisiones del agente en tiempo real.
- Comparacion de configuraciones de PPO: el fichero de hiperparametros sirve como punto de partida para experimentos de ablacion (por ejemplo, desactivar RND con strength 0 y comparar la recompensa media).
- Material de referencia para plantillas de model card: el repositorio ilustra el uso de `model-index` con metadatos de ML-Agents, util como plantilla para publicar otros agentes entrenados.
- Evaluacion academica de entornos de juguete: escenario controlado para estudiar estabilidad de PPO y varianza de la recompensa antes de pasar a entornos de alta dimensionalidad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Modelo | Tarea | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| PPO | reinforcement-learning | Pyramids | mean_reward | 1,75 +/- 0,30 | No |

El autor indica que el resultado se obtuvo probando 100 rondas y eligiendo las acciones segun sus probabilidades. No se han publicado resultados de benchmarks adicionales ni comparaciones con otros agentes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB, por lo que el artefacto es muy pequeno y cabe holgadamente en cualquier GPU consumer, aunque no se especifica el tamano exacto del fichero ONNX.
- GPU recomendadas: no se declara ninguna; la inferencia de una MLP de 512 unidades puede ejecutarse en CPU.
- GPU consumer: si, practicamente cualquier GPU consumer, e incluso CPU, es suficiente para la inferencia.
- Opciones de despliegue: ONNX Runtime (integrado en el Space `unity/ML-Agents-Pyramids`), Unity ML-Agents con el fichero ONNX, o ejecucion en Python con `onnxruntime`. No se especifican soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada otros agentes comparables en el mismo entorno Pyramids ni datos alternativos de rendimiento.

## Limitaciones y advertencias

- Modelo altamente especializado en un unico entorno (Pyramids); no generaliza a otras tareas ni entornos.
- Resultado `mean_reward` de 1,75 +/- 0,30 marcado como no verificado por el autor; la varianza es alta y no se detalla el protocolo exacto de evaluacion.
- Licencia no disponible: sin licencia explicita no se puede asumir permiso para uso comercial ni para redistribucion.
- Sin informacion sobre sesgos, alucinacion o limitaciones idiomaticas, porque el modelo no procesa lenguaje.
- El autor indica que las acciones se seleccionan probabilisticamente; en produccion habria que decidir si se usa muestreo o argmax y documentarlo.
- El repositorio ocupa 0.0 GB y no es posible verificar el contenido exacto de los artefactos desde los datos disponibles.
- No se proporciona informacion sobre versiones de ML-Agents, Unity ni ONNX Runtime, lo que puede causar problemas de compatibilidad en reproducciones futuras.

## Enlaces

- https://huggingface.co/melos77/ppo-Pyramids
- https://huggingface.co/spaces/unity/ML-Agents-Pyramids
- https://github.com/Unity-Technologies/ml-agents
