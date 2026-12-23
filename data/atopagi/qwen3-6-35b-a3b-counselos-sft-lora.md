# atopagi/qwen3.6-35b-a3b-counselos-sft-lora

## Resumen

`atopagi/qwen3.6-35b-a3b-counselos-sft-lora` es un ajuste fino (SFT mediante LoRA) del modelo `unsloth/Qwen3.6-35B-A3B`, un transformer de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario `atopagi` en Hugging Face y esta pensado, por el nombre del repositorio, para una tarea de dominio especifica de "counselos" (asesoramiento o consejo), aunque la model card no documenta el dataset ni los objetivos concretos del entrenamiento.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y un tamano de repositorio de 3,7 GB, lo que sugiere que se almacenan los adaptadores LoRA o una version cuantizada comprimida en lugar de los pesos completos en bf16 (que rondarian los 70 GB). Es relevante porque demuestra el flujo habitual de personalizacion de modelos MoE grandes con Unsloth y TRL sobre hardware asequible, aunque la documentacion disponible es minima y no incluye evaluaciones.

El modelo base pertenece a la familia Qwen 3.6 y esta etiquetado como `qwen3_5_moe`, lo que indica una arquitectura MoE de la serie Qwen 3.5/3.6. La informacion publica disponible no detalla la longitud de contexto, los idiomas completos ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, etiqueta `qwen3_5_moe` |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B), segun el sufijo A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo ocupa 3,7 GB, compatible con cuantizacion 4-bit o adaptadores LoRA) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `unsloth/Qwen3.6-35B-A3B` |
| Libreria | transformers |
| Tamano del repositorio | 3,7 GB |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del modelo base `unsloth/Qwen3.6-35B-A3B`, que emplea una arquitectura Mixture of Experts con 35B parametros totales y unos 3B activos por token. El sufijo `A3B` confirma que solo se activa una fraccion pequena de los expertos en cada paso, lo que reduce el coste computacional de inferencia respecto a un modelo denso de 35B.

El entrenamiento se realizo con Unsloth (que acelera el fine-tuning de modelos grandes) y TRL, segun las etiquetas del repositorio. El nombre del repositorio indica una tecnica LoRA sobre SFT, y el tamano de 3,7 GB del repo es coherente con adaptadores LoRA o pesos cuantizados en lugar de pesos completos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del ajuste. Tampoco se documenta si el modelo base utiliza decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen 3.6.
- Razonamiento y matematicas: capacidades tipicas de la familia Qwen, aunque no verificadas en esta ficha por falta de benchmarks.
- Generacion de codigo: el modelo base Qwen 3.6 soporta tareas de programacion, pero no se han publicado evaluaciones del ajuste.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible; depende del modelo base y del ajuste.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: la model card declara unicamente ingles (`en`), por lo que el uso en castellano no esta garantizado.
- Capacidad especial de dominio: el nombre del repositorio sugiere un ajuste para tareas de asesoramiento ("counselos"), pero no se detalla la tarea concreta.

## Casos de uso

- Asistente de asesoramiento en ingles: el modelo parece ajustado para tareas de consejo o counseling; podria usarse en un chatbot de apoyo conversacional en ingles, siempre que se valide la calidad del ajuste con pruebas propias.
- Prototipado de fine-tuning de modelos MoE: sirve como ejemplo reproducible de como aplicar LoRA sobre un MoE de 35B con Unsloth y TRL, util para equipos que quieran replicar el pipeline.
- Experimentacion academica con modelos MoE: util para investigar el comportamiento de adaptadores LoRA sobre arquitecturas MoE de Qwen 3.6.
- Inferencia en hardware limitado: al tener solo ~3B parametros activos, el modelo puede desplegarse con cuantizacion 4-bit en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) si los pesos completos se cuantizan, aunque el repo de 3,7 GB sugiere ya una version compacta.
- Generacion de texto en ingles en pipelines de transformers: compatible con `text-generation-inference` y `transformers`, lo que facilita su integracion en servicios de generacion de texto.
- Evaluacion comparativa de ajustes SFT: puede emplearse como punto de partida para comparar el efecto de LoRA en tareas de dominio frente al modelo base `unsloth/Qwen3.6-35B-A3B`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un MoE de 35B en bf16 requiere aproximadamente 70 GB de VRAM; en cuantizacion 4-bit, alrededor de 18-20 GB.
- GPU recomendadas: para pesos completos en bf16, A100 80 GB o H100 80 GB; para cuantizacion 4-bit, RTX 4090 (24 GB) o A6000 (48 GB).
- Cabe en consumer GPU: si se cuantiza a 4-bit, es posible en RTX 4090; en 8-bit, requeriria al menos 40 GB (A100 40 GB o A6000).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible con MoE), llama.cpp/Ollama si se dispone de GGUF (no confirmado en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| atopagi/qwen3.6-35b-a3b-counselos-sft-lora | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-MoE (familia Qwen 3) | variable (p. ej. 30B-A3B) | 32K-128K segun version | Apache 2.0 | Hugging Face |
| Mixtral 8x7B | 46,7B totales / ~12,9B activos | 32K | Apache 2.0 | Hugging Face |

La comparativa se basa en datos publicos de la familia Qwen y de Mixtral; no se dispone de benchmarks del ajuste `counselos-sft-lora` para comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste de un modelo base en ingles, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado; cualquier uso en produccion requiere validacion con datos propios.
- Limitaciones de contexto o idioma: la model card declara solo ingles; no se garantiza un buen rendimiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset de ajuste deben verificarse por separado.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, sin benchmarks ni documentacion del dataset de entrenamiento; se recomienda tratar el modelo como experimental y validar su calidad antes de desplegarlo.
- El tamano de 3,7 GB sugiere que el repo contiene adaptadores LoRA o pesos cuantizados; es necesario confirmar el formato exacto antes de intentar cargarlo con transformers.

## Enlaces

- Hugging Face: https://huggingface.co/atopagi/qwen3.6-35b-a3b-counselos-sft-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.6-35B-A3B
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- Qwen (familia de modelos): https://huggingface.co/Qwen
