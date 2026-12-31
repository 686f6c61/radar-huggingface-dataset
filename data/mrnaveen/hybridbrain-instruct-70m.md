# MrNaveen/HybridBrain-Instruct-70M

## Resumen

HybridBrain-Instruct-70M es un modelo de lenguaje causal de 74,41 millones de parámetros desarrollado por MrNaveen, entrenado desde cero en PyTorch con una arquitectura híbrida propia denominada HybridBrain-V2. Su rasgo diferencial es la búsqueda de un coste de cómputo lineal O(N) en lugar del O(N²) de la atención completa de un transformer estándar, combinando atención local de ventana deslizante de 128 tokens con una memoria asociativa de largo alcance basada en pesos rápidos hebbianos de bajo rango.

El modelo se publica en dos variantes: una base preentrenada (`MrNaveen/hybridbrain-70M`) y esta versión Instruct, afinada con supervisión (SFT) sobre 67.631 pares de instrucción y respuesta en inglés sin etiquetas desconocidas. Emplea un tokenizador SentencePiece BPE propio de 16.384 tokens y ventanas de contexto de 1.024 tokens en preentrenamiento y 512 en SFT.

Resulta relevante como experimento reproducible de arquitecturas híbridas y de memoria recurrente acotada en la escala de ~70M parámetros, con licencia Apache-2.0, paquete PyPI propio (`hybridbrain`) y artículo publicado en Zenodo. No obstante, es un modelo en inglés, de escala reducida y con resultados de benchmarks declarados por el autor y no verificados, por lo que su uso en producción debe plantearse con expectativas calibradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridBrain-V2, híbrida lineal O(N): atención local de ventana deslizante con RoPE más memoria de pesos rápidos hebbianos de bajo rango; bloques `HybridBrainForCausalLM` |
| Parametros totales | 74.849.420 (74,41M en la model card; embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en preentrenamiento; 512 tokens en SFT |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16, safetensors de aproximadamente 149 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), librería `hybridbrain` |

Detalles arquitectónicos adicionales: 12 bloques híbridos con `res_scale` de 1/sqrt(2·num_layers), dimensión oculta de 640, vocabulario de 16.384 tokens (SentencePiece BPE), atención local con 10 cabezas de dimensión 64 y ventana de 128 tokens, memoria hebbiana con rango 192, decaimiento 0,98, alpha 0,1, tamaño de chunk 128 y gating sigmoide aprendido, y MLP SwiGLU con ratio 2,8 (dimensión 1.792) más RMSNorm.

## Arquitectura y entrenamiento

La arquitectura es híbrida y no replica un transformer puro. En lugar de mantener una caché KV que crece con la longitud de la secuencia, el modelo limita el estado a un mecanismo recurrente/local: la atención causal de ventana deslizante de 128 tokens resuelve la sintaxis de corto alcance, mientras que los pesos rápidos hebbianos de bajo rango, procesados por chunks de 128 tokens con decaimiento y gating sigmoide aprendido, aportan recuperación asociativa de largo alcance. Cada bloque incorpora un MLP SwiGLU con RMSNorm.

El entrenamiento parte de inicialización aleatoria (pérdida de entropía cruzada inicial de ~9,86) y consta de tres etapas. La etapa 1 cubre 1.000 millones de tokens de un corpus educativo y narrativo mixto (FineWeb-Edu, SimpleStories, Wikipedia y PG-19), con la que la pérdida de validación baja a 3,0167 (pérdida de test de 3,0966). La etapa 2 es un cooldown de 300 millones de tokens con Cosmopedia-v2 al 50 %, FineWeb-Edu al 30 % y SimpleStories al 20 %, alcanzando una pérdida de validación de 2,6479 y de test de 2,6284 (perplejidad de 13,85). La etapa 3 consiste en SFT sobre 67.631 pares filtrados de inglés sin `<unk>`, procedentes de alpaca-cleaned, databricks-dolly-15k, no_robots y queensland-ai-meetup-sft-v2, con enmascarado de tokens de prompt, hasta una pérdida de validación de 2,2643 (perplejidad de 9,62). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal y completado de texto en inglés, con método `generate_text` en la librería `hybridbrain`.
- Conversación de instrucciones con system message y método `generate_reply`, orientada a respuestas concisas y útiles.
- Razonamiento de sentido común físico básico en formato zero-shot (medido en PIQA).
- Conocimiento científico de nivel escolar en formato zero-shot (medido en ARC-Easy).
- Control de decodificación configurable: temperatura, top-k, top-p y penalización de repetición.
- Procesamiento de secuencias con coste lineal O(N) y estado recurrente acotado, gracias a la memoria hebbiana de bajo rango.
- No se documentan capacidades de tool calling, function calling, agentes, modo de razonamiento extendido, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Prototipado de investigación en arquitecturas híbridas: el modelo permite reproducir desde cero un esquema de atención local más memoria hebbiana en un solo GPU de consumo, facilitando ablaciones sobre ventana, rango y decaimiento sin coste elevado.
- Experimentos de escalabilidad O(N): útil para comparar el coste y la perplejidad de un modelo lineal frente a transformers cuadráticos de tamaño similar en el rango de 70M de parámetros.
- Generación de texto narrativo breve en inglés: el modelo fue preentrenado con SimpleStories y PG-19, por lo que puede continuar cuentos y pasajes de forma coherente con contexto de hasta 512–1.024 tokens.
- Asistentes conversacionales muy acotados y de bajo presupuesto: con 149 MB en bfloat16, cabe en entornos CPU o en GPUs modesta, apropiado para demos internas y pruebas de integración antes de escalar a modelos mayores.
- Evaluación comparativa de pipelines de prompting: el tokenizador BPE de 16.384 tokens y los parámetros de decodificación explícitos lo convierten en un banco de pruebas económico para estudiar efectos de temperatura, top-k y penalización de repetición.
- Educación e introducción al lenguaje natural para desarrolladores: permite estudiar de forma práctica el ciclo completo de entrenamiento (corpus, etapas, SFT con enmascarado de prompt) con recursos muy reducidos y código publicado en GitHub y PyPI.
- Generación de respuestas de pregunta y respuesta sencillas en inglés: con 67.631 pares de instrucción en el ajuste, puede atender consultas factuales simples y tareas de reescritura o resumen muy corto.

