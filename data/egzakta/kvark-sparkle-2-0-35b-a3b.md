# Egzakta/Kvark-Sparkle-2.0-35B-A3B

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un ajuste fino del modelo multimodal Qwen4-35B-A3B desarrollado por Egzakta AI Lab, el equipo responsable de la familia KVARK. El objetivo del entrenamiento no es mejorar la precisión del modelo base, sino reducir el número de tokens de razonamiento necesarios para llegar a una respuesta, manteniendo una calidad prácticamente equivalente. Sobre 313 problemas de retención de 10 benchmarks, el modelo emplea un 46,8 % menos de tokens de razonamiento en la mediana y un 24,9 % menos de media, con una precisión del 71,6 % frente al 73,5 % del base.

El modelo conserva intacta la arquitectura del Qwen4-35B-A3B: un transformer MoE híbrido con 40 capas que combina Gated DeltaNet (atención lineal) y Qwen Sparse Attention en patrón 3:1, con 256 expertos enrutados y 8 activos por token. La intervención del ajuste se limita a 130 tensores de proyección de atención (1,28B parámetros), dejando intactos el cabezal MTP de decodificación especulativa, el codificador de visión y la tabla de embeddings de n-gramas. La licencia sigue siendo Apache 2.0.

Es relevante ahora porque ataca uno de los costes dominantes en producción con modelos de razonamiento: la latencia y el gasto en tokens de pensamiento. Al reducir los tokens de razonamiento sin degradar de forma significativa la precisión, y al mantener el cabezal MTP (que decodifica a 4.785 tokens/s con MTP=3, 1,62 veces la tasa de MTP=0 en una H200), el modelo resulta atractivo para despliegues de agentes y razonamiento a gran escala donde el coste por consulta importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE híbrido con Gated DeltaNet + Qwen Sparse Attention) |
| Parametros totales | 56,8B (35,0B LM + 20,5B tabla de embeddings de n-gramas + 0,9B cabezal MTP + 0,4B codificador de visión) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos; evaluado con hasta 32.768 tokens generados y 34.816 tokens de prompt |
| Tipos de cuantizacion | BF16, FP8 (block-scaled de Qwen), GGUF (IQ4_XS a Q8_0 y BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 y FP8), GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen4-35B-A3B sin modificaciones: 40 capas de decodificador, de las cuales 30 son Gated DeltaNet (atención lineal) y 10 son Qwen Sparse Attention (QSA), en un patrón 3:1. La atención QSA usa 16 cabezas de consulta, 2 cabezas clave-valor, dimensión de cabeza 256 y un presupuesto de indexación de 2.048 tokens. Cada capa MoE contiene 256 expertos enrutados (8 activos por token) y 1 experto compartido, con hyper-conexiones de 4 ramas. El modelo incluye una tabla de embeddings de n-gramas (bigramas y trigramas) de 20,5B parámetros inyectada en la capa 2, un cabezal MTP de una capa MoE híbrida para decodificación especulativa y un codificador de visión de 27 capas.

El ajuste fino de Egzakta modificó únicamente 130 tensores (1,28B parámetros, 2,38 GiB en BF16): las proyecciones `q/k/v/o_proj` de las 10 capas QSA (40 tensores) y `in_proj_qkv`, `in_proj_z` y `out_proj` de las 30 capas Gated DeltaNet. El resto de tensores, incluidos el cabezal MTP, el codificador de visión y la tabla de embeddings, son idénticos byte a byte al modelo base. No se detalla en la información disponible la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO; el autor solo describe el objetivo de reducir tokens de razonamiento. El modelo se distribuye con la caché KV en BF16 de 20 KiB por token y un estado de Gated DeltaNet de aproximadamente 60 MiB por secuencia independientemente de la longitud de contexto.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) activable.
- Razonamiento matemático y resolución de problemas científicos de nivel experto.
- Generación de código y resolución de problemas de programación competitiva.
- Capacidades multimodales de imagen a texto gracias al codificador de visión de 27 capas heredado del base.
- Decodificación especulativa mediante cabezal MTP (hasta MTP=3), que acelera la inferencia.
- Razonamiento eficiente: menos tokens de pensamiento para llegar a la respuesta que el modelo base.
- Soporte de contexto largo (hasta 1.048.576 tokens nativos).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Razonamiento científico asistido: el modelo puede resolver preguntas de nivel GPQA Diamond con modo de pensamiento activo, útil en herramientas de investigación que necesitan respuestas razonadas sobre física, química o biología.
- Generación de código en producción: con un pass@1 del 50 % en LiveCodeBench v6, puede integrarse en pipelines de revisión y generación de código donde el coste por token de razonamiento es crítico.
- Agentes autónomos multi-paso: la reducción del 46,8 % en tokens de razonamiento en la mediana abarata las cadenas de razonamiento largas típicas de agentes que planifican y ejecutan subtareas.
- Análisis de documentos extensos: con contexto nativo de 1.048.576 tokens y caché KV de 20 KiB por token, es adecuado para resumir o extraer información de corpus largos en una sola pasada.
- Asistencia matemática y tutoría: con un 84 % de precisión en AIME 2025+2026, puede emplearse en plataformas educativas que necesitan resolver problemas paso a paso con justificación.
- Procesamiento de imágenes y texto combinados: el pipeline image-text-to-text permite describir imágenes, responder preguntas sobre capturas o extraer datos de documentos escaneados.
- Despliegue en infraestructura con presupuesto ajustado: las variantes GGUF (desde 32,4 GB) y FP8 (60,2 GB) permiten servir el modelo en GPUs de gama alta consumer o en nodos con memoria limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con modo de pensamiento activo, FP8 y MTP=3, sobre subconjuntos de retención:

