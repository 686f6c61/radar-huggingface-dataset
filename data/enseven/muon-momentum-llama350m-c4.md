# enseven/muon-momentum-llama350m-c4

## Resumen

LLaMA-350M on C4 es un conjunto de nueve checkpoints de investigación publicados por el usuario enseven en Hugging Face, fruto de una reproducción del experimento de la tabla 6 del artículo *Denoise First, Orthogonalize Later* (arXiv 2606.03899). No se trata de un modelo pensado para uso general, sino de un artefacto experimental para estudiar cómo afecta el orden entre promediado de momento y ortogonalización en el optimizador Muon durante el preentrenamiento. Cada checkpoint corresponde a una combinación de tres pipelines de Muon (pre-polar, post-polar y polar-only) y tres semillas de inicialización.

La arquitectura es un transformer LLaMA de 24 capas, anchura 1024, 16 cabezas de atención y MLP de 2736, con vocabulario de 32000 tokens y 368 millones de parámetros. Se entrenó sobre 1.18 mil millones de tokens del corpus C4 en inglés, con el tokenizador de t5-base y secuencias truncadas a 1024 tokens. El entrenamiento se detuvo a los 3000 pasos, con un H100 por ejecución y unas 2.3 horas por run.

Su relevancia es metodológica: ofrece checkpoints controlados (mismos datos, mismo orden, solo cambia el optimizador y su LR ajustado) para comparar el efecto del orden de las operaciones en Muon. Las pérdidas de validación reproducen las diferencias cualitativas del artículo (pre-polar mejor que post-polar, y este mejor que polar-only), aunque con un desfase absoluto de 0.16 a 0.21 respecto a los valores publicados. No está ajustado a instrucciones ni a seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LLaMA (24 capas, anchura 1024, 16 cabezas, MLP 2736) |
| Parametros totales | 368M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaMA clásica: 24 bloques transformer con atención multi-cabeza de 16 cabezas, dimensión de modelo 1024, MLP con dimensión intermedia 2736 y vocabulario de 32000 tokens del tokenizador t5-base. Los pesos se exportan en bf16, tal como se entrenaron. La innovación no está en la arquitectura, sino en el optimizador: se aplica Muon (código de los autores del artículo) a las matrices 2D de los bloques y AdamW con LR 3e-4 a embeddings, cabeza de salida y normalizaciones.

El entrenamiento usa 3.07 millones de documentos C4 `en` (1.18B tokens), truncados a 1024 tokens, con el mismo orden de datos en todas las ejecuciones; las semillas solo cambian la inicialización. Se realizan 3000 pasos de 1024 documentos, con 1000 pasos de warmup y decaimiento coseno hasta 0.1×. Los tres pipelines comparados son: pre-polar (Muon estándar, actualización O(M_t), LR 0.020, β 0.95), post-polar (momento sobre O(G_t), LR 0.020, β 0.95) y polar-only (sin momento, O(G_t), LR 0.035). Cada pipeline se ejecuta con tres semillas. El fichero `export_check.json` recoge la pérdida de cada modelo exportado sobre 256 documentos de validación y la diferencia de logits respecto al código de entrenamiento original (a nivel de redondeo bf16).

## Capacidades

- Generación de texto autoregresiva en inglés, limitada a la distribución de C4 y a 1024 tokens de contexto.
- Modelado de lenguaje base: útil para medir pérdida de validación y perplejidad en C4.
- Comparación controlada de optimizadores: permite analizar el efecto del orden de promediado y ortogonalización sobre los pesos entrenados.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- Multilingüe: no, solo inglés.
- No tiene modo thinking, visión ni audio.
- No está ajustado a instrucciones ni a seguridad.

## Casos de uso

