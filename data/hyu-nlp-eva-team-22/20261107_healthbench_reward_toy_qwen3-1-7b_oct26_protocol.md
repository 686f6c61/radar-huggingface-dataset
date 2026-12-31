# hyu-nlp-eva-team-22/20261107_healthbench_reward_toy_qwen3-1.7b_oct26_protocol

## Resumen

Este repositorio publica una coleccion de checkpoints de Qwen3-1.7B entrenados con tecnicas de aprendizaje por refuerzo para la tarea de recompensa en el benchmark HealthBench. Lo desarrolla el equipo hyu-nlp-eva-team-22 como archivo publico de un experimento comparativo de cuatro metodos de entrenamiento (weighted category deficit, GRPO, POWER y Focal) con un protocolo fijo de 512 ejemplos de entrenamiento durante 4 epocas y 64 pasos de rollout por metodo.

El modelo base es Qwen3-1.7B, un transformer decoder-only de 1.7 mil millones de parametros con capacidad de generacion de texto. El checkpoint se distribuye en formato BF16 listo para inferencia en safetensors, junto con el tokenizer y un manifiesto de integridad de ficheros. No se incluyen estados de optimizador ni de dataloader en las snapshots publicas.

La relevancia actual radica en que estos checkpoints exponen el resultado intermedio de un pipeline de RL para una tarea de evaluacion especifica (reward modeling sobre el protocolo HealthBench del 26 de octubre), lo que permite a investigadores reproducir inferencias sin acceso al entorno de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) |
| Parametros totales | 1.7 miles de millones (heredado del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible; el checkpoint publicado esta en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) + tokenizer y config |

## Arquitectura y entrenamiento

La arquitectura corresponde al backbone de Qwen/Qwen3-1.7B, un transformer decoder-only denso. Sobre ese modelo base se aplica un ajuste fino con aprendizaje por refuerzo cuyo detalle tecnico se describe en la model card publicada: un protocolo fijo de 512 ejemplos de entrenamiento por 4 epocas, con 64 pasos de rollout por metodo, y una submuestra de validacion identica de 128 ejemplos.

Se comparan cuatro metodos: weighted category deficit, GRPO, POWER y Focal. El metodo Focal mantiene una excepcion aprobada de juez de entrenamiento pairwise. El proceso de entrenamiento utilizo vLLM 0.8.5 para los rollouts de la politica, con un presupuesto de memoria agregada de GPU del 0.60, y un juez Qwen3-32B en BF16 que comparte GPU con la politica (ocupando aproximadamente 0.34 del presupuesto, dejando unos 0.26 para la politica, perfilado pico y cache KV). Los microbatches de inferencia de log-probabilidad politica/referencia se reducen a 4 por margen de memoria. Los checkpoints completos para reanudacion exacta del entrenamiento se mantienen localmente cada 10 pasos, ademas del ultimo y el final.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Compatible con transformers y con endpoints de inferencia compatibles (tag endpoints_compatible).
- Inferencia en BF16 sin necesidad de reentrenamiento (pesos listos para usar).
- No se documentan capacidades especificas adicionales (vision, audio, tool calling, agentes) en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion reproducible de metodos de RL: los checkpoints publicados permiten a investigadores ejecutar inferencia sobre el mismo protocolo de 512 ejemplos y 128 de validacion para comparar GRPO frente a POWER, Focal y weighted category deficit sin replicar el entrenamiento.
- Reward modeling sobre prompts de salud: instanciar el checkpoint subido en un pipeline de clasificacion de respuestas medicas generadas, puntuando candidatos segun el objetivo aprendido.
- Analisis de divergencia entre metodos: comparar las salidas de los cuatro checkpoints por paso (global_step_000001) sobre un conjunto fijo de prompts para medir si las politicas convergen o divergen.
- Integracion en endpoints compatibles: el tag endpoints_compatible permite exponer el modelo detras de una API REST y consultarlo desde servicios de evaluacion automatica.
- Investigacion sobre alineacion de modelos pequenos: usar Qwen3-1.7B como politica ligera de bajo coste en experimentos academicos de RL.
- Auditoria de integridad y reproducibilidad: el manifiesto de integridad de ficheros incluido en cada snapshot permite verificar que los pesos no han sido modificados.
- Baselines para HealthBench: servir como linea base de referencia en papers que comparen metodos de reward modeling en dominio sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 1.7B en BF16 requiere aproximadamente 3.4 GB solo para pesos; con cache KV y overhead de runtime, alrededor de 5-8 GB para contextos moderados.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3070, RTX 4060 Ti, RTX 4070) para BF16; con cuantizacion a 4 bits (no distribuida en este repo) seria viable en 6 GB.
- Cabe en consumer GPU: si, en GPUs como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Opciones de despliegue: transformers (formato nativo publicado), vLLM (usado por los autores para rollouts, version 0.8.5), llama.cpp y Ollama previa conversion a GGUF (no incluida).
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Nota: el repo pesa 440.5 GB por la acumulacion de checkpoints historicos, no por el tamano de un checkpoint individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-1.7B + RL) | 1.7B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | Heredado de Qwen3 | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Modelos Qwen3 de mayor tamano (p. ej. 32B usados como juez) | 32B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints del mismo experimento (weighted category deficit, GRPO, POWER, Focal) | 1.7B | No disponible | No disponible | Apache 2.0 | Mismo repositorio |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; hereda los sesgos del modelo base Qwen3-1.7B.
- Riesgo de alucinacion: presente en cualquier modelo generativo de texto; en dominio sanitario (HealthBench) el riesgo es especialmente critico.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto efectiva tras el ajuste, ni los idiomas entrenados. No disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el entrenamiento se realizo sobre un protocolo especifico (HealthBench del 26 de octubre) y puede conllevar obligaciones de atribucion.
- Caveat de produccion: el repo pesa 440.5 GB por el archivo de checkpoints historicos; el uso en produccion debe apuntar a una snapshot concreta (`<method>/checkpoints/global_step_000001/`), no al repositorio completo.
- Los pesos publicados son BF16 y no incluyen versiones cuantizadas; desplegar en entornos con VRAM limitada exige conversión propia a GGUF o AWQ/GPTQ.
- Los snapshots no incluyen estados de optimizador ni dataloader; no son aptos para reanudar entrenamiento exacto (eso solo existe localmente en el entorno del autor).
- El uso de un juez Qwen3-32B en el entrenamiento no se distribuye en este repositorio; la reproduccion completa del pipeline no esta garantizada solo con estos ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyu-nlp-eva-team-22/20261107_healthbench_reward_toy_qwen3-1.7b_oct26_protocol
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio vLLM (runtime usado por los autores): https://github.com/vllm-project/vllm
- No se proporcionaron enlaces a papers, blogs, demos ni repositorios adicionales en la informacion disponible.
