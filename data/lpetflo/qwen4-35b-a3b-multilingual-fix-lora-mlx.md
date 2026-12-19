# lpetflo/Qwen4-35B-A3B-Multilingual-Fix-LoRA-MLX

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-LoRA-MLX es un adaptador LoRA en formato MLX para el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario lpetflo. Se trata de una conversión desde el export GGUF de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (v3.2, rango 37), que corrige la fuga multilingüe del modelo base: caracteres chinos simplificados sueltos, mezclas entre sistemas de escritura y palabras en inglés que se cuelan en más de 60 idiomas.

La particularidad técnica es que el LoRA modifica únicamente la cabeza de salida (`lm_head`, llamada `output.weight` en GGUF), con factores `lm_head.lora_a` de forma [2048, 37] y `lm_head.lora_b` de forma [37, 248320] en f16, idénticos bit a bit a los del GGUF. El repositorio incluye además el script de conversión `convert_gguf_to_mlx.py`, que es un renombrado puro porque llama.cpp ya almacena `lora_a` como [in, rank] y `lora_b` como [rank, out], exactamente el layout de `LoRALinear` en mlx-lm.

Su relevancia es acotada pero concreta: permite aplicar el arreglo multilingüe en el ecosistema Apple Silicon (MLX, oMLX) sin pasar por llama.cpp, y sirve como referencia de cómo portar adaptadores que tocan la cabeza LM entre formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base Qwen4-35B-A3B); solo afecta a `lm_head` |
| Parametros totales | No disponible (depende del modelo base; el adaptador tiene 2 x 2048 x 37 + 2 x 37 x 248320 elementos en f16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; oMLX lo aplica sobre pesos cuantizados oQ/oQh del modelo base |
| Idiomas soportados | Más de 60 idiomas según la model card (corrige fugas en todos ellos); alemán destacado en los tags |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapters.safetensors` (f16) + `adapter_config.json` en formato mlx-lm |
| Rango LoRA | 37 (scale 1.0 = alpha/rank publicado) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 37 aplicado exclusivamente a la capa `lm_head` del modelo base Qwen4-35B-A3B. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos, ni si hubo etapas de RLHF o DPO en el entrenamiento original del adaptador.

La innovación relevante es de formato, no de entrenamiento: la conversión GGUF a MLX es un renombrado directo de tensores, ya que ambos formatos comparten la disposición [in, rank] / [rank, out]. El autor verifica que los tensores convertidos reproducen el delta GGUF→PEFT dentro del redondeo f16, y señala que los exports GGUF (f16) y PEFT (bf16) del repositorio original difieren ligeramente más allá del redondeo de formato (pico |Δ| ≈ 0.05, diferencia elemento a elemento ≤ 0.08), probablemente por ser dos factorizaciones del mismo efecto.

## Capacidades

- Corrección de fuga multilingüe: elimina caracteres chinos simplificados sueltos, empalmes entre sistemas de escritura y palabras en inglés aleatorias en más de 60 idiomas.
- No añade capacidades nuevas al modelo base; hereda las de Qwen4-35B-A3B (generación de texto, razonamiento, código, etc., según el modelo base, no detalladas en la información disponible).
- Compatible con oMLX ≥ 0.8.6, que aplica el adaptador en tiempo de carga sobre pesos cuantizados y reutiliza la misma cabeza LM para el draft head MTP.
- Compatible con mlx-lm mediante `--adapter-path`.
- Ajuste de intensidad mediante `lora_parameters.scale` en `adapter_config.json` (1.0 = fuerza publicada; equivale a `--lora-scaled …:0.8` en llama.cpp).

## Casos de uso

- Despliegue en Apple Silicon con MLX: aplicar el adaptador sobre Qwen4-35B-A3B en un Mac para obtener respuestas multilingües limpias sin depender de llama.cpp ni de GPUs NVIDIA.
- Generación multilingüe en producción: usar el modelo con el LoRA adjunto para evitar que las respuestas en alemán, francés o español contengan caracteres chinos o palabras en inglés sueltas, un fallo frecuente en modelos MoE multilingües.
- Servicio de chat con oMLX: cargar el adaptador desde la interfaz de oMLX (Model Settings → Advanced → LoRA adapter) apuntando a la carpeta o al repositorio, con cuantización oQ/oQh del modelo base.
- Evaluación comparativa de factorizaciones: usar el script `convert_gguf_to_mlx.py` y los tensores incluidos para reproducir y comparar los exports GGUF y PEFT del adaptador original.
- Investigación sobre adaptadores de cabeza LM: servir como ejemplo reproducible de un LoRA que solo toca `lm_head` y de su portabilidad entre llama.cpp y mlx-lm.
- Ajuste de fuerza del arreglo: modular `scale` entre 0 y 1 para equilibrar la corrección de fugas frente a la fidelidad al modelo base en tareas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que los benchmarks publicados del adaptador original se ejecutaron sobre el export GGUF del que desciende esta conversión, pero no incluye cifras.

## Requisitos de hardware

- VRAM/RAM unificada: no disponible para el adaptador (los factores suman aproximadamente 2 x 2048 x 37 + 2 x 37 x 248320 elementos en f16, es decir, del orden de decenas de MB); el requisito real lo marca el modelo base Qwen4-35B-A3B.
- GPU recomendadas: no disponible en la información proporcionada; el formato MLX está orientado a Apple Silicon (memoria unificada).
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: oMLX ≥ 0.8.6 (con soporte de adaptadores LM head desde el PR jundot/omlx#6227, commit 4052363b3) y mlx-lm con `--adapter-path`. En builds anteriores a 0.8.6 la entrada aparece deshabilitada con el mensaje de que solo se pueden adaptar proyecciones dentro de las capas del decodificador.
- Latencia y throughput: no disponibles.
- Nota: la conversión no requiere Mac; solo necesita `gguf`, `numpy` y `safetensors`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lpetflo/Qwen4-35B-A3B-Multilingual-Fix-LoRA-MLX | LoRA MLX sobre Qwen4-35B-A3B | No disponible (adaptador de rango 37 sobre lm_head) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA original (GGUF f16 y PEFT bf16) | Mismo adaptador | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B totales, 3B activos (según el nombre) | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador solo corrige la fuga multilingüe en la cabeza de salida; no mejora otras capacidades del modelo base.
- Requiere oMLX ≥ 0.8.6 para aplicar adaptadores de `lm_head`; en versiones anteriores la entrada aparece deshabilitada. La release 0.8.6rc1 es anterior al merge del PR y necesita hotpatch de `omlx/lora_adapters.py`.
- Mientras hay un adaptador LoRA adjunto, oMLX desactiva el MTP del VLM, porque la ruta MTP esquiva el módulo envuelto.
- Los exports GGUF y PEFT del adaptador original no son idénticos bit a bit (diferencia elemento a elemento ≤ 0.08); esta conversión desciende del GGUF, que es el que se usó en los benchmarks publicados.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB según la API; no hay evidencia de validación comunitaria.
- No hay información sobre sesgos, riesgo de alucinación, límites de contexto ni restricciones adicionales más allá de la licencia Apache 2.0.
- El pipeline no está definido en la API de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lpetflo/Qwen4-35B-A3B-Multilingual-Fix-LoRA-MLX
- Adaptador original: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de oMLX con soporte de adaptadores LM head: https://github.com/jundot/omlx/pull/6227
