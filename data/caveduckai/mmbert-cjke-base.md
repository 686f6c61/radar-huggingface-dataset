# CaveduckAI/mmBERT-cjke-base

## Resumen

DuckBERT-base es un codificador (encoder) de 312 millones de parámetros especializado en coreano, chino, japonés e inglés, desarrollado por Warp Space Inc. (CaveduckAI) como backbone para los modelos ligeros de clasificación, moderación y etiquetado de secuencias que operan dentro de la plataforma de personajes de IA Caveduck. Parte de jhu-clsp/mmBERT-base, de arquitectura ModernBERT, y aplica una estrategia de transferencia de conocimiento: sustituye el tokenizador Gemma 2 (256K) por el tokenizador Gemma 3 (262K) y continúa el preentrenamiento en modalidad masked language modeling durante 132 mil millones de tokens.

El problema que resuelve es concreto: el tokenizador Gemma 2 inserta un espacio de prefijo delante de los tokens, lo que desalinea los límites de token con los límites de palabra en chino y japonés (idiomas sin espacios) y desperdicia contexto en coreano. El cambio de tokenizador reduce un 27,3 % los tokens necesarios para texto coreano y un 12,0 % para texto chino, manteniendo intactos japonés e inglés. El modelo supera a mmBERT-base en 12 de 14 tareas de fine-tuning en coreano, japonés y chino.

