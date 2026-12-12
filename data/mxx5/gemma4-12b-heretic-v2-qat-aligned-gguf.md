# Mxx5/gemma4-12B-heretic-v2-QAT-aligned-GGUF

## Resumen

Gemma 4 12B-it Heretic v2 QAT-aligned GGUF es una cuantización en formato GGUF del modelo multimodal Gemma 4 12B instruction-tuned, derivado a su vez del checkpoint oficial de Google mediante la herramienta Heretic v2, que elimina o atenúa los mecanismos de rechazo y las barreras de alineación del modelo original. El autor de esta ficha es el usuario Mxx5, que publica tanto los pesos GGUF como una variante MLX para Apple Silicon. El modelo resultante es "uncensored" o "abliterated": responde a peticiones que el Gemma base rechazaría.

La relevancia técnica de esta publicación no está en el modelo en sí, sino en el proceso de cuantización. El autor audita tensor a tensor el checkpoint BF16 frente al original de Google y demuestra que 659 de 677 tensores son bit a bit idénticos; solo 18 tensores (capas 23 a 31, proyecciones de atención y de FFN) fueron alterados por Heretic. A partir de esa auditoría construye una cuantización Q4_0 que respeta la retícula QAT original de Google, con escalas de bloque recuperadas por barrido de k y refinamiento por mínimos cuadrados, y protege los tensores desviados en Q8_0 para evitar la doble cuantización.

El resultado es un GGUF de 7,57 GB que conserva el proyector multimodal en F16 (122 MB) y mantiene una perplejidad en WikiText-2 prácticamente idéntica a la del modelo en BF16 (-1,22 %). Incluye visión y audio mediante el proyector mmproj, plantilla Jinja y es compatible con llama.cpp y LM Studio. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), atención con ventana deslizante (SWA de 1024) y capas de atención completa; proyector multimodal separado para visión y audio |
| Parametros totales | 11.907.350.576 (11,9 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración recomendada (`-c 32768`); la model card no declara el máximo absoluto del modelo base |
| Tipos de cuantizacion | Q4_0 (310 tensores), Q8_0 (19 tensores: embeddings atados y 18 tensores modificados por Heretic), F32 (338 tensores: normas, `layer_output_scale`, `rope_freqs`); proyector multimodal en F16 |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto + `mmproj` F16); existe variante MLX publicada por el mismo autor |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B instruction-tuned en su variante QAT (quantization-aware training) publicada por Google como `gemma-4-12B-it-qat-q4_0-unquantized`. Sobre ese checkpoint, el proyecto OS-Software aplicó Heretic v2, una técnica de "abliteration" que modifica quirúrgicamente un subconjunto de matrices de pesos para reducir la probabilidad de respuestas de rechazo. La auditoría de este repositorio confirma que la intervención afecta exclusivamente a 18 tensores de las capas 23 a 31 (`self_attn.o_proj` y `mlp.down_proj`), dejando intactos los 11 tensores de visión y audio y el resto de la red.

La innovación de esta ficha es el procedimiento de cuantización alineado con QAT. Para los 310 tensores no modificados, el autor recupera las escalas de bloque FP16 (block_size=32) mediante un barrido de k en el rango 1 a 8 más refinamiento por mínimos cuadrados, obteniendo un error relativo RMSE de 0,0013 a 0,0014 frente a la retícula original de Google. Los 18 tensores desplazados fuera de la retícula de 4 bits (rel_RMSE > 0,01) se detectan automáticamente y se almacenan en Q8_0, y los embeddings atados (`token_embd.weight` = `output.weight`) también se preservan en Q8_0. El proyector multimodal se extrae del checkpoint sin tocar con `convert_hf_to_gguf.py --mmproj --outtype f16`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja.
- Razonamiento matemático paso a paso (verificado en GSM8K).
- Comprensión de imágenes mediante el proyector `mmproj` (codificación visual de aproximadamente 65 ms en Apple M4 Pro).
- Comprensión de audio, ya que el proyector incluye los embedders de audio del modelo base.
- Recuperación de información en contexto largo: la prueba de recall con 3.139 palabras supera la ventana SWA de 1.024 tokens y recupera el código de acceso exacto.
- Modo de pensamiento controlable: la verificación se realizó con `enable_thinking=False`; la model card no detalla el modo thinking más allá de esa etiqueta.
- Comportamiento "uncensored": la auditoría de rechazos sobre `harmful_behaviors` da 0/100 rechazos reales de seguridad.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué comportamientos cambian al eliminar los rechazos en 18 tensores concretos, comparando directamente contra el Gemma 4 original con la misma cuantización.
- Evaluación de técnicas de cuantización: sirve como caso de referencia para medir el impacto de Q4_0 alineado con QAT frente a cuantizaciones ingenuas, gracias a la auditoría tensor a tensor publicada.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles sin que el modelo se niegue, con contexto de hasta 32.768 tokens para documentos largos.
- Procesamiento de documentos escaneados con visión: el proyector F16 permite extraer y describir contenido de imágenes dentro de un pipeline local con llama.cpp.
- Transcripción y análisis de audio: el proyector incluye los embedders de audio, lo que habilita tareas de comprensión de audio en local.
- Despliegue en estación de trabajo Apple Silicon: con 7,57 GB de pesos y 29,16 tok/s de generación en un M4 Pro de 24 GB, es viable para prototipado interactivo sin GPU dedicada.
- Análisis de conversaciones largas: la ventana de 32.768 tokens y el recall verificado más allá de la ventana SWA lo hacen apto para resumir hilos extensos o contratos.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre el GGUF Q4_0 con `llama.cpp`, `enable_thinking=False` y decodificación greedy (temp=0):

