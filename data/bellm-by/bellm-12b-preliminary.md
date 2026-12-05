# bellm-by/bellm-12b-preliminary

## Resumen

BeLLM 12B preliminary es un modelo de lenguaje base en bielorruso desarrollado por bellm-by mediante preentrenamiento continuado (continued pre-training, CPT) sobre Gemma 4 12B de Google. El modelo parte de los pesos de Gemma 4 12B y se entrena con 9.898 millones de tokens, de los cuales el 74,69% son texto en bielorruso (ortografía estándar, libros, noticias, Wikipedia, Taraškievica y Łacinka) y el 25,31% restante son datos de replay en inglés, matemáticas, Python y ruso para mitigar el olvido catastrófico.

Se trata de un modelo de completado de texto puro: no está ajustado por instrucciones y no dispone de plantilla de chat. Su relevancia radica en que cubre un hueco importante en el ecosistema de modelos open source para lenguas de bajos recursos, ofreciendo un rendimiento en bielorruso que supera a alternativas mucho más grandes como Gemma 4 31B en varias pruebas específicas del idioma (BPB, be_pairs, Lexicon, Proverbs, INCLUDE-know, rus→bel).

Con 11.959.730.224 parámetros reales y un repositorio de 24 GB en safetensors, el modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de investigación sobre lenguas eslavas orientales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 Unified, clase `Gemma4UnifiedForCausalLM`) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, cuantizacion posible via herramientas externas) |
| Idiomas soportados | bielorruso (be), con capacidad residual en ingles y ruso por los datos de replay |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Gemma 4 12B, actualizado en todos sus parámetros durante el CPT con Megatron-LM. El entrenamiento utilizó 16 GPUs NVIDIA GH200 durante 1.513 horas-GPU, con un batch efectivo de 240 × 4.096 tokens, learning rate constante de 2e-5 tras un warmup de 150 pasos, gradient clipping de 1.0 y sin fase de decay. Los pesos liberados son la media de los últimos cinco checkpoints de los 850 pasos finales.

La composición del dataset es deliberadamente bilingüe-controlada: 7.393 millones de tokens en bielorruso (HPLT v4.0 ×2, libros propios ×2, noticias propias ×2, Wikipedia ×2, Taraškievica ×1 y Łacinka ×1) y 2.505 millones de tokens de replay (Nemotron-CC-v2.1 en inglés, Nemotron-CC-Math-v1, stack-edu en Python y FineWeb2-HQ-Plus en ruso). Los datos bielorrusos se limpiaron y deduplicaron con la herramienta ReMova. El conteo de tokens usa el tokenizador de Gemma 4, excluye BOS e incluye muestras repetidas. No se aplicó RLHF ni DPO: es un modelo base sin alineamiento.

## Capacidades

- Generación de texto y completado de texto en bielorruso, tanto en ortografía estándar como en Taraškievica y Łacinka.
- Razonamiento lingüístico específico del bielorruso: pares gramaticales, léxico, refranes y analogías.
- Conocimiento factual sobre Bielorrusia y cultura bielorrusa (evaluado con INCLUDE).
- Traducción bidireccional inglés↔bielorruso y ruso→bielorruso.
- Capacidad residual de generación en inglés y ruso, heredada del modelo base y reforzada con datos de replay.
- Razonamiento matemático básico y generación de código Python, gracias a los datos de replay de Nemotron-CC-Math-v1 y stack-edu.
- No soporta tool calling ni function calling de forma nativa (modelo base sin ajuste por instrucciones).
- No soporta agentes ni razonamiento multi-paso guiado (carece de modo thinking y de plantilla de chat).
- No dispone de capacidades de visión, audio ni multimodalidad, pese a que el tag `image-text-to-text` aparece en los metadatos de Hugging Face (el pipeline declarado es text-generation).

## Casos de uso

