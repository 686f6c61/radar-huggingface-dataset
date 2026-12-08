# Egzakta/Kvark-Sparkle-2.0-35B-A3B

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un fine-tune del modelo Qwen4-35B-A3B desarrollado por Egzakta AI Lab (equipo detrás de KVARK). El modelo se ha entrenado con un objetivo concreto: alcanzar la respuesta correcta empleando menos tokens de razonamiento que el modelo base, manteniendo una precisión prácticamente equivalente. Es, por tanto, un modelo orientado a la eficiencia en el razonamiento más que a maximizar la puntuación bruta en benchmarks.

Arquitectónicamente hereda intacta la estructura del Qwen4-35B-A3B: un transformer MoE con 56,8B de parámetros totales, de los cuales unos 3B se activan por token, combinando 30 capas de Gated DeltaNet (atención lineal) y 10 capas de Qwen Sparse Attention en un patrón 3:1, más una tabla de embeddings n-gram de 20,5B parámetros, una cabeza MTP para decodificación especulativa y un codificador visual de 0,4B. El entrenamiento solo modifica 130 tensores de proyección de atención (1,28B parámetros); el resto de pesos es idéntico byte a byte al modelo base.

Su relevancia actual reside en que demuestra que es posible reducir el coste de inferencia en modelos de razonamiento (menos tokens generados por respuesta) con una pérdida de precisión estadísticamente no concluyente, lo que lo hace atractivo para despliegues en producción donde el coste por token y la latencia importan. La licencia Apache 2.0 y la disponibilidad de variantes FP8 y GGUF facilitan su adopción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE híbrido con atención lineal y sparse attention) |
| Parámetros totales | 56.823.261.843 (56,8B) |
| Parámetros activos | Aproximadamente 3B por token (8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | BF16, FP8 (block-scaled), GGUF (IQ4_XS a Q8_0 y BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP8), GGUF |

## Arquitectura y entrenamiento

El modelo mantiene sin cambios la arquitectura del Qwen4-35B-A3B. Consta de 40 capas decodificadoras: 30 capas de Gated DeltaNet (atención lineal) y 10 capas de Qwen Sparse Attention (QSA) dispuestas en patrón 3:1. La atención QSA emplea 16 cabezas de query, 2 cabezas key-value, dimensión de cabeza 256 y un presupuesto de indexación de 2.048 tokens. La capa MoE contiene 256 expertos enrutados (8 activos por token) más un experto compartido por capa, con hyper-connections de 4 ramas. Incluye además una tabla de embeddings n-gram de 20,5B parámetros (bigramas y trigramas, inyectados en la capa 2), una cabeza MTP de una capa MoE híbrida para decodificación especulativa y un codificador visual de 27 capas y 0,4B parámetros.

El entrenamiento (fine-tune) modificó únicamente 130 tensores que suman 1,28B parámetros (2,38 GiB en BF16): las proyecciones q/k/v/o de las 10 capas QSA (40 tensores) y las proyecciones in_proj_qkv, in_proj_z y out_proj de las 30 capas Gated DeltaNet (90 tensores). Los 1.336 tensores restantes son idénticos byte a byte al modelo base, incluida la cabeza MTP y el codificador visual. No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es el objetivo de eficiencia: reducir el número de tokens de razonamiento manteniendo la precisión, con decodificación especulativa MTP=3 que alcanza 4.785 tokens por segundo en una H200 (1,62x respecto a MTP=0).

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) activable.
- Razonamiento eficiente: genera menos tokens de razonamiento que el modelo base para llegar a la misma respuesta.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador visual heredado.
- Razonamiento matemático y resolución de problemas (evaluado en AIME 2025 y 2026).
- Generación de código (evaluado en LiveCodeBench v6).
- Seguimiento de instrucciones con formato estricto (evaluado en IFEval).
- Conocimiento científico y de dominio (evaluado en GPQA Diamond).
- Decodificación especulativa mediante cabeza MTP para acelerar la inferencia.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Razonamiento en producción con coste controlado: al reducir los tokens de razonamiento un 46,8% en la mediana, disminuye el coste por consulta en cargas de trabajo de razonamiento intensivo, manteniendo una precisión cercana al modelo base.
- Asistentes de resolución de problemas matemáticos: el modelo obtiene un 84% en AIME 2025+2026, adecuado para tutorización o verificación de ejercicios con razonamiento paso a paso.
- Generación de código asistida: con un pass@1 del 50% en LiveCodeBench v6, puede integrarse en herramientas de autocompletado o revisión de código donde el coste por token sea crítico.
- Procesamiento de documentos largos: su contexto nativo de 1.048.576 tokens permite analizar manuales, contratos o repositorios completos en una sola pasada.
- Análisis de imágenes con texto (image-text-to-text): el codificador visual heredado permite tareas de descripción, extracción de información o respuesta a preguntas sobre imágenes.
- Pipelines con decodificación especulativa: la cabeza MTP con MTP=3 permite servir el modelo con mayor throughput (4.785 tokens/s en H200) en entornos vLLM o SGLang con FP8.
- Evaluación científica asistida: con un 81,25% en GPQA Diamond, útil para tareas de razonamiento de nivel experto en dominios científicos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con thinking activado, FP8 y MTP=3, sobre subconjuntos held-out reducidos:

| Benchmark | Métrica | Valor | Tamaño del subconjunto |
|---|---|---|---|
| GPQA Diamond | Accuracy | 81,25 | 32 ítems |
| MMLU-Pro | Accuracy | 81,25 | 32 ítems |
| IFEval | Prompt-level strict accuracy | 87,50 | 32 ítems |
| AIME 2025 + 2026 | Accuracy | 84,00 | 25 ítems |
| LiveCodeBench v6 | pass@1 | 50,00 | 32 ítems |

Comparación global declarada por el autor frente al modelo base en 313 problemas held-out de 10 benchmarks: 71,6% de precisión frente a 73,5% (diferencia de -1,92 puntos, intervalo del 95% de -5,8 a +2,2), con un 46,8% menos de tokens de razonamiento en la mediana (24,9% menos en media). En el panel de desarrollo de 160 ítems ambos obtienen 73,1%.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 114 GB de pesos (no cabe en una sola GPU consumer); FP8 requiere unos 60,2 GB; GGUF cuantizado entre 32,4 y 49,9 GB (BF16 GGUF: 112,8 GB).
- Caché KV: 20 KiB por token en BF16; el estado de Gated DeltaNet ocupa unos 60 MiB por secuencia independientemente de la longitud de contexto.
- GPU recomendadas: H200 (el autor reporta 4.785 tokens/s con MTP=3), A100 80GB, H100 80GB para BF16; para FP8, GPUs con soporte de FP8 block-scaled (H100, H200, L40S).
- GPU consumer: no cabe en BF16 ni FP8 en GPUs de 24 GB; las variantes GGUF IQ4_XS (32,4 GB) pueden ejecutarse en configuraciones multi-GPU o en GPUs de 48 GB como la RTX 6000 Ada; en una RTX 4090 de 24 GB no cabe el modelo completo.
- Opciones de despliegue: Transformers (BF16), vLLM y SGLang (FP8), llama.cpp, Ollama y LM Studio (GGUF).
- Latencia y throughput: 4.785 tokens/s con MTP=3 en una H200, 1,62x respecto a MTP=0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B | 56,8B totales / ~3B activos | 1.048.576 | Apache 2.0 | HF (BF16, FP8, GGUF) | Fine-tune eficiente en tokens de razonamiento |
| Qwen4-35B-A3B (base) | 56,8B totales / ~3B activos | 1.048.576 | Apache 2.0 | HF | Modelo base; mayor precisión (73,5% vs 71,6%) pero más tokens de razonamiento |
| Qwen3.8-27B (base de Sparkle 1.x) | no disponible | no disponible | no disponible | HF | Generación anterior de la familia KVARK Sparkle |

No se dispone de datos de benchmarks de terceros para comparar directamente con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks se han evaluado sobre subconjuntos held-out muy reducidos (25-32 ítems), lo que implica alta varianza y baja fiabilidad estadística; los resultados no están verificados por terceros.
- La precisión global es ligeramente inferior a la del modelo base (-1,92 puntos), con un intervalo que incluye el cero, por lo que la equivalencia no está demostrada de forma concluyente.
- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin datos específicos de mitigación en la información disponible.
- Sesgos conocidos: no se documentan en la información proporcionada; al derivar del modelo base, hereda los sesgos de este.
- La licencia Apache 2.0 permite uso comercial, pero al ser un fine-tune del Qwen4-35B-A3B conviene verificar las condiciones del modelo base.
- El contexto nativo de 1.048.576 tokens se evaluó con hasta 32.768 tokens generados y una ventana de prompt de 34.816 tokens; el rendimiento en contextos cercanos al máximo no está documentado.
- El despliegue en BF16 requiere hardware de alta gama (≥114 GB de VRAM); en GPUs consumer solo es viable mediante cuantización GGUF agresiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Variante FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/Egzakta/Kvark-Sparkle-2.0-35B-A3B-evals
- Colección KVARK Sparkle MoE: https://huggingface.co/collections/Egzakta/kvark-sparkle-moe-6b13fbee06fbfe625ece214a
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Sitio del autor: https://egzakta.com