| Benchmark | Subconjunto | Métrica | Valor |
|---|---|---:|---:|
| GPQA Diamond | 32 items | Accuracy | 81,25 % |
| MMLU-Pro | 32 items | Accuracy | 81,25 % |
| IFEval | 32 items | Prompt-level strict accuracy | 87,50 % |
| AIME 2025 + 2026 | 25 items | Accuracy | 84,00 % |
| LiveCodeBench v6 | 32 items | pass@1 | 50,00 % |

Comparación global declarada frente al base Qwen4-35B-A3B sobre 313 problemas de 10 benchmarks: 71,6 % de precisión frente a 73,5 % (diferencia de -1,92 puntos, intervalo del 95 % de -5,8 a +2,2), con un 46,8 % menos de tokens de razonamiento en la mediana y un 24,9 % menos de media. En el panel de desarrollo de 160 items ambos modelos obtienen un 73,1 %. El autor reporta 4.785 tokens/s con MTP=3 en una H200, 1,62 veces la tasa de MTP=0.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 114 GB de pesos (113,7 GB en disco); FP8 alrededor de 60 GB; GGUF IQ4_XS desde 32,4 GB hasta Q8_0 en 49,9 GB (BF16 GGUF: 112,8 GB).
- GPU recomendadas: H200 o H100 para BF16 y para aprovechar MTP=3; A100 80 GB para FP8; GPUs con 48 GB o más para GGUF de alta calidad.
- Cabe en GPU consumer: las variantes GGUF de 4 bits (32,4 GB) caben en una RTX 4090 de 24 GB solo con offloading parcial a CPU; no cabe completa en 24 GB. Una RTX 6000 Ada (48 GB) puede alojar GGUF Q4 o Q5.
- Opciones de despliegue: vLLM y SGLang para FP8; llama.cpp, Ollama y LM Studio para GGUF; Transformers para BF16 e investigación.
- Latencia y throughput: 4.785 tokens/s con MTP=3 en una H200 (1,62 veces la tasa de MTP=0). La caché KV de 20 KiB por token en BF16 y el estado de Gated DeltaNet de unos 60 MiB por secuencia condicionan el throughput en contextos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B | 56,8B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face (BF16, FP8, GGUF) | Ajuste eficiente en tokens de razonamiento |
| Qwen4-35B-A3B (base) | 35B LM, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face | Modelo de referencia; más tokens de razonamiento, +1,92 puntos de precisión |
| Kvark-Sparkle-2.1-35B-A3B | 35B LM, ~3B activos | no disponible | Apache 2.0 | Hugging Face (incluye adaptador LoRA de 87 MB) | Versión posterior que cierra la brecha de precisión con el base |

## Limitaciones y advertencias

- Los benchmarks publicados usan subconjuntos de retención pequeños (25 a 32 items) y no están verificados; la precisión estimada tiene intervalos amplios.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- La reducción de tokens de razonamiento puede degradar la precisión en tareas que requieren cadenas de pensamiento muy largas; la diferencia global es de -1,92 puntos con un intervalo que cruza cero, pero en casos individuales puede ser mayor.
- Riesgo de alucinación inherente a los modelos de razonamiento, especialmente en dominios científicos y matemáticos fuera de la distribución de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones y sesgos del Qwen4-35B-A3B base, no documentados en detalle en la información disponible.
- Existe una versión posterior (2.1) que cierra la brecha de precisión con el base; para nuevas integraciones conviene evaluar esa versión o su adaptador LoRA.
- El despliegue en BF16 exige más de 100 GB de VRAM; solo las variantes FP8 y GGUF son viables en hardware de gama alta consumer o nodos de 48 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Versión 2.1: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Adaptador LoRA 2.1: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-LoRA
- Variante FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-GGUF
- Dataset de evaluaciones: https://huggingface.co/datasets/Egzakta/Kvark-Sparkle-2.0-35B-A3B-evals
- Colección KVARK Sparkle MoE: https://huggingface.co/collections/Egzakta/kvark-sparkle-moe-6b13fbee06fbfe625ece214a
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Sitio del autor: https://egzakta.com
