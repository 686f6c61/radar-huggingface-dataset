# anugrah55/spatialgym-qwen3.5-4b-grpo-v5c

## Resumen

spatialgym-qwen3.5-4b-grpo-v5c es un ajuste fino del modelo Qwen3.5-4B llevado a cabo por el usuario anugrah55 mediante aprendizaje por refuerzo con el algoritmo GRPO (Group Relative Policy Optimization), implementado a traves de la libreria TRL de Hugging Face. El modelo parte de la base Qwen3.5-4B, un transformer de aproximadamente 4.000 millones de parametros desarrollado por el equipo Qwen de Alibaba, y sobre el se aplica una etapa de optimizacion de politica orientada a mejorar el razonamiento, presumiblemente en tareas de tipo espacial dado el nombre del proyecto (SpatialGym).

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo derivado de un base solido, entrenado con una tecnica de RL moderna (GRPO, popularizada por DeepSeekMath) y publicado con una licencia restrictiva de tipo all-rights-reserved. No hay informacion publica sobre el dataset de entrenamiento, el numero de pasos, la composicion de las recompensas ni los resultados obtenidos, por lo que la mayor parte de las especificaciones tecnicas deben marcarse como no disponibles.

El modelo se distribuye en formato safetensors, con un tamano de repositorio de 1,4 GB, compatible con la libreria transformers y con endpoints de inferencia. No se han publicado resultados de benchmarks ni datos de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | Aproximadamente 4.000 millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, probablemente bf16/fp16) |
| Idiomas soportados | No disponible |
| Licencia | all-rights-reserved (otros terminos; modelo base Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5. No se dispone de informacion detallada sobre numero de capas, dimensiones ocultas, mecanismo de atencion (si incorpora atencion lineal o hibrida) ni ventana de contexto, ya que la model card del ajuste no reproduce esos datos y la informacion proporcionada no los incluye. El tamano del repositorio (1,4 GB) es coherente con pesos en precision reducida para un modelo de 4.000 millones de parametros.

El entrenamiento se realizo con GRPO, un algoritmo de optimizacion de politica sin modelo critico (critic-free) que estima la ventaja relativa de cada respuesta dentro de un grupo de muestras generadas para el mismo prompt. La model card cita el paper DeepSeekMath (arXiv:2402.03300) como referencia del metodo. Se utilizo TRL 1.19.0, Transformers 5.22.2, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se especifican el numero de pasos, el tamano del dataset, la funcion de recompensa ni si hubo etapas previas de SFT. El nombre del proyecto (SpatialGym) sugiere un entorno de entrenamiento orientado a tareas espaciales o de razonamiento geometrico, pero no hay documentacion publica que lo confirme.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del base Qwen3.5-4B, aunque no se documentan evaluaciones especificas tras el ajuste.
- Razonamiento espacial o geometrico: el nombre del proyecto (SpatialGym) apunta a un entrenamiento orientado a este tipo de tareas, sin evidencia publica de resultados.
- Codigo y matematicas: presumiblemente conserva las capacidades del base, no verificadas tras el ajuste.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este ajuste.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en RL para LLM: el modelo sirve como referencia de un pipeline GRPO completo con TRL, util para reproducir o adaptar el entrenamiento a otros dominios.
- Experimentacion con razonamiento espacial: si el proyecto SpatialGym se orienta a tareas de geometria o navegacion, el modelo puede emplearse como punto de partida para evaluar mejoras en ese dominio frente al base.
- Fine-tuning posterior: al estar basado en Qwen3.5-4B, puede servir como inicializacion para ajustes adicionales en tareas especificas, siempre que se respete la licencia.
- Evaluacion comparativa de tecnicas de RL: util para contrastar GRPO frente a otras tecnicas (PPO, DPO) sobre el mismo base en entornos controlados.
- Prototipado de asistentes conversacionales: con la pipeline de transformers indicada en la model card, se puede desplegar rapidamente para pruebas de generacion de texto multi-turno.
- Docencia y formacion: ejemplo practico de como se publica un modelo derivado con licencia restrictiva y de las implicaciones legales que ello conlleva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 8-10 GB para los pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,5-3,5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso local sin cuantizar.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (pipeline nativo), vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), aunque no se documenta soporte oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| spatialgym-qwen3.5-4b-grpo-v5c | ~4.000 M | No disponible | all-rights-reserved | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4.000 M | No disponible en la informacion | Apache-2.0 | Hugging Face |
| DeepSeekMath-7B (referencia GRPO) | 7.000 M | 4.096 tokens (tipico) | Apache-2.0 (con restricciones de uso) | Hugging Face |
| Modelos derivados con GRPO de tamano similar | Variable | Variable | Variable | Hugging Face |

La comparativa es limitada porque no se dispone de datos de rendimiento del modelo ajustado. Frente al base Qwen3.5-4B, la diferencia principal es la licencia (all-rights-reserved frente a Apache-2.0) y la etapa de RL adicional, cuyos efectos no estan documentados.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite copiar, reutilizar, redistribuir ni entrenar sobre estos pesos sin permiso escrito del autor, lo que invalida practicamente cualquier uso comercial o de investigacion abierta.
- Ausencia total de documentacion sobre el dataset, las recompensas y los resultados del entrenamiento: imposible evaluar la calidad o la robustez del ajuste.
- Riesgo de alucinacion: inherente a los modelos de 4.000 millones de parametros, agravado por la falta de evaluacion.
- Sesgos: no documentados; se heredan los del base Qwen3.5-4B, que tampoco se detallan en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Sin soporte oficial ni comunidad: 0 descargas y 1 like en el momento de la consulta, lo que implica ausencia de validacion externa.
- El modelo base Qwen3.5-4B es Apache-2.0, pero la licencia del ajuste es mas restrictiva; cualquier uso debe atenerse a los terminos del autor.
- No apto para produccion sin una evaluacion previa exhaustiva por parte del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anugrah55/spatialgym-qwen3.5-4b-grpo-v5c
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
- Licencia del autor: https://github.com/anugrah55/spatialgym/blob/main/LICENSE
