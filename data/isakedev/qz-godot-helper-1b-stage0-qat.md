# isakeDev/qz-godot-helper-1b-stage0-qat

## Resumen

`isakeDev/qz-godot-helper-1b-stage0-qat` es un checkpoint base "Stage 0" del proyecto Qz-Godot-Helper-1B: una version puramente textual de `Qwen/Qwen3.5-0.8B` a la que se ha eliminado el codificador de vision y que se ha entrenado con Quantization-Aware Training (QAT) para alinear su cuantizacion con el tipo `GGML_TYPE_Q4_0` de `llama.cpp` (bloques de 32 con escala FP16 y amax con signo).

El modelo conserva 752,39 millones de parametros en una arquitectura `Qwen3_5ForCausalLM` hibrida (18 capas Gated DeltaNet y 6 capas de atencion GQA completa con 8 cabezas de consulta y 2 de clave/valor, dimension oculta 1024 y vocabulario de 248.320 tokens con embeddings atados). Se ha destilado con KL sobre el vocabulario completo desde `Qwen/Qwen3.5-9B` (profesor en FP8 nativo sobre H100) durante 23 millones de tokens, con enfasis en portugues de Brasil, chat y codigo.

Su relevancia practica esta en ofrecer GGUF listos para ejecucion en movil y edge (415,7 MB en Q4_0 puro y 446,0 MB con cabeza Q5_0) que mejoran de forma medible la perplejidad en PT-BR frente a la cuantizacion post-entrenamiento del modelo original. Es, explicitamente, una base general: la especializacion en Godot 3.5 y 4.2-4.8 llega en las etapas 1-3 del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `Qwen3_5ForCausalLM`: 18 capas Gated DeltaNet + 6 capas de atencion completa GQA (8Q/2KV), H=1024, V=248.320 atado |
| Parametros totales | 752,39 M (texto unicamente, sin codificador de vision) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | `Q4_0` (cuerpo y embeddings atados) y `Q4_0` con cabeza `Q5_0`; pesos BF16 pre-alineados a la rejilla Q4_0 para QAT posterior |
| Idiomas soportados | Portugues (PT-BR) e ingles |
| Licencia | Apache 2.0 (heredada de `Qwen/Qwen3.5-0.8B` y `Qwen/Qwen3.5-9B`) |
| Formato de pesos | safetensors (BF16) y GGUF (`Q4_0`, `Q4_0 + head Q5_0`); incluye `mtp_native.safetensors` con 15 tensores `mtp.*` (MTP-1) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` y mantiene su arquitectura hibrida: 18 capas Gated DeltaNet (attention lineal con compuertas) combinadas con 6 capas de atencion GQA completa, dimension oculta 1024 y un vocabulario de 248.320 tokens con matriz de embeddings y cabeza de salida atadas. Se ha eliminado el codificador de vision, dejando un modelo solo de texto de 752,39 M de parametros. Tambien se preservan los 15 tensores `mtp.*` (MTP-1) preentrenados del modelo original en `mtp_native.safetensors`.

El entrenamiento combina dos tecnicas. Por un lado, QAT con un kernel `@triton.jit` que replica exactamente la cuantizacion `GGML_TYPE_Q4_0` de `llama.cpp` (bloques de 32, escala FP16 tomada del amax con signo) mediante straight-through estimator, con paridad del 100% frente a la referencia y unas 20 veces mas rapido que PyTorch en modo eager; las compuertas `in_proj_ba` de DeltaNet y las normalizaciones se mantienen en BF16. Por otro, destilacion KL sobre el vocabulario completo (248.320 tokens) desde `Qwen/Qwen3.5-9B` en FP8 nativo (`torch._scaled_mm`, 17,5-17,8K tok/s), con T=1.0, peso de KL 1.0 y peso de entropia cruzada 0.0. El corpus suma 23 M de tokens: 15 M iniciales de chat, codigo, PT-BR e ingles, mas 8 M de refinamiento equilibrado (35% codigo bruto Python/JS/TS/C#, 25% texto educativo en ingles, 15% PT-BR y 25% chat).

## Capacidades

- Generacion de texto conversacional multi-turno en portugues de Brasil e ingles.
- Generacion de codigo general: el autor reporta calidad funcional en JavaScript (por ejemplo, funciones `debounce` correctas) y en Python, JS, TS y C# como parte del corpus.
- Control nativo de etiquetas think: modo de razonamiento activado o desactivado mediante `--chat-template-kwargs '{"enable_thinking": false}'`.
- Conocimientos generales y educativos: el ejemplo verificado en la model card resuelve correctamente una explicacion sobre fotosintesis en PT-BR.
- Compatibilidad con endpoints de texto (`text-generation`, etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes y multi-paso: no disponible en la informacion proporcionada.
- Capacidad multimodal (vision, audio): no disponible; el codificador de vision fue eliminado.
- Especializacion en Godot: no incluida en este checkpoint; prevista para las etapas 1-3 del proyecto.

## Casos de uso

- Asistencia de chat offline en movil: con el GGUF de 446 MB (`Q4_0 + head Q5_0`) se puede ejecutar en Termux, PocketPal o LM Studio, gestionando conversaciones en PT-BR o ingles sin conexion y con baja huella de memoria.
- Generacion de fragmentos de codigo en dispositivos edge: el modelo produce funciones utilitarias cortas (como el `debounce` verificado) y puede insertarse en editores o asistentes locales alimentados por `llama-cli`.
- Tutoria educativa en portugues de Brasil: su perplejidad en PT-BR (57,57) es inferior incluso a la del modelo base 0.8B en BF16 (66,57), por lo que es adecuado para explicaciones breves de conceptos tecnicos o cientificos en ese idioma.
- Filtro o preprocesador de datos en pipelines en ingles y portugues: el modelo puede clasificar o reescribir textos cortos en local antes de pasarlos a un modelo mayor, aprovechando su bajo coste de ejecucion.
- Base para el desarrollador de QAT: los safetensors BF16 pre-alineados a la rejilla Q4_0 permiten continuar el entrenamiento cuantizacion-consciente o generar nuevas cuantizaciones sin partir del modelo original.
- Punto de partida para especializacion en Godot: las etapas 1-3 del proyecto (Engram, cartridge ternario denso enchufable y RLVR con `godot --headless`) se construyen sobre este checkpoint congelado, por lo que sirve como base reproducible de ese desarrollo.
- Prototipado de agentes conversacionales con modo sin razonamiento: el interruptor de etiquetas think permite priorizar latencia baja en respuestas directas y activar el razonamiento solo cuando se requiera.

## Benchmarks y rendimiento

Perplejidad (lower is better), evaluada con los mismos prompts fijos y cuantizacion de bloques de 32 identica a `GGML_TYPE_Q4_0` / `Q5_0`:

| Modelo / variante | PT-BR PPL | EN Tech PPL | GDScript PPL |
|---|---:|---:|---:|
| `Qwen/Qwen3.5-9B` (profesor FP8) | 21,058 | 49,802 | 1,890 |
| `Qwen/Qwen3.5-0.8B` original (BF16) | 66,573 | 120,850 | 4,685 |
| `Qwen/Qwen3.5-0.8B` original (PTQ Q4_0) | 77,641 | 121,423 | 5,023 |
| Stage 0 QAT (23 M tok) - Q4_0 puro | 58,900 | 137,728 | 5,004 |
| Stage 0 QAT (23 M tok) - Q4_0 + cabeza Q5_0 | 57,569 | 133,373 | 4,934 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 0,42 GB con el GGUF Q4_0 puro (415,7 MB) y 0,45 GB con la variante Q4_0 + cabeza Q5_0 (446,0 MB); el repositorio completo ocupa 4,0 GB por los safetensors BF16 adicionales.
- GPUs recomendadas: el modelo esta disenado para ejecucion en CPU movil y edge; con 752 M de parametros no requiere GPU dedicada. Para QAT o reentrenamiento, el autor uso H100 para el profesor y kernels Triton de QAT; GPUs consumer como RTX 4090 pueden alojar el modelo BF16 sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (el peso Q4_0 son unos 0,4 GB y en BF16 unos 1,5 GB); tambien cabe en telefonos y dispositivos ARM.
- Opciones de despliegue: `llama.cpp` (probado con la version b13880, `llama-cli` y `llama-completion`), Termux, PocketPal, LM Studio; compatible con endpoints de texto.
- Latencia y throughput: no disponible en la informacion proporcionada; el autor solo indica el objetivo de "maximo tok/s en movil" para la variante Q4_0 pura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `isakeDev/qz-godot-helper-1b-stage0-qat` | 752,39 M (texto) | no disponible (ejemplo con 4096) | PPL PT-BR 57,57; EN Tech 133,37; GDScript 4,93 (Q4_0 + Q5_0 head) | Apache 2.0 | Hugging Face, GGUF listos para usar |
| `Qwen/Qwen3.5-0.8B` original | 0.8B (multimodal) | no disponible | PPL PT-BR 66,57; EN Tech 120,85; GDScript 4,69 (BF16) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-9B` (profesor) | 9B | no disponible | PPL PT-BR 21,06; EN Tech 49,80; GDScript 1,89 (FP8) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otras alternativas de 0.8B en la informacion proporcionada.

