# auditdpo/qwen3-1.7b-selective-dpo

## Resumen

auditdpo/qwen3-1.7b-selective-dpo es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) sobre el modelo Qwen3-1.7B, publicado por el usuario auditdpo. Se trata de la etapa final de un pipeline de alineamiento en dos fases: primero un ajuste supervisado (SFT) y despues una optimizacion de preferencias con un conjunto de 30.340 pares, bajo una variante denominada "selective DPO" implementada en el repositorio audit_dpo. El modelo base es auditdpo/qwen3-1.7b-sft, que a su vez deriva del Qwen3-1.7B original.

El modelo conserva la arquitectura y el tamano del Qwen3-1.7B (1.720.574.976 parametros segun los pesos en safetensors), por lo que hereda las capacidades del modelo original: generacion de texto, razonamiento, codigo y soporte multilingue, con una ventana de contexto que no se detalla en la informacion disponible. La relevancia de esta publicacion es acotada: se trata de un artefacto de investigacion con 36 descargas y sin likes, orientado a reproducir el experimento de alineamiento selectivo, no a un uso generalista en produccion.

La licencia Apache 2.0 permite uso comercial y modificacion, pero la ausencia de documentacion sobre idiomas, contexto y evaluacion limita su adopcion directa. Es un candidato util para quienes quieran estudiar el efecto del DPO selectivo sobre un modelo pequeno, o como punto de partida para un ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B; no detallada en la model card) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste por DPO sobre el checkpoint SFT auditdpo/qwen3-1.7b-sft (commit 416063e281b929eddc7b53f4b3b2fe2b355c4eda), que a su vez parte de Qwen3-1.7B. La etapa de preferencias utiliza el dataset auditdpo/train (commit 170c3d02551571b22eea2c667e5f73d2b1eb18e0), configuracion `selective_dpo`, con 30.340 pares de preferencia. Los hiperparametros reportados son beta = 0.01, learning rate = 8e-07 y batch efectivo de 128, con una perdida de entrenamiento media sobre pares de 0.449472. La semilla utilizada es 42.

La innovacion declarada es el metodo "selective DPO" del repositorio github.com/IvanDobrovolsky/audit_dpo, que no se describe en detalle en la model card. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO convencional. Los logs y las perdidas por par estan disponibles en el directorio `run/` del repositorio. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto autoregresiva, heredada del Qwen3-1.7B base.
- Razonamiento y matematicas basicas, segun las capacidades del modelo original (no verificadas en esta ficha).
- Generacion de codigo, sujeta al rendimiento del modelo base.
- Soporte multilingue: no confirmado en la informacion disponible.
- Tool calling / function calling: no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo thinking: la model card no menciona etiquetas think ni modos de razonamiento extendido.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Investigacion sobre alineamiento: reproducir el pipeline SFT + DPO selectivo con la semilla 42 y comparar la perdida de pares (0.449472) frente a variantes con otros betas o learning rates.
- Evaluacion de robustez de preferencias: usar los 30.340 pares de auditdpo/train para medir como cambia la distribucion de respuestas tras el DPO con beta = 0.01.
- Generacion de texto ligera en local: al tener 1.720 millones de parametros, puede ejecutarse en una GPU de consumo con cuantizacion de 4 u 8 bits para tareas de redaccion y resumen de baja exigencia.
- Prototipado de asistentes conversacionales: servir el modelo con transformers o vLLM para validar prompts y flujos antes de migrar a un modelo mayor.
- Ajuste adicional: usar el checkpoint como punto de partida para un nuevo SFT o DPO sobre un dominio concreto, aprovechando que la licencia Apache 2.0 lo permite.
- Educacion y docencia: estudiar el efecto del DPO en un modelo pequeno con logs por par disponibles en `run/`, util para cursos de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 6-8 GB en GPU.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,8 GB para pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) para FP16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas, y en cuantizacion de 4 bits en GPUs con 4-6 GB.
- Opciones de despliegue: transformers (segun el ejemplo de la model card), llama.cpp u Ollama tras convertir a GGUF, vLLM y TGI si se genera el artefacto correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| auditdpo/qwen3-1.7b-selective-dpo | 1,72 B | no disponible | Apache 2.0 | Hugging Face, 36 descargas |
| Qwen3-1.7B (original) | 1,72 B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente distribuido |
| auditdpo/qwen3-1.7b-sft (checkpoint previo) | 1,72 B | no disponible | Apache 2.0 | Hugging Face |
| Otros DPO de ~1,7 B | variable | variable | variable | no disponible |

La comparativa se limita al linaje directo del modelo porque no se dispone de datos de rendimiento ni de contexto para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al derivar de Qwen3-1.7B, hereda los sesgos del modelo base y de los datos de preferencia de auditdpo/train.
- Riesgo de alucinacion propio de un modelo de 1,7 B, especialmente en tareas de conocimiento factual y matematicas complejas.
- No se especifican los idiomas soportados ni la longitud de contexto; no se debe asumir un contexto largo sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion publica hace recomendable una validacion propia antes de desplegarlo en produccion.
- El checkpoint es un artefacto de investigacion con muy poca traccion (36 descargas, 0 likes) y sin pipeline declarado; no hay garantia de mantenimiento.
- No se documentan capacidades de tool calling ni de agente; no deben asumirse.
- Los logs de entrenamiento estan en `run/`, pero no se ofrece una evaluacion de calidad de las respuestas tras el DPO.

## Enlaces

- Hugging Face: https://huggingface.co/auditdpo/qwen3-1.7b-selective-dpo
- Modelo base SFT: https://huggingface.co/auditdpo/qwen3-1.7b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del metodo: https://github.com/IvanDobrovolsky/audit_dpo
