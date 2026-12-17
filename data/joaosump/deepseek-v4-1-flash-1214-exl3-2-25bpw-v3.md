# joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3 es una cuantización EXL3 (formato de ExLlamaV3 con codebook `mul1`) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario joaosump. El modelo original es un transformer de arquitectura MoE (mixture of experts) con capacidades multimodales de imagen-texto a texto, y esta versión lo comprime a una media efectiva de 2,244 bits por peso (bpw) en los expertos enrutados, manteniendo atención, expertos compartidos, LM head, embeddings, router y torre de visión en BF16 o 6 bpw.

La ficha es relevante porque demuestra una técnica de cuantización presupuestada por experto: en lugar de aplicar un ancho de bits uniforme, asigna 1,5, 2, 2,5 o 3 bpw a cada matriz de experto según su frecuencia de enrutamiento y su sensibilidad medida por capa. El resultado son 152,5 GB de expertos enrutados que caben en 56 GB de VRAM más un arena de 110 GB de RAM, sin lecturas a NVMe incluso a 1M de contexto, con una pérdida de calidad de KL top-256 de 0,0768 frente al modelo MXFP4 sin pérdidas.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 17 de diciembre de 2026. Es la tercera iteración (v3) de una serie del mismo autor, con mejoras medibles respecto a v2 en perplejidad sobre conversaciones reales de código (9,549 frente a 9,672) a costa de una decodificación un 3-4% más lenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de visión; familia `deepseek_v41` |
| Parametros totales | 80.534.106.480 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (validado a 1M en el motor Luma) |
| Tipos de cuantizacion | EXL3 con codebook `mul1`: expertos enrutados a 1,5 / 2 / 2,5 / 3 bpw (media efectiva 2,244 bpw); atención, expertos compartidos y LM head a 6 bpw; embedding, router, normas y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (42 shards `model-000NN-of-00042.safetensors` + 2 shards externos de tablas Engram del modelo base) |
| Tamaño del repositorio | 161,2 GB |
| Librería | exllamav3 |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit `8108c1f4`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura MoE con capacidades de visión (pipeline `image-text-to-text`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La cuantización EXL3 se realizó con ExLlamaV3 `1.7.4` y calibración por defecto para MoE sobre 229.264 tokens, combinando la mezcla por defecto de ExLlamaV3 con conversaciones de código agéntico.

La innovación técnica de esta ficha es el planificador presupuestado por experto. Asigna un par de anchos de bits (gate/up y down) a cada experto en función de su cuota de enrutamiento, la sensibilidad medida por capa y el error por experto de cada candidato, con un máximo de dos pares de anchos por capa. La distribución resultante es: 5.330 expertos a 3/3 bpw en las capas 7-38 (los más enrutados), 4.485 a 2/2 bpw, 3.359 a 1,5/1,5 bpw (los menos enrutados), 1.273 a 1,5/2 bpw, 607 a 2/3 bpw, y un pequeño resto tomado de cuantizaciones de terceros (v1 y lucataco). Los tensores de atención, expertos compartidos, LM head, embedding, router, normas y torre de visión son byte-idénticos a los de v1 y v2. Las tablas Engram son externas y deben descargarse del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline `conversational`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`); la torre de visión se mantiene en BF16.
- Razonamiento agéntico y multi-paso: el autor reporta 48/48 ejecuciones superadas en una suite de 12 tareas agénticas a través del servidor.
- Generación de código y conversaciones de código agéntico: la calibración incluye conversaciones de este tipo y la perplejidad se mide sobre ellas.
- Contexto largo: validado a 1M de tokens sin lecturas a NVMe.
- Soporte de tool calling / function calling: no se menciona explícitamente en la información disponible; el modelo base es de tipo conversacional y agéntico, por lo que es probable, pero no está confirmado.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento con etiquetas think: no se menciona en la información disponible.

## Casos de uso

- Asistente de programación agéntico en local: el modelo puede ejecutar tareas de código multi-paso con 1M de contexto y 74 tok/s de decodificación en un equipo con RTX 5090 + RTX 3090 + 128 GB DDR5, suficiente para iterar sobre repositorios grandes sin salir a la nube.
- Atención al cliente automatizada de contexto largo: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos, manteniendo todos los expertos residentes en VRAM y RAM sin lecturas a disco.
- Análisis de documentos e imágenes: el pipeline image-text-to-text con torre de visión en BF16 permite extraer información de capturas, diagramas o documentos escaneados junto a texto.
- Evaluación de cuantizaciones en investigación: el repositorio incluye `expert_map.json` y `quantization_config.json` con el ancho de bits y la fuente de cada matriz, lo que lo convierte en un caso de estudio reproducible para estudiar el impacto de la cuantización por experto en MoE.
- Despliegue en estaciones de trabajo con VRAM limitada: la combinación de 56 GB de VRAM más 110 GB de RAM permite servir un MoE de 80.500 millones de parámetros en hardware prosumer de dos GPUs (5090 + 3090) con 128 GB de DDR5.
- Prototipado de agentes con contexto masivo: la ventana de 1M tokens y la suite agéntica validada (48/48) lo hacen adecuado para pipelines de agentes que acumulan estado largo entre pasos.
- Investigación sobre decodificación especulativa y placement de expertos: el autor documenta colocación de 3.719 expertos en VRAM (más 488 prestados entre prompts) y 11.641 en un arena de RAM de 109,5 GB, útil como referencia para optimizar el reparto VRAM/RAM.

## Benchmarks y rendimiento

Datos medidos por el autor en Luma, RTX 5090 32 GB + RTX 3090 24 GB + 128 GB DDR5, a 1M de contexto, frente al modelo 1214 MXFP4 sin pérdidas (KL top-256 sobre 8 × 1024 tokens, media de dos colocaciones de expertos) y frente a v2:

| Metrica | v2 | v3 (este repo) |
|---|---:|---:|
| KL top-256 (Lucebox) | 0,0816 | 0,0768 |
| Perplejidad en conversaciones reales de código (64 × 2.048 tokens) | 9,672 | 9,549 |
| Perplejidad en conjunto agéntico (16 × 1.024 tokens) | 5,200 | 5,265 |
| Expertos en NVMe | 0 | 0 |
| Decodificación agéntica en caliente | 77,2 tok/s | 74,1 tok/s |
| Decodificación en conversaciones reales de código (tras prompts de 15K tokens) | 77,4 tok/s | 74,7 tok/s |
| Suite agéntica a través del servidor (12 tareas) | 64,5 tok/s | 62,4 tok/s, 48/48 ejecuciones superadas |

Error de salida por experto sobre sus tokens enrutados (activaciones de decodificación de código agéntico, relativo a la cuantización de 3 bits de diffbot; menor es mejor; media de 32 expertos muestreados por capa):

| Cuantizacion | 1,5-bit | 2-bit | 3-bit |
|---|---:|---:|---:|
| Este repo | 7,08 | 3,25 | 0,74 |
| lucataco 2,9bpw (ExLlamaV3 por defecto, 512K tokens) | - | 3,42 | 0,90 |
| LibertAIDAI 2,9bpw | - | 3,65 | 0,95 |
| Avifenesh 2,8bpw | - | 3,77 | 0,95 |
| v1 (misma cuenta, ponderación por afinidad) | - | 4,16 | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 56 GB de VRAM para mantener todos los expertos residentes, más un arena de 110 GB de RAM (109,5 GB en la medición del autor). El repositorio ocupa 161,2 GB en disco, más los dos shards externos de tablas Engram del modelo base.
- GPU recomendadas: el autor validó con RTX 5090 (32 GB) + RTX 3090 (24 GB) + 128 GB DDR5. No se han publicado mediciones en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí, en configuraciones de dos GPU de gama alta (32 GB + 24 GB) con 128 GB de RAM del sistema. No cabe en una sola GPU de consumo.
- Opciones de despliegue: validado en Luma, el motor del autor. No probado de extremo a extremo en ExLlamaV3 ni en TabbyAPI por el autor. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 74,1 tok/s de decodificación agéntica en caliente; 74,7 tok/s en conversaciones reales de código tras prompts de 15K tokens; 62,4 tok/s en la suite agéntica a través del servidor. La decodificación es un 3-4% más lenta que v2 porque los expertos de 3 bits son más grandes y caben menos en VRAM, lo que obliga a leer más bytes de RAM por token.
- Colocación medida: 3.719 expertos en VRAM (más 488 prestados entre prompts) y 11.641 en un arena de RAM de 109,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL top-256) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (v3, 2,25 bpw) | 80.534.106.480 | 1M | 0,0768 | MIT | Hugging Face, 0 descargas |
| v2 (mismo autor, 2,25 bpw) | 80.534.106.480 | 1M | 0,0816 | MIT | Hugging Face |
| v1 (mismo autor, 2,25 bpw) | 80.534.106.480 | 1M | no disponible | MIT | Hugging Face |
| lucataco 2,9bpw | 80.534.106.480 | no disponible | error 2-bit 3,42; 3-bit 0,90 | MIT | Hugging Face |
| diffbot 3bpw-2x-RTX-PRO-6000 | 80.534.106.480 | no disponible | referencia de 3 bits | no disponible | Hugging Face |
| Modelo base MXFP4 | 80.534.106.480 | 1M | referencia sin pérdidas | MIT | Hugging Face |

La comparativa se limita a cuantizaciones del mismo modelo base, ya que no se dispone de información sobre alternativas de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base DeepSeek-V4.1-Flash-1214.
- Riesgo de alucinación: no cuantificado; la cuantización introduce una pérdida de calidad medible (KL top-256 de 0,0768 frente al MXFP4 sin pérdidas), mayor en los expertos de 1,5 bits.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles. El contexto de 1M tokens está validado en Luma, pero no en ExLlamaV3 ni TabbyAPI.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución. Los tensores tomados de v1 y de lucataco son byte-idénticos a los originales, ambos MIT.
- Requiere descargar dos shards externos (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`) del modelo base para las tablas Engram; sin ellos el modelo no es funcional.
- Compatibilidad: codebook `mul1` con tensores de 1,5 bpw (solo `mul1`), 2 bpw, 2,5 bpw y 3 bpw, formatos que escribe ExLlamaV3 `1.7.4`. Gate y up de un mismo experto siempre comparten ancho. Validado solo en Luma; no probado de extremo a extremo en ExLlamaV3 ni TabbyAPI.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 17 de diciembre de 2026; no hay evidencia de uso en producción ni de validación independiente.
- La decodificación es un 3-4% más lenta que v2 y la perplejidad en el conjunto agéntico es ligeramente peor (5,265 frente a 5,200), aunque mejora en conversaciones reales de código y en KL.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) ni mediciones en GPU de datacenter.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Commit del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Versión anterior v2: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw-v2
- Versión anterior v1: https://huggingface.co/joaosump/DeepSeek-V4.1-Flash-1214-EXL3-2.25bpw
- Cuantización de lucataco (2,9 bpw): https://huggingface.co/lucataco/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Cuantización de diffbot (3 bpw): https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
