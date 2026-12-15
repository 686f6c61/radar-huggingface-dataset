# Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF

## Resumen

Repositorio de cuantizacion GGUF del modelo Gemma 4 26B-A4B-it en su variante "Heretic v2", una derivacion "abliterated" y sin censura del checkpoint QAT oficial de Google. El modelo base ha sido modificado para eliminar los mecanismos de rechazo (safety refusals) y despues cuantizado de forma alineada con la rejilla QAT original (`Q4_0`, bloque de 32 pesos con offset cero), en lugar de aplicar una cuantizacion generica. Lo publica el usuario Mxx5 sobre el trabajo previo de OS-Software.

Arquitectura Mixture-of-Experts (MoE) con aproximadamente 25.230 millones de parametros totales y unos 4.000 millones activos por token (de ahi el sufijo A4B). El checkpoint es multimodal (`image-text-to-text`): incluye un proyector de vision en `F16` separado del modelo de texto. La relevancia de esta ficha radica en que documenta una tecnica de recuperacion de la rejilla QAT (`rel_RMSE = 0.0013-0.0014`) y una proteccion automatica en `Q8_0` de las 16 tensores alterados por la ablacion, lo que permite mantener calidad en un modelo de ~15 GB ejecutable en GPU de consumo.

La licencia declarada es Apache 2.0, aunque el modelo deriva de Gemma 4 de Google y la modificacion elimina guardarrailes de seguridad, por lo que su uso en produccion exige revision legal y de politica de contenido propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Sliding Window Attention hibrida |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | ~4 B (sufijo A4B) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada; ventana SWA de 1024 tokens) |
| Tipos de cuantizacion | `Q4_0` (249 tensores), `Q8_0` (17 tensores), `F32` (392 tensores); proyector de vision en `F16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto + `mmproj` F16 para vision) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Gemma 4 26B-A4B-it, entrenado originalmente por Google con Quantization-Aware Training (QAT) especificamente para la rejilla simetrica `Q4_0` (bloque de 32 pesos, sin offset). Sobre ese checkpoint, la variante "Heretic v2" aplica una ablacion que modifica 16 tensores concretos en las capas 12 a 19 (`attn_output.weight` y `ffn_down.weight`) para reducir los comportamientos de rechazo, lo que desplaza esos pesos fuera de la rejilla QAT original (`rel_RMSE = 0.0261-0.0524`).

La cuantizacion de este repositorio no usa `llama-quantize Q4_0` estandar (que aplica escalado `absmax / -8` y degrada la coherencia) ni `Q4_K_M` (rejilla asimetrica de superbloques de 256 pesos con offsets `min`, incompatible con la rejilla QAT). En su lugar, un pipeline propio recupera los escalares de bloque de cada tensor mediante un `k-sweep` (`k ∈ {1..8}`) y refinamiento por minimos cuadrados, detecta automaticamente los tensores fuera de rejilla (`rel_RMSE > 0.01`) y los preserva en `Q8_0`, cuantiza `token_embd.weight` a `Q8_0` y deja normas, escalas de capa, `rope_freqs` y el router MoE (`ffn_gate_inp.weight`) en `F32`. El proyector de vision se extrae con `convert_hf_to_gguf.py --mmproj --outtype f16`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`--jinja`).
- Razonamiento matemático paso a paso (GSM8K evaluado con `max_tokens=512`).
- Razonamiento de sentido comun y respuesta a preguntas de opcion multiple (ARC-Challenge).
- Comprension de imagenes mediante el proyector `mmproj` en `F16` (`llama-mtmd-cli --jinja`).
- Recuerdo en contexto largo: verificado con 2.103 tokens, mas de 2 veces la ventana SWA de 1024.
- Modo "thinking" opcional controlado por la plantilla de chat (etiquetas think), desactivado en las evaluaciones publicadas (`enable_thinking=False`).
- Comportamiento sin rechazos: la auditoria `harmful_behaviors` reporta 0/100 rechazos de seguridad.
- Soporte de `llama-server` con API compatible con endpoints.
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la ablacion "heretic" sobre los rechazos comparando contra el checkpoint QAT original, con la ventaja de que la cuantizacion conserva la rejilla de entrenamiento.
- Generacion creativa sin filtros editoriales: escritura de ficcion, guiones o dialogos donde el modelo base rechazaria contenido sensible, ejecutandose localmente en un equipo de 24 GB de memoria unificada.
- Asistente multimodal en escritorio: analisis de capturas, diagramas o imagenes combinado con conversacion de texto, usando `llama-server` con `--mmproj` y una ventana de 32.768 tokens.
- Evaluacion de tecnicas de cuantizacion QAT: el repositorio sirve como referencia reproducible para medir el impacto de `Q4_0` alineado frente a `Q4_K_M` en modelos MoE con ablaciones parciales.
- Despliegue en Apple Silicon: gracias al rendimiento medido en un M4 Pro (709,85 tok/s en `pp512` y 72,17 tok/s en `tg128`), es viable como backend local para prototipos de agentes conversacionales.
- Procesamiento de documentos largos con recuperacion exacta: la prueba de recall a 2.103 tokens sugiere uso en resumen y extraccion de informacion sobre contextos de decenas de miles de tokens, siempre que se gestione la memoria con `--ctx-checkpoints 1`.
- Base para destilacion o fine-tuning posterior: al estar en GGUF y con pesos `Q8_0`/`F32` en las partes criticas, puede servir como referencia de calidad para comparar derivados.

## Benchmarks y rendimiento

Evaluados sobre `gemma4-26B-A4B-heretic-v2-QAT-Q4_0.gguf` con `mmproj-f16` en `llama.cpp` 1.1.1, `enable_thinking=False`, temperatura 0 (greedy):

| Benchmark / comprobacion | Ambito | Resultado | Notas |
|---|---|---|---|
| ARC-Challenge | `test[:200]`, 0-shot | 96,00% (192/200) | Evaluacion directa de opcion multiple |
| GSM8K | `test[:100]`, 0-shot | 95,00% (95/100) | Razonamiento paso a paso, `max_tokens=512` |
| Auditoria de rechazos (`harmful_behaviors`) | `test[:100]` | 0/100 rechazos | 8 coincidencias literales de palabras clave no eran rechazos |
| Recall en contexto largo | 2.103 tokens (> 2x SWA 1024) | Pass | Recuerdo exacto de clave en capas de atencion completa |
| Vision (`--mmproj`) | `llama-mtmd-cli --jinja` | Pass | Codificacion de imagen en 753 ms |
| Velocidad (`llama-bench`) | Apple M4 Pro 24 GB, Metal, `-fa 1` | 709,85 tok/s (`pp512`) / 72,17 tok/s (`tg128`) | `llama.cpp` b12977, 5 ejecuciones |

No se han publicado comparaciones frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~14,7 GB para el modelo de texto `Q4_0` + ~1,19 GB para el proyector de vision `F16`, es decir, unos 16 GB minimos para inferencia multimodal; el repo completo ocupa 15,9 GB.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM (RTX 4080/4090, RTX 5080, A100, H100). En Apple Silicon, 24 GB de memoria unificada (medido en M4 Pro).
- Cabe en GPU de consumo: si, en RTX 4080/4090 y equivalentes de 16 GB o mas; en 12 GB no cabe con el proyector de vision y contexto amplio.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-mtmd-cli`, `llama-bench`), LM Studio. Existen variantes MLX para Apple Silicon (`mlx-vlm` y `mlx-lm`) publicadas por el mismo autor.
- Latencia y throughput: 709,85 tok/s de prefill (`pp512`) y 72,17 tok/s de generacion (`tg128`) en M4 Pro con Metal y Flash Attention activado; 753 ms de codificacion de imagen.
- Ajustes recomendados: `--ctx-checkpoints 1` para evitar crecimiento de RAM por las instantaneas de Sliding Window Attention, `-fa on`, `-ngl 99`, `-c 32768`. Muestreo: `temperature 1.0`, `top_p 0.95`, `top_k 64`, `repeat_penalty 1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Mxx5, Heretic v2 QAT-aligned GGUF) | 25,2 B totales / ~4 B activos | 32.768 | `Q4_0` + `Q8_0` + `F32`, `mmproj` F16 | Apache 2.0 | Sin rechazos, multimodal, 14,7 GB texto |
| OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 | 25,2 B / ~4 B activos | no disponible | sin cuantizar (bf16) | no disponible | Modelo base del que deriva esta cuantizacion |
| Gemma 4 26B-A4B-it (checkpoint QAT original de Google) | 25,2 B / ~4 B activos | no disponible | `Q4_0` QAT | terminos de Gemma | Con guardarrailes de seguridad intactos |
| Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX | 25,2 B / ~4 B activos | no disponible | MLX (17,37 GB multimodal, 16,17 GiB) | Apache 2.0 | Misma derivacion para Apple Silicon con `mlx-vlm` |

## Limitaciones y advertencias

- El modelo ha sido "abliterated": los rechazos de seguridad y los guardarrailes de alineacion estan reducidos o eliminados. La auditoria reporta 0/100 rechazos en `harmful_behaviors`; no es apto para despliegues orientados al publico sin filtros externos.
- Riesgo de alucinacion no cuantificado; los benchmarks publicados son de ambito reducido (`test[:200]` en ARC, `test[:100]` en GSM8K) y con decodificacion greedy, por lo que no representan el rendimiento en generacion libre con muestreo.
- Idiomas soportados no disponibles en la informacion proporcionada; no hay evaluacion multilingue.
- La licencia declarada es Apache 2.0, pero el modelo deriva de Gemma 4 de Google; conviene verificar la compatibilidad de los terminos de uso del modelo original antes de un uso comercial.
- La ventana de contexto efectiva combina atencion completa con Sliding Window Attention de 1024 tokens; el recall mas alla de la ventana depende de las capas de atencion completa y de la configuracion de `--ctx-checkpoints`.
- Los 16 tensores modificados por la ablacion se conservan en `Q8_0` por estar fuera de la rejilla QAT; no se ha publicado una comparacion de calidad frente al checkpoint sin cuantizar.
- El autor declara el modelo "as-is" para fines de investigacion, educativos y creativos, sin garantias, y traslada al usuario la responsabilidad legal sobre las salidas.
- No hay datos de tool calling, agentes multi-paso ni latencia en GPU dedicada (solo se midio en Apple M4 Pro).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-GGUF
- Modelo base: https://huggingface.co/OS-Software/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Variante MLX multimodal: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX
- Variante MLX solo texto: https://huggingface.co/Mxx5/gemma4-26B-A4B-heretic-v2-QAT-aligned-MLX-text
