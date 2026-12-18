# fiale-plus/Ornith-1.5-9B-pi-adapted

## Resumen

Ornith-1.5-9B-pi-adapted es un adaptador LoRA de bajo rango (r=8, alpha=16) publicado por el usuario fiale-plus sobre el modelo base ornith-ai/Ornith-1.5-9B, un transformer hibrido de la familia qwen3_5 con 24 capas de atencion lineal Gated DeltaNet (GDN) y 8 capas de atencion completa. El adaptador especializa el modelo para actuar como agente de programacion dentro del harness pi (operaciones read, edit, write y bash), con solo 1,97 millones de parametros entrenables, lo que representa el 0,021 por ciento de los pesos del modelo base.

La relevancia practica del adaptador reside en su eficiencia: pesa 3,8 MB en formato GGUF LoRA y 7,5 MB en safetensors BF16, y se monta en tiempo de ejecucion sobre un GGUF cuantizado Q4_K_M del modelo base sin anadir VRAM apreciable. Segun la model card, permite ejecutar tareas de edicion multi-archivo en una GPU de portatil con 8 GB de VRAM (RTX 4060 Laptop), reduciendo el consumo de tokens por tarea resuelta en un 38 por ciento y mejorando la tasa de exito en conjuntos de evaluacion retenidos.