- Reproducción de experimentos de optimizadores: cargar los nueve checkpoints y comparar pérdidas de validación para verificar la reproducibilidad de la tabla 6 del artículo en un entorno propio.
- Estudio del efecto del momento en Muon: analizar diferencias en normas de pesos, espectros de matrices y trayectorias de entrenamiento entre pre-polar, post-polar y polar-only.
- Investigación sobre estabilidad del entrenamiento: usar las tres semillas por pipeline para estimar varianza entre inicializaciones con datos idénticos.
- Docencia y formación: ejemplo pequeño y reproducible de preentrenamiento de un transformer tipo LLaMA con un optimizador no estándar en una sola GPU H100.
- Validación de pipelines de exportación: comparar la pérdida registrada en `export_check.json` con la obtenida al recargar los pesos en transformers, para detectar errores de conversión.
- Punto de partida para fine-tuning controlado: usar un checkpoint como inicialización en estudios que aíslen el efecto del optimizador previo frente a un ajuste posterior.
- Análisis de sesgos y errores de texto web: al estar entrenado solo con C4, sirve para estudiar qué sesgos introduce ese corpus en un modelo pequeño.

## Benchmarks y rendimiento

Los únicos datos publicados son las pérdidas de validación sobre 10.2M tokens de C4 en el paso 3000 (media ± desviación estándar entre semillas):

| Pipeline | Actualización | LR de Muon | β | Pérdida val. (media ± std) | Pérdida en el artículo |
|---|---|---|---|---|---|
| Pre-polar (Muon estándar) | O(M_t) | 0.020 | 0.95 | 3.1476 ± 0.0012 | 2.9696 |
| Post-polar | momento sobre O(G_t) | 0.020 | 0.95 | 3.3157 ± 0.0035 | 3.1568 |
| Polar-only (sin momento) | O(G_t) | 0.035 | – | 3.4464 ± 0.0036 | 3.2402 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0.8 GB de pesos (368M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, menos de 2 GB para contextos de 1024 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; se entrenó en una H100 por ejecución (unas 2.3 horas por run).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (carga directa con `subfolder`), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| enseven/muon-momentum-llama350m-c4 | 368M | 1024 | MIT | Investigación de optimizadores Muon |
| LLaMA original de 350M (Meta) | ~350M | 2048 | Licencia LLaMA | Modelo base de referencia |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | Modelo pequeño entrenado con más tokens |
| Pythia-410M | 410M | 2048 | Apache 2.0 | Suite de investigación con checkpoints |

La comparación directa con modelos base comerciales o de investigación no es significativa en calidad: este modelo se detuvo a los 3000 pasos y no está pensado para tareas de generación. Su valor es la comparación controlada entre pipelines de Muon, algo que ninguno de los modelos anteriores ofrece.

## Limitaciones y advertencias

- Modelos de investigación pequeños detenidos tras 3000 pasos; no son útiles como modelos de lenguaje generales.
- No están ajustados a instrucciones ni a seguridad.
- Pueden reproducir sesgos y errores del texto web de C4.
- Contexto limitado a 1024 tokens, insuficiente para muchas aplicaciones reales.
- Solo inglés; no hay soporte multilingüe.
- El tokenizador t5-base añade `</s>` al final del texto y no hay token BOS; para generación hay que pasar `add_special_tokens=False`.
- Las pérdidas absolutas están 0.16–0.21 por encima de las del artículo; las diferencias entre pipelines se reproducen, pero los valores no son directamente comparables con los publicados.
- Licencia MIT: permite uso comercial, pero el modelo no es adecuado para producción por su calidad y falta de ajuste.
- No se documentan cuantizaciones ni conversiones a GGUF; el uso previsto es en transformers con bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enseven/muon-momentum-llama350m-c4
- Space con código, logs y el informe completo: https://huggingface.co/spaces/enseven/repro-2606.03899-muon-momentum
- Artículo *Denoise First, Orthogonalize Later*: https://arxiv.org/abs/2606.03899
- Dataset C4: https://huggingface.co/datasets/allenai/c4
