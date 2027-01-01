# hypermnesic/Qwen3-4B-TS2

## Resumen

Qwen3-4B-TS2 es un checkpoint derivado de Qwen/Qwen3-4B mediante la técnica Toposynthesis (TS²), un método de poda estructurada por anchura guiada por uso que elimina físicamente el 30 % de las unidades MLP (se conservan 6.810 de 9.728 por capa en las 36 capas). El resultado es un modelo de 3.215.699.456 parámetros en safetensors, con un tamaño en disco de 6.144,4 MB, publicado por el usuario hypermnesic bajo licencia Apache 2.0.

A diferencia de las técnicas de poda con máscaras dispersas, TS² compacta los tensores de forma que el checkpoint resultante es autocontenido y puede combinarse con cuantización posterior (INT8, INT4, GGUF). Está orientado a despliegue local en hardware de consumo, con un pico de VRAM asignada de 6,27 GB en BF16 para 512 tokens de prompt y 128 generados.

El modelo se publica con soporte declarado para francés e inglés en la model card, aunque los metadatos del Hub no listan idiomas. La precisión cae de forma apreciable frente al Qwen3-4B original en evaluaciones zero-shot, lo que conviene valorar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B, con poda estructurada de anchura en capas MLP (36 capas) |
| Parametros totales | 3.215.699.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en checkpoint publicado; compatible con cuantizacion posterior INT8, INT4 y GGUF |
| Idiomas soportados | fr, en (segun la model card; los metadatos del Hub no los declaran) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6.144,4 MB en disco) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen3-4B, un transformer denso, sobre el que se aplica Toposynthesis (TS²), una técnica de poda estructurada por anchura guiada por uso con compactación física directa de los tensores MLP. Se eliminan 6.810 unidades de 9.728 por capa en las 36 capas, es decir, un 30 % de las unidades MLP, sin máscara dispersa en tiempo de inferencia.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores. Tampoco se documenta un proceso de fine-tuning de recuperación tras la poda: las evaluaciones presentadas se describen como zero-shot sin post-tuning.

Como referencias de calidad, en el conjunto retenido la pérdida NLL en BF16 es de 3,8003 para TS² frente a 3,2775 del modelo completo y 12,9381 de una poda por magnitud con el mismo presupuesto.

## Capacidades

- Generación de texto en inglés y francés según la model card.
- Razonamiento y resolución de tareas de conocimiento general, con precisión reducida respecto al modelo base en evaluaciones zero-shot.
- Conversación multiturno (etiqueta "conversational").
- Compatible con transformers y con text-generation-inference, así como con endpoints compatibles.
- Despliegue local con huella reducida ("compact", "local-first").
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistente conversacional local en escritorio: el checkpoint ocupa 6,1 GB en BF16 y maneja 512 tokens de prompt con 128 generados en 6,33 GiB de VRAM, por lo que encaja en una GPU de 16 GB para pruebas y uso personal.
- Reducción de huella antes de cuantizar: sirve como paso previo aINT8/INT4/GGUF en pipelines que necesitan un modelo Qwen3 de 4B clase con menos unidades MLP activas.
- Evaluación de técnicas de poda: referencia reproducible para comparar TS² frente a poda por magnitud con el mismo presupuesto de compresión (NLL 3,8003 frente a 12,9381).
- Prototipado en francés e inglés: tareas de generación y conversación en ambos idiomas documentados por el autor.
- Investigación en adaptación local: se propone como alternativa junto a RAG y QLoRA dentro de un stack local de adaptación de modelos.
- Inferencia en servidores compatibles con TGI o endpoints compatibles para pruebas de integración antes de mover cargas a un modelo mayor.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-eval (BF16, seed=0, use_kernels=False, batch_size=8 en cuda:0, subconjunto de 200 ejemplos por tarea):

| Tarea (0-shot, n=200) | Metrica | Qwen/Qwen3-4B | Qwen3-4B-TS2 |
|---|---|---|---|
| arc_challenge | acc_norm | 0,540 (±0,0353) | 0,370 (±0,0342) |
| hellaswag | acc_norm | 0,580 (±0,0350) | 0,485 (±0,0354) |
| winogrande | acc | 0,645 (±0,0339) | 0,585 (±0,0349) |

