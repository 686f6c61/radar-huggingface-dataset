# ml-intern-internal/gpt-350m-fineweb-edu-pilot

## Resumen

`gpt-350m-fineweb-edu-pilot` es un repositorio de código y receta de entrenamiento (no un modelo entrenado) publicado por el usuario `ml-intern-internal` para preentrenar desde cero un transformer tipo GPT-2 medium de aproximadamente 355 millones de parámetros sobre el corpus FineWeb-Edu. El repositorio incluye `train.py` (script completo de entrenamiento con streaming de datos, tokenización BPE de GPT-2, empaquetado en bloques de 1024 tokens, logging con Trackio y subida de checkpoints al Hub) y `smoke.py` (envoltorio de validación con objetivo de 2 millones de tokens).

La model card declara explícitamente que **no se ha entrenado ningún peso**: el entorno de preparación no tenía acceso a ejecución en GPU, por lo que los scripts nunca se han ejecutado. Por tanto, el artefacto es una plantilla reproducible de preentrenamiento a escala de laboratorio (piloto de ~15 millones de tokens, escalable a 20.000 millones) más que un modelo utilizable en inferencia.

Su relevancia es metodológica: documenta de forma honesta los costes de cómputo (55-90 GPU-horas en una A100-80GB para 20B tokens), hiperparámetros concretos y la configuración de datos necesaria para reproducir un preentrenamiento desde cero con pesos compatibles con `transformers.GPT2LMHeadModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 medium (nanoGPT-style, nombres de pesos compatibles con HF GPT-2) |
| Parametros totales | ~355M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (no hay pesos entrenados) |
| Idiomas soportados | No disponible (el corpus FineWeb-Edu es mayoritariamente inglés, pero no se declara) |
| Licencia | ODC-BY |
| Formato de pesos | `model.safetensors` + `config.json` (planificado; no existen pesos) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con la forma de GPT-2 medium: 24 capas, 16 cabezas de atención, dimensión de modelo `d=1024`, contexto de 1024 tokens, vocabulario de 50.257 tokens con tokenizador BPE de GPT-2 y embeddings atados (tied embeddings). El total resultante es de ~355M parámetros. Los nombres de pesos siguen la convención de Hugging Face GPT-2 para permitir la carga directa con `transformers.GPT2LMHeadModel.from_pretrained`.

El entrenamiento previsto usa el split `train` de `HuggingFaceFW/fineweb-edu` en la configuración `sample-10BT` (para el piloto) o `sample-100BT` (para el run completo de 20B tokens), con la columna `text`, documentos empaquetados a través de fronteras en bloques de 1024 tokens y `add_special_tokens=False`. La receta del piloto (~15M tokens) emplea micro-batch 16 × acumulación de gradiente 4 × secuencia 1024 = 65.536 tokens por paso, autocast en bf16, AdamW fusionado (β=(0.9, 0.95), weight decay 0.1 en parámetros de dimensión ≥2), LR pico 3e-4 con 100 pasos de warmup y decaimiento coseno hasta el 10% del pico, clipping de gradiente 1.0 y 500.000 tokens reservados para validación. Para el run de 20B tokens la receta propone LR pico ≈2.5e-4, warmup de ~2.000 pasos y batch de 512 × 1024 tokens (~305.000 pasos), con una pérdida de validación final esperada en el rango 3.1-3.3. No se menciona RLHF, DPO ni ninguna fase de ajuste posterior al preentrenamiento.

## Capacidades

- El repositorio **no contiene un modelo entrenado**, por lo que no hay capacidades de inferencia verificables.
- La arquitectura planificada (GPT-2 medium) solo soportaría generación de texto autoregresiva; no hay soporte previsto de visión, audio ni modalidades adicionales.
- No se declara soporte de tool calling, function calling ni razonamiento multi-paso.
- No se declara modo de razonamiento ni etiquetas think.
- El tokenizador BPE de GPT-2 cubre multilingüismo de forma limitada, pero el autor no documenta capacidades multilingües.
- El script de entrenamiento incluye logging con Trackio, evaluación de pérdida de validación y subida de checkpoints al Hub.

## Casos de uso

- Reproducción de un preentrenamiento desde cero a pequeña escala: el script `smoke.py` permite validar en 2 millones de tokens el pipeline completo (streaming de datos, paso en GPU, guardado y subida al Hub) antes de lanzar un run mayor, lo que resulta útil para depurar infraestructura de entrenamiento.
- Estudio de dinámicas de escalado: la receta documenta hiperparámetros y presupuestos de cómputo concretos (55-90 GPU-horas para 20B tokens en una A100-80GB), lo que permite calibrar experimentos de scaling law en entornos académicos con presupuesto limitado.
- Benchmark de pipelines de datos: al usar FineWeb-Edu con empaquetado en bloques de 1024 tokens y tokenizador GPT-2, sirve como línea base reproducible para comparar estrategias de filtrado o mezcla de datos.
- Docencia y formación en preentrenamiento: el código nanoGPT-style con nombres de pesos compatibles con HF GPT-2 es adecuado para explicar el ciclo completo de entrenamiento de un transformer decoder-only.
- Punto de partida para ajuste posterior: si se ejecutara el entrenamiento, el checkpoint resultante (formato `safetensors` + `config.json`) sería cargable directamente con `transformers` para fine-tuning supervisado en tareas de clasificación o generación.
- Evaluación de costes de infraestructura: las cifras de throughput (~60-100k tokens/s en una A100-80GB) permiten estimar presupuestos de entrenamiento antes de comprometer recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una estimación de pérdida de validación esperada (3.1-3.3) para el run de 20B tokens, que no constituye un resultado medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos entrenados). Como referencia teórica, un modelo denso de ~355M parámetros en bf16 ocuparía aproximadamente 0,7 GB de pesos; en fp32, ~1,4 GB.
- GPU recomendadas para entrenamiento: el autor cita una A100-80GB como referencia para el run de 20B tokens, con un throughput de ~60-100k tokens/s.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño, un modelo de 355M parámetros cabría en GPUs consumer con suficiente VRAM, pero no hay validación empírica.
- Opciones de despliegue: no disponible; el checkpoint planificado sería compatible con `transformers` (GPT2LMHeadModel), lo que permitiría usar vLLM, TGI o llama.cpp tras conversión, pero no se ha probado.
- Latencia y throughput estimados: solo se documenta el throughput de entrenamiento (~60-100k tokens/s en A100-80GB); no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| gpt-350m-fineweb-edu-pilot | ~355M | 1024 | ODC-BY | Solo código y receta, sin pesos |
| GPT-2 medium (OpenAI) | 355M | 1024 | MIT (según publicación) | Pesos disponibles |
| Pythia-410M (EleutherAI) | 410M | 2048 | Apache 2.0 | Pesos disponibles |
| SmolLM-360M (Hugging Face) | 360M | 2048 | Apache 2.0 | Pesos disponibles |

La comparativa se limita a la forma arquitectónica, ya que el repositorio no ofrece pesos ni resultados medidos. Frente a GPT-2 medium comparte exactamente la geometría (24 capas, 16 cabezas, d=1024, vocabulario 50.257); frente a Pythia-410M y SmolLM-360M difiere en el contexto (1024 frente a 2048) y en que estos últimos sí publican checkpoints entrenados y evaluaciones.

## Limitaciones y advertencias

- **No existen pesos entrenados**: el propio autor advierte que los scripts nunca se han ejecutado porque el entorno no tenía acceso a GPU. Cualquier uso en inferencia es imposible sin ejecutar antes el entrenamiento.
- Los scripts no han sido validados; el autor recomienda leerlos antes de confiar en ellos.
- El contexto de 1024 tokens es corto para aplicaciones modernas de agentes o documentos largos.
- El corpus FineWeb-Edu es principalmente inglés; no se documentan capacidades multilingües.
- La licencia ODC-BY permite uso comercial con atribución, pero al no haber pesos el punto es moot hasta que se entrene.
- El run completo de 20B tokens no cabe en un presupuesto de 3 dólares según el propio autor (~150-400 dólares en una sola GPU).
- No hay evaluación de sesgos, alucinación ni seguridad, al no existir modelo entrenado.
- La pérdida de validación esperada (3.1-3.3) es una estimación del autor, no un resultado medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/gpt-350m-fineweb-edu-pilot
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper FineWeb-Edu (Pagnoni et al., 2024): https://arxiv.org/abs/2406.17557
- Badge "Built with ML Intern": https://hf.co/chat?mode=ml-intern
