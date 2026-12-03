# abdelhayali91/Qwen3.8-27B-NariQ-MTP-GGUF

## Resumen

Qwen3.8-27B NariQ + MTP (GGUF) es una redistribución cuantizada del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario abdelhayali91. El repositorio parte de la cuantización NariQ de nari-labs (una técnica de codificación trellis que reduce el peso de los tensores manteniendo los valores byte a byte idénticos a los originales en la representación cuantizada) y le injerta una capa de decodificación especulativa MTP (multi-token prediction, capa `nextn`) extraída de la cuantización de unsloth. El resultado es un GGUF que decodifica aproximadamente 1,8 veces más rápido que el NariQ original sin alterar las respuestas del modelo.

El modelo base es un transformer de 29.873.253.184 parámetros (unos 29,9 mil millones) con capacidades de imagen-texto a texto, según el pipeline declarado en Hugging Face. La ventana de contexto nativa es de 262.144 tokens según las notas del autor, aunque el ejemplo de despliegue documentado usa 65.536 tokens. La relevancia de esta ficha está en que demuestra una técnica de parcheo de capas MTP sobre cuantizaciones con codificación trellis, un escenario donde los drafters externos convencionales no funcionan porque comparten embeddings y LM head con el modelo objetivo.

El repositorio incluye dos ficheros GGUF (3,0 bpw y 2,5 bpw) de 12,9 GB y 11,2 GB respectivamente, más el script `mtp_graft.py` sin dependencias para reproducir el injerto. La licencia es Apache-2.0, heredada de las tres fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8), con capa MTP `nextn` injertada; atención recurrente y atención completa por capas (`attention.recurrent_layers`) |
| Parametros totales | 29.873.253.184 (29,9 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens (nativa); el ejemplo de despliegue usa 65.536 |
| Tipos de cuantizacion | NariQ 3,0 bpw y NariQ 2,5 bpw (codificación trellis); mmproj en BF16 para visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de 29,9 mil millones de parámetros con mezcla de capas de atención recurrente y atención completa, según la metainformación `attention.recurrent_layers` que el autor modifica al injertar la capa MTP. La cuantización NariQ aplica codificación trellis a los tensores, lo que reduce el tamaño en disco (12,9 GB a 3,0 bpw para 29,9 mil millones de parámetros) manteniendo los valores cuantizados idénticos byte a byte a los del fichero NariQ original. El autor no documenta el dataset de entrenamiento ni si hubo RLHF o DPO; esa información corresponde al modelo base Qwen3.8-27B y no se reproduce en esta ficha.

La innovación técnica del repositorio es el injerto de la capa MTP: se añaden los tensores `blk.64.*` (atención, FFN, `nextn.eh_proj` y normas), `blk.64.nextn.shared_head_head.weight` y `blk.64.nextn.embed_tokens.weight` desde `unsloth/Qwen3.8-27B-GGUF` (concretamente `Qwen3.8-27B-UD-Q5_K_XL.gguf`). El LM head y el embedding se añaden en forma plana porque la versión NariQ los tiene codificados en trellis y el grafo MTP no puede consumirlos (provoca los asserts `missing LM head` y `cur_backend_id != -1`). También se ajusta la metainformación: `qwen35.block_count` pasa de 64 a 65, `qwen35.nextn_predict_layers` se fija a 1 y se añade una entrada de atención completa a `attention.recurrent_layers`. El injerto no requiere reentrenamiento y el autor verifica que las puntuaciones de su suite local son idénticas con y sin la capa.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking (presupuesto de tokens ampliable; el autor documenta un modo con 5 veces el presupuesto).
- Generación de código (el autor reporta 61 tok/s en decodificación de código frente a 45 tok/s en chat).
- Capacidades de visión: pipeline `image-text-to-text`, con proyector multimodal `Qwen3.8-27B-NariQ-mmproj-BF16.gguf`.
- Decodificación especulativa MTP con aceptación del 72 % a n-max 3 y del 79 % a n-max 2.
- Soporte de contexto largo (hasta 262.144 tokens nativos, aunque no cabe en GPUs de 20 GB con MTP).
- Tareas de agente y búsqueda: el autor reporta mejoras en las categorías de instruction following, vision y search al activar thinking.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo con decodificación acelerada: en una RTX A4500 de 20 GB, el fichero de 3,0 bpw con MTP a n-max 3 alcanza 53,0 tok/s frente a 29,3 tok/s del original, lo que permite servir un modelo de 29,9 mil millones de parámetros en una sola tarjeta con latencia interactiva.
- Asistentes conversacionales de contexto largo: con 65.536 tokens de ventana en el ejemplo documentado (y hasta 262.144 nativos), el modelo puede mantener conversaciones multi-turno con documentación extensa adjunta.
- Análisis de imágenes con descripción textual: el pipeline `image-text-to-text` y el proyector mmproj BF16 permiten tareas de captioning, extracción de información de capturas o lectura de documentos escaneados.
- Generación de código en pipelines locales: el autor mide 61 tok/s en decodificación de código con MTP, adecuado para autocompletado e integración en editores o herramientas de CI/CD que requieran un modelo local.
- Tareas de agente e instruction following: el autor reporta que con thinking activado la puntuación en instruction following pasa de 50 a 100 y en search de 88 a 100 en su suite de 72 tareas, lo que lo hace apto para flujos de varios pasos.
- Reproducción e investigación sobre decodificación especulativa: el script `mtp_graft.py` sin dependencias permite replicar el injerto de la capa MTP sobre otras cuantizaciones trellis, útil para estudiar aceleración de inferencia sin cambio de salidas.
- Evaluación comparativa de cuantizaciones: los ficheros de 2,5 y 3,0 bpw permiten medir el compromiso entre tamaño (11,2 GB frente a 12,9 GB) y calidad (el autor reporta 85,0 en la suite local para 3,0 bpw y 76,1 para el 2,0 bpw original).

## Benchmarks y rendimiento

El autor publica resultados de su suite local de 72 tareas (coding, reasoning, instruction following, search, agent, vision, long context; decodificación greedy) y de velocidad de decodificación en una RTX A4500 de 20 GB.

| Configuracion | Overall | Coding | Decode tok/s |
|---|---:|---:|---:|
| Original NariQ 3,0 bpw (sin MTP) | 85,0 | 75,0 (12/16) | 27,4 |
| NariQ 3,0 bpw + MTP, n-max 3 | 85,0 | 75,0 (mismas 4 falladas) | 56,6 |
| NariQ 3,0 bpw + MTP, thinking (5x presupuesto) | 91,3 | 44,0 | 51,5 |
| NariQ 2,0 bpw original | 76,1 | no disponible | no disponible |
| unsloth Qwen3.8-27B UD-Q4_K_M | 90,8 | no disponible | no disponible |
| unsloth Qwen3.8-27B UD-Q5_K_XL (dos builds) | 80,4–82,6 | no disponible | no disponible |

| Configuracion MTP | Decode tok/s | Aceptacion MTP |
|---|---:|---:|
| 3,0 bpw, sin MTP | 29,3 | - |
| 3,0 bpw + MTP, n-max 2 | 46,7 | 79 % |
| 3,0 bpw + MTP, n-max 3 | 53,0 (código 61 / chat 45) | 72 % |
| 3,0 bpw + MTP, n-max 4 | 53,0 | 64 % |
| 2,5 bpw + MTP, n-max 3 | 53,1 | 72 % |
| 2,5 bpw + MTP, n-max 3, contexto 128k | 52,3 | 72 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,9 GB para el fichero de 3,0 bpw y 11,2 GB para el de 2,5 bpw, más aproximadamente 1 GB adicional si el embedding MTP se mantiene en CPU.
- GPU recomendadas: RTX A4500 de 20 GB (medida por el autor), y por requisito de kernels NariQ, Ampere o posterior (A100, H100, RTX 30xx/40xx en adelante).
- Cabe en GPU de consumo: sí, en tarjetas con 16–20 GB o más; el autor confirma que 262k de contexto con MTP no cabe en una tarjeta de 20 GB.
- Opciones de despliegue: llama.cpp mediante el fork de nari-labs (probado con el build Windows CUDA 12.8 `b12431-nariv0`); no se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: 53,0 tok/s de decodificación a 3,0 bpw con MTP n-max 3 en RTX A4500 (61 tok/s en código, 45 tok/s en chat); 52,3 tok/s con contexto de 128k; 29,3 tok/s sin MTP.
- Configuración de referencia: `llama-server -m ... -c 65536 -fa on -ngl all -sm none -mg 0 --spec-type draft-mtp --spec-draft-n-max 3 -ot "nextn\.embed_tokens=CPU" --mmproj ... --temp 1.0 --top-k 20 --top-p 0.95 --min-p 0`.
- El motor rechaza colocar la capa MTP en una segunda GPU con `-ot blk\.64\.=CUDA1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento suite local | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B NariQ 3,0 bpw + MTP (este) | 29,9 mil millones | 262.144 | 85,0 (91,3 con thinking) | Apache-2.0 | GGUF NariQ |
| Qwen3.8-27B NariQ 3,0 bpw original | 29,9 mil millones | 262.144 | 85,0 | Apache-2.0 | GGUF NariQ |
| Qwen3.8-27B NariQ 2,0 bpw original | 29,9 mil millones | 262.144 | 76,1 | Apache-2.0 | GGUF NariQ |
| unsloth Qwen3.8-27B UD-Q4_K_M | 29,9 mil millones | no disponible | 90,8 | Apache-2.0 | GGUF |
| unsloth Qwen3.8-27B UD-Q5_K_XL | 29,9 mil millones | no disponible | 80,4–82,6 | Apache-2.0 | GGUF |

## Limitaciones y advertencias

- Las puntuaciones de benchmark provienen de una suite local del autor (72 tareas), no de evaluaciones estándar independientes; no son directamente comparables con MMLU, HumanEval o GSM8K.
- Con thinking activado, el coding baja de 75,0 a 44,0 en la suite del autor porque la mayoría de respuestas de código siguen en razonamiento cuando se agota el presupuesto; el autor recomienda desactivar thinking para código.
- La decodificación especulativa MTP depende de un fork específico de llama.cpp (nari-labs); no hay soporte documentado en vLLM, TGI u Ollama.
- Los kernels NariQ requieren GPU Ampere o posterior; no funciona en tarjetas anteriores.
- El contexto de 262.144 tokens no cabe en una GPU de 20 GB con MTP; el ejemplo documentado usa 65.536.
- El motor rechaza distribuir la capa MTP a una segunda GPU, lo que limita configuraciones multi-GPU.
- El injerto añade un embedding de aproximadamente 1 GB que el autor recomienda mantener en RAM de sistema.
- No se documentan sesgos conocidos, tasas de alucinación ni composición del dataset de entrenamiento en la información proporcionada.
- No se declaran los idiomas soportados; el rendimiento multilingüe no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.8-27B deben verificarse en su repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abdelhayali91/Qwen3.8-27B-NariQ-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización NariQ: https://huggingface.co/nari-labs/Qwen3.8-27B-NariQ-GGUF
- Cuantización unsloth (origen de la capa MTP): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Script de injerto: `mtp_graft.py` (incluido en el repositorio)
- Proyecto de pruebas: https://github.com/Abdelhayali/DualGPU-V100-A4500