El diseno clave es un hallazgo empirico: congelar las 24 capas GDN y adaptar unicamente las 32 proyecciones de atencion completa (q, k, v, o) evita interferencias que degradaban el rendimiento cuando se adaptaban tambien las capas lineales. El modelo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido qwen3_5: 24 capas Gated DeltaNet (atencion lineal) + 8 capas de atencion completa; adaptador LoRA sobre las 32 proyecciones self_attn.{q,k,v,o}_proj |
| Parametros totales | Modelo base 9B (no verificado); adaptador LoRA: 1,97M parametros entrenables (0,021% del total), r=8, alpha=16 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona KV cache unificado de 64K en pruebas con B=4) |
| Tipos de cuantizacion | Adaptador en BF16 (safetensors) y F16 (GGUF LoRA); modelo base usado en Q4_K_M con KV cache q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT) y GGUF LoRA (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura hibrida qwen3_5, que combina 24 capas de atencion lineal Gated DeltaNet con 8 capas de atencion completa. El adaptador LoRA se entrena mediante SFT (supervised fine-tuning) durante 1 epoca y 20 pasos, con rango 8 y alpha 16, aplicado exclusivamente a las 32 proyecciones de las capas de atencion completa, manteniendo congeladas las capas GDN. La model card documenta una ablacion controlada: una variante v1 que adaptaba tambien las 48 proyecciones GDN (80 proyecciones en total, r=16, 3 epocas) obtenia una norma de cambio de pesos media de 0,2500 en GDN frente a 0,0000 en la version final, y sufria interferencias que degradaban el rendimiento (0/8 en el conjunto deep frente a 6/8 de la version QSA-only).

El entrenamiento se realizo sobre tareas de agente de programacion en el harness pi, con operaciones read, edit, write y bash. La model card afirma que no existe solapamiento entre los datos de entrenamiento y las 27 tareas retenidas empleadas en la evaluacion. No se proporcionan datos sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El adaptador se distribuye en dos formatos: un GGUF LoRA nativo de llama.cpp que se monta con `--lora-scaled` sobre un GGUF Q4_K_M del modelo base, y un safetensors PEFT compatible con vLLM y transformers.

## Capacidades

- Generacion de texto conversacional y orientada a tareas de programacion.
- Edicion de codigo multi-archivo mediante las operaciones del harness pi: read, edit, write y bash.
- Razonamiento en modo thinking, con control mediante presupuesto de razonamiento (`--reasoning-budget`, recomendado 2048 en flujo unico y 1536 con B=4).
- Ejecucion de tareas de agente multi-paso: la model card reporta hasta 34 turnos en una tarea del conjunto deep.
- Auditorias de codigo en modo solo lectura (read-only code audits).
- Soporte de tool calling y function calling a traves del formato de herramientas del harness pi.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agente de programacion autonomo en local: el adaptador se monta sobre un GGUF Q4_K_M del modelo base con llama.cpp y `--lora-scaled`, permitiendo ejecutar tareas de edicion multi-archivo en una GPU de 8 GB de VRAM sin coste adicional de memoria.
- Edicion de repositorios Python multi-archivo: la model card reporta un 75 por ciento de exito (6/8) en repos Python profundos frente al 50 por ciento (4/8) del modelo base, con un 38 por ciento menos de tokens por tarea resuelta.
- Auditoria de codigo en modo solo lectura: en el conjunto de 4 tareas de auditoria con B=4, el adaptador mantiene 4/4 aciertos consumiendo 1.456 tokens frente a 5.106 del modelo base (3,5 veces menos) y 55,1 s frente a 149,0 s (2,7 veces mas rapido).
- Integracion en pipelines de CI/CD con batching concurrente: con B=4 el adaptador triplica la tasa de exito en el conjunto deep (3/8 frente a 1/8) con un overhead de VRAM practicamente nulo (6.887 frente a 6.833 MiB).
- Tareas de automatizacion Bash y Git: el adaptador mantiene el 100 por ciento de exito en las tareas gen_07 (triage de logs Bash) y gen_08 (regresion Git) con entre un 10,5 y un 20,8 por ciento menos de tokens y entre 23 y 31 segundos menos de latencia.
- Despliegue con vLLM o transformers: el formato safetensors PEFT permite servir el adaptador junto al modelo base en infraestructura de servidor o fusionarlo con `merge_and_unload()` para distribuirlo como modelo unico.
- Prototipado rapido en portatiles: el tamano de 3,8 MB del GGUF LoRA facilita su distribucion y montaje sobre el modelo base ya descargado, sin necesidad de reentrenar ni redistribuir los pesos completos.

## Benchmarks y rendimiento

Resultados de la model card en conjuntos retenidos sin contaminacion, ejecutados en una RTX 4060 Laptop (8 GB VRAM) con llama.cpp, GGUF Q4_K_M, KV cache q8_0, FlashAttention y `--jinja --reasoning-format deepseek`. La unica variable entre Stock y Adaptado es el montaje del LoRA con `--lora-scaled ...:1.0`.

| Conjunto (16 tareas multi-archivo, -np 1, T=0.6, top_p=0.95, rb=2048) | Stock Ornith-1.5-9B | + LoRA 3,8 MB | Delta |
|---|---:|---:|---|
| Combinado 16 repos no vistos | 6/16 (37,5%) | 9/16 (56,3%) | +18,8 pp (+50% rel., paired 4-1) |
| Deep 8 repos Python multi-archivo | 4/8 (50,0%) | 6/8 (75,0%) | +25,0 pp (paired 3-1) |
| Cross-domain 8 clases (Rust, Node.js, MVCC/asyncio, Bash/Git) | 2/8 (25,0%) | 3/8 (37,5%) | +12,5 pp (paired 1-0, cero regresiones) |
| Tokens por tarea resuelta | 28.009 | 17.377 | -38,0% (1,61x eficiencia) |
| Tokens totales / tiempo de pared | 168.054 / 4.883 s | 156.397 / 4.538 s | -6,9% tokens, -7,1% tiempo |

| Conjunto B=4 (T=0.6, 8 GB VRAM) | Stock | + LoRA 3,8 MB | Ganancia |
|---|---:|---:|---|
| Deep 8 tareas multi-archivo (effort=high) | 1/8 (12,5%) | 3/8 (37,5%) | 3,0x |
| dev_* 8 tareas multi-archivo (rb=4096) | 1/8 (T=0.6) / 2/8 (T=0.2) | 3/8 (37,5%) | +50% a 3x |
| Auditorias solo lectura (4 tareas, low) | 4/4, 5.106 tok, 149,0 s | 4/4, 1.456 tok, 55,1 s | 3,5x menos tokens, 2,7x mas rapido |
| Suite corta 11 tareas validas (low) | 11/11, 57 turnos, 19.378 tok | 10/11, 47 turnos, 16.878 tok | -17,5% turnos, -12,9% tokens |
| VRAM (B=4, KV q8_0 64K) | 6.833 / 8.188 MiB | 6.887 / 8.188 MiB | Overhead practicamente nulo |

Ablacion de arquitectura documentada en la model card:

| Variante | Proyecciones adaptadas | Rango / epocas | Norma media ||dW||_F (QSA / GDN) | Deep 8 (-np 1 / B=4) | Short 11 |
|---|---|---|---:|---:|---:|
| Stock (rb=4096 / rb=2048) | - | - | 0 / 0 | 1/8 (4/8 a 2048) / 1/8 | 11/11 (19,4K tok) |
| v1 (QSA + GDN, 3 ep) | 80 (32 QSA + 48 GDN) | r=16, 3 ep (72 pasos) | 0,1814 / 0,2500 | 0/8 / 1/8 (interferencia GDN) | 8/11 |
| v2 (QSA-only, 1 ep) [release] | 32 (solo self_attn, GDN congelado) | r=8, 1 ep (20 pasos) | 0,0506 / 0,0000 | 6/8 (75%) / 3/8 (37,5%) | 10/11 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un overhead practicamente nulo (6.887 frente a 6.833 MiB en B=4 con KV cache q8_0 de 64K). El modelo base en Q4_K_M con KV cache q8_0 cabe en 8 GB de VRAM.
- GPU recomendadas: NVIDIA GeForce RTX 4060 Laptop GPU (8 GB VRAM), la unica GPU documentada en la model card para todas las pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB de VRAM o mas usando el GGUF Q4_K_M del modelo base.
- Opciones de despliegue: llama.cpp con `--lora-scaled` (formato GGUF LoRA), vLLM y transformers + peft (formato safetensors), o `merge_and_unload()` para fusionar el adaptador en los pesos del modelo base.
- Latencia y throughput estimados: en el conjunto de 16 tareas, 156.397 tokens en 4.538 s de tiempo de pared para el adaptador frente a 168.054 tokens en 4.883 s del modelo base. En auditorias solo lectura con B=4, 55,1 s frente a 149,0 s.
- Ajustes de inferencia recomendados en la model card: `--reasoning-budget 2048` en flujo unico y 1536 con B=4; mantener `--temp 0.6 --top-p 0.95`, ya que T=0.2 induce bucles de repeticion en modelos thinking qwen3_5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (deep 8, -np 1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B (base, stock) | 9B | No disponible | 4/8 (50%) con rb=2048 | No disponible | Hugging Face |
| Ornith-1.5-9B-pi-adapted (v2, QSA-only) | 9B + 1,97M LoRA | No disponible | 6/8 (75%) con rb=2048 | MIT | Hugging Face |
| Ornith-1.5-9B-pi v1 (QSA + GDN, descartada) | 9B + LoRA r=16 | No disponible | 0/8 (-np 1) / 1/8 (B=4) | MIT | No publicada |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye comparativas con modelos de terceros de tamano o tarea similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el adaptador esta orientado a tareas de edicion de codigo con verificacion mediante tests, no a generacion abierta.
- Limitaciones de contexto o idioma: la model card no documenta la longitud de contexto del modelo base ni los idiomas soportados. En las pruebas se uso un KV cache unificado de 64K con B=4.
- Rendimiento en lenguajes compilados o JavaScript: en las 4 tareas gen_01 a gen_04 (Rust con cargo test y Node.js con node --test, sin ejemplos en entrenamiento), tanto el modelo base como el adaptador obtuvieron 0/4 en tests ocultos bajo el limite de 300 s, aunque el adaptador realizo 2,2 veces mas ediciones quirurgicas (12 frente a 4) sin regresiones.
- Regresion observada: en la tarea deep_01_kv_wal el adaptador paso de PASS a FAIL bajo el limite de 300 s (unico par con perdida en el conjunto de 16).
- Sensibilidad a la temperatura: T=0.2 induce bucles de repeticion en modelos thinking qwen3_5; se recomienda T=0.6 y top_p=0.95.
- Restricciones de licencia: MIT, permite uso comercial y modificaciones. El modelo base ornith-ai/Ornith-1.5-9B tiene licencia no disponible en la informacion proporcionada, por lo que conviene verificar sus terminos antes de uso comercial.
- Caveat de produccion: el adaptador solo modifica las 32 proyecciones de atencion completa; su comportamiento depende del GGUF Q4_K_M del modelo base y de las flags de llama.cpp documentadas (`--jinja --reasoning-format deepseek`, `--lora-scaled`).
- Recuento de parametros sin verificar: el tamano de 9B del modelo base no esta verificado en la informacion proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/fiale-plus/Ornith-1.5-9B-pi-adapted
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Harness pi: https://github.com/earendil-works/pi
