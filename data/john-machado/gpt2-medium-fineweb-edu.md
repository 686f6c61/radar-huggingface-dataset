# John-Machado/gpt2-medium-fineweb-edu

## Resumen

GPT-2 medium fineweb-edu es una reproducción desde cero del GPT-2 medium de OpenAI, entrenada por John Machado (desarrollador independiente) sobre el subconjunto `sample-10BT` del dataset FineWeb-Edu de Hugging Face. El modelo parte de pesos aleatorios y se entrena con 9.850 millones de tokens, sin inicialización desde los pesos originales de OpenAI. Su interés no reside en superar el estado del arte, sino en servir como referencia reproducible y didáctica: todo el pipeline (modelo, bucle de entrenamiento y scripts de evaluación) está escrito a mano en PyTorch y publicado con nombres legibles para cada peso y cada paso.

La arquitectura es la del GPT-2 medium clásico: transformer decoder-only de 24 capas, dimensión de modelo 1024, 16 cabezas de atención, contexto de 1024 tokens y embeddings atados, con 354.823.168 parámetros. Es un modelo base (no instruction-tuned) orientado a continuación de texto en inglés con estilo de página educativa, lo que refleja la composición de FineWeb-Edu.

Su relevancia actual es fundamentalmente metodológica: documenta el coste real de entrenar un modelo de 355M (17,8 horas en una H100 SXM a ~156.000 tokens/s), publica las curvas de pérdida y compara con los GPT-2 originales de 2019 en HellaSwag y en pérdida de validación sobre FineWeb-Edu. Es un recurso útil para quienes estudian recetas de entrenamiento a pequeña escala, no una alternativa a modelos generativos modernos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 medium), 24 capas, d_model 1024, 16 cabezas, embeddings atados |
| Parametros totales | 354.823.168 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas externas, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien cargable desde el repo GitHub con `load_gpt2`) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura GPT-2 medium de OpenAI: transformer decoder-only con 24 bloques, 16 cabezas de atención, dimensión 1024, contexto de 1024 tokens y atado de embeddings de entrada y salida. No incorpora innovaciones arquitectónicas: es una implementación limpia y legible del diseño original en PyTorch, sin atención lineal, sin decodificación especulativa y sin mecanismos híbridos.

El entrenamiento se realizó sobre FineWeb-Edu `sample-10BT` (revisión `87f09149ef4734204d70ed1d046ddc9ca3f2b8f9`) con tokenizador GPT-2, leyendo 9.854.302.149 tokens una sola vez y en orden. Se ejecutaron 18.795 pasos de 524.288 tokens (micro-batch 8 × acumulación 64 × 1024), con AdamW (betas 0.9/0.95), weight decay 0.1 sobre pesos 2-D, recorte de norma de gradiente a 1.0 y dropout 0.0. El learning rate siguió un warmup lineal de 715 pasos hasta 3e-4 y decaimiento coseno hasta 3e-5, siguiendo los hiperparámetros del modelo de 350M de GPT-3. Se usó bf16 con autocast, TF32, atención fusionada vía SDPA de PyTorch y `torch.compile`, sobre una única NVIDIA H100 80GB SXM en RunPod durante 17,8 horas a ~156.000 tokens/s. La pérdida final fue 2.8788 sobre el conjunto de validación completo de FineWeb-Edu (2.8610 en la comprobación intraentrenamiento sobre los primeros 163.840 tokens).

## Capacidades

- Generación de texto en inglés con continuación coherente y estilo de página educativa (texto tipo libro de texto).
- Razonamiento de sentido común limitado, evaluado en HellaSwag (34,15% de precisión).
- Capacidad básica de completar y reformular texto expositivo; no responde preguntas de forma fiable al no estar alineado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Multilingüe: únicamente inglés; el tokenizador GPT-2 degrada el rendimiento en otros idiomas.
- Sin modo thinking, sin visión, sin audio y sin capacidades multimodales.
- Carga directa con `transformers` (AutoModelForCausalLM) y con la implementación propia del repositorio GitHub (`gpt2.from_hf.load_gpt2`).

## Casos de uso

- Docencia y reproducción de recetas de entrenamiento: sirve como referencia completa para estudiar cómo se entrena un GPT-2 medium desde cero, con bucle, hiperparámetros y scripts de evaluación publicados y comentados.
- Experimentos de investigación a pequeña escala: permite comparar variantes de datos, tokenizadores o hiperparámetros sobre una base de 355M con pérdida de validación reproducible sobre FineWeb-Edu.
- Generación de texto sintético de estilo educativo: útil para aumentar corpus de texto expositivo en inglés en tareas de clasificación o recuperación, siempre con revisión humana por el riesgo de invención.
- Pruebas de infraestructura de inferencia: su tamaño permite validar pipelines de vLLM, TGI, llama.cpp u Ollama en hardware modesto antes de escalar a modelos mayores.
- Baseline en evaluaciones de sentido común: proporciona una referencia actualizada en HellaSwag (34,15%) frente a los GPT-2 originales, útil para calibrar mejoras en modelos pequeños.
- Fine-tuning supervisado para tareas concretas de continuación de texto (por ejemplo, completar descripciones técnicas o resúmenes educativos) partiendo de pesos con licencia MIT y sin restricciones de uso comercial.
- Estudio de sesgos y errores factuales en modelos entrenados sobre web filtrada: sus fallos documentados (por ejemplo, capitales incorrectas como Adelaida por Australia o Estambul por Turquía) sirven como caso de análisis.

