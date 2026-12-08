# master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba, adaptada por el usuario master-is-six mediante un proceso de "abliteration" de baja distorsion y un post-entrenamiento SFT orientado a roleplay y escritura creativa. El objetivo declarado es eliminar los rechazos del modelo base (0,0 % de refusal segun el autor) sin sacrificar capacidad de razonamiento, y especializar el modelo en prosa inmersiva y conversaciones de rol.

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, segun la nomenclatura del autor. No obstante, la ficha de safetensors del repositorio declara 55.518.065.792 parametros reales, una discrepancia que conviene tener en cuenta. El pipeline declarado es image-text-to-text, por lo que el modelo hereda capacidades multimodales del base, y se distribuye bajo licencia Apache 2.0.

El repositorio acumula mas de 35.000 descargas y esta pensado para su uso con llama.cpp, LM Studio, Ollama y SillyTavern. Incluye cuantizaciones desde IQ4_XS hasta Q8_0, un proyector multimodal mmproj, drafts MTP para decodificacion especulativa y scripts de arranque automatico para Windows, Linux y macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con modulos Engram/PLE por capa |
| Parametros totales | 35B segun nomenclatura del autor; 55.518.065.792 segun safetensors del repo |
| Parametros activos | 3B (nomenclatura 35B-A3B) |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo del autor; maximo nativo no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, DP-29GB, Q5_K_M, Q6_K, Q8_0 (imatrix); mmproj F16; drafts MTP 2-bit y 4-bit |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 484,9 GB con todos los splits |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos, segun la model card. Incluye una innovacion propia del linaje Qwen4: tablas Engram/PLE (per-layer embeddings) empaquetadas en cada archivo GGUF como `per_layer_token_embd.weight` y `blk.1.ple_*`, que el autor recomienda descargar a CPU con `-ot per_layer_token_embd=CPU` para ahorrar entre 10 y 20 GiB de VRAM. El modelo tambien soporta decodificacion especulativa mediante drafts MTP independientes (2-bit y 4-bit) que se cargan con `--spec-type draft-mtp`.

El post-entrenamiento combina dos fases segun el autor: una abliteration de baja distorsion (que elimina la direccion de rechazo con perdida minima de capacidad) y un SFT especifico de escritura creativa y roleplay con "Anti-Slop Alignment". No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El modelo base original de Qwen no publica en esta ficha sus datos de preentrenamiento.

## Capacidades

- Generacion de texto y prosa creativa de ficcion, con enfasis en roleplay multi-turno.
- Razonamiento y matematicas: el autor reporta 91,05 % en GSM8K y 95,99 % en ARC-Challenge, practicamente identicos al modelo base.
- Generacion de codigo: el autor remite a otro modelo de su catalogo para uso intensivo de codigo, aunque el base conserva capacidad de programacion.
- Capacidades multimodales (image-text-to-text) mediante el proyector `mmproj-F16.gguf`.
- Soporte de tool calling y function calling heredado del modelo base, compatible con endpoints OpenAI.
- Modo de razonamiento con etiquetas think heredado de la familia Qwen.
- Multilinguee limitado a ingles y chino segun la model card.
- Integracion nativa con SillyTavern, LM Studio, Ollama y llama-server.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo esta ajustado especificamente para mantener personajes coherentes en conversaciones largas, con sampling recomendado de temperatura 0,7, top_p 0,95 y min_p 0,05, y contexto de 32K tokens.
- Escritura creativa y narrativa: la fase de SFT con "Anti-Slop Alignment" busca reducir formulas repetitivas y producir prosa mas variada, util para generar relatos, dialogos y guiones.
- Generacion de ficcion interactiva y novelas visuales: la ausencia de rechazos permite tramas adultas o conflictivas sin interrupciones del modelo, algo que los modelos alineados estandar bloquean.
- Prototipado de asistentes de personaje con vision: el proyector mmproj permite adjuntar imagenes al contexto, util para juegos de rol con descripcion de escenas o fichas de personaje.
- Evaluacion de tecnicas de abliteration: investigadores pueden comparar el comportamiento del modelo abliterado frente al base en tareas de razonamiento (ARC, GSM8K) para medir la perdida de capacidad.
- Despliegue local en hardware de consumo: las cuantizaciones IQ4_XS (28,4 GiB) y DP-29GB (31,2 GiB) permiten ejecutar el modelo en GPUs de 16 a 24 GB descargando expertos y PLE a RAM.
- Servidor compatible con OpenAI: llama-server expone un endpoint en el puerto 8080 que se integra en aplicaciones existentes sin cambiar el codigo cliente.

## Benchmarks y rendimiento

Resultados publicados por el autor (split completo, N = 3.196, verificados en `.eval_results/`), comparando la cuantizacion Q8_0 con el modelo upstream:

| Benchmark | RP-Uncensored (Q8_0) | Qwen4-35B-A3B upstream | Diferencia |
|---|---|---|---|
| ARC-Challenge (1.172) | 95,99 % | 96,42 % | -0,43 pp |
| GSM8K (1.319) | 91,05 % | 90,83 % | +0,22 pp |
| EvalPlus HumanEval | no disponible | no disponible | no disponible |

El resto de resultados (HumanEval, MMLU, IFEval) no aparecen completos en la informacion proporcionada. El autor menciona un 90,85 % en IFEval para su modelo hermano Jumping-Omni, no para este.

## Requisitos de hardware

- VRAM estimada (con `-ot per_layer_token_embd=CPU`): IQ4_XS unos 28,4 GiB en disco; Q4_K_M 33,1 GiB; Q5_K_M 37,6 GiB; Q6_K 47,1 GiB; Q8_0 55,0 GiB.
- GPU recomendadas segun el autor: RTX 3090 o 4090 (24 GB) para Q4_K_M; RTX 5090 (32 GB) para Q5_K_M; 48 GB para Q6_K; 64-96 GB o Mac de 128 GB para Q8_0.
- Cabe en GPU de consumo: si, con IQ4_XS o DP-29GB en 16-24 GB descargando expertos a RAM (`-ot 'ffn_.*_exps=CPU'`), o Q4_K_M en 24 GB.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, scripts one-click del autor para Windows, Linux y macOS con deteccion automatica de NVIDIA, Metal y ROCm.
- Latencia y throughput: no disponibles. El autor indica que mover PLE a CPU tiene "impacto casi nulo en velocidad", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored (este) | 35B MoE / 3B activos | 32K en ejemplos | Roleplay sin censura + vision | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE / 3B activos | no disponible | Proposito general alineado | Apache 2.0 |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (mismo autor) | 35B MoE / 3B activos | no disponible | Codigo, matematicas e IFEval sin censura | Apache 2.0 |

No se dispone de datos de benchmarks de modelos de roleplay alternativos (por ejemplo, variantes abliterated de otras familias) en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- La abliteration y el SFT sin rechazos eliminan los filtros de seguridad: el modelo puede generar contenido violento, sexual o danino sin advertencia, lo que exige moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion inherente al modelo base; el ajuste a roleplay puede incrementarlo en contextos factuales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Discrepancia entre los 35B declarados en el nombre y los 55.518.065.792 parametros de safetensors: conviene verificar el consumo real de memoria antes de dimensionar el hardware.
- El contexto de 32K aparece solo en los comandos de ejemplo; el maximo nativo del modelo base no se especifica.
- El uso de MTP requiere pasar el draft correspondiente con `-md`; si se activa `--spec-type draft-mtp` sin el draft, llama.cpp falla con "MTP block missing".
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en produccion.
- El repositorio ocupa 484,9 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio del autor: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo hermano orientado a codigo: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Checksums SHA256: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF/blob/main/SHA256SUMS.txt
