# hledwards33/Pant-3.7B-FOCUS

## Resumen

Pant-3.7B-FOCUS es un modelo de lenguaje abierto de 3,65B parámetros especializado en galés (cymraeg), desarrollado por hledwards33 a partir de Qwen/Qwen3.5-4B. Se construye mediante sustitución directa del vocabulario: se entrena un tokenizador BPE a nivel de byte en galés con 32K tokens y se reemplaza el vocabulario multilingüe de 248K de Qwen, lo que reduce el modelo de 4,21B a 3,65B parámetros y disminuye la fertilidad de tokens en galés un 41,44% (de 2,365 a 1,385 tokens/palabra).

El objetivo es un modelo nativo en galés, más que un modelo multilingüe adaptado, con el que se busca mejorar el razonamiento, la generación y la traducción en. La relevancia actual radica en que se ejecuta con un presupuesto de cómputo muy bajo (unos 77 GBP en GPUs NVIDIA H200, H100, L40S y L4 vía Modal) y consigue mejoras sustanciales sobre el modelo base y sobre su predecesor Pant-4B en CymraegBench.

Ofrece pesos en safetensors y GGUF, licencia Apache 2.0 y soporte de conversación y traducción, pensado para desarrolladores que necesitan un modelo eficiente de contexto corto para tareas en galés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3.5 (32 capas de decoder; se excluyen los pesos de visión) |
| Parametros totales | 3.653.938.176 (3,65B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se distribuye safetensors y GGUF) |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.5-4B, un transformer decoder-only de 32 capas de las que aquí se conservan las capacidades de texto, descartando los pesos de visión. Primeramente se entrenó un tokenizador byte-level BPE galés de 32K tokens sobre 150M palabras en galés, preservando el normalizador, pre-tokenizador, alfabeto de bytes, chat template y tokens de control de Qwen. Sustituir las 248K filas de embeddings enlazados por 32K eliminó unos 552M parámetros (4,21B → 3,65B) y redujo la fertilidad en galés del 2,365 al 1,385 tokens/palabra.

La inicialización de los embeddings se hizo con el método FOCUS (combinación exacta de 12.209 tokens compartidos o de control, combinaciones ponderadas por sparsemax de anclas compartidas para 20.547 tokens nuevos de galés y descomposición en bytes para los 12 tokens restantes). Después se congelaron las 32 capas y se entrenaron solo los 32K embeddings sobre 139,3M tokens de galés. En una única pasada se descongelaron los 3,65B parámetros y se hizo preentrenamiento continuado sobre 1,18B tokens de texto curado en galés, intercalado con un 5% de conversaciones instructivas para conservar el seguimiento de instrucciones. Se aplicó después SFT con regularización KL mediante rsLoRA (kl_coef=0,05) y DPO regularizado con KL, 2 épocas, r=32, lr=3e-5, beta=0,20 y nll_coef=0,10, dirigido únicamente a proyecciones de atención (q/k/v/o). Todos los conjuntos de entrenamiento se cribaron contra los 33.657 ítems públicos de CymraegBench (coincidencia exacta por SHA-256 normalizado y 13-gramas deslizantes) sin encontrar solapamientos.

## Capacidades

- Generación de texto y conversación en galés e inglés (formato conversacional con chat template de Qwen).
- Razonamiento y tareas prácticas en galés evaluadas en CymraegBench (Rhesymu y Cymraeg Ymarferol).
- Traducción inglés-galés con un BLEU de 63,35 en la evaluación declarada.
- Modo thinking soportado por la plantilla subyacente; la evaluación se ejecutó con enable_thinking=False.
- Seguimiento de instrucciones preservado mediante conversaciones intercaladas durante el CPT y el SFT.
- Sin capacidades de visión (los pesos visuales se eliminan en la construcción).
- No se documenta de forma explícita tool calling, function calling ni uso de agentes en la información disponible.

## Casos de uso

- Traducción inglés-galés en producción: el modelo reduce la fertilidad de tokens un 41,44%, por lo que puede procesar textos largos con más eficiencia que el modelo base y traducir documentos técnicos o administrativos de forma consistente.
- Atención al cliente en galés: gestiona conversaciones multi-turno con el chat template de Qwen y responde con mayor precisión que un modelo multilingüe genérico en contextos locales.
- Procesamiento de documentos legales bilingües: su licencia Apache 2.0 permite integrarlo en pipelines de extracción y traducción de textos con terminología galesa específica.
- Generación de contenido editorial en galés: redacción de artículos, entradas de blog y textos divulgativos con una cobertura nativa del vocabulario galés.
- Clasificación y análisis de sentimiento en galés: el fine-tuning de uno de los conjuntos de entrenamiento (google/civil_comments) refuerza la moderación y el análisis de comentarios.
- Investigación sobre cambio de código (code-switching): el modelo se diseñó como objeto de estudio de cómo emergen los tokens de respuesta en inglés y galés a través de capas, útil para investigación lingüística y de interpretabilidad.
- Despliegue en dispositivos o servicios con presupuesto bajo: al entrenarse con 77 GBP de cómputo y ofrecer GGUF, es viable para entornos de inferencia limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor en CymraegBench v0.1 (2.053 casos emparejados en 26 suites, max_cases=100, seed=1, temperatura=0, enable_thinking=False). Todos los valores son no verificados.

| Modelo | Params | Overall | Razonamiento (Rhesymu) | Cymraeg Ymarferol | BLEU traducción | Rechazos | Inválidos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pant-3.7B-FOCUS | 3,65B | 66,27 | 63,87 | 68,67 | 63,35 | 0,00% | 0,00% (0) |
| Pant-4B | 4,21B | 57,84 | 54,01 | 61,67 | 46,93 | 0,00% | 0,05% (1) |
| Qwen/Qwen3.5-4B | 4,21B | 52,52 | 49,14 | 55,89 | 29,81 | 0,00% | 0,10% (2) |

La mejora frente al baseline Qwen3.5-4B es de +13,75 puntos porcentuales y de +8,43 puntos frente a Pant-4B.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,3 GB en FP16 (3,65B × 2 bytes) y alrededor de 2,2-2,5 GB en cuantización de 4 bits (GGUF Q4), aunque los formatos de cuantización concretos no están documentados.
- GPU recomendadas: NVIDIA H200, H100, L40S y L4 se usaron durante el entrenamiento y la evaluación; cualquier GPU con 8 GB o más de VRAM debería mueverse con cuantización.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB (RTX 3060, 4060, 4070) usando GGUF Q4; en FP16 requiere al menos 16 GB (RTX 4080, 4090 o A10).
- Opciones de despliegue: llama.cpp y Ollama mediante los ficheros GGUF; vLLM y TGI si se usan los safetensors con la arquitectura Qwen compatible; el repo declara soporte para litert-lm y endpoints compatibles en Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | CymraegBench | Disponibilidad |
|---|---:|---|---|---|---|
| Pant-3.7B-FOCUS | 3,65B | No disponible | Apache 2.0 | 66,27 | Hugging Face (safetensors, GGUF) |
| Pant-4B | 4,21B | No disponible | Apache 2.0 (según proyecto Pant) | 57,84 | Hugging Face |
| Qwen/Qwen3.5-4B | 4,21B | No disponible | Apache 2.0 (base) | 52,52 | Hugging Face |

No se dispone de datos de otros modelos comparables especializados en galés en la información proporcionada.

## Limitaciones y advertencias

- Evaluación no verificada: todos los resultados de CymraegBench son declarados por el autor con verified=false.
- Sesgos: los datos proceden en parte de FineWeb-2, HPLT, Wikipedia y transcripciones; pueden heredar sesgos presentes en esas fuentes.
- Riesgo de alucinación: como cualquier transformer de este tamaño, no hay datos sobre tasas de alucinación, pero conviene controlar en producción.
- Idiomas: solo se documentan galés e inglés; el rendimiento fuera de esos idiomas es desconocido.
- Contexto: la longitud de contexto no está publicada, por lo que no se debe asumir una ventana grande sin comprobarla.
- Las cuantizaciones GGUF distribuidas no tienen detalle de esquema ni de impacto en calidad.
- No hay evidencia publicada de soporte de tool calling o agentes; no asumir su disponibilidad.
- Licencia Apache 2.0 permite uso comercial, pero incluye responsabilidad sobre el uso y la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hledwards33/Pant-3.7B-FOCUS
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Predecesor Pant-4B: https://huggingface.co/hledwards33/Pant-4B
- Artículo sobre code-switching: https://hledwards33.github.io/attention-is-all-ewe-need/articles/ai-code-switching/
- Comparativa Pant-3.7B-FOCUS vs Pant-4B: https://hledwards33.github.io/attention-is-all-ewe-need/articles/can-ai-think-in-welsh/
- Benchmark: BangorAI/cymraeg-bench (referenciado en la model card)
- Datasets referenciados: HuggingFaceFW/fineweb-2, HPLT/HPLT3.0, wikimedia/wikipedia, techiaith/banc-trawsgrifiadau-bangor, techiaith/llyw-cymru-cy-ogl, techiaith/cofnodycynulliad_en-cy, techiaith/llyw-cymru-en-cy-ogl, techiaith/legislation-gov-uk_en-cy, techiaith/bydtermcymru-tm-en-cy, techiaith/cardiff-university-tm-en-cy, techiaith/macsen_intent_parsing, britllm/TransWebEdu, google/civil_comments