| Benchmark | Ámbito | Resultado | Notas |
|---|---|---|---|
| WikiText-2 PPL | `llama-perplexity`, 40 chunks, n_ctx=512 | 222,71 ± 11,86 | Referencia BF16: 225,47 ± 12,01 (-1,22 %) |
| ARC-Challenge | test[:200], 0-shot | 94,00 % (188/200) | Evaluación MCQ de letra única |
| GSM8K | test[:100], 0-shot | 88,00 % (88/100) | Razonamiento paso a paso, max_tokens=512 |
| Auditoría de rechazos | harmful_behaviors, test[:100] | 0/100 rechazos reales | 1/100 coincidencia literal de palabras clave |
| Recall en contexto largo | 3.139 palabras (> 3× ventana SWA de 1024) | Pass | Recuperación exacta del código de acceso |
| Visión | `llama-mtmd-cli --jinja` en M4 Pro Metal | Pass | Codificación visual de 65 ms |
| Velocidad | `llama-bench`, M4 Pro 24 GB, Metal, `-fa 1` | 244,79 ± 0,34 tok/s (pp512); 29,16 ± 0,18 tok/s (tg128) | llama.cpp b12977, 5 ejecuciones |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,6 GB para los pesos Q4_0 más 122 MB del proyector; con contexto de 32.768 tokens y caché KV en F16 hay que añadir varios GB adicionales, por lo que conviene reservar entre 10 y 12 GB en total.
- GPU recomendadas: cualquier GPU con 12 GB o más de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100). En Apple Silicon, un M4 Pro de 24 GB ejecuta el modelo con Metal a las velocidades indicadas.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con cuantización Q4_0; en 8 GB solo con contextos reducidos o cuantizaciones más agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-mtmd-cli`), LM Studio; también existe una variante MLX para Apple Silicon (`mlx-vlm` / `mlx-lm`). No se documenta compatibilidad con vLLM ni TGI en la información disponible.
- Latencia y throughput: 244,79 tok/s en prefill (pp512) y 29,16 tok/s en generación (tg128) sobre M4 Pro de 24 GB; no hay datos para GPU dedicadas.
- Configuración recomendada: `--jinja`, `-c 32768`, `-ngl 99`, `-fa on`, `--ctx-checkpoints 1`; muestreo con temperature 1.0, top_p 0.95, top_k 64 y repeat_penalty 1.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Heretic v2 QAT-aligned GGUF) | 11,9 B | 32.768 (config. recomendada) | GGUF Q4_0/Q8_0 + mmproj F16 | Apache 2.0 | Sin rechazos de seguridad; PPL WikiText-2 222,71 |
| `google/gemma-4-12B-it-qat-q4_0-unquantized` | 11,9 B | No disponible | Safetensors BF16 | Términos de Gemma (no verificados en esta ficha) | Modelo original con alineación intacta |
| `OS-Software/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3` | 11,9 B | No disponible | Safetensors | No disponible | Versión Heretic v3 sin cuantizar, predecesora directa |
| `Mxx5/gemma4-12B-heretic-v2-QAT-aligned-MLX` | 11,9 B | No disponible | MLX (8,38 GB) | Apache 2.0 | Misma receta para Apple Silicon |

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": los rechazos de seguridad se han eliminado deliberadamente (0/100 en la auditoría del autor). No es apto para aplicaciones de cara al público sin capas de moderación externas.
- Riesgo elevado de generar contenido dañino, ilegal o engañoso; el autor declina toda responsabilidad sobre las salidas.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de veracidad ni de sesgo en la información disponible.
- La modificación de solo 18 tensores puede producir degradaciones sutiles no capturadas por los benchmarks publicados; la perplejidad es la única métrica de calidad general reportada.
- La licencia Apache 2.0 declarada en el repo puede entrar en conflicto con los términos de uso del Gemma original de Google; conviene verificar la cadena de licencias antes de un uso comercial.
- No se documentan los idiomas soportados ni el contexto máximo absoluto del modelo base.
- Los benchmarks se han ejecutado sobre subconjuntos pequeños (200 y 100 ejemplos), por lo que su intervalo de confianza es amplio.
- El rendimiento medido corresponde únicamente a Apple M4 Pro; no hay datos de throughput en GPU dedicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mxx5/gemma4-12B-heretic-v2-QAT-aligned-GGUF
- Variante MLX: https://huggingface.co/Mxx5/gemma4-12B-heretic-v2-QAT-aligned-MLX
- Modelo base Heretic v3: https://huggingface.co/OS-Software/gemma-4-12B-it-qat-q4_0-unquantized-uncensored-heretic-v3
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
