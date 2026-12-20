# Hooshaai/svd-linear-attention-gpt2-squeezing-heads-distill-inject

## Resumen

`Hooshaai/svd-linear-attention-gpt2-squeezing-heads-distill-inject` es un checkpoint derivado de GPT-2 (124 M de parámetros) publicado por el usuario Hooshaai, orientado a experimentos de compresión de modelos mediante descomposición en valores singulares (SVD), atención lineal y la técnica que el autor denomina `squeezing_heads_distill_inject`. El modelo se presenta como una variante factorizada y destilada de GPT-2 evaluada sobre el conjunto de datos wikitext2.

A pesar del nombre y de las etiquetas, los datos declarados en la model card muestran que no se ha producido compresión efectiva: el modelo original tiene 124 439 808 parámetros y el comprimido 125 619 456, con una tasa de compresión de 1,0x, un ratio del 0,0 %, 0 capas factorizadas y una reducción de FLOPs del 0,0 %. Es decir, el checkpoint contiene esencialmente los mismos pesos que GPT-2, posiblemente con alguna capa adicional o reinyectada.

El interés del repositorio es, por tanto, metodológico más que práctico: documenta un pipeline de evaluación y compresión (con decenas de hiperparámetros para ASVD, ADMM, LoRA, cuantización y destilación) aplicado a GPT-2, y sirve como referencia para reproducir o comparar técnicas de compresión. No es un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), con módulo experimental de atención lineal / SVD |
| Parámetros totales | 125 619 456 (según la model card; GPT-2 base tiene 124 439 808) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (heredada de GPT-2; no se indica otra en la model card) |
| Tipos de cuantización | No disponible (la model card menciona configuraciones de cuantización ADMM/CoopQ/FAQ en el barrido, pero no se declara un formato final) |
| Idiomas soportados | No disponible (GPT-2 está entrenado principalmente en inglés) |
| Licencia | MIT |
| Formato de pesos | Safetensors / PyTorch (biblioteca `transformers`; el repo aparece con tamaño 0,0 GB, por lo que los pesos pueden no estar materializados) |

## Arquitectura y entrenamiento

La arquitectura base es GPT-2, un transformer decoder-only de 12 capas, 12 cabezas de atención, dimensión de modelo 768 y 124 M de parámetros. Sobre esta base, el autor aplica un módulo denominado `squeezing_heads_distill_inject`, que según la nomenclatura combina compresión de cabezas de atención, destilación e inyección de componentes. La model card no describe en detalle el mecanismo interno del módulo ni publica el código del mismo.