## Limitaciones y advertencias

- La perplejidad en finalizacion tecnica en ingles empeora frente al 0.8B original (133,4 frente a 120,9) por el peso de chat y PT-BR en los primeros 15 M de tokens.
- La especializacion en APIs de Godot 4.x aun no existe: es un checkpoint general previo a las etapas 1-3.
- El contexto maximo no esta documentado en la ficha; el ejemplo de uso fija `-c 4096`, por lo que conviene no asumir ventanas mayores sin verificarlo contra el modelo base.
- Solo se declaran portugues (PT-BR) e ingles; el comportamiento en castellano no esta evaluado.
- Riesgo de alucinacion tipico de un modelo de 0,8B: sus conocimientos enciclopedicos son limitados y hereda los sesgos de los datos de destilacion de `Qwen/Qwen3.5-9B`.
- Licencia Apache 2.0 permisiva, incluido uso comercial, pero el nombre del proyecto (Qz-Godot-Helper-1B) sugiere dependencias de marca; conviene revisar terminos de Godot si se integra en productos comerciales.
- El repositorio no incluye evaluacion de seguridad ni de sesgo; los resultados son metricas de perplejidad del autor.
- Las descargas y los "likes" son cero en el momento de la consulta y el modelo acaba de publicarse: sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isakeDev/qz-godot-helper-1b-stage0-qat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han proporcionado enlaces adicionales (papers, blogs, repositorios o demos) en la informacion disponible.