## Benchmarks y rendimiento

| Benchmark | GPT-2 small (124M, este autor) | GPT-2 medium (355M, este modelo) | GPT-2 small OpenAI (2019) | GPT-2 medium OpenAI (2019) |
|---|---|---|---|---|
| HellaSwag accuracy (10.042 preguntas, acc_norm) | 30,40% | **34,15%** | 29,55% | 37,64% |
| Pérdida de validación FineWeb-Edu (99.631.104 tokens) | 3,0548 | **2,8788** | no evaluado | 3,0239 |
| Perplejidad FineWeb-Edu | 21,2 | **17,8** | no evaluado | 20,6 |

Notas: el margen de error de HellaSwag es de aproximadamente ±0,9 a ±1 punto. La comparación de pérdida favorece a los modelos del autor porque entrenaron sobre FineWeb-Edu mientras que los de OpenAI lo hicieron sobre WebText; HellaSwag es la comparación más equitativa. El azar en HellaSwag es 25%.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,7-0,8 GB solo para pesos; con caché KV para 1024 tokens y overhead de runtime, alrededor de 1,5-2 GB.
- En cuantización de 8 bits: ~0,4 GB de pesos; en 4 bits: ~0,2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna sirve; cabe holgadamente en RTX 3060 12 GB, RTX 4060, RTX 4090, así como en A100, H100 o L4. También es viable en CPU para inferencia por lotes pequeños.
- Despliegue: `transformers` (referencia del autor), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp u Ollama mediante conversión a GGUF no publicada por el autor.
- Latencia y throughput: el autor reporta ~156.000 tokens/s durante el entrenamiento en una H100; no se publican cifras de inferencia. En una RTX 4090 se puede esperar generación interactiva en tiempo real para lotes pequeños, aunque no hay medición oficial.
- Entrenamiento reproducible: una única H100 80GB SXM durante 17,8 horas; el autor indica que los ajustes están en `src/run/settings_gpt2_medium.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| John-Machado/gpt2-medium-fineweb-edu | 354,8M | 1024 | 34,15% | MIT | Hugging Face |
| openai-community/gpt2-medium | 355M | 1024 | 37,64% | MIT | Hugging Face |
| John-Machado/gpt2-small-fineweb-edu | 124M | 1024 | 30,40% | MIT | Hugging Face |
| openai-community/gpt2 | 124M | 1024 | 29,55% | MIT | Hugging Face |

La comparación con GPT-2 medium original es la más directa: misma arquitectura y mismo número de parámetros, con una diferencia de 3,5 puntos en HellaSwag a favor de OpenAI, atribuible a diferencias en datos (WebText frente a FineWeb-Edu) y a la receta de entrenamiento. Frente a modelos pequeños modernos (por ejemplo, la familia Qwen2.5-0.5B o SmolLM2-360M) no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Es un modelo base: continúa texto, no responde preguntas de forma fiable ni sigue instrucciones.
- No es una fuente de hechos: inventa detalles con seguridad; el propio autor documenta errores como nombrar Adelaida como capital de Australia o Estambul como capital de Turquía.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés y con estilo de página educativa; el rendimiento fuera de ese registro será deficiente.
- Entrenado sobre texto web, por lo que puede reflejar sesgos y errores del corpus original.
- Sin alineación (RLHF/DPO) ni filtros de seguridad; no debe desplegarse en producción orientada a usuarios sin capas adicionales de moderación.
- Licencia MIT para los pesos y el código, pero el uso del dataset FineWeb-Edu está sujeto a ODC-By 1.0 y a los términos de Common Crawl; conviene revisarlos antes de un uso comercial a gran escala.
- No se han publicado resultados de benchmarks más allá de HellaSwag y la pérdida de validación; no hay datos de MMLU, GSM8K, HumanEval ni evaluaciones multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/John-Machado/gpt2-medium-fineweb-edu
- Modelo hermano (GPT-2 small): https://huggingface.co/John-Machado/gpt2-small-fineweb-edu
- Repositorio de código: https://github.com/JohnMachado11/GPT-2
- Blog del autor sobre el entrenamiento: https://johnmachado.dev/blog/how-i-trained-gpt2-medium/
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de HellaSwag: https://arxiv.org/abs/1905.07830
- Script de evaluación HellaSwag de referencia (build-nanogpt): https://github.com/karpathy/build-nanogpt/blob/master/hellaswag.py
