# Centauri-Bloom/Bloom-Text-0.1

## Resumen

Bloom-Text-0.1 es un checkpoint experimental de un modelo de lenguaje causal entrenado desde cero por el proyecto independiente Centauri-Bloom, una iniciativa comunitaria no afiliada a BigScience BLOOM. Se trata de un transformer decoder-only de tipo pre-norm con 13,99 millones de parámetros y embeddings de entrada/salida atados, pensado como prueba de concepto de un pipeline de entrenamiento reproducible en hardware modesto. El checkpoint publicado corresponde a 3.000 pasos de entrenamiento desde inicialización aleatoria sobre una GPU T4 gratuita de Google Colab, con un presupuesto total de 49,15 millones de tokens.

El modelo se entrenó sobre una mezcla de dos fuentes: ocho obras de dominio público de Project Gutenberg y 50.000 historias del dataset TinyStories. Su tokenizador es un BPE ByteLevel de 8.192 tokens entrenado exclusivamente sobre el split de entrenamiento. La ventana de contexto es de 512 tokens y el modelo solo declara soporte para inglés.

Es relevante como referencia educativa y de investigación: documenta de forma transparente la configuración, el presupuesto de cómputo, la evolución de la pérdida y los hashes de los artefactos, lo que permite reproducir el experimento. No debe confundirse con los modelos BLOOM de BigScience ni considerarse un modelo listo para producción: el propio autor lo etiqueta como pre-release experimental y no conforme con la definición OSAID 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only pre-norm (`bloom.model.Bloom`) |
| Parámetros totales | 13.989.888 (~13,99 M), según model card; el recuento de safetensors indica 17.135.616 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (el repo incluye safetensors y tag gguf, sin detallar variantes) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0, sujeta a los términos de los datasets upstream (CDLA-Sharing-1.0 para TinyStories; dominio público en EE. UU. para las obras de Gutenberg) |
| Formato de pesos | safetensors (`model.safetensors`, 68.550.160 bytes, SHA-256 `279c4fce...`); tag gguf en el repo |

Otras especificaciones: `vocab_size=8192`, `width=384`, `heads=6`, `layers=6`. Tokenizador BPE ByteLevel de 8.192 tokens. Config SHA-256 `543260f5...`. Tamaño del repo: 1,0 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only con normalización previa (pre-norm), 6 capas, dimensión de modelo 384 y 6 cabezas de atención, con embeddings de entrada y salida atados. El vocabulario es de 8.192 tokens mediante un tokenizador BPE ByteLevel entrenado estrictamente sobre el split de entrenamiento, lo que evita filtración desde validación o test.

El entrenamiento se realizó desde inicialización aleatoria durante 3.000 pasos con `batch_size=16`, `grad_accum=2`, contexto de 512, optimizador AdamW con `lr=3e-4`, scheduler coseno y 150 pasos de warmup, en precisión mixta fp16 sobre una T4 de Colab. En total se procesaron 49.152.000 tokens en 551,03 segundos (~9,2 minutos). La pérdida final de entrenamiento fue 2,3414 y la de validación (en nats/token, sobre el split de dominio público más 500 historias de validación de TinyStories) evolucionó de ~9,08 en la inicialización a 4,52 en el paso 500, 4,00 en el paso 1.000 y 3,5416 en el paso 3.000. La mezcla de datos combina seis libros de dominio público de Gutenberg (1.188.671 bytes UTF-8 en el split de entrenamiento) con 50.000 historias de TinyStories. No se documenta RLHF, DPO ni ninguna fase de alineación posterior al preentrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada a prosa simple y narrativa breve (cuentos infantiles, frases cortas).
- Continuación de prompts con coherencia local en contextos de hasta 512 tokens.
- Capacidad limitada de razonamiento y matemáticas: no se documenta entrenamiento específico ni evaluación en estas áreas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüe: no; solo inglés declarado.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Generación con muestreo configurable (temperatura, top-k); los ejemplos de la model card usan `temperature=0.8`, `top_k=40`, `seed=42`.

## Casos de uso

- Docencia y divulgación sobre entrenamiento de LLM: sirve para explicar paso a paso el pipeline completo (tokenizador, dataset, bucle de entrenamiento, curvas de pérdida) con un coste de cómputo de minutos en una GPU gratuita.
- Reproducción de experimentos de scaling a pequeña escala: permite variar hiperparámetros (capas, ancho, contexto, mezcla de datos) y medir el efecto sobre la pérdida de validación en un entorno controlado.
- Generación de cuentos e historias infantiles sintéticas: el modelo está entrenado mayoritariamente con TinyStories y produce continuaciones narrativas simples en inglés, útil para prototipos de generación de contenido breve.
- Pruebas de integración de pipelines de inferencia: al ser un modelo de ~14 M de parámetros y safetensors estándar, es adecuado para validar flujos con PyTorch, conversión a GGUF y despliegue en llama.cpp u Ollama antes de pasar a modelos mayores.
- Evaluación de tokenizadores BPE de vocabulario reducido: permite estudiar el impacto de un vocabulario de 8.192 tokens en la compresión y en la calidad de la generación en inglés.
- Benchmarking interno de infraestructura: por su tamaño mínimo, sirve como carga de trabajo de referencia para medir latencia y throughput de frameworks de inferencia en hardware variado.
- Estudio de sesgos y artefactos en modelos entrenados con datos de dominio público y TinyStories: útil para analizar qué patrones lingüísticos y estereotipos se aprenden con un presupuesto tan limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de entrenamiento y validación (final de entrenamiento 2,3414; validación 3,5416 en el paso 3.000) y tiempos de ejecución (551,03 s para 3.000 pasos en una T4).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (13,99 M de parámetros ≈ 28 MB de pesos; el repo completo ocupa 1,0 GB por los artefactos adicionales). En cuantización de 8 bits o 4 bits, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el checkpoint se entrenó en una NVIDIA T4. Funciona en RTX 3060, RTX 4090, A100, H100 y en CPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en iGPU y CPU.
- Opciones de despliegue: PyTorch nativo (librería declarada), llama.cpp/Ollama vía conversión a GGUF (el repo incluye tag gguf), y frameworks genéricos de Hugging Face. No se documenta soporte específico de vLLM o TGI.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo se espera latencia de milisegundos por token en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Bloom-Text-0.1 | ~14 M (13,99 M según model card) | 512 | Inglés | Apache-2.0 (sujeta a datasets) | Checkpoint experimental, 3.000 pasos, sin benchmarks |
| TinyStories-1M (Microsoft) | ~1 M | 512 (típico en la familia) | Inglés | MIT (familia TinyStories) | Entrenado específicamente para narrativa infantil; referencia habitual en experimentos de este tamaño |
| TinyStories-33M (Microsoft) | ~33 M | 512 (típico en la familia) | Inglés | MIT (familia TinyStories) | Mayor capacidad narrativa; mismo dominio de datos |
| GPT-2 small | 124 M | 1.024 | Inglés | MIT | Modelo de referencia de la era pre-2020; mucho mayor y con más contexto |

La comparación se basa en categoría y tamaño; no se dispone de benchmarks comunes publicados para Bloom-Text-0.1 que permitan una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo experimental pre-release: solo 3.000 pasos desde inicialización aleatoria; la calidad de generación es limitada y los ejemplos de la model card muestran repeticiones y coherencia frágil.
- Riesgo alto de alucinación y de texto incoherente, especialmente fuera del dominio de cuentos infantiles y prosa simple.
- Ventana de contexto muy corta (512 tokens), lo que impide tareas de contexto largo.
- Solo inglés; no hay soporte multilingüe declarado.
- Sesgos: al entrenarse con TinyStories y obras de dominio público de Gutenberg, puede reproducir estereotipos de género y roles presentes en cuentos infantiles y literatura clásica; no se documenta ninguna mitigación.
- Licencia: el código del repositorio es Apache-2.0, pero el checkpoint está sujeto a los términos de los datasets upstream (CDLA-Sharing-1.0 para TinyStories y dominio público en EE. UU. para las obras de Gutenberg). Verificar compatibilidad antes de uso comercial.
- No es una release conforme con OSAID 1.0 según el propio autor (pendiente de scripts completos de mezcla, política de estado del optimizador y revisión de mantenedores, Issue #12).
- No afiliado a BigScience BLOOM; el nombre puede inducir a confusión.
- Discrepancia entre el recuento de parámetros de la model card (13.989.888) y el de safetensors (17.135.616); conviene verificar antes de integrar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Centauri-Bloom/Bloom-Text-0.1
- Repositorio del proyecto: https://github.com/InterstellarNerd8760/centauri-bloom
- Notebook de entrenamiento: https://github.com/InterstellarNerd8760/centauri-bloom/blob/main/notebooks/colab-bloom-0.1-t4.ipynb
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset de preentrenamiento: https://huggingface.co/datasets/Centauri-Bloom/Bloom-Text-Pretraining
