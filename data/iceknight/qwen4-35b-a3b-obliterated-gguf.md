# IceKnight/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es un conjunto de cuantizaciones en formato GGUF de un modelo MoE (mezcla de expertos) de Qwen4, concretamente de la variante de 35B de parámetros totales y 3B activos, que ha sido sometida a una cirugía de representación sin LoRA («abliteration» u «obliteration») por parte de OBLITERATUS para eliminar los mecanismos de rechazo y censura del modelo original. El trabajo de cuantización y empaquetado lo firma el usuario IceKnight y está diseñado para su uso con llama.cpp, preservando a alta precisión las matrices que fueron modificadas durante el proceso de abliteration.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 de Alibaba y se caracteriza por una arquitectura MoE con 35.896.231.808 parámetros totales, 40 capas de tronco más una capa MTP (multi-token prediction) adicional, y capacidades multimodales (pipeline image-text-to-text) así como etiquetas think para razonamiento explícito. La versión presentada aquí mantiene esa arquitectura pero elimina la tabla PLE (n-gram/engram) compartida, verificada como idéntica byte a byte a la del modelo stock, reduciendo así el tamaño de los ficheros sin pérdida funcional.

La relevancia actual reside en que ofrece builds alternativos de precisión mixta —desde 18,52 GB con ~4,13 BPW hasta 25,40 GB con 5,66 BPW— que permiten ejecutar un modelo MoE multimodal de 35B en equipos con entre 20 y 32 GB de memoria, manteniendo un KL bajo frente a la línea base Q4_K_XL (0,0254 en código para el build UD3.5-IQ3_S-Slim) y protegiendo las matrices alteradas por OBLITERATUS a Q5_K/Q6_K/Q8_0. El modelo ha registrado 32.698 descargas desde su creación el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal con capa MTP (blk.40) y PLE omitida |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | 3B (según denominación A3B; dato exacto de expertos activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL, UD3.5-IQ3_S-Slim, GSQ-IQ3_S-Hybrid, GSQ-IQ3_S-Slim (con mezclas Q2_K/IQ2_XS/IQ3_XXS/IQ2_S/IQ2_XXS/IQ2_XS/IQ1_M, Q4_K, Q5_K, Q6_K, Q8_0, BF16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con safetensors BF16 como origen) |

Ficheros disponibles y tamaños:

| Fichero | Tamaño | BPW | Uso recomendado |
|---|---:|---:|---|
| Qwen4-35B-A3B-OBLITERATED-no-ple-UD3.5-IQ3_S-Slim.gguf | 18,52 GB | 4,13 | Mejor build 3-bit en conjunto |
| Qwen4-35B-A3B-OBLITERATED-no-ple-Q4_K_XL.gguf | 25,40 GB | 5,66 | Máxima precisión si caben 25+ GB |
| Qwen4-35B-A3B-OBLITERATED-no-ple-GSQ-IQ3_S-Hybrid.gguf | 20,61 GB | 4,59 | Protección de tensores modificados a Q5_K/Q6_K/Q8_0 |
| Qwen4-35B-A3B-OBLITERATED-no-ple-GSQ-IQ3_S-Slim.gguf | 18,61 GB | 4,15 | Build intermedio, superado por UD3.5-IQ3_S-Slim |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas de tronco (`L0-L39`) más una capa MTP (`blk.40`) que permite decodificación especulativa con drafting integrado; los tensores MTP de `blk.40` fueron restaurados desde `Qwen/Qwen4-35B-A3B` (31 tensores intactos, cuantizados a Q5_K con indexer en BF16). El modelo incluye mecanismos de atención lineal (`linear_attn.out_proj`) y atención estándar (`self_attn.o_proj`), así como expertos compartidos (`mlp.shared_expert.down_proj`) y expertos enrutados (`mlp.experts.down_proj` y `ffn_gate_exps`/`ffn_up_exps`). La tabla PLE compartida (n-gram/engram) se omite en todos los builds por ser byte a byte idéntica a la del modelo original.

El proceso de cuantización emplea una importance matrix calibrada por Unsloth (`imatrix_unsloth.gguf_file`, 632 entradas / 93 chunks) en el build Q4_K_XL, y matrices aprendidas de Gumbel-Softmax Quantization con optimización Riemánica restringida (GSQ-RCO) de ISTA-DASLab para los builds GSQ. Los builds tipo GSQ realizan un empalme exacto (splice) byte a byte de 80 tensores `ffn_gate_exps`/`ffn_up_exps` desde `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` (21,47B parámetros, dos tercios de los pesos MoE enrutados, sin modificar por OBLITERATUS), con asignación de bits por capa (`IQ3_S` x54, `IQ3_XXS` x14, `IQ2_S` x4, `IQ2_XXS` x4, `IQ2_XS` x2, `IQ1_M` x2). En el build Slim, 34 tensores `ffn_down_exps` (L6–L39) se cuantizan a Q4_K con imatrix.

La cirugía de abliteration sin LoRA modifica únicamente `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj`, `mlp.experts.down_proj` (L6–L39) y 37 filas de `lm_head.weight` («lexotomía» de 37 tokens de salida); estos tensores se protegen a Q8_0 o Q5_K/Q6_K para evitar cuantizar los pesos alterados. No hay datos disponibles sobre dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo explícito (etiquetas think en el modelo base Qwen4).
- Comprensión multimodal de imagen y texto (pipeline `image-text-to-text`).
- Generación de código, con métricas KL de cuantización específicas para code (KL 0,0254 en UD3.5-IQ3_S-Slim; 0,0395 en GSQ-IQ3_S-Hybrid).
- Razonamiento multi-paso y soporte de agentes y conversaciones multi-turno (etiqueta `conversational`, `endpoints_compatible`).
- Comportamiento «uncensored» por eliminación de los mecanismos de rechazo vía abliteration (etiquetas `abliterated`, `uncensored`, `obliterated`).
- Decodificación especulativa mediante la capa MTP restaurada (`blk.40`), con aceptación de borradores reportada como superior en el build UD3.5-IQ3_S-Slim.
- Compatible con llama.cpp (tag `llama.cpp`) y endpoints estilo OpenAI.
- Idiomas soportados: no disponibles.

## Casos de uso

- Inferencia local de un MoE multimodal de 35B en estaciones de trabajo de 24 GB: usar el build UD3.5-IQ3_S-Slim (18,52 GB) permite cargar el modelo completo en una RTX 4090 o RTX 5090 con margen para contexto y overlays.
- Asistentes conversacionales sin restricciones temáticas: el proceso de abliteration elimina rechazos de censura, adecuado para prototipos de investigación sobre robustez y alineación en los que se necesita que el modelo no eluda preguntas.
- Razonamiento multi-paso y agentes: las etiquetas think del modelo base y el soporte conversacional/multi-turno lo hacen apto para cadenas de razonamiento con herramientas (tool calling en el modelo base; no se detalla soporte específico en esta ficha).
- Generación y revisión de código con llama-server: los builds SLIM reportan KL de code 0,0254–0,0395 y 88,3%–94,2% de Top-1 frente a Q4_K_XL, suficiente para autocompletado y revisión en IDE o pipelines CI.
- Investigación en seguridad y red-teaming de modelos: la combinación de abliteration + cuantizaciones documentadas permite estudiar cómo la cuantización afecta a los mecanismos de rechazo eliminados.
- Despliegue con decodificación especulativa: la capa MTP restaurada acelera la generación en llama.cpp, útil para asistentes interactivos de baja latencia.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite describir o extraer información de capturas y diagramas técnicos en local, sin envío a servicios externos.
- Prototipado en investigación académica: los cuatro builds con BPW documentados (4,13 a 5,66) permiten trazar curvas precisión/tamaño para estudiar el impacto de la cuantización en modelos MoE abliterados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son métricas de fidelidad de cuantización frente al build Q4_K_XL:

| Build | BPW | KL (code) | Top-1 vs Q4_K_XL | Ahorro frente a Hybrid |
|---|---:|---:|---:|---:|
| UD3.5-IQ3_S-Slim | 4,13 | 0,0254 | 88,3% | -2,09 GB |
| Q4_K_XL | 5,66 | referencia | 100% | +4,79 GB |
| GSQ-IQ3_S-Hybrid | 4,59 | 0,0395 | 94,2% | referencia |
| GSQ-IQ3_S-Slim | 4,15 | no disponible | no disponible | -2,00 GB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~19 GB para UD3.5-IQ3_S-Slim y GSQ-IQ3_S-Slim (18,5–18,6 GB de pesos), ~21 GB para GSQ-IQ3_S-Hybrid (20,61 GB) y ~26 GB para Q4_K_XL (25,40 GB), más el espacio de contexto KV y buffers.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 (32 GB) para los builds Slim; A6000/RTX 6000 Ada (48 GB) o A100/H100 para los builds mayores o contextos largos.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) para los builds Slim con contexto moderado; los builds de 25,4 GB requieren 32 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (verificado por la librería `gguf` y el tag `llama.cpp`), Ollama y llama-server (endpoints compatibles OpenAI; etiqueta `endpoints_compatible`). No se indica soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Checksums SHA-256 de los cuatro ficheros publicados en la model card (útil para verificar descargas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | ~35,9B totales / 3B activos | no disponible | línea base con rechazos activos | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-OBLITERATED (BF16) | ~35,9B / 3B activos | no disponible | versión abliterada sin cuantizar; referencia de los GGUF | Apache 2.0 | Hugging Face (OBLITERATUS) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | ~35,9B / 3B activos | no disponible | build IQ3_S con GSQ-RCO; base de los empalmes GSQ | no disponible | Hugging Face (ISTA-DASLab) |
| Este modelo (GGUF de OBLITERATED) | ~35,9B / 3B activos | no disponible | KL de code 0,0254–0,0395 frente a Q4_K_XL | Apache 2.0 | Hugging Face (IceKnight) |

No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para ninguno de estos modelos en la información disponible.

## Limitaciones y advertencias

- Alucinación: al tratarse de una cuantización de 3–4 bits de los expertos enrutados, puede incrementarse el riesgo de errores factuales frente a BF16; se recomienda validar en dominios sensibles.
- Sesgos: la abliteration elimina rechazos pero no corrige sesgos subyacentes del modelo base; puede producir contenido inapropiado o no seguro sin control adicional.
- Idiomas: no hay datos de cobertura lingüística; verificar el comportamiento en castellano antes de producción.
- Contexto: no se especifica longitud de contexto soportada; los builds BGUF de llama.cpp dependen de la configuración de RoPE y memoria disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 y las herramientas asociadas deben revisarse si se redistribuye.
- Compatibilidad: los builds `--no-ple` omiten la tabla PLE compartida; verificar que la versión de llama.cpp usada gestione correctamente la ausencia de esas capas (metadatos PLE preservados).
- La capa MTP (`blk.40`) se restauró desde el modelo stock, por lo que su comportamiento de drafting puede diferir del esperado tras la abliteration.
- El build GSQ-IQ3_S-Slim está marcado como superado por UD3.5-IQ3_S-Slim.
- No inventar valores de benchmarks: no hay números publicados de MMLU, HumanEval ni GSM8K en la información disponible.
- El repo ocupa 83,1 GB en total, por lo que descargar solo el fichero GGUF deseado evita consumir disco innecesario.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IceKnight/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo base abliterado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Cuantizaciones dinámicas de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Build GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
