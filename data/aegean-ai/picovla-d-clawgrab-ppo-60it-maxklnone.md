# aegean-ai/picovla-d-clawgrab-ppo-60it-maxklnone

## Resumen

PicoVLA-D (variante `clawgrab-ppo-60it-maxklnone`) es un checkpoint de un modelo de vision-lenguaje-accion (VLA) de tamano muy reducido, publicado por el usuario `aegean-ai` en Hugging Face. Segun la model card, se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una politica inicial entrenada por imitacion (behavioral cloning), optimizando una recompensa dispersa de entrega ("sparse delivery reward"). La variante concreta corresponde a 60 iteraciones de PPO sin parada temprana por divergencia de KL ("no KL early stop").

El interes practico es acotado pero claro: documenta un experimento de aprendizaje por refuerzo aplicado a un VLA tipo "picovla" (modelo de muy pocos parametros, orientado a control robotico o agentes encarnados en entornos simulados). Con solo 915.853 parametros de pesos en el repositorio y un tamano de repo de 0,0 GB, el modelo esta pensado para ejecutarse en CPU o en GPU de gama de entrada, y sirve como referencia reproducible de una receta de RL (PPO con recompensa dispersa) sobre una politica de imitacion.

La informacion publicada es minima: no hay pipeline declarado, no se listan idiomas, no se aportan benchmarks ni detalles de la arquitectura o del dataset de entrenamiento. Esta ficha recoge lo disponible y marca explicitamente como "no disponible" todo lo que la model card no documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion); arquitectura interna no disponible |
| Parametros totales | 915.853 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe unicamente el procedimiento de ajuste: el modelo parte de una politica entrenada por behavioral cloning y se refina con PPO frente a una recompensa dispersa de entrega. La variante `maxklnone` indica que no se aplica parada temprana por KL maximo durante las 60 iteraciones de PPO. No se especifica la arquitectura de la red (backbone visual, encoder de lenguaje, cabeza de accion), ni el numero de tokens o episodios de entrenamiento, ni la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO.

El unico dato adicional de la model card es una metrica denominada `history`, descrita como "list of 7 values", sin nombres de eje, unidades ni valores concretos. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o mecanismos hibridos.

## Capacidades

- Control de agente o politica de accion en un entorno de simulacion con recompensa de entrega ("delivery reward"), segun la descripcion del entrenamiento.
- Generacion de acciones a partir de observaciones, propio de un modelo VLA; el detalle de las modalidades de entrada no esta documentado.
- Razonamiento multi-paso y soporte de agentes: no disponible como capacidad declarada; el entrenamiento con PPO sugiere optimizacion de politicas secuenciales, pero no se documenta.
- Tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think), vision o audio: no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo sobre politicas de imitacion: el checkpoint sirve como punto de partida reproducible para comparar PPO con y sin parada temprana por KL en tareas de entrega con recompensa dispersa.
- Experimentos de robotica simulada en CPU: con menos de un millon de parametros, puede ejecutarse en estaciones de trabajo sin GPU para validar pipelines de evaluacion de politicas.
- Ablaciones de recetas de RL: la variante `maxklnone` permite aislar el efecto de eliminar el limite de KL frente a otras variantes del mismo autor.
- Docencia y formacion: ejemplo compacto de un flujo behavioral cloning seguido de PPO, util para explicar el ciclo completo de entrenamiento de un agente.
- Integracion en entornos de evaluacion tipo gym: el checkpoint puede cargarse con `safetensors` y conectarse a un bucle de simulacion para medir la recompensa de entrega.
- Prototipado de agentes encarnados de bajo coste: util como baseline ligero antes de escalar a modelos VLA mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una metrica `history` con 7 valores sin detallar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 915.853 parametros; no se publican mediciones.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer es suficiente y la inferencia en CPU es viable.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual y en CPU.
- Opciones de despliegue: carga directa de `safetensors`; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada. La comparativa se limita a atributos verificables del propio checkpoint.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| aegean-ai/picovla-d-clawgrab-ppo-60it-maxklnone | 915.853 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas VLA de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado con una recompensa especifica de entrega, su comportamiento fuera de esa tarea es incierto.
- Riesgo de alucinacion: no aplica de forma directa a un modelo de accion, pero no hay evaluacion de robustez ni de generalizacion.
- Limitaciones de contexto o idioma: no disponibles; no se declaran idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales.
- Caveats para produccion: el checkpoint tiene 35 descargas y 0 likes, sin pipeline declarado ni benchmarks; no se recomienda su uso en produccion sin evaluacion propia. El tamano de repo de 0,0 GB y la ausencia de documentacion de arquitectura dificultan la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-maxklnone
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