- Completado de texto y autocompletado en bielorruso: el modelo puede usarse como base para sistemas de escritura asistida, correctores o generadores de texto en aplicaciones editoriales, aprovechando su bajo BPB (0,507) frente a alternativas.
- Investigación lingüística sobre bielorruso: evaluación de fenómenos gramaticales, morfología y ortografía (estándar, Taraškievica, Łacinka) mediante prompts de completado y análisis de probabilidades.
- Traducción automática ruso→bielorruso e inglés→bielorruso: el modelo obtiene 63,1 y 59,3 respectivamente en las métricas de traducción reportadas, por lo que puede integrarse como componente en pipelines de traducción o como base para fine-tuning supervisado.
- Generación de contenido cultural y educativo: refranes, definiciones léxicas y conocimiento factual sobre Bielorrusia, útil para plataformas educativas o enciclopedias en lengua bielorrusa.
- Base para fine-tuning por instrucciones: al ser un modelo base Apache 2.0, sirve como punto de partida para construir un modelo chat o instruct en bielorruso con SFT y DPO posteriores.
- Generación de código Python y razonamiento matemático en contextos bielorrusos: útil para asistentes técnicos que necesiten explicar o generar código con comentarios o documentación en bielorruso.
- Experimentación académica en CPT para lenguas de bajos recursos: la receta (datos, hiperparámetros, media de checkpoints) es reproducible y sirve de referencia para otros idiomas.

## Benchmarks y rendimiento

| Benchmark | Gemma 4 12B | Gemma 4 31B | Qwen3.5 35B-A3B | Apertus 8B | Prelude 9B | Zorka Vieniera 12B | BeLLM 12B (preliminary) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BPB ↓ | 0.713 | 0.545 | 0.605 | 0.594 | 1.089 | 0.570 | **0.507** |
| be_pairs | 0.762 | 0.819 | 0.787 | 0.763 | 0.581 | 0.845 | **0.925** |
| Lexicon | 0.653 | 0.640 | 0.607 | 0.653 | 0.487 | 0.873 | **0.907** |
| Proverbs | 0.180 | 0.375 | 0.211 | 0.102 | 0.039 | 0.242 | **0.711** |
| Analogy | 0.430 | **0.875** | 0.705 | 0.627 | 0.251 | 0.797 | 0.732 |
| INCLUDE-know | 0.326 | 0.457 | 0.413 | 0.370 | 0.217 | — | **0.500** |
| INCLUDE-MC | 0.347 | **0.439** | 0.417 | 0.320 | 0.316 | 0.331 | 0.353 |
| Riddles | 0.340 | **0.564** | 0.479 | 0.319 | 0.255 | 0.340 | 0.447 |
| BelGLUE | 0.697 | **0.835** | 0.791 | 0.606 | 0.541 | — | 0.699 |
| PIQA (be) | 0.663 | 0.755 | **0.786** | 0.500 | 0.449 | 0.725 | 0.571 |
| PIQA (en) | 0.694 | **0.755** | **0.755** | 0.561 | 0.653 | — | 0.643 |
| eng→bel | 55.9 | **59.4** | 55.5 | 55.0 | 24.9 | 57.7 | 59.3 |
| rus→bel | 60.2 | 63.0 | 60.8 | 60.9 | 28.5 | 61.8 | **63.1** |
| bel→eng | 62.2 | **63.9** | 62.5 | 62.2 | 53.4 | 62.5 | 61.7 |

