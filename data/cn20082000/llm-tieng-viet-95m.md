# cn20082000/llm-tieng-viet-95m

## Resumen

LLM tiếng Việt 95M es un modelo de lenguaje en vietnamita de 95.177.472 parámetros, entrenado desde cero por el usuario cn20082000 sobre una única GPU RTX 3080 Ti con fines educativos. Implementa una arquitectura estilo Llama escrita a mano (12 capas, dimensión de embedding 768, RMSNorm, RoPE, SwiGLU, GQA 12/4, contexto de 1.024 tokens y vocabulario BPE propio de 16.384 tokens con embeddings atados) y se publica en formato safetensors con licencia MIT.

El modelo se presenta como un hito ("mốc L") de un proyecto de preentrenamiento propio: aproximadamente 3.000 millones de tokens en vietnamita procedentes de Wikipedia, noticias y subtítulos de conversaciones, seguidos de un ajuste supervisado (SFT) con fuentes humanas como ViQuAD, vietnamese_no_robots, PhoMT, WikiHow vi y ViMMRC. No se empleó destilación desde modelos mayores.

Su relevancia es fundamentalmente metodológica y de investigación reproducible: demuestra el ciclo completo (tokenizador BPE propio, preentrenamiento con Muon + AdamW y calendario WSD con fase de anneal, SFT y evaluación) en un presupuesto de hardware de consumo. No está pensado para producción: el propio autor advierte de que el diálogo libre es débil y de que el modelo tiende a inventar hechos cuando no se le aporta contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (decoder-only), 12 capas, embd 768, RMSNorm, RoPE, SwiGLU, GQA 12/4, KV cache |
| Parametros totales | 95.177.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repositorio: 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de inspiración Llama implementado desde cero: 12 capas, dimensión de modelo 768, normalización RMSNorm, codificación posicional rotatoria (RoPE), activación SwiGLU en el bloque feed-forward y atención con consultas agrupadas (GQA) con proporción 12/4, además de caché KV. El tokenizador es un BPE entrenado por el autor con vocabulario de 16.384 tokens y embeddings atados entre entrada y salida.

El preentrenamiento consumió aproximadamente 3.000 millones de tokens en vietnamita procedentes de Wikipedia, noticias y subtítulos de conversaciones, filtrados y deduplicados. Se optimizó con Muon + AdamW y un calendario WSD con fase de anneal. La fase de SFT utilizó datos humanos: ViQuAD, vietnamese_no_robots, preguntas y respuestas extraídas del corpus, PhoMT, WikiHow vi, ViMMRC y diálogos multiturno, incluyendo parches de comportamiento para que el modelo exprese cuando no dispone de información. El autor declara explícitamente que no se emplearon datos destilados de modelos mayores.

## Capacidades

- Generación de texto en vietnamita con ventana de contexto de 1.024 tokens.
- Respuesta a preguntas extractivas cuando se le proporciona el pasaje de contexto (orientado a uso con RAG).
- Razonamiento básico y opción múltiple: obtiene 35,0 % en el conjunto de desarrollo de VMLU Vi-MQA (106/303) medida por log-likelihood normalizada por longitud y sin RAG.
- Capacidad limitada de diálogo multiturno, entrenada con conversaciones sintéticas y fuentes humanas de SFT.
- Comportamiento de "decir que no se sabe" cuando falta información, introducido mediante parches de comportamiento en el SFT.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- No se documenta modo de razonamiento tipo thinking ni etiquetas think.

## Casos de uso

