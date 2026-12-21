# komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.22bpw-H8-V8-NG8

## Resumen

Esta ficha describe una cuantización EXL3 (ExLlamaV3) del modelo Qwen4-35B-A3B-Unbound v1.4, publicada por el usuario komeijishiki. El modelo base es un fine-tune completo de Qwen/Qwen4-35B-A3B realizado por nokeep, con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, más una tabla N-gram de 20.000 millones de parámetros. La variante "Unbound" elimina las negativas (refusals) directamente en los pesos, orientándola a casos de uso sin restricciones de contenido.

La cuantización emplea EXL3 con un promedio de 4,22 bits por peso (bpw) en los expertos enrutados, almacenando las dos capas de expertos más sensibles a 5 bits y el resto a 4 bits. El resto de componentes (atención GDN/QSA/indexer, expertos compartidos, `embed_tokens`, `lm_head` y el tower de visión) se mantiene en 8 bits, y se incluye la tabla N-gram completa de 8 bits (19,37 GiB). El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidades multimodales de visión.

Es relevante para desarrolladores que necesitan desplegar un MoE multimodal de gran tamaño en GPUs de consumo o en servidores con VRAM limitada, manteniendo el comportamiento sin restricciones del fine-tune original. La licencia Apache 2.0 permite uso comercial, aunque las implicaciones de un modelo sin refusals deben evaluarse con cuidado en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4) con atención GDN/QSA/indexer, tower de visión y tabla N-gram |
| Parametros totales | 35B (MoE) + 20B (N-gram); pesos completos en el Hub: 10.516.133.504 |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: 4,22 bpw promedio en expertos (2 capas a 5 bits, resto a 4 bits), 8 bits en atención/shared experts/embeddings/vision, 6 bits en MTP, 8 bits en N-gram |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B con arquitectura MoE: 35.000 millones de parámetros totales, 3.000 millones activos por token, y una tabla N-gram adicional de 20.000 millones de parámetros. Incluye mecanismos de atención GDN, QSA e indexer, expertos compartidos, un tower de visión para entrada image-text-to-text y un módulo MTP (multi-token prediction). Sobre este base, nokeep realizó un fine-tune completo que da lugar a la variante Unbound v1.4, que elimina las negativas en los pesos.

La cuantización de komeijishiki usa EXL3 con calibración basada en 384 conversaciones generadas por el propio Unbound v1.4, junto con Hessians por experto ponderados por afinidad MoE (`-mae 0.01`). Las dos capas de expertos más sensibles a la cuantización se seleccionaron por medición, no por posición, y se almacenan a 5 bits; el resto de expertos enrutados a 4 bits. La tabla N-gram completa se incluye en 8 bits (`ngram_embedding.safetensors`, 19,37 GiB). El módulo MTP se cuantiza a 6 bits y los componentes de atención, expertos compartidos, embeddings, `lm_head` y visión a 8 bits.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas (capacidad esperada de la familia Qwen4; no se detallan benchmarks en la información disponible).
- Generación de código (capacidad esperada; no se detallan benchmarks).
- Comprensión de imágenes y texto (pipeline image-text-to-text, tower de visión en 8 bits).
- Comportamiento sin restricciones de contenido (variante Unbound: refusals eliminadas en los pesos).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Decodificación con MTP (multi-token prediction) para acelerar la inferencia.

## Casos de uso

- Asistentes conversacionales sin filtros de contenido: el modelo mantiene el comportamiento Unbound, adecuado para entornos de investigación o generación creativa donde se requiere baja tasa de rechazos, con conversaciones multi-turno en inglés o chino.
- Análisis de imágenes con descripción textual: el tower de visión en 8 bits permite tareas de image-text-to-text como captioning, VQA o extracción de información de capturas y documentos.
- Despliegue en GPUs de consumo: la cuantización EXL3 a 4,22 bpw reduce la huella de memoria respecto al modelo original, permitiendo ejecutar un MoE de 35B con 3B activos en tarjetas de gama alta de consumo mediante ExLlamaV3.
- Investigación sobre cuantización de MoE: el repositorio documenta la selección de capas sensibles por medición y el uso de Hessians ponderados por afinidad, útil como referencia metodológica.
- Generación de texto en chino e inglés: el soporte bilingüe permite aplicaciones de traducción, resumen o redacción en ambos idiomas.
- Evaluación de modelos sin censura: útil para estudiar sesgos, robustez y comportamiento de modelos con refusals eliminadas en entornos controlados.
- Prototipado de aplicaciones multimodales: la combinación de visión y texto en un único modelo cuantizado facilita prototipos de asistentes que procesan imágenes y responden en texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 41,9 GB, de los cuales la tabla N-gram en 8 bits son 19,37 GiB; el resto de pesos (expertos a 4-5 bits, atención y visión a 8 bits) suma aproximadamente 22 GB. La VRAM necesaria dependerá de si se carga la tabla N-gram completa y del contexto utilizado; no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no confirmado; el tamaño total del repo (41,9 GB) sugiere que se requiere una GPU con al menos 48 GB de VRAM si se carga todo, o menos si se omite la tabla N-gram, pero no hay datos oficiales.
- Opciones de despliegue: ExLlamaV3 (librería declarada, `exllamav3`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Unbound EXL3 4.22bpw) | 35B MoE + 20B N-gram, 3B activos | no disponible | no disponible | apache-2.0 | Hugging Face, formato EXL3 |
| nokeepai/Qwen4-35B-A3B-Unbound (base sin cuantizar) | 35B MoE + 20B N-gram, 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B MoE, 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo es una variante "Unbound" con las negativas eliminadas en los pesos; puede generar contenido inapropiado o dañino y no es adecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones; los modelos sin refusals tienden a ser más propensos a afirmar contenido no verificado.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin restricciones puede incumplir políticas de contenido de plataformas o normativas sectoriales.
- La cuantización a 4,22 bpw introduce pérdida de precisión respecto al modelo base; no se documenta la degradación medida.
- Requiere ExLlamaV3 para cargar los pesos EXL3; no es compatible con otros runtimes sin conversión.
- El tamaño del repo (41,9 GB) y la tabla N-gram de 19,37 GiB pueden dificultar el despliegue en entornos con VRAM o almacenamiento limitados.
- No se proporciona información sobre tool calling, agentes ni longitud de contexto, lo que limita la evaluación para casos de uso avanzados.
- Los metadatos del Hub indican 0 descargas y 0 likes en el momento de la consulta; el modelo no cuenta con validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.22bpw-H8-V8-NG8
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Thumbnail: https://huggingface.co/komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.22bpw-H8-V8-NG8/resolve/main/thumbnail.png