La relevancia actual radica en que ofrece un encoder multilingüe de tamaño contenido (312M), contexto de 8.192 posiciones y licencia MIT, orientado a producción en tareas de comprensión y etiquetado donde los LLM generativos resultan costosos o lentos. Es un modelo de la familia fill-mask, no un modelo generativo conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) |
| Parámetros totales | 312.511.745 (312M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 posiciones máximas |
| Tipos de cuantización | no disponible (pesos en safetensors, probablemente bf16/fp32; cuantizaciones GGUF/ONNX no documentadas) |
| Idiomas soportados | coreano (ko), chino (zh), japonés (ja), inglés (en); multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |
| Tokenizador | Gemma 3 (vocabulario de 262K) |
| Objetivo de entrenamiento | masked language modeling (MLM) |
| Tamaño del repo | 1,9 GB |

## Arquitectura y entrenamiento

DuckBERT-base es un encoder transformer de la familia ModernBERT, con 312M de parámetros y 8.192 posiciones máximas de contexto. La innovación principal no está en la arquitectura sino en el tokenizador: se reemplaza el vocabulario Gemma 2 de mmBERT-base por el de Gemma 3 (262K), lo que rompe la tabla de embeddings. Para recuperar el conocimiento del modelo original, los nuevos embeddings se inicializan a partir de tokens solapados y promedios de subtokens, y después se aplica un preentrenamiento en tres fases.

El entrenamiento se estructura en tres etapas: la etapa 1 estabiliza los embeddings (solo embeddings y cabeza MLM entrenables, 2B tokens, LR 1e-4 coseno, tasa de enmascaramiento del 30 %); la etapa 2 adapta todos los parámetros (30B tokens, LR 8e-5 coseno); y la etapa 3 incorpora dominio (100B tokens, LR 8e-5 con decaimiento en los últimos 20B, tasa de enmascaramiento que baja del 30 % al 15 % en los últimos 20B). El objetivo es MLM con longitud de secuencia 512, aproximadamente 1M tokens por paso, autocast bf16 y FlashAttention-2. El entrenamiento se ejecutó en 4 GPU NVIDIA H200 con DDP en kt cloud AI Nexus, a unos 600k tokens/s. La pérdida MLM en held-out promediada sobre los cuatro idiomas fue de 1,65 tras la etapa 2 y 1,22 tras la etapa 3.

Los datos de las etapas 1-2 (32B tokens) provienen de FineWeb2 (kor_Hang, cmn_Hani, jpn_Jpan), Wikipedia (ko/zh/ja) y FineWeb-edu para inglés. La etapa 3 (100B tokens) añade FineWeb2 y HPLT v2 para web en coreano, chino y japonés, DCLM-baseline para inglés y corpus coreanos de AI Hub (libros, relatos, literatura clásica), construidos mediante proyectos de la Agencia Nacional de la Sociedad de la Información de Corea (NIA).

## Capacidades

- Codificación de texto bidireccional para comprensión del lenguaje natural (NLU) en coreano, chino, japonés e inglés.
- Masked language modeling: relleno de tokens enmascarados (pipeline fill-mask).
- Clasificación de secuencias: clasificación de temas, inferencia textual (NLI), análisis de sentimiento y similitud semántica.
- Etiquetado de secuencias (NER y span detection), donde la alineación de límites del tokenizador Gemma 3 aporta ventaja.
- Extracción de embeddings contextuales para búsqueda semántica, clustering y recuperación.
- Base para fine-tuning en tareas downstream con cabezas específicas.
- Capacidades multilingües limitadas a los cuatro idiomas declarados (ko, zh, ja, en); no se documenta soporte para otras lenguas.
- No soporta tool calling ni function calling de forma nativa (es un encoder, no un modelo generativo).
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Moderación de contenido en plataformas de personajes de IA: clasificación de mensajes de usuario en coreano, chino y japonés con un encoder de 312M, mucho más barato y rápido que un LLM generativo para filtrar contenido inapropiado en tiempo real.
- Reconocimiento de entidades nombradas (NER) en coreano: el modelo mejora la F1 de KLUE-NER de 89,7 a 91,2 respecto a mmBERT-base, lo que lo hace adecuado para extraer nombres, lugares y organizaciones de textos coreanos en pipelines de indexación.
- Búsqueda semántica y recuperación de documentos: generar embeddings de pasajes en los cuatro idiomas para un motor de búsqueda vectorial, con contexto de 8.192 tokens que permite indexar fragmentos largos sin truncar.
- Clasificación de temas y etiquetado editorial: asignar categorías a artículos o publicaciones multilingües (por ejemplo, CLUE TNEWS en chino o KLUE-TC en coreano) en un sistema de gestión de contenidos.
- Análisis de similitud semántica para deduplicación: calcular similitud entre pares de frases en coreano (KLUE-STS, Pearson 92,5) o japonés (JSTS) para detectar contenido duplicado o casi duplicado.
- Inferencia de lenguaje natural (NLI) para verificación de afirmaciones: comprobar si una premisa implica una hipótesis en coreano (KLUE-NLI, 85,8 de accuracy) o chino (CLUE OCNLI, 74,6), útil en sistemas de fact-checking.
- Segmentación y etiquetado de secuencias en japonés: la mejora en WikiAnn ja (F1 de 68,8 a 70,2) permite usar el modelo para extraer entidades en textos japoneses dentro de flujos de procesamiento documental.

## Benchmarks y rendimiento

Los resultados provienen de un protocolo reducido propio del autor (fp32, 20k muestras de entrenamiento por tarea, 3 épocas, batch 32, mejor de dos learning rates 3e-5 y 5e-5, truncado a 512 tokens, hasta 3k muestras de evaluación, una sola semilla). El autor advierte que no son comparables con cifras de leaderboards y que diferencias inferiores a 0,5 en una tarea son ruido. Puntuaciones ×100.

| Tarea | Idioma | Métrica | mmBERT-base | DuckBERT-base | Δ |
|---|---|---|---|---|---|
| KLUE-TC | ko | macro F1 | 81,3 | 82,3 | +1,0 |
| KLUE-NLI | ko | accuracy | 84,4 | 85,8 | +1,4 |
| KLUE-STS | ko | Pearson | 91,5 | 92,5 | +1,0 |
| KLUE-NER | ko | F1 | 89,7 | 91,2 | +1,5 |
| WikiAnn ko | ko | F1 | 88,5 | 87,9 | -0,6 |
| JGLUE MARC-ja | ja | accuracy | 95,9 | 96,1 | +0,2 |
| JGLUE JNLI | ja | accuracy | 91,1 | 92,1 | +1,0 |
| JGLUE JSTS | ja | Pearson | 92,2 | 91,9 | -0,3 |
| WikiAnn ja | ja | F1 | 68,8 | 70,2 | +1,4 |
| CLUE TNEWS | zh | accuracy | 54,6 | 55,8 | +1,2 |
| CLUE OCNLI | zh | accuracy | 74,3 | 74,6 | +0,3 |
| CLUE CMNLI | zh | accuracy | 78,5 | 79,0 | +0,5 |
| CLUE AFQMC | zh | accuracy | 74,0 | 75,0 | +1,0 |
| WikiAnn zh | zh | F1 | 77,2 | 78,2 | +1,0 |
| XNLI en | en | accuracy | 84,1 | 82,9 | -1,2 |
| WikiAnn en | en | F1 | 83,1 | 81,8 | -1,3 |

Promedios por idioma: coreano (5 tareas) 87,1 → 87,9 (+0,8); japonés (4 tareas) 87,0 → 87,6 (+0,6); chino (5 tareas) 71,7 → 72,5 (+0,8); conjunto ko+ja+zh (14 tareas) 81,6 → 82,3 (+0,7); inglés (2 tareas) 83,6 → 82,3 (-1,3).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 312M de parámetros ocupan aproximadamente 1,25 GB; en bf16/fp16, unos 0,63 GB; en int8, unos 0,32 GB. A ello hay que sumar memoria para activaciones y el vocabulario de 262K del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar el modelo en fp16 para tareas de clasificación. Para fine-tuning, se recomienda una A100, H100 o H200; el autor entrenó con 4× H200.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, incluso en fp32 para inferencia.
- Opciones de despliegue: transformers (PyTorch) de forma nativa; se puede exportar a ONNX o TorchScript para inferencia optimizada. El soporte de vLLM, llama.cpp, Ollama o TGI no está documentado para este modelo, y al ser un encoder fill-mask no es el caso de uso habitual de esos motores.
- Latencia y throughput: no se han publicado cifras de latencia ni throughput de inferencia en la información disponible. El entrenamiento reportó unos 600k tokens/s en 4× H200 con DDP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| DuckBERT-base (este) | 312M | 8.192 | ko, zh, ja, en | MIT | Tokenizador Gemma 3; mejor en 12/14 tareas CJK que su base |
| mmBERT-base | 307M | 8.192 | multilingüe | MIT (según modelo base) | Tokenizador Gemma 2; peor en coreano y chino, mejor en inglés |
| XLM-RoBERTa-base | 278M | 512 | multilingüe (100 idiomas) | MIT | Referencia clásica de encoder multilingüe, contexto mucho menor |
| mBERT (bert-base-multilingual) | 178M | 512 | multilingüe (104 idiomas) | Apache 2.0 | Encoder más antiguo, sin contexto largo ni optimización CJK |

La comparación con XLM-RoBERTa-base y mBERT es a nivel de categoría (encoder multilingüe de tamaño base); no se dispone de resultados de benchmarks comunes en la información proporcionada para establecer una comparación numérica directa con esos modelos.

## Limitaciones y advertencias

- Es un encoder de masked language modeling, no un modelo generativo: no produce texto libre ni mantiene conversaciones.
- El soporte lingüístico se limita a coreano, chino, japonés e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- El cambio de tokenizador degrada el rendimiento en inglés: -1,2 en XNLI y -1,3 en WikiAnn en comparación con mmBERT-base.
- Los benchmarks proceden de un protocolo reducido con una sola semilla y no son comparables con cifras de leaderboards; diferencias por debajo de 0,5 deben tratarse como ruido.
- Riesgo de sesgos heredados de los corpus de preentrenamiento (FineWeb2, Wikipedia, HPLT v2, DCLM, AI Hub), no evaluados ni mitigados de forma explícita en la model card.
- Riesgo de alucinación: al ser un modelo de relleno de máscaras y clasificación, el riesgo se manifiesta como predicciones erróneas o etiquetas incorrectas, no como texto inventado; conviene validar en producción con datos propios.
- Aunque la licencia es MIT y permite uso comercial, el modelo base mmBERT-base y los datasets de origen pueden tener condiciones propias que conviene revisar antes de un despliegue comercial.
- El repositorio cambió de nombre (antes CaveduckAI/mmBERT-cjke-base); el identificador antiguo redirige, pero las integraciones deben actualizarse al nuevo ID.
- No hay datos publicados sobre cuantización, latencia ni throughput de inferencia, lo que dificulta estimar costes de producción sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaveduckAI/mmBERT-cjke-base
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Sitio del desarrollador (Caveduck): https://caveduck.io
- Paper de referencia citado en los tags (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset HPLT 2.0: https://huggingface.co/datasets/HPLT/HPLT2.0_cleaned
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset FineWeb-edu-score-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu-score-2
