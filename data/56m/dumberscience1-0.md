# 56m/DumberScience1.0

## Resumen

DumberScience1.0 es un modelo de lenguaje de 535.584 parámetros (aproximadamente 0,54 M) desarrollado por el usuario 56m, obtenido mediante preentrenamiento continuado sobre el modelo base Dumber-535k. Se trata de un modelo experimental de la categoría sub-1M, orientado a mejorar la comprensión lectora científica de contexto corto (512 tokens) en inglés. El problema que aborda es acotado: en modelos de menos de un millón de parámetros, la ganancia en tareas de ciencia solo puede venir de la lectura contextual, no del conocimiento cerrado memorizado.

La propuesta resulta relevante para la comunidad de investigación en modelos diminutos porque documenta un experimento de ablación controlado (sciq con y sin pasaje de apoyo) que separa mejora real de contaminación de benchmark, además de verificar que no hay olvido catastrófico en nueve tareas estándar. La arquitectura es LlamaForCausalLM con 5 capas, tamaño oculto 96, 4 cabezas de atención y vocabulario de 768 tokens. El entrenamiento consumió 299.999.744 tokens de un corpus mixto de matemáticas, web educativa y Wikipedia (el primer 0,5% reservado a validación).

La licencia Apache 2.0 y el formato safetensors lo hacen redistribuible sin fricción, aunque su utilidad práctica queda limitada a experimentación e investigación por su tamaño y su vocabulario reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal) |
| Parametros totales | 535.584 (aprox. 0,54 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (repo sin pesos cuantizados; archivo safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,0 GB) |
| Tamano oculto | 96 |
| Capas / cabezas | 5 / 4 |
| Tamano de vocabulario | 768 |
| Modelo base | 56m/dumber-535k |
| Corpus de entrenamiento | 299.999.744 tokens |
| Mejor val_loss / val_ppl | 2,2045 / 9,07 (step 250) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal estándar de tipo Llama, con 5 capas, dimensión oculta 96, 4 cabezas de atención y un vocabulario extremadamente reducido de 768 tokens. No es MoE ni incorpora innovaciones como decodificación especulativa o atención lineal; su interés está en la metodología de preentrenamiento continuado sobre todos los parámetros en bf16/fp16 con pesos maestros en fp32, partiendo de 56m/dumber-535k.

El corpus de entrenamiento suma 299.999.744 tokens empaquetados con delimitador EOS en binario int16 y seq_len=512. La mezcla combina finemath (finemath-4plus, 35,5M tokens), infiwebmath (24,0M), finepdfs-edu (154,2M), fineweb-edu (50,0M), cosmopedia-v2 de smollm-corpus (8,3M) y Wikipedia en inglés (27,9M), con pesos objetivo entre el 7% y el 23% por fuente. La optimización usó AdamW (betas 0,9/0,95, weight_decay 0,01, sin decaimiento en sesgos y normalización), lr pico 2e-4 con decaimiento coseno a 0,1×LR, warmup lineal del 3%, clipping de gradiente 1,0, batch efectivo de 65.536 tokens por paso y una sola época por fuente. El checkpoint final se seleccionó por menor val_loss (2,2045, ppL 9,07 en el paso 250; 2,2107 en el paso 8498). No se menciona RLHF, DPO ni ninguna etapa de alineación por preferencias.

## Capacidades

- Generación de texto autocausal en inglés, con ventana de 512 tokens.
- Comprensión lectora de pasajes científicos cortos (1 a 3 frases de apoyo) con mejora sustancial frente al modelo base.
- Clasificación de opciones múltiples en tareas de ciencia y sentido común (SciQ, PIQA, HellaSwag, ARC, OpenBookQA, BoolQ, RACE).
- Razonamiento matemático básico y lectura de contenido educativo procedente de FineMath y FineWeb-EDU.
- No dispone de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso explícito.
- Capacidad multilingüe limitada al inglés (etiqueta de idioma: en).
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Investigación sobre modelos sub-1M: permite replicar un protocolo de preentrenamiento continuado y evaluar el efecto de la mezcla educativa en un presupuesto de cómputo reducido.
- Experimentos sobre lectura contextual: el caso de SciQ con pasaje de apoyo (56,00% acc_norm) frente a SciQ sin apoyo (25,20%, nivel de azar) lo convierte en una base limpia para estudiar cómo otorgar capacidad de lectura a modelos minúsculos.
- Ablación de contaminación de benchmark: el diseño con sciq_no_support hace posible controlar si una mejora proviene de memorización o de lectura con contexto, algo útil como plantilla metodológica en otros modelos.
- Clasificación de opciones múltiples sobre textos educativos de longitud corta: integrable en pipelines de evaluación con lm-evaluation-harness sin requerir GPU dedicada.
- Docencia y divulgación técnica: es un ejemplo didáctico de arquitectura Llama mínima (5 capas, 96 de dimensión, vocabulario 768) que cabe en una tarjeta gráfica integrada y en CPU.
- Prototipado de evaluaciones de olvido catastrófico: sus nueve tareas y dieciséis métricas sirven de referencia para medir estabilidad al continuar el preentrenamiento de modelos diminutos.
- Servir como modelo base para pruebas de tokenización reducida: un vocabulario de 768 tokens permite estudiar el efecto del tamaño de vocabulario en tareas de lectura.

## Benchmarks y rendimiento

Evaluaciones ejecutadas con lm-evaluation-harness en modo 0-shot, dtype=auto y CUDA, bajo condiciones idénticas para el modelo base y para DumberScience1.0 (checkpoint best).

| Tarea | Métrica | Base (56m/dumber-535k) | DumberScience1.0 | Diferencia |
|---|---|---:|---:|---:|
| sciq (con apoyo) | acc | 45,00% | 58,50% | +13,50 pt |
| sciq (con apoyo) | acc_norm | 42,90% | 56,00% | +13,10 pt |
| sciq_no_support | acc | 23,30% | 25,10% | +1,80 pt |
| sciq_no_support | acc_norm | 25,50% | 25,20% | -0,30 pt |
| arc_easy | acc | 28,41% | 28,41% | +0,00 pt |
| arc_easy | acc_norm | 29,00% | 28,87% | -0,13 pt |
| arc_challenge | acc | 17,66% | 17,92% | +0,26 pt |
| arc_challenge | acc_norm | 22,10% | 21,76% | -0,34 pt |
| piqa | acc | 52,61% | 53,86% | +1,25 pt |
| piqa | acc_norm | 51,52% | 53,10% | +1,58 pt |
| hellaswag | acc | 26,65% | 27,38% | +0,73 pt |
| hellaswag | acc_norm | 27,05% | 27,59% | +0,55 pt |
| openbookqa | acc | 12,00% | 13,00% | +1,00 pt |
| openbookqa | acc_norm | 24,40% | 25,80% | +1,40 pt |
| boolq | acc | 37,83% | 37,89% | +0,06 pt |
| race | acc | 20,96% | 21,24% | +0,29 pt |

Resumen de la ablación: SciQ con apoyo pasó de 42,90% a 56,00% acc_norm (+13,10 pt), mientras que SciQ sin apoyo permaneció en el nivel de azar (25,50% a 25,20%, -0,30 pt). En el cómputo total de las nueve tareas, doce métricas mejoraron, una quedó igual y tres se movieron dentro de ±0,35 pt, lo que el autor interpreta como ausencia de olvido catastrófico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (el modelo tiene 535.584 parámetros); con int8 o int4 queda muy por debajo de los 100 MB. No se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU CUDA, desde una GTX 1050 o una tarjeta integrada reciente; también en CPU (el modelo ocupa menos de medio megabyte de pesos).
- Cabe en GPU de consumo sin ninguna duda: sí, en cualquier tarjeta de consumo con soporte CUDA o incluso en CPU con PyTorch.
- Opciones de despliegue: transformers, lm-evaluation-harness, text-generation-inference (tag de la model card) y endpoints compatibles. No se indica soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea destacada | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| 56m/DumberScience1.0 | 0,54 M | 512 | SciQ acc_norm 56,00% | Apache 2.0 | Hugging Face, repo de 0,0 GB |
| 56m/dumber-535k (base) | 0,54 M | 512 | SciQ acc_norm 42,90% | Apache 2.0 | Hugging Face |
| Otros modelos sub-4M (referenciados por el autor) | 2 M – 3,8 M | no disponible | no disponible | no disponible | no disponible |
| Modelos de referencia mayores (mencionados sin especificar) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card indica que DumberScience1.0 compite estrechamente con modelos sub-4M de 2 M a 3,8 M parámetros y se acerca a modelos de referencia mayores en SciQ condicionado a apoyo, pero no se aportan nombres ni cifras concretas de esos competidores en la información disponible.

## Limitaciones y advertencias

- Capacidad muy limitada: con 535.584 parámetros, no memoriza hechos científicos de forma cerrada; OpenBookQA y SciQ sin apoyo permanecen cerca del azar.
- Riesgo alto de alucinación fuera de la ventana de contexto; no debe usarse para respuestas factuales sin pasaje de apoyo.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos largos, conversaciones multi-turno o resúmenes extensos.
- Vocabulario de 768 tokens: cobertura léxica muy reducida, lo que penaliza texto natural y rarezas ortográficas.
- Idioma exclusivamente inglés; no hay evaluación en español ni en otros idiomas.
- Sin tool calling, sin modo agente y sin sistema de seguridad o alineación por preferencias (no consta RLHF/DPO).
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución; el autor indica que conserva la licencia del modelo base. Verificar el archivo LICENSE antes de desplegar.
- Repositorio recién creado (2026-12-24), con 0 descargas y 0 likes: no hay evidencia de comunidad ni de soporte.
- No se han publicado pesos cuantizados (GGUF, int8, int4) ni referencias de latencia y throughput.
- El uso en producción con fines de cara al usuario no está recomendado; su valor es metodológico y de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/56m/DumberScience1.0
- Modelo base: https://huggingface.co/56m/dumber-535k
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset FinePDFs-EDU: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset FineWeb-EDU: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Wikipedia (en): https://huggingface.co/datasets/wikimedia/wikipedia
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada
