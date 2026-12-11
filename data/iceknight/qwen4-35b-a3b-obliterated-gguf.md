# IceKnight/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una colección de cuantizaciones GGUF de alta precisión del modelo Qwen4-35B-A3B-OBLITERATED, una variante "abliterada" (sin censura conductual) del Qwen4-35B-A3B de Qwen. El autor de las cuantizaciones es IceKnight, y el modelo base OBLITERATED procede de OBLITERATUS, que aplicó una cirugía de representación zero-LoRA sobre los pesos originales de Qwen. El resultado es un modelo conversacional multimodal (pipeline image-text-to-text) con 35.896.231.808 parámetros totales y arquitectura Mixture-of-Experts (MoE) con expertos enrutados.

La relevancia de esta ficha está en la estrategia de cuantización: en lugar de aplicar una receta uniforme, el autor preserva a alta precisión (Q8_0, Q5_K, Q6_K) exactamente los tensores que la cirugía de OBLITERATUS modificó, y recurre a cuantizaciones más agresivas (GSQ-RCO IQ3_S de ISTA-DASLab) solo en los tensores que permanecen idénticos al modelo stock. Esto permite ofrecer tres builds entre 18,61 GB y 25,40 GB con pérdida de fidelidad medida (KL de 0,0395 a 0,0462 frente al build Q4_K_XL) y Top-1 del 93,6 % al 94,2 %.

El modelo conserva la arquitectura híbrida del Qwen4 original (atención lineal/GDN, MoE con expertos compartidos, capa MTP de decodificación especulativa, indexadores QSA y tabla PLE), y se distribuye bajo licencia Apache 2.0. Es relevante para quienes necesitan un modelo de razonamiento sin restricciones conductuales, con capacidad multimodal y despliegue local en GGUF mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal (GDN), expertos compartidos, capa MTP e indexadores QSA; pipeline image-text-to-text |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible (la model card menciona presupuestos KV de 256K–512K para el build Slim, sin cifra oficial de contexto) |
| Tipos de cuantizacion | Q4_K_XL (5,66 BPW), GSQ-IQ3_S Hybrid (4,59 BPW), GSQ-IQ3_S Slim (4,15 BPW); componentes internos en Q8_0, Q5_K, Q6_K, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XXS, IQ2_XS, IQ1_M, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida: capas de atención lineal (denominadas GDN en los nombres de tensor) combinadas con atención estándar, un bloque MoE con expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) y expertos compartidos (`mlp.shared_expert.down_proj`), hiper-conexiones (`output_hc_*`), indexadores QSA (`indexer.q_proj`, `indexer.k_proj`), una tabla PLE (n-gram/engram) y una capa MTP (Multi-Token Prediction) en `blk.40` para decodificación especulativa. El total de tensores del build es 911, con un tronco principal de 40 capas más la capa MTP.