La negrita indica el mejor resultado reportado. En BPB, be_pairs, Lexicon, Proverbs, INCLUDE-know y rus→bel, BeLLM 12B supera a todos los modelos comparados, incluido Gemma 4 31B. En cambio, queda por debajo en Analogy, INCLUDE-MC, Riddles, BelGLUE, PIQA y bel→eng. El benchmark `be_pairs` incluye pares gramaticales propios que se publicarán con BelEval.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 32 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 12-14 GB; en 4 bits, alrededor de 7-8 GB.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 80 GB, GH200 para entrenamiento; para inferencia, RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto corto o en 8 bits con holgura.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantización de 8 o 4 bits; en GPUs de 16 GB solo con cuantización de 4 bits.
- Opciones de despliegue: transformers (clase `Gemma4UnifiedForCausalLM`), vLLM y TGI si soportan la arquitectura Gemma 4 Unified; llama.cpp/Ollama requerirían conversión a GGUF, no confirmada en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB (be) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeLLM 12B preliminary | 11,96B | no disponible | 0,507 | Apache 2.0 | Hugging Face |
| Gemma 4 12B (base) | 12B | no disponible | 0,713 | Gemma license | Hugging Face |
| Gemma 4 31B | 31B | no disponible | 0,545 | Gemma license | Hugging Face |
| Zorka Vieniera 12B | 12B | no disponible | 0,570 | no disponible | Hugging Face |
| Qwen3.5 35B-A3B (base) | 35B (3B activos) | no disponible | 0,605 | Apache 2.0 | Hugging Face |

BeLLM 12B se posiciona como el mejor modelo en BPB para bielorruso entre los comparados, con una ventaja clara sobre su modelo base (Gemma 4 12B) y sobre Zorka Vieniera 12B, otro modelo específico para bielorruso. Frente a Gemma 4 31B, gana en métricas lingüísticas específicas (be_pairs, Lexicon, Proverbs, INCLUDE-know, rus→bel) pero pierde en tareas de razonamiento general (Analogy, Riddles, BelGLUE, PIQA).

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones ni plantilla de chat: no responde bien a prompts conversacionales sin un SFT previo.
- Riesgo de alucinación factual, especialmente en dominios poco representados en el corpus bielorruso (libros y noticias propios, HPLT v4.0, Wikipedia).
- Sesgos potenciales derivados de las fuentes: noticias y libros propios pueden introducir sesgos editoriales; Wikipedia y HPLT tienen cobertura desigual.
- El conocimiento en inglés y ruso puede haberse degradado parcialmente pese al replay del 25,31%; los benchmarks muestran caídas en PIQA (en) y bel→eng frente a Gemma 4 12B.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 12B tiene su propia licencia de Google; conviene revisar la compatibilidad de los términos de Gemma con la redistribución bajo Apache 2.0.
- El identificador de modelo en el ejemplo de uso de la model card (`belllm-by/gemma-4-pt-mg-500-750-1000`) no coincide con el ID publicado (`bellm-by/bellm-12b-preliminary`); verificar antes de cargar en producción.
- El tag `image-text-to-text` en Hugging Face puede inducir a error: el pipeline declarado es text-generation y no se documentan capacidades multimodales.
- La versión es "preliminary" y los pesos son una media de checkpoints sin decay; pueden aparecer inestabilidades en generaciones largas.
- No hay información pública sobre longitud de contexto efectiva ni sobre el soporte real de la arquitectura Gemma 4 Unified en vLLM, TGI o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bellm-by/bellm-12b-preliminary
- Modelo base Gemma 4 12B: https://huggingface.co/google/gemma-4-12B
- Gemma 4 31B: https://huggingface.co/google/gemma-4-31B
- Qwen3.5 35B-A3B Base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Apertus 8B: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Prelude 9B: https://huggingface.co/openeurollm/prelude-base
- Zorka Vieniera 12B: https://huggingface.co/ewxxyyzz/zorka-vieniera-12b
- Dataset HPLT v4.0: https://hplt-project.org/datasets/v4.0
- Dataset Nemotron-CC-v2.1: https://huggingface.co/datasets/nvidia/Nemotron-CC-v2.1
- Dataset Nemotron-CC-Math-v1: https://huggingface.co/datasets/nvidia/Nemotron-CC-Math-v1
- Dataset stack-edu: https://huggingface.co/datasets/HuggingFaceTB/stack-edu
- Dataset FineWeb2-HQ-Plus: https://huggingface.co/datasets/epfml/FineWeb2-HQ-Plus
- Herramienta ReMova: https://github.com/mineralsfree/ReMova
