# MaklukGabut/GabutGPT-v3

## Resumen

GabutGPT-v3 (nombre en clave Billy) es un modelo de lenguaje de tipo GPT, decoder-only y entrenado desde cero en PyTorch por el usuario MaklukGabut, especializado exclusivamente en indonesio. Con aproximadamente 50,1 millones de parámetros, 8 capas, dimensión de embedding de 640 y una ventana de contexto de 1024 tokens, se posiciona como un modelo base pequeño orientado a la generación de texto continuado, no a instrucciones.

El modelo se entrenó sobre unos 1.000 millones de tokens procedentes de CulturaX, FineWeb-2 y Wikipedia en indonesio, con un vocabulario BPE a nivel de byte de 16.384 tokens. Su relevancia radica en ser un ejemplo reproducible de entrenamiento from-scratch en un idioma de recursos medios, con scripts de tokenización, preparación de datos y generación incluidos en el repositorio.

No es un asistente: no tiene ajuste por instrucciones ni por seguridad, y su uso está pensado para experimentación, investigación y como base para fine-tuning posterior. La licencia MIT facilita su reutilización, aunque el autor advierte de sesgos, alucinaciones y spam de apuestas presente en los datos web sin filtrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 8 capas, `n_embd=640`, 10 cabezas (`head_dim=64`), SwiGLU (`ffn_hidden=1728`), RMSNorm, QK-Norm, RoPE |
| Parametros totales | ~50,1 M (incluye embedding de tokens 16.384 × 640, atado a la cabeza de salida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only de 8 capas con dimensión de embedding de 640 y 10 cabezas de atención de 64 dimensiones cada una. Emplea SwiGLU como capa feed-forward con dimensión oculta de 1728, normalización RMSNorm con QK-Norm, codificación posicional rotatoria (RoPE) y atención mediante `scaled_dot_product_attention` de PyTorch, que selecciona automáticamente kernels Flash o memory-efficient. El vocabulario es un BPE a nivel de byte de 16.384 tokens, entrenado sobre las mismas fuentes que el corpus. El dropout es 0,0.

El entrenamiento se realizó en PyTorch con precisión bf16 en GPU Ampere o superiores y fp16 con GradScaler en otras GPU (por ejemplo, T4). Se procesaron 65.536 tokens por iteración (batch 8 × acumulación de gradiente 8 × 1024 tokens), con un plan de 15.259 iteraciones (aproximadamente una época). El checkpoint final se guardó en el paso 14.500, tras unos 950 millones de tokens. El optimizador usó un pico de learning rate de 5e-4, 400 iteraciones de warmup y decaimiento coseno hasta el 10 %. El throughput medio registrado fue de unas 22.000 tokens por segundo. No se aplicó RLHF, DPO ni ajuste por instrucciones: es un modelo base puro.

Los datos provienen de tres fuentes mezcladas round-robin con igual número de documentos por fuente: CulturaX (`id`), FineWeb-2 (`ind_Latn`) y Wikipedia (`20231101.id`). El corpus de entrenamiento contiene 1.000.414.403 tokens y el de validación 5.080.083 tokens, separados por hash de documento para evitar fugas. La limpieza incluyó normalización Unicode NFC, eliminación de líneas en blanco y descarte de documentos con menos de 200 caracteres o menos del 70 % de letras y espacios. No se aplicó deduplicación ni filtrado de spam.

## Capacidades

- Generación de texto continuado en indonesio: el modelo completa prompts y produce texto fluido dentro de su ventana de 1024 tokens.
- Modelado de lenguaje autorregresivo con decodificación por muestreo configurable (temperatura, top-k, top-p, penalización de repetición y no-repeat de 4-gramas) y caché KV.
- Tokenizador BPE a nivel de byte con 16.384 tokens, con 4,63 caracteres por token y 1,55 tokens por palabra en documentos de retención.
- Tokens especiales de chat (`<|user|>`, `<|assistant|>`, `<|system|>`) presentes en el vocabulario, aunque sin significado aprendido porque el entrenamiento fue solo con texto plano.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al indonesio; no se entrenó el tokenizador para otros idiomas.

## Casos de uso

- Experimentación académica en modelado de lenguaje en indonesio: el modelo sirve como línea base reproducible para comparar técnicas de tokenización, arquitectura o currículum de datos en un idioma de recursos medios, con scripts de entrenamiento y preparación de datos incluidos.
- Fine-tuning para tareas específicas en indonesio: al ser un modelo base pequeño y con licencia MIT, puede ajustarse para clasificación de texto, resumen o generación controlada en dominios concretos con recursos de cómputo modestos.
- Generación de texto en entornos sin GPU: con ~50 M de parámetros cabe en CPU y permite prototipos de generación de texto en indonesio en portátiles o dispositivos embebidos, usando el script `generate_billy.py`.
- Investigación sobre sesgos y contaminación de datos web: el autor documenta la presencia de spam de apuestas en línea en los datos sin filtrar, lo que convierte al modelo en un caso de estudio para medir cómo el ruido web se refleja en la generación.
- Evaluación de métricas de compresión y perplejidad: los valores de validación (loss 3,149, BPB 0,986, perplejidad ≈ 23,3) permiten usar el modelo como referencia para comparar tokenizadores y arquitecturas en indonesio.
- Educación y docencia en NLP: el repositorio incluye `Billy.py`, `train_tokenizer.py`, `prepare_data.py` y `data_sources.py`, lo que facilita explicar el ciclo completo de entrenamiento from-scratch en un curso o taller.
- Generación de texto sintético para aumento de datos en indonesio: aunque con cautela por las alucinaciones, puede usarse para producir borradores o completar fragmentos en tareas de preentrenamiento de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de validación durante el entrenamiento:

| Paso | Val loss | Val BPB |
|---|---|---|
| 0 | 9,823 | 3,074 |
| 250 | 5,784 | 1,810 |
| 1000 | 4,006 | 1,254 |
| 2000 | 3,733 | 1,168 |
| 4750 | 3,464 | 1,084 |
| 12000 | 3,173 | 0,993 |
| 13250 | 3,158 | 0,988 |
| 14500 | 3,149 | 0,986 |

El checkpoint final (paso 14.500) tiene una pérdida de validación de 3,149 (perplejidad ≈ 23,3). La pérdida seguía mejorando lentamente cuando se detuvo el entrenamiento. El autor advierte de que el registro de entrenamiento conservado está incompleto (cubre los pasos 0–4.760 y 11.520–13.320).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~50,1 M de parámetros; en bf16/fp16 ocupa aproximadamente 100 MB de pesos, y en fp32 unos 200 MB. Con caché KV para 1024 tokens el consumo adicional es mínimo (8 capas × 10 cabezas × 64 dimensiones × 2 × 1024 × 2 bytes ≈ 20 MB), por lo que la inferencia completa cabe holgadamente en menos de 500 MB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; el autor menciona explícitamente Ampere o superiores para bf16 y T4 para fp16 con GradScaler. Una RTX 4090, A100 o H100 están sobradamente dimensionadas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de VRAM, e incluso en CPU sin GPU, como indica el autor.
- Opciones de despliegue: el modelo no carga con `transformers`; requiere descargar el repositorio y ejecutar `generate_billy.py` con PyTorch, `tokenizers`, `safetensors` y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no se publican cifras de inferencia; el throughput de entrenamiento fue de unas 22.000 tokens/s en el registro del autor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor frente a otros modelos. Como referencia estructural, se puede comparar con otros modelos pequeños de la misma categoría, aunque los datos de rendimiento de GabutGPT-v3 no permiten una comparación cuantitativa directa:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GabutGPT-v3 | ~50,1 M | 1024 | indonesio | MIT | safetensors (código propio) |
| GPT-2 small | 124 M | 1024 | inglés | MIT | safetensors / PyTorch |
| SmolLM-135M | 135 M | 2048 | inglés | Apache 2.0 | safetensors (transformers) |
| Qwen2.5-0.5B | 0,5 B | 32.768 | multilingüe | Apache 2.0 | safetensors (transformers) |

La comparación de rendimiento con estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo pequeño y subentrenado: 50 M de parámetros y menos de una época de datos; el texto suele ser fluido pero fabrica hechos con frecuencia. No debe usarse para nada factual.
- Spam de apuestas en línea: los datos web en bruto contenían spam de apuestas en indonesio y no se filtró. En una muestra del paso 12.000, el prompt "Indonesia adalah" produjo texto de sitios de apuestas, y salidas similares pueden seguir apareciendo.
- Solo modelo base: sin ajuste por instrucciones, sin ajuste de seguridad y sin comportamiento de rechazo. Puede reproducir sesgos y contenido inseguro presente en texto web.
- Solo indonesio: no se entrenó para otros idiomas y el tokenizador no está optimizado para ellos.
- Contexto corto: 1024 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Sin deduplicación ni filtrado de spam en el corpus, lo que puede inflar la exposición a contenido repetido o de baja calidad.
- No compatible con `transformers`: requiere ejecutar el código incluido en el repositorio, lo que limita su integración en pipelines estándar.
- Los tokens de chat presentes en el vocabulario no tienen significado aprendido; no deben usarse como si el modelo estuviera ajustado para conversación.
- El registro de entrenamiento conservado está incompleto, lo que dificulta la reproducibilidad exacta de la curva de pérdida.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre la calidad ni la seguridad del contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaklukGabut/GabutGPT-v3
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
