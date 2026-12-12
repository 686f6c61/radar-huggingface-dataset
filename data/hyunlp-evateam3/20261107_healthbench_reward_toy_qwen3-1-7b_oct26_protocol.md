# hyunlp-evateam3/20261107_healthbench_reward_toy_qwen3-1.7b_oct26_protocol

## Resumen

Este repositorio alberga una coleccion de checkpoints de politicas de aprendizaje por refuerzo construidas sobre el modelo base Qwen3-1.7B, desarrolladas por el equipo hyunlp-evateam3. No se trata de un modelo nuevo entrenado desde cero, sino de un archivo experimental que documenta un estudio comparativo de cuatro metodos de RL (weighted category deficit, GRPO, POWER y Focal) aplicados sobre el mismo modelo base para una tarea de recompensa vinculada a HealthBench. El objetivo es publicar, paso a paso, los pesos de politica listos para inferencia en BF16 que resultan de cada metodo, permitiendo reproducir y comparar el comportamiento de cada variante.

El entrenamiento se realizo sobre un conjunto fijo de 512 ejemplos durante 4 epocas, con 64 pasos de rollout por metodo y un subconjunto de validacion identico de 128 ejemplos, siguiendo un protocolo fechado el 26 de octubre. La relevancia actual reside en que expone de forma transparente la infraestructura y el protocolo de un experimento de RLHF/reward modeling sobre un modelo pequeno (1.700 millones de parametros), lo que facilita el estudio de tecnicas de optimizacion de recompensa en entornos con recursos limitados.

El repositorio es exclusivamente un archivo de pesos y metadatos de protocolo: no incluye conversaciones de entrenamiento, respuestas del juez, credenciales ni ficheros de entorno. Cada paso completado se publica como pesos de politica en BF16 con tokenizer, config y un manifiesto de integridad de ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), con tokenizer y config |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros. Sobre esta base se aplican cuatro metodos de optimizacion por refuerzo en un experimento controlado: weighted category deficit, GRPO, POWER y Focal. El entrenamiento utiliza 512 ejemplos fijos durante 4 epocas, con 64 pasos de rollout por metodo y un subconjunto de validacion identico de 128 ejemplos, todo ello bajo el protocolo original del 26 de octubre. Focal mantiene una excepcion aprobada de juez de entrenamiento por pares.

La infraestructura descrita revela un montaje con multiples GPUs: la politica conserva su estado original de entrenamiento en una GPU (Daisy GPU0), mientras que un juez Qwen3-32B en BF16 abarca Daisy GPU0-1 y comparte la GPU0 con la politica; otras dos instancias de juez se distribuyen en Freesia GPU0-1 y GPU2-3. El rollout de politica usa vLLM 0.8.5 con un objetivo de memoria agregada del 0,60, del cual el juez ocupa aproximadamente 0,34 y la politica alrededor de 0,26 para perfilado y cache KV. Los microbatches de inferencia de log-probabilidad de politica y referencia se reducen a 4 para ganar margen de memoria. No se documentan innovaciones arquitectonicas propias, sino un pipeline de RL sobre un modelo preentrenado.

## Capacidades

- Generacion de texto: al estar basado en Qwen3-1.7B, hereda la capacidad de generacion de texto del modelo base.
- Razonamiento y matematicas: capacidades heredadas del modelo base, no verificadas en esta ficha.
- Codigo: capacidades heredadas del modelo base, no verificadas en esta ficha.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales: el modelo esta especializado como politica de recompensa en el contexto de HealthBench; no se documentan modos thinking, vision ni audio.

## Casos de uso

- Investigacion en RLHF y reward modeling: el repositorio permite comparar cuatro metodos de optimizacion por refuerzo (weighted category deficit, GRPO, POWER, Focal) sobre el mismo modelo base y el mismo conjunto de validacion, lo que facilita estudios reproducibles de tecnicas de recompensa.
- Reproduccion de experimentos: al publicarse cada paso completado como pesos BF16 listos para inferencia con tokenizer, config y manifiesto de integridad, un investigador puede cargar el checkpoint de un paso concreto y replicar las condiciones del protocolo del 26 de octubre.
- Evaluacion comparativa de politicas: los 128 ejemplos de validacion identicos permiten medir el comportamiento de cada variante bajo las mismas condiciones, util para analisis de ablacion entre metodos.
- Docencia y formacion: el conjunto de checkpoints sirve como material didactico para ilustrar como se estructura un pipeline de RL con juez separado y rollout con vLLM en un entorno de recursos limitados.
- Desarrollo de sistemas de puntuacion de respuestas sanitarias: aunque el repositorio no incluye el juez ni los datos, los pesos de politica pueden emplearse como punto de partida para experimentar con puntuacion de respuestas en el dominio de HealthBench.
- Auditoria de infraestructura: la documentacion de asignacion de GPUs, objetivos de memoria y microbatches permite estudiar configuraciones de despliegue de politica y juez co-locados en un mismo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1.700 millones de parametros en BF16, se requieren aproximadamente 3,4 GB solo para los pesos; con cache KV y overhead, el consumo tipico ronda los 5-8 GB en funcion de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; para cuantizacion a 8 bits o 4 bits, GPUs de 4-6 GB pueden ser suficientes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o superiores.
- Opciones de despliegue: transformers (libreria declarada), vLLM 0.8.5 (usado en el entrenamiento original), y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se documentan en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Qwen3-1.7B + RL) | 1.7B | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | apache-2.0 | Hugging Face |
| Qwen3-32B (juez usado en el experimento) | 32B | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y al juez empleado en el experimento, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un archivo experimental de checkpoints, no un modelo listo para produccion; los pesos corresponden a pasos intermedios de un estudio de RL.
- No se incluyen datos de entrenamiento, respuestas del juez ni conversaciones, por lo que no es posible auditar el contenido exacto del entrenamiento.
- No se declaran idiomas soportados, lo que impide garantizar cobertura multilingue.
- No se documentan benchmarks ni evaluaciones de calidad, por lo que se desconoce el rendimiento real de las politicas publicadas.
- El uso comercial esta permitido por la licencia apache-2.0, pero el modelo hereda los sesgos y riesgos de alucinacion del Qwen3-1.7B base, no evaluados en esta ficha.
- La infraestructura descrita (juez Qwen3-32B co-locado, vLLM 0.8.5, objetivos de memoria ajustados) es especifica del entorno de entrenamiento y no se traslada directamente a un despliegue de inferencia estandar.
- El tamano del repositorio (440,5 GB) refleja la acumulacion de multiples checkpoints, lo que puede dificultar su descarga y almacenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hyunlp-evateam3/20261107_healthbench_reward_toy_qwen3-1.7b_oct26_protocol
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