Validación de pérdida con el mismo presupuesto (30 % de unidades MLP eliminadas, conjunto retenido):

| Variante | NLL de referencia completa | NLL poda por magnitud | NLL TS² | Tamano de exportacion | Pico de VRAM asignada |
|---|---:|---:|---:|---:|---:|
| Qwen3-4B-TS2 | 3,2775 | 12,9381 | 3,8003 | 6.144,4 MB | 6,27 GB |

Rendimiento extremo a extremo en NVIDIA GeForce RTX 5080 (16 GB VRAM, transformers 5.27.1, use_kernels=False, prompt de 512 tokens, 128 generados, greedy do_sample=False, mediana de 3 pasadas tras warmup):

| Prefill (tok/s) | Decode (tok/s) | Pico de VRAM (GiB) |
|---:|---:|---:|
| 8.125,20 | 29,15 | 6,33 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: 6,27 GB de pico asignado (6,33 GiB en la medición end-to-end) para 512 tokens de prompt y 128 generados.
- Tamaño en disco: 6.144,4 MB de safetensors; el repositorio del Hub ocupa 6,4 GB.
- Compatible con GPU de consumo de 16 GB como la RTX 5080 citada; también cabe en tarjetas de 8 a 12 GB si se aplica cuantización posterior (INT8/INT4/GGUF), aunque no se publican cifras concretas de esos formatos.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles por metadatos. No se documenta soporte explícito de llama.cpp, Ollama ni vLLM en la model card, aunque la compatibilidad con GGUF se menciona como cuantización posterior.
- Throughput medido en RTX 5080: 8.125,20 tok/s en prefill y 29,15 tok/s en decodificación con prompt de 512 y salida de 128 tokens.
- Latencia no publicada de forma directa; por el throughput, la generación de 128 tokens a 29,15 tok/s ronda los 4,4 s sin contar prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (arc_challenge / hellaswag / winogrande) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-TS2 | 3.215.699.456 | no disponible | 0,370 / 0,485 / 0,585 | Apache 2.0 | Hugging Face (hypermnesic) |
| Qwen/Qwen3-4B | 4.022.000.000 (aprox.) | no disponible en la informacion | 0,540 / 0,580 / 0,645 | Apache 2.0 | Hugging Face (Qwen) |
| Poda por magnitud (30 % MLP, mismo presupuesto) | mismo pico que TS2 | no disponible | no disponible (solo NLL 12,9381) | n/a | no disponible |

No se dispone de datos comparativos frente a otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Caída de precisión notable frente al Qwen3-4B base: arc_challenge baja de 0,540 a 0,370, hellaswag de 0,580 a 0,485 y winogrande de 0,645 a 0,585, con solapamiento parcial de los intervalos de confianza.
- La NLL retenida empeora de 3,2775 a 3,8003 respecto al modelo completo.
- La técnica se documenta como aplicada a esta arquitectura; la extensión a otras arquitecturas queda como trabajo interno del autor.
- Los idiomas declarados en la model card (fr, en) no coinciden con los metadatos del Hub, que no listan ninguno: conviene verificar el comportamiento fuera de esos idiomas.
- No se documenta longitud de contexto soportada en la información disponible; no asumir el contexto del Qwen3-4B base.
- No se documenta fine-tuning de recuperación tras la poda, por lo que el rendimiento medido corresponde a un checkpoint podado sin post-entrenamiento.
- Riesgo de alucinación no cuantificado en la información disponible; la degradación de tareas de razonamiento sugiere mayor margen de error que el modelo base.
- Licencia Apache 2.0 heredada del Qwen3-4B base, con pesos modificados; se recomienda revisar los términos del modelo base antes de uso comercial.
- El modelo tiene 285 descargas y 0 likes en el Hub en la fecha de consulta, y no procede de un laboratorio con trayectoria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen3-4B-TS2
- Sitio del autor: https://hypermnesic.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