Sobre el entrenamiento original de Qwen4-35B-A3B no se aporta información en la documentación disponible (número de tokens, composición del dataset, RLHF/DPO). Lo que sí está documentado es el post-procesado: OBLITERATUS aplicó una cirugía de representación zero-LoRA que modifica únicamente `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj`, `mlp.experts.down_proj` (capas L6–L39) y 37 filas de `lm_head.weight` (lexotomía de salida de 37 tokens). Los 80 tensores de expertos enrutados `ffn_gate_exps` y `ffn_up_exps` (21,47B parámetros, dos tercios de los pesos MoE enrutados) permanecen idénticos al modelo stock. Las cuantizaciones de IceKnight explotan este hecho: el build Hybrid copia literalmente esos 80 tensores del build IQ3_S de ISTA-DASLab (con rejillas GSQ y asignación de bits RCO por capa) y mantiene el resto a alta precisión. Los builds omiten la tabla PLE compartida (`--no-ple`), verificada byte-idéntica al stock, y restauran los 31 tensores MTP de `blk.40` desde el Qwen original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito (tag `reasoning` en la model card).
- Procesamiento image-text-to-text (entrada de imagen y texto).
- Generación de código y matemáticas (implícito en el perfil del modelo base, no verificado con benchmarks en la información disponible).
- Tool calling / function calling: no confirmado explícitamente en la información proporcionada.
- Razonamiento multi-paso y uso como agente: no confirmado explícitamente.
- Capacidades multilingües: no disponibles.
- Modo "uncensored"/"abliterated": el modelo ha sido sometido a cirugía para eliminar restricciones conductuales, lo que cambia el perfil de rechazo.
- Decodificación especulativa mediante la capa MTP restaurada (`blk.40`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Despliegue local en estaciones con 24 GB de VRAM: el build GSQ-IQ3_S-Hybrid (20,61 GB) cabe en una RTX 4090 o A6000 con cuantización de 4,59 BPW, permitiendo inferencia de un MoE de 35B en hardware de consumo alto.
- Equipos con 12–16 GB de VRAM y 32 GB de RAM: el build Slim (18,61 GB, 4,15 BPW) está diseñado explícitamente para estos presupuestos y para ventanas KV de 256K–512K, útil en asistentes de documento largo con offload parcial a CPU.
- Investigación sobre alineación y censura: al ser una variante abliterada, sirve para estudiar diferencias de comportamiento respecto al Qwen4-35B-A3B stock en tareas de rechazo, sesgo y seguridad.
- Razonamiento con decodificación especulativa: la capa MTP restaurada permite acelerar la generación en llama.cpp, adecuado para pipelines de razonamiento de cadena larga donde la latencia importa.
- Procesamiento multimodal de documentos: el pipeline image-text-to-text permite extraer y razonar sobre contenido de imágenes y texto combinados en un mismo flujo.
- Fine-tuning ligero sobre GGUF (LoRA): la preservación de los tensores modificados a Q5_K/Q6_K/Q8_0 reduce el ruido de cuantización en las capas sensibles, lo que es útil si se planea adaptar el modelo con LoRA sobre los expertos enrutados.
- Evaluación comparativa de recetas de cuantización: los tres builds con KL y Top-1 medidos frente a Q4_K_XL permiten reproducir estudios de degradación por cuantización en arquitecturas MoE híbridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta métricas internas de fidelidad de cuantización respecto al build Q4_K_XL:

| Build | Tamano | BPW | KL (code) | Top-1 vs Q4_K_XL |
|---|---|---|---|---|
| Q4_K_XL | 25,40 GB | 5,66 | referencia | referencia |
| GSQ-IQ3_S Hybrid | 20,61 GB | 4,59 | 0,0395 | 94,2 % |
| GSQ-IQ3_S Slim | 18,61 GB | 4,15 | 0,0462 | 93,6 % |

## Requisitos de hardware

- VRAM estimada: 25,40 GB (Q4_K_XL), 20,61 GB (Hybrid), 18,61 GB (Slim) solo para pesos; añadir el presupuesto KV según contexto.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 24 GB (Hybrid y Slim con margen ajustado), A6000 48 GB.
- Consumer GPU: el build Slim está pensado para equipos de 12–16 GB de VRAM con 32 GB de RAM mediante offload; el Hybrid encaja en 24 GB; el Q4_K_XL requiere 32 GB o más de VRAM o offload parcial.
- Opciones de despliegue: llama.cpp (versiones `c3e91d6` y `dd3417b` citadas), Ollama y otros frontends compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en endpoints tipo TGI/vLLM, aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IceKnight/Qwen4-35B-A3B-OBLITERATED-GGUF | 35,9B totales | no disponible | Apache 2.0 | GGUF | Variante abliterada, 3 builds 4,15–5,66 BPW |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35,9B totales | no disponible | Apache 2.0 | safetensors BF16 | Base sin cuantizar del que derivan los GGUF |
| Qwen/Qwen4-35B-A3B | 35,9B totales | no disponible | Apache 2.0 | safetensors | Modelo stock alineado, sin cirugía abliterada |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35,9B totales | no disponible | Apache 2.0 | GGUF | Cuantización GSQ-RCO IQ3_S del stock, usada como fuente de los tensores de expertos |

## Limitaciones y advertencias

- El modelo ha sido abliterado: elimina mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o sensible sin filtros. No apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación no cuantificado en la información disponible; el proceso de cuantización añade degradación adicional medida en KL 0,0395–0,0462 frente al build de referencia.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe más allá del comportamiento del modelo base.
- Longitud de contexto oficial no especificada; los presupuestos KV de 256K–512K citados son orientativos para el build Slim.
- La omisión de la tabla PLE (`--no-ple`) y la restauración de la capa MTP desde el stock implican que el comportamiento puede diferir del modelo OBLITERATED original en decodificación especulativa y en tareas dependientes de n-gramas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin censura recae en el desplegador.
- No se han publicado evaluaciones de seguridad ni benchmarks estándar; la adopción en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IceKnight/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo stock: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Imatrix de Unsloth citada en la model card: `unsloth/Qwen4-35B-A3B-GGUF` (referencia textual, sin URL verificada en la información disponible)
- llama.cpp: no se proporciona URL en la información disponible
