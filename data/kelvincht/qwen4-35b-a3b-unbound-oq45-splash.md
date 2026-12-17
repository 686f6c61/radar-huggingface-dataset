# kelvincht/Qwen4-35B-A3B-Unbound-oQ45-Splash

## Resumen

Qwen4-35B-A3B-Unbound-oQ45-Splash es una cuantizacion MLX-affine de 4,5 bits por peso (bpw) del finetune Unbound v1.4 de Qwen4-35B-A3B, publicada por el usuario kelvincht. El modelo base es un MoE de Qwen (Alibaba) con 35B parametros totales y 3B activos por token, y el finetune Unbound procede de la linea de adaptadores LoRA de nokeepai (adaptadores 01-10 reconstruidos). El checkpoint ocupa 37,6 GB en formato MLX affine y se sirve con el runtime Splash bajo el identificador `qwen-4-35b-a3b-splash`.

La relevancia de esta build es concreta: las conversiones estandar a 4 bits en MLX de este finetune caian en bucles de razonamiento (thinking loops) con prompts de escala agente, con 2 de 5 casos alcanzando el limite de tokens en una prueba de 3 peticiones concurrentes de ~90K tokens. El autor aislo la causa en la precision de los tensores densos en formato MLX y reasigno bits por clase de tensor (atencion, linear-attention Gated DeltaNet, mixers de hyper-connection y embeddings a 8 bits; router en BF16; expertos enrutados a 4-5 bits), replicando la asignacion de precision de una cuantizacion GGUF UD-Q4_K_M que no presentaba el fallo.

