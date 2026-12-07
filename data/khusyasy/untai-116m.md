# khusyasy/Untai-116M

## Resumen

Untai-116M es un modelo de lenguaje base bilingüe (inglés e indonesio, con presencia de Python y matemáticas) de 115,64 millones de parámetros, entrenado desde cero por el desarrollador independiente khusyasy. Emplea una arquitectura Llama de 30 capas con atención GQA (9:3) y un vocabulario ByteLevel BPE de 16.384 tokens entrenado específicamente sobre inglés, indonesio y Python. Su rasgo más distintivo es haber sido entrenado íntegramente en una única GPU NVIDIA L4 de 24 GB mediante Google Colab Pro, con un presupuesto total de 77,8 unidades de cómputo.

El modelo está diseñado de forma nativa para contexto largo: se entrenó hasta 32K tokens y se extiende a 64K mediante YaRN (factor 32x en inferencia). Incorpora innovaciones como RoPE en FP32 con theta=100000, FlexAttention compilado para enmascaramiento intra-documento y una segunda fase de entrenamiento con datos de recuperación numérica de pares clave-valor enmascarados.

Se distribuye como checkpoint base preentrenado (no ajustado por instrucciones), pensado para fine-tuning posterior, adaptación LoRA o evaluación de contexto largo. Su relevancia radica en demostrar que es posible entrenar un modelo con contexto extendido y cobertura bilingüe inglés-indonesio con recursos mínimos, aunque sus resultados en benchmarks cortos quedan por debajo de modelos similares entrenados con órdenes de magnitud más de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, 30 capas, d_model=576, ffn=1536, GQA 9:3, head_dim=64) |
| Parametros totales | 115.640.640 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K nativo, extendido a 64K mediante YaRN (32x en inferencia) |
| Tipos de cuantizacion | GGUF Q8_0 disponible (123,5 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles, indonesio (con datos de Python y matematicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Llama decoder-only de 30 capas con dimensión oculta de 576, feed-forward de 1536, atención con query grouping 9:3 (9 cabezas de query por 3 de clave/valor) y dimensión de cabeza 64. El vocabulario es un ByteLevel BPE de 16.384 tokens entrenado desde cero sobre inglés, indonesio y Python. Para el contexto largo emplea RoPE en FP32 con theta=100000, sin QK-Norm, y YaRN con factor 16x para el contexto nativo de 32K y 32x para inferencia a 64K, junto con FlexAttention compilado para enmascaramiento intra-documento.

El entrenamiento se dividió en dos fases. La fase 1 consumió 2,55B tokens con contexto de 2K y schedule WSD estable con LR 3e-3: 48% web educativo inglés y PDFs, 32% indonesio (SEA-PILE-v2, FineWeb-2, FinePDFs-Edu, Wikipedia ID), 17% Python y matemáticas y 3% de calentamiento ChatML. La fase 2 añadió 450M tokens escalando el contexto de 8K a 16K y 32K con decaimiento lineal WSD de 3e-3 a 3e-5, compuesta por 48% documentos largos naturales, 18% chat y QA, 12% recuperación numérica KV enmascarada (ignore_index=-100, Xiong et al., 2024) y 22% de replay corto. El motor de entrenamiento fue un FastLlamaBackbone en PyTorch puro con paridad HF inferior a 0,0005, LigerFusedLinearCrossEntropyLoss y optimi.AdamW con kahan_sum=True, todo sobre una única L4 de 24 GB.

## Capacidades

- Generación de texto base en inglés e indonesio, sin ajuste por instrucciones.
- Modelado de lenguaje autorregresivo para completar secuencias y continuar documentos.
- Capacidad de contexto largo nativo hasta 32K tokens y hasta 64K con YaRN.
- Recuperación numérica de pares clave-valor dentro del contexto (entrenada explícitamente en la fase 2).
- Generación de código Python básico, dado el 17% de tokens de Python y matemáticas en el preentrenamiento.
- Soporte de plantilla ChatML para calentamiento conversacional (3% en fase 1, 18% en fase 2), sin ser un modelo instruido.
- No dispone de tool calling ni function calling entrenado de forma explícita.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües limitadas a inglés e indonesio.

## Casos de uso

- Fine-tuning para clasificación o extracción de información en indonesio: al ser un checkpoint base con licencia Apache 2.0 y solo 116M de parámetros, se puede adaptar con LoRA en una GPU consumer para tareas de NLP en indonesio donde los modelos grandes resultan caros de desplegar.
- Investigación en contexto largo: sirve como banco de pruebas controlado para estudiar el comportamiento de YaRN y RoPE en modelos pequeños, comparando las curvas BPB por posición publicadas por el autor.
- Generación de código Python asistida en entornos con recursos mínimos: con 123,5 MB en GGUF Q8_0, puede ejecutarse en CPU o en dispositivos embebidos para autocompletar fragmentos simples.
- Educación e investigación académica: su tamaño permite reproducir el pipeline completo de entrenamiento (FastLlamaBackbone, Liger kernel, optimi) en una sola GPU, útil para cursos y experimentos de scaling laws.
- Prototipado de asistentes conversacionales en indonesio: partiendo del calentamiento ChatML, se puede afinar con instrucciones para construir un chatbot ligero en ese idioma.
- Evaluación de retrieval numérico en contexto: el modelo fue entrenado con sondas KV numéricas, por lo que puede usarse como referencia para medir la degradación de recuperación a distintas longitudes de contexto.
- Despliegue en edge o navegador: el tamaño reducido en Q8_0 permite integrarlo en aplicaciones locales sin dependencia de la nube, siempre que las expectativas de calidad sean moderadas.

## Benchmarks y rendimiento

Resultados cortos (`lm-eval 0.4.13`, `max_length=2048`):

| Benchmark | Métrica | Resultado |
|---|---|---|
| Held-out Val EN / ID / CODE | Bits-per-Byte (menor mejor) | 1,0417 / 1,0684 / 1,2533 |
| WikiText | Word PPL / BPB | 65,06 / 1,1265 |
| BLiMP (67 tareas) | Accuracy | 73,56% |
| PIQA | acc / acc_norm | 59,68% / 57,73% |
| ARC-Easy | acc / acc_norm | 42,13% / 39,44% |
| HellaSwag | acc / acc_norm | 27,14% / 28,12% |
| LAMBADA OpenAI | Accuracy / PPL | 20,40% / 169,38 |
| WinoGrande | Accuracy | 50,28% |
| XStoryCloze EN / ID | Accuracy | 51,75% / 50,50% |
| XCOPA-ID | Accuracy | 56,40% |
| COPAL-ID estándar / coloquial | Accuracy | 50,27% / 53,67% |
| SQuAD v2 (limit=400) | F1 / HasAns F1 / NoAns Exact | 5,33% / 6,05% / 4,69% |
| TyDiQA-GoldP EN / ID | F1 (EM) | 9,0% (1,0%) / 2,0% (0,0%) |

Comparación con baselines públicos de 100M-160M (acc_norm para ARC-E, HellaSwag y PIQA; acc para LAMBADA y WinoGrande):

| Modelo | Params / Tokens | Contexto | ARC-E | HellaSwag | LAMBADA | PIQA | WinoGrande | Media-5 |
|---|---|---|---|---|---|---|---|---|
| SmolLM2-135M | 135M / 2T | 8K | 58,54% | 43,01% | 42,89% | 68,39% | 52,49% | 53,06% |
| SmolLM-135M | 135M / 600B | 2K | 56,10% | 42,65% | 37,57% | 68,23% | 52,72% | 51,45% |
| OPT-125M | 125M / 180B | 2K | 39,90% | 31,60% | 38,56% | 62,02% | 51,78% | 44,77% |
| L20-Edu-135M | 134,5M / 13B | 8K | 49,58% | 32,40% | 26,02% | 61,48% | 50,83% | 44,06% |
| GPT-2 Small | 124M / 40GB | 1K | 39,73% | 31,38% | 30,76% | 62,08% | 50,67% | 42,92% |
| Untai-116M | 115,6M / 3,0B | 32K → 64K | 39,44% | 28,12% | 20,40% | 57,73% | 50,28% | 39,19% |
| Pythia-160M | 160M / 300B | 2K | 36,41% | 30,30% | 12,25% | 59,79% | 50,75% | 37,90% |
| Cerebras-GPT-111M | 111M / 2,2B | 2K | 35,06% | 27,20% | 19,12% | 58,11% | 49,01% | 37,70% |

Auditoría de contexto largo (BPB por posición, held-out):

| Dominio | 0-2K | 2K-8K | 8K-16K | 16K-32K | 32K-64K (YaRN) |
|---|---|---|---|---|---|
| EN | 1,0225 | 1,0926 | 1,0963 | 1,1147 | 1,0985 |
| ID | 1,1630 | 1,1784 | 1,0660 | 1,1561 | 1,2303 |
| CODE | 1,2838 | 1,1465 | 1,2226 | 1,3100 | 1,2620 |

RULER de NVIDIA (`lm-eval 0.4.13`, `limit=25` por longitud, BF16):

| Tarea | 4K | 8K | 16K | 32K | 64K (YaRN) |
|---|---|---|---|---|---|
| niah_single_2 | 68,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| niah_multikey_1 | 32,0% | 20,0% | 4,0% | 0,0% | 4,0% |
| niah_multikey_2 | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| ruler_vt | 1,6% | 0,0% | 0,0% | 12,8% | 24,0% |
| ruler_qa_hotpot | 8,0% | 4,0% | 8,0% | 4,0% | 4,0% |

BABILong (`RMT-team/babilong`, `compare_answers`, `limit=50` por longitud):

| Tarea | 0K | 4K | 8K | 16K | 32K | 64K (YaRN) |
|---|---|---|---|---|---|---|
| qa1 | 10,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| qa2 | 16,0% | 2,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| qa3 | 8,0% | 4,0% | 4,0% | 4,0% | 0,0% | 0,0% |

mLongRR (`PortNLP/mLongRR`, EN e ID, 2K-64K con YaRN): 0,0% en `1needle_en`, `1needle_id`, `3needle_en` y `3needle_id`. Sonda interna de recuperación numérica KV en distribución (n=10 por longitud): 90,0% (4K), 90,0% (8K), 70,0% (16K), 70,0% (32K), 60,0% (64K con YaRN).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,25 GB de pesos, más caché KV; holgado en cualquier GPU con 4 GB o más.
- VRAM estimada en GGUF Q8_0: alrededor de 0,15 GB de pesos, ejecutable en CPU.
- GPU recomendadas: NVIDIA L4 (la usada en entrenamiento), RTX 3060/4060, RTX 4090, A100 o H100; cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 4 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Transformers, llama.cpp, Ollama (Modelfile incluido en el repo), TGI (el modelo tiene tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, se espera throughput alto en GPU consumer, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Media-5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Untai-116M | 115,6M | 32K → 64K | 39,19% | Apache 2.0 | Hugging Face + GGUF |
| SmolLM2-135M | 135M | 8K | 53,06% | Apache 2.0 | Hugging Face |
| OPT-125M | 125M | 2K | 44,77% | MIT | Hugging Face |
| Pythia-160M | 160M | 2K | 37,90% | Apache 2.0 | Hugging Face |

Untai-116M ofrece la ventana de contexto más amplia de la comparativa (hasta 64K con YaRN) y cobertura bilingüe inglés-indonesio, pero rinde por debajo de SmolLM2-135M y OPT-125M en benchmarks cortos, y solo supera ligeramente a Pythia-160M y Cerebras-GPT-111M. Su ventaja es la eficiencia de entrenamiento (una sola L4) y el soporte nativo de contexto largo, no la calidad bruta en tareas cortas.

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste por instrucciones: no sigue instrucciones de forma fiable sin fine-tuning previo.
- Rendimiento bajo en tareas de conocimiento y sentido común (HellaSwag 28,12%, LAMBADA 20,40%), por debajo de modelos similares entrenados con mucho más cómputo.
- Las evaluaciones de contexto largo muestran degradación severa: RULER cae a 0% en `niah_single_2` a partir de 8K, y mLongRR da 0% en todas las longitudes; la ventana de 64K con YaRN no equivale a recuperación efectiva de información.
- Riesgo alto de alucinación y de generar texto incoherente en tareas complejas, dado el tamaño y el limitado número de tokens de entrenamiento (3B).
- Cobertura lingüística restringida a inglés e indonesio; no hay datos de otros idiomas.
- El calentamiento ChatML no convierte al modelo en un asistente conversacional fiable.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khusyasy/Untai-116M
- Referencia OlmPool (2026): https://arxiv.org/html/2608
- Referencia L20-Edu-135M (2026): https://arxiv.org/html/2606.22189v1
- Paper Xiong et al. (2024) sobre recuperación KV enmascarada: no disponible como enlace directo en la información proporcionada
- Repositorio GGUF dentro del modelo: https://huggingface.co/khusyasy/Untai-116M/tree/main/gguf
- Sonda BABILong: https://huggingface.co/datasets/RMT-team/babilong
- Sonda mLongRR: https://huggingface.co/datasets/PortNLP/mLongRR