El entrenamiento/evaluación se realizó sobre wikitext2 con un pipeline configurado con `seq_len=128`, `batch_size=4`, `learning_rate=0.0002`, optimizador AdamW, precisión fp16 y 200 pasos de fine-tuning en modo `head` con LoRA (r=16, alpha=32, dropout=0,05) sobre las proyecciones `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. La configuración incluye decenas de parámetros para técnicas de compresión (ASVD, AASVD, AdaSVD, ADMM, ARMOR, ASTRO, CoopQ, CUR, DOBI, FLAP, etc.), lo que sugiere un barrido experimental más que un entrenamiento final consolidado. No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO (GPT-2 original no los usó).

## Capacidades

- Generación de texto autoregresiva en inglés, heredada de GPT-2.
- Razonamiento básico y completado de texto de corto alcance; no es un modelo de razonamiento avanzado.
- Generación de código muy limitada (GPT-2 no está específicamente entrenado para código).
- Capacidades matemáticas básicas y limitadas.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües muy limitadas (GPT-2 es principalmente inglés).
- No se declara modo de pensamiento (thinking), visión ni audio.
- El módulo de atención lineal / SVD es una capacidad de eficiencia, no una capacidad funcional nueva.

## Casos de uso

- Investigación en compresión de modelos: el checkpoint sirve como punto de partida para reproducir y comparar técnicas de SVD, atención lineal y destilación sobre GPT-2, dado que la model card documenta exhaustivamente los hiperparámetros del pipeline.
- Evaluación de pipelines de compresión: útil para validar que un framework de compresión (ASVD, ADMM, LoRA, etc.) produce checkpoints cargables en `transformers` sin romper la compatibilidad.
- Experimentos académicos de eficiencia: permite medir el impacto de la factorización SVD y la atención lineal en perplejidad y pérdida de validación sobre wikitext2.
- Prototipado de generación de texto en inglés de baja exigencia: para tareas simples de completado de texto donde no se requiere calidad de estado del arte.
- Benchmarking de infraestructura: al ser un modelo pequeño (125 M), es adecuado para probar despliegues con vLLM, llama.cpp u Ollama en hardware modesto.
- Docencia y formación: ejemplo práctico de cómo se estructura una model card con métricas de compresión y configuración de benchmark.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre wikitext2:

| Métrica | Valor |
|---|---|
| Accuracy | 94,97 % |
| F1 Score | 0,0 |
| Precision | N/A |
| Recall | N/A |
| Validation Loss | N/A |
| Verification Status | PASS |
| Fecha de evaluación | 2026-09-24 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, perplejidad en wikitext2) en la información disponible. Los valores de accuracy y F1 declarados no son comparables con benchmarks de generación de texto y su interpretación es dudosa (F1 = 0,0 con accuracy = 94,97 % sugiere una métrica de clasificación mal adaptada a una tarea de lenguaje). No se inventan números adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para los pesos (125 M × 2 bytes) más overhead de activaciones y KV cache; en la práctica, menos de 1 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,25 GB; en 4 bits: aproximadamente 0,15 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (biblioteca declarada), vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI.
- Latencia y throughput estimados: no disponibles (la model card indica "N/A tokens/sec" y "N/A MB" de VRAM pico).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SVD GPT-2) | 125,6 M | 1024 | Accuracy 94,97 % en wikitext2 (métrica no estándar); sin benchmarks estándar | MIT | Hugging Face, 8 descargas |
| GPT-2 base (openai-community/gpt2) | 124,4 M | 1024 | Perplejidad ~29 en wikitext2 (referencia conocida); benchmarks estándar publicados | MIT | Hugging Face, muy usado |
| GPT-2 medium | 355 M | 1024 | Mejor perplejidad que base | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1024 | Ligeramente inferior a GPT-2 base, ~40 % menos parámetros | MIT | Hugging Face |

Este checkpoint no aporta ventajas medibles frente a GPT-2 base: los parámetros son ligeramente superiores, la compresión es nula (0,0 %) y no hay benchmarks estándar que demuestren mejora. DistilGPT-2 ofrece una reducción real de parámetros con calidad cercana.

## Limitaciones y advertencias

- No hay compresión efectiva: la tasa es 1,0x y el ratio 0,0 %, por lo que el nombre "SVD" y "linear attention" no se traduce en ahorro de parámetros ni de FLOPs según los propios datos del autor.
- El repositorio aparece con tamaño 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o estar vacíos; conviene verificar antes de usarlo.
- La métrica de accuracy (94,97 %) sobre wikitext2 no es una métrica estándar para generación de texto y no permite comparación fiable; F1 = 0,0 y validation loss N/A indican una evaluación incompleta o mal configurada.
- Sesgos conocidos: hereda los sesgos de GPT-2 (entrenado con WebText), incluyendo sesgos de género, raza y estereotipos.
- Riesgo de alucinación: alto para un modelo de 125 M sin ajuste por instrucciones.
- Limitaciones de contexto: 1024 tokens; no soporta ventanas largas.
- Limitaciones de idioma: principalmente inglés; rendimiento pobre en castellano y otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base GPT-2 también es MIT, por lo que no hay restricción adicional conocida.
- Caveats para producción: no es un modelo apto para producción sin validación; la documentación del módulo `squeezing_heads_distill_inject` es inexistente y no hay código asociado en la información disponible.
- La configuración del benchmark incluye rutas locales de Windows (`D:\SVD_Project\...`) y decenas de hiperparámetros no documentados, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-gpt2-squeezing-heads-distill-inject
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