## Benchmarks y rendimiento

Datos declarados por el autor (métricas no verificadas):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), split test | Test Cross-Entropy Loss | 2,6284 |
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), split test | Test Perplexity | 13,85 |
| Zero-Shot Physical Commonsense Reasoning | PIQA, split validation | Zero-Shot Accuracy | 63,5 |
| Zero-Shot Grade-School Science | ARC-Easy, split test | Zero-Shot Accuracy | 39,5 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, split validation | SFT Validation Loss | 2,2643 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, split validation | SFT Validation Perplexity | 9,62 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones frente a modelos similares. Todos los valores proceden del model-index de la model card y figuran con `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 74,41M de parámetros en bfloat16, el peso cifra aproximadamente 149 MB; en int8 rondaría unos 75 MB y en int4 unos 40 MB, aunque el modelo no publica pesos cuantizados.
- Precisión nativa y recomienda bfloat16, por lo que se requiere GPU Ampere o posterior (A100, H100, RTX 30xx, RTX 40xx) para aprovecharla plenamente.
- Cabe en GPU de consumo sin dificultad: RTX 3060, RTX 3070, RTX 4090, así como en iGPU y CPU para inferencia de demostración con pacientes tiempos de respuesta.
- Opciones de despliegue: la librería propia `hybridbrain` (instalable con `pip install hybridbrain`) y ejecución directa en PyTorch; al tratarse de una arquitectura personalizada, no hay soporte documentado en vLLM, TGI, llama.cpp ni Ollama, ni formatos GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| HybridBrain-Instruct-70M | 74,41M | 512 (SFT) / 1.024 (preentrenamiento) | Híbrida lineal O(N), atención local + memoria hebbiana | Apache-2.0 | Perplejidad SFT 9,62; PIQA 63,5; ARC-Easy 39,5 (autor, no verificados) |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han proporcionado datos de modelos alternativos de la misma escala o categoría en la información disponible; no se incluyen comparaciones.

## Limitaciones y advertencias

- Idioma: solo inglés; no hay soporte multilingüe declarado, incluido el castellano.
- Tamaño reducido: con 74,41M de parámetros, la capacidad de razonamiento complejo, matemáticas y conocimiento factual general es acotada; ARC-Easy con 39,5 % de acierto lo ilustra frente al azar de cuatro opciones.
- Riesgo elevado de alucinación y de respuestas incorrectas en preguntas factuales o técnicas, habitual en modelos de esta escala y corpus.
- Contexto corto: 512 tokens efectivos en la variante Instruct y 1.024 en la base, insuficientes para documentos largos o conversaciones extensas sin truncado.
- Benchmarking no verificable: todas las métricas declaradas por el autor tienen `verified: false`; PIQA y ARC-Easy se midieron en zero-shot sin evaluación independiente.
- Licencia Apache-2.0: permite uso comercial y modificación, pero al incorporar corpus con licencias propias (FineWeb-Edu, Cosmopedia-v2, PG-19, alpaca-cleaned, dolly-15k, no_robots) conviene revisar las condiciones de los datos subyacentes antes de un despliegue comercial.
- Ecosistema limitado: la arquitectura es personalizada, por lo que no existe soporte documentado en servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama) ni cuantizaciones publicadas, lo que complica el despliegue en producción.
- Rendimiento de inferencia: la memoria hebbiana y la atención deslizante requieren kernels propios; el rendimiento real frente a un transformer estándar de igual tamaño no está medido en la información disponible.
- Sesgos: no se han documentado análisis de sesgo ni de toxicidad; el corpus educativo y narrativo en inglés puede introducir sesgos culturales y de género no caracterizados.
- Madurez: con 266 descargas y 0 likes en el Hub y publicación en diciembre de 2026, se trata de un modelo reciente, de autor individual y con validación comunitaria escasa.

## Enlaces

- Modelo Instruct en Hugging Face: https://huggingface.co/MrNaveen/HybridBrain-Instruct-70M
- Modelo base en Hugging Face: https://huggingface.co/MrNaveen/hybridbrain-70M
- Repositorio GitHub: https://github.com/proj24ai-26/HybridBrainLM
- Paper en Zenodo (v1.0.0, CC BY 4.0): https://doi.org/10.5281/zenodo.25792139
- Paquete PyPI: `pip install hybridbrain`
- Datasets citados: HuggingFaceFW/fineweb-edu, SimpleStories/SimpleStories, HuggingFaceTB/cosmopedia-v2, yahma/alpaca-cleaned, databricks/databricks-dolly-15k, HuggingFaceH4/no_robots, mrdbourke/queensland-ai-meetup-sft-v2