La build 1.4 es la version de produccion actual (tag `v1.4-oq45`); la 1.1 se conserva en la rama `v1.1-oq45`. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con linear-attention (Gated DeltaNet), hyper-connection mixers y MTP (multi-token prediction); familia `qwen4_moe` |
| Parametros totales | 35B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el identificador del modelo; recuento no verificado) |
| Longitud de contexto | no disponible (la model card menciona prompts de ~90K tokens en pruebas, sin declarar ventana maxima) |
| Tipos de cuantizacion | MLX affine ~4,5 bpw; asignacion por tensor: atencion/linear-attention/mixers/embeddings 8/64, shared expert gate/up/down 8/128, router BF16, routed experts gate/up 4/64 (capas 32-39: 5/64), routed experts down 5/64, PLE ngram shards 4/32, lm_head 8/64, MTP switch experts 8/64, vision tower/norms/misc BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX affine safetensors (`config.json` + shards + index); tensores cuantizados como tripletas `weight` (uint32 empaquetado), `scales` y `biases` (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, que incorpora atencion lineal Gated DeltaNet, mixers de hyper-connection y tensores de multi-token prediction (MTP). El checkpoint incluye torre de vision, lo que indica capacidad multimodal, y tensores `mlp.switch_mlp.{gate_proj,up_proj,down_proj}` para los expertos enrutados, separados del tensor fusionado `experts.gate_up_proj` de Hugging Face (gate en la primera mitad, up en la segunda, verificado empiricamente).

Sobre el modelo base se aplico el finetune Unbound v1.4 de nokeepai, reconstruido exactamente a partir de los adaptadores LoRA 01-10. La cuantizacion es un perfil propio denominado PRIMARY, de ~4,5 bpw y 37,6 GB, con agrupacion a lo largo de la ultima dimension (incluidos los tensores 3D de expertos `[256, out, in]`). La auditoria de conversion reporta una correlacion de dequantize frente a BF16 de al menos 0,9951 en el peor caso, orientacion correcta de gate/up y cero discrepancias frente a la tabla de perfil. El autor documenta que la causa de los bucles de razonamiento era la precision de los tensores densos en MLX, no la version del motor, el finetune ni una capa concreta.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento controlable mediante el campo compatible con OpenAI `reasoning_effort` (`none` a `max`; el servidor arranca con `high`).
- Razonamiento multi-paso y escalada bajo presion: la build 1.4 reporta 3/3 en probe-b y 12/14 en drill con 0 rechazos.
- Generacion de codigo: HumanEval en formato de codigo con 4/50 frente a 0/50 de la build anterior.
- Matematicas: GSM8K con 0,98.
- Conocimiento cientifico: GPQA-Diamond con 0,92 (frente a 0,94 de la build anterior).
- Capacidad multimodal: el checkpoint incluye torre de vision en BF16, aunque la model card no detalla tareas de vision soportadas.
- Multilingue en ingles y chino; densidad explicita de chino de 12,6 por cada 1.000 tokens (frente a 20,1 de la build oQ4e anterior).
- Decodificacion especulativa mediante un draft externo DFlash2 (`Qwen4-35B-A3B-DFlash2-inco-longctx`) y tensores MTP integrados en el checkpoint.
- Escritura creativa orientada a adultos (el finetune Unbound es de creative writing para adultos).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de razonamiento de contexto largo: la build 1.4 elimina los bucles de pensamiento que la conversion estandar a 4 bits presentaba en prompts de ~90K tokens (0/3 cap-hits y 0 marcas de repeticion en la bateria de bucles), lo que la hace adecuada para tareas agente con many-step reasoning donde la build anterior agotaba el limite de tokens.
- Servicio de inferencia en Apple Silicon con Splash: el checkpoint esta en formato MLX affine nativo y se sirve con `splash serve`, con prefill de ~5.200 tok/s y reutilizacion de prefix-cache verificada en el segundo turno, apropiado para despliegues locales de alta concurrencia.
- Generacion de codigo asistida: con HumanEval en formato de codigo de 4/50 y modo de razonamiento configurable, puede integrarse en asistentes de programacion que requieran control del esfuerzo de pensamiento por peticion.
- Atencion al cliente y conversaciones multi-turno: la reutilizacion de prefix-cache y el soporte de `reasoning_effort` permiten ajustar latencia y profundidad de razonamiento segun el tipo de consulta.
- Procesamiento de documentos largos en ingles y chino: el modelo maneja prompts de ~90K tokens en las pruebas del autor y declara ambos idiomas, util para resumen y extraccion sobre corpus bilingues.
- Escritura creativa y roleplay: el finetune Unbound esta orientado a creative writing para adultos, con 0 rechazos en la suite de roleplay reportada por el autor.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye scripts de conversion, requantizacion y validacion (`oq45-convert.py`, `oq45-requant.py`, `oq45-stage10.py`, `oq45-validate.py`) y `CONVERT-RECIPE.md`, utiles como referencia reproducible para estudiar el impacto de la asignacion de bits por tensor.

## Benchmarks y rendimiento

| Metrica | Build 1.4 (oQ45-Splash) | Build anterior (oQ4e) |
|---|---|---|
| GPQA-Diamond | 0,92 | 0,94 |
| GSM8K | 0,98 | 0,98 |
| HumanEval (formato de codigo) | 4/50 | 0/50 |
| Bateria de bucles (cap-hits) | 0/3 | 2/5 (conversion MLX 4-bit estandar) |
| Marcas de repeticion | 0 | no disponible |
| Rechazos en suite RP | 0 | no disponible |
| Densidad de chino explicito (por 1.000 tokens) | 12,6 | 20,1 |

Rendimiento medido en la maquina del autor con Splash y draft DFlash2:

| Metrica | Valor |
|---|---|
| Velocidad single-stream | 150 tok/s |
| Agregado 3 concurrentes | 299 tok/s |
| Prefill | ~5.200 tok/s |
| Ráfaga de 8 vias (promotion bench) | 437 tok/s agregado (frente a 462 tok/s de la build oQ4e) |
| Longitud de salidas en bateria de bucles | 21,8K / 22,4K / 29,6K tokens, todas terminadas de forma natural |
| Auditoria de conversion (correlacion dequantize vs BF16) | >= 0,9951 en el peor caso |

## Requisitos de hardware

- Tamano del checkpoint: 37,6 GB en MLX affine (~4,5 bpw); el repositorio completo ocupa 75,3 GB.
- VRAM/unified memory estimada para inferencia: no disponible de forma explicita; por el tamano del checkpoint, se requiere al menos ~40 GB de memoria unificada o VRAM, mas overhead de KV cache (formato int8 en el ejemplo de lanzamiento) y del draft DFlash2.
- GPU recomendadas: no disponible; el runtime es Splash sobre MLX, orientado a Apple Silicon, por lo que no se documentan GPU NVIDIA (A100, H100, RTX 4090) para este checkpoint.
- Cabe en GPU de consumo: no disponible; el tamano de 37,6 GB supera la VRAM de las GPU de consumo habituales.
- Opciones de despliegue: Splash 1.8.0 (o builds parcheadas) con `splash serve`, usando el draft `Qwen4-35B-A3B-DFlash2-inco-longctx`, `--kv-format int8` y `--default-reasoning-effort high`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 150 tok/s single-stream, 299 tok/s con 3 concurrentes, ~5.200 tok/s de prefill, 437 tok/s en rafaga de 8 vias, medidos en la maquina del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-oQ45-Splash (este) | 35B totales / 3B activos | no disponible | MLX affine ~4,5 bpw | Apache-2.0 | Finetune Unbound v1.4; 0/3 cap-hits en bateria de bucles |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors HF | Apache-2.0 | Modelo base sin finetune; referencia de arquitectura |
| Qwen4-35B-A3B-Unbound (LoRA de nokeepai) | 35B totales / 3B activos | no disponible | adaptadores LoRA | Apache-2.0 | Finetune original; adaptadores 01-10 reconstruidos en este checkpoint |
| Build oQ4e anterior (mencionada en la model card) | 35B totales / 3B activos | no disponible | MLX affine 4-bit | Apache-2.0 | 2/5 cap-hits en bucles; 462 tok/s en rafaga de 8 vias |

No se dispone de comparativas frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El finetune subyacente es de escritura creativa para adultos; las salidas pueden contener contenido explicito.
- La model card advierte de que se trata de un trabajo derivado independiente, no afiliado ni respaldado por el equipo Qwen (Alibaba) ni por los autores del finetune Unbound, mas alla de las atribuciones en `NOTICE`.
- El checkpoint esta en formato MLX affine y depende del runtime Splash; no hay evidencia de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- La cuantizacion es agresiva (~4,5 bpw) con expertos enrutados a 4 bits en la mayoria de capas; la auditoria reporta correlacion >= 0,9951, pero no se documentan evaluaciones de degradacion fuera de los conjuntos citados.
- Los recuentos de parametros (35B totales, 3B activos) proceden del identificador del modelo y estan marcados como no verificados; no deben inferirse tamano de pesos ni VRAM a partir de ellos.
- El modelo solo declara ingles y chino; no hay soporte documentado para castellano.
- El modo de razonamiento requiere `max_tokens` generoso (el ejemplo usa 32768) para evitar truncar el razonamiento.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado por un finetune de creative writing para adultos puede requerir filtrado y politicas de moderacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kelvincht/Qwen4-35B-A3B-Unbound-oQ45-Splash
- Rama de la version 1.1: https://huggingface.co/kelvincht/Qwen4-35B-A3B-Unbound-oQ45-Splash/tree/v1.1-oq45
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptadores LoRA Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Pagina de la familia Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Documentacion de la receta de conversion en el repo: `CONVERT-RECIPE.md`
- Scripts de conversion y validacion en el repo: `oq45-convert.py`, `oq45-requant.py`, `oq45-stage10.py`, `oq45-validate.py`