- Experimentación docente y de aprendizaje: reconstruir y comparar el pipeline completo (tokenizador BPE, preentrenamiento, SFT y evaluación) en una sola GPU de consumo, algo viable con 95M de parámetros y una ventana de 1.024 tokens.
- Punto de partida para fine-tuning en vietnamita: la licencia MIT y el tamaño reducido permiten adaptar el modelo a tareas concretas (clasificación de texto, resumen corto, extracción) en hardware modesto.
- Pruebas de evaluación bajo RAG: al estar entrenado con preguntas sobre corpus y parches de "no tengo información", sirve para validar pipelines de recuperación en vietnamita donde el pasaje se inyecta en el prompt de hasta 1.024 tokens.
- Investigación sobre optimizadores y calendarios de aprendizaje: reproduce el efecto de Muon + AdamW con WSD y fase de anneal sobre un modelo de 95M, con pérdida de validación documentada de 2,3379 (≈0,71 bits/byte).
- Banco de pruebas de tokenizadores en vietnamita: permite estudiar el impacto de un vocabulario BPE de 16.384 tokens en la compresión y en la calidad de generación de un idioma de recursos medios.
- Estudio de alucinación y calibración: el autor documenta que el modelo inventa hechos sin contexto, lo que lo convierte en un caso controlado de juguete para medir alucinación en modelos pequeños entrenados sin destilación.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Val loss pretrain | 2,3379 (≈0,71 bits/byte) | Documentado por el autor |
| MCQ wiki (200 preguntas) | 38,5 % | Documentado por el autor |
| Set de 40 preguntas de conversación propio | 6/40 | Documentado por el autor |
| VMLU Vi-MQA dev (303 preguntas) | 106/303 = 35,0 % | Log-likelihood normalizada por longitud, RAG desactivado; detalle por pregunta en `eval/vmlu_chi_tiet.txt` |
| Vi-SQuAD (muestra de 30 preguntas) | ≈10/30 | Chaqueado a mano, no oficial: el conjunto de test no tiene respuestas públicas |

No se han publicado comparaciones frente a otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en FP32: ~380 MB de pesos (95.177.472 parámetros × 4 bytes), más la caché KV de 12 capas con GQA 12/4 y contexto 1.024, que es pequeña.
- Inferencia en FP16/BF16: ~190 MB de pesos, holgado en cualquier GPU de 4 GB o incluso en CPU.
- Cuantizaciones de 8 y 4 bits: no documentadas por el autor; al ser un arquitectura Llama estándar serían aplicación directa de las herramientas habituales, pero no hay artefactos publicados ni cifras medidas.
- GPU recomendadas: una RTX 3080 Ti fue el hardware de entrenamiento; para inferencia basta una GPU de consumo modesta o incluso CPU.
- Despliegue: no se documentan backend soportados, pero al ser una arquitectura Llama con safetensors admite vLLM, llama.cpp o TGI mediante conversión; no hay repositorio Ollama publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| LLM tiếng Việt 95M (este) | 95,2 M | 1.024 | Vietnamita | MIT | VMLU Vi-MQA dev 35,0 %; val loss 2,3379 |
| Alternativa de ~100M en vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos vietnamitas de mayor escala (p. ej. PhoGPT, VinAI PhoGPT) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos numéricos verificables de modelos comparables de la misma categoría para hacer una comparación cuantitativa.

## Limitaciones y advertencias

- Tamaño muy pequeño (95M) y entrenamiento de ~3B tokens: el diálogo libre es débil y el rendimiento en razonamiento es bajo (6/40 en el conjunto de conversación propio).
- Tendencia documentada a inventar hechos cuando no se aporta contexto; el autor recomienda usarlo con RAG para preguntas factuales.
- Contexto muy corto (1.024 tokens), lo que limita conversaciones largas y documentos extensos.
- Entrenado exclusivamente en vietnamita: no se documenta competencia en otros idiomas.
- Uso declarado por el autor únicamente para aprendizaje; no debe emplearse en producción ni para información importante.
- Licencia MIT sin cláusula de uso comercial restrictiva según los metadatos, aunque la model card restringe el uso a fines de aprendizaje; conviene atender a la advertencia del autor.
- Sin descargas ni likes en el Hub y sin pipeline declarado: el soporte de integración con librerías estándar no está verificado.
- Sin datos publicados sobre sesgos, rendimiento por subdominio o evaluación con cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cn20082000/llm-tieng-viet-95m
- Detalle por pregunta de VMLU Vi-MQA: `eval/vmlu_chi_tiet.txt` (referenciado en la model card del repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
