# endomorphosis/Qwen3.5-0.8B-bilateral-sft

## Resumen
Qwen3.5-0.8B-bilateral-sft es un ajuste supervisado (SFT) del checkpoint text-only `principled-intelligence/Qwen3.5-0.8B-text-only`, publicado por el usuario de Hugging Face endomorphosis con licencia Apache 2.0. El modelo resuelve una tarea muy concreta: la conversión bidireccional entre texto en lenguaje natural y enunciados formales en estilo Lean, mediante dos direcciones denominadas `formalize` (natural a formal) y `verbalize` (formal a natural). Es relevante porque demuestra un pipeline de entrenamiento reproducible y auditado (hashes SHA-256 de pesos, token cache y manifiestos) sobre un modelo de 752 millones de parámetros, orientado al dominio legal y a la formalización matemática verificable.

La arquitectura es de tipo causal-LM (transformer decoder-only), con 24 capas, dimensión oculta 1024 y vocabulario de 248 320 tokens. El entrenamiento se hizo con AdamW, a una tasa de aprendizaje de 2e-4, batch de 8 y 27 514 pasos (aproximadamente una época) sobre 220 104 ejemplos de entrenamiento y 12 030 de validación, con longitud máxima de secuencia de 2048 tokens.

No obstante, la propia model card advierte de una deriva de verbosidad al final del entrenamiento: la proporción de longitud entre generación y referencia sube a 4,20 en `formalize` y 8,07 en `verbalize`, y el exact match en 16 sondas fijas cae a 0, aunque la pérdida de validación sea muy baja (0,0044). Es, por tanto, un modelo de investigación con advertencia explícita de uso.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal decoder-only, text-only) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (max_len de entrenamiento); longitud máxima nativa del base no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), bfloat16 |
| Capas / dimension oculta / vocabulario | 24 capas / 1024 / 248 320 |
| Modelo base | principled-intelligence/Qwen3.5-0.8B-text-only |
| Tarea | SFT bilateral: formalize (natural -> Lean) y verbalize (Lean -> natural) |
| Libreria | transformers (>= 5.2.0 segun el autor) |

## Arquitectura y entrenamiento
El modelo es un transformer causal decoder-only de 24 capas con dimensión oculta 1024 y vocabulario de 248 320 tokens, guardado en bfloat16 mediante `save_pretrained(safe_serialization=True)`. El tokenizer y la plantilla de chat se heredan sin cambios del checkpoint base. El objetivo de entrenamiento es causal-LM supervisado sobre las completaciones únicamente (tokens de prompt enmascarados con -100), con cross-entropy desplazada por trozos (`chunk=2048`) para evitar copias completas de logits en fp32. Se usó `gradient_checkpointing`, atención SDPA, tf32 permitido y AdamW con lr 2e-4, betas (0,9 / 0,999), eps 1e-8, weight decay 0,01 y grad clip 1,0. El entrenamiento se hizo en una única NVIDIA GeForce RTX 3090 con torch 2.11.0+cu128 y transformers 5.27.1 (CUDA 12.8).

Los datos provienen del release `uslm-119-102-files-v1`, con manifiesto fijado por hash. Se construyeron pares bilaterales (text, lean); las direcciones `text <-> reconstruction` se descartaron porque en 85 024 de 85 149 filas (el 99,9 %) el texto y la reconstrucción eran idénticos, lo que las convertía en tareas de copia. Tras filtrar lados vacíos y aplicar `max_chars=6000`, quedaron 220 104 ejemplos de entrenamiento (924 descartados) y 12 030 de validación. Se tokenizó a `max_len=2048` con 4 truncamientos. La evaluación se realizó cada 500 pasos (56 evaluaciones en total: pérdida de validación y 16 sondas de generación fijas con exact match y ratio de longitud).

## Capacidades
- Conversión `formalize`: transforma texto en lenguaje natural en un enunciado formal de estilo Lean.
- Conversión `verbalize`: transforma un enunciado formal de estilo Lean en texto en lenguaje natural.
- Generación de texto autoregresiva con plantilla de chat (`tokenizer` y `chat_template` heredados del base).
- Causal-LM text-only: sin codificador de visión ni comportamiento multimodal.
- No se documenta tool calling, function calling, modo thinking, agentes ni multi-step reasoning.
- No se documentan capacidades multilingües específicas; los idiomas soportados figuran como no disponibles.
- Capacidad específica del dominio: terminología legal y formalización matemática orientada a el asistente de verificación Lean, aunque el rendimiento fuera de dominio se degrada según el autor.

## Casos de uso
- Formalización automática de cláusulas legales: el modelo recibe texto contractual en lenguaje natural y produce un enunciado formal en estilo Lean, útil para pipelines de auditoría y razonamiento legal asistido.
- Verbalización de enunciados formales: convierte especificaciones Lean en explicaciones legibles para revisores no técnicos, por ejemplo en informes de cumplimiento normativo.
- Generación asistida de lemas en el asistente de verificación: propone enunciados formales intermedios que luego un humano o un modelo mayor verifica, aprovechando su formato de salida consistente.
- Construcción y mantenimiento de bases de conocimiento legal formalizado: al tener entrenamiento bilateral, permite idas y vueltas entre la fuente natural y la representación formal para detectar incoherencias.
- Prototipado en investigación de razonamiento formal: el checkpoint sirve como línea base reproducible (hashes y manifiesto documentados) para comparar pipelines de SFT bilateral frente a modelos mayores.
- Inferencia en entornos con recursos limitados: con 752 millones de parámetros cabe en GPUs consumer (una RTX 3090 basta para entrenar), lo que permite experimentación local sin infraestructura de centro de datos.
- Filtrado y normalización de corpora legales: la dirección `formalize` puede usarse para convertir documentos en formulaciones estandarizadas antes de procesarlos con otros modelos o bases de datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una tabla de evaluación interna con 16 sondas fijas:

| Paso | Train loss | Val loss | Exact match en sondas | Ratio de longitud (generación/referencia) |
|---|---|---|---|---|
| 500 | 0,0904 | 0,1370 | 0,125 | 1,27 |
| 27 514 (final) | 0,0014 | 0,0044 | 0,000 | 5,65 |

La model card desglosa el ratio de longitud final por dirección: 4,20 para `formalize` y 8,07 para `verbalize`. El autor indica que las generaciones se alargan respecto a las referencias al final del entrenamiento y que el exact match de las 16 sondas es 0, lo que debe leerse como una advertencia de deriva de verbosidad, no como una valoración de calidad. El historial completo por paso (con los SHA-256 de `model.pt` y `optimizer.pt`) está en el `receipt.json` del entrenamiento.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 1,5 GB de pesos más el overhead de activaciones; con cuantización a 8 bits bajaría a unos 0,75-0,8 GB, aunque no se publican versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para bfloat16; el entrenamiento del autor se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) con checkpointing de gradientes.
- Cabe en GPU consumer: sí (RTX 3050, RTX 4060, RTX 4090, modelos con >= 2-4 GB de VRAM); también en CPU, aunque sin latencias documentadas.
- Opciones de despliegue: transformers >= 5.2.0 con `Qwen3_5ForCausalLM`; el autor indica que el soporte en vLLM, SGLang, llama.cpp y Ollama sigue la advertencia del modelo base y no está verificado en este repositorio.
- Latencia y throughput estimados: no disponibles. El entrenamiento usó batch 8, `attn_implementation=sdpa` y `max_new_tokens=256` en el ejemplo de uso, sin mediciones de rendimiento publicadas.
- Almacenamiento: 1,5 GB de tamaño total del repositorio.

## Comparativa con modelos similares
No hay datos de benchmarks comparables publicados en la información disponible. A modo orientativo de la familia y del tamaño:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| endomorphosis/Qwen3.5-0.8B-bilateral-sft | 752 M | 2048 (entrenamiento) | SFT bilateral legal Lean / natural | Apache 2.0 | Checkpoint recién publicado, 0 descargas |
| principled-intelligence/Qwen3.5-0.8B-text-only | ~0,8 B (según nombre) | no disponible | Base text-only de Qwen3.5 | no disponible | Modelo base |
| Qwen/Qwen3.5-0.8B (original) | 0,8 B | no disponible en la fuente | Causal-LM instruct/base | Apache 2.0 | Referencia de la familia |

## Limitaciones y advertencias
- Solo texto: no hay codificador de visión ni comportamiento multimodal.
- Dominio específico: está entrenado sobre los pares legal/Lean del release `uslm-119-102-files-v1`; el estilo y la jerga fuera de dominio se degradan.
- Deriva de verbosidad documentada: ratios de longitud de 4,20 en `formalize` y 8,07 en `verbalize` al final del entrenamiento, con exact match 0 en 16 sondas; los usuarios deben imponer restricciones de longitud o de estructura.
- Sin ajuste de seguridad ni de instrucciones más allá de este SFT: no es un modelo alineado para uso general.
- Compatibilidad verificar: probado solo con transformers >= 5.2.0 (`Qwen3_5ForCausalLM`); vLLM, SGLang, llama.cpp y Ollama no están verificados en este repositorio.
- Idiomas soportados no disponibles en los metadatos; no hay garantía de comportamiento multilingüe.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; en una tarea de formalización, las alucinaciones pueden producir enunciados Lean plausibles pero incorrectos.
- Licencia Apache 2.0: permite uso comercial con las condiciones de la licencia, pero el autor no ofrece garantías de idoneidad; la lista de limitaciones es explícita al respecto.
- Repositorio recién creado (29 de diciembre de 2026) con 0 descargas y 0 likes: sin validación comunitaria todavía.

## Enlaces
- Hugging Face: https://huggingface.co/endomorphosis/Qwen3.5-0.8B-bilateral-sft
- Modelo base: https://huggingface.co/principled-intelligence/Qwen3.5-0.8B-text-only
- Licencia referenciada: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Pipeline transformers: https://huggingface.co/docs/transformers (no específico del modelo)
- Script de entrenamiento y datos: referenciados en la model card como `ipfs_datasets_py/scripts/ops/autoencoder/train_bilateral_smollm2.py` y release `uslm-119-102-files-v1`; no se proporcionan URL públicas en la información disponible.
