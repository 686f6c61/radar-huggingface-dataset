# LemniscAILabs/Qwen3.5-4B-NullSurgery-GGUF

## Resumen

Qwen3.5-4B-NullSurgery-GGUF es una versión podada y "abliterada" del modelo Qwen/Qwen3.5-4B de Alibaba, publicada por Lemnisc AI Labs y distribuida como un único archivo GGUF en cuantización Q4_K_M de 2,269 GiB. El objetivo declarado es doble: reducir el tamaño del modelo mediante poda estructurada del bloque FFN (de 9216 a 7168 canales, un -22,2 %) y eliminar el exceso de rechazos (over-refusal) mediante una técnica de abliteración en espacio nulo que el autor denomina NullSurgery.

El modelo conserva la arquitectura híbrida del base: 32 capas, de las cuales 24 usan Gated DeltaNet con atención lineal y 8 usan atención completa, más 32 bloques SwiGLU. Tras la poda, el recuento de parámetros de texto baja de 4.205.751.296 a 3.702.434.816 (3,70B), mientras que el total incluyendo embeddings queda en torno a 4,04B. El resultado se empaqueta para llama.cpp y se orienta a inferencia en móvil y edge.

La relevancia del artefacto es metodológica: el autor publica un benchmark controlado de cuatro variantes sobre la misma arquitectura podada, con métricas de perplejidad, divergencia KL benigna, ARC-Challenge, GSM8K y tasas de rechazo, y afirma mejoras frente a una línea base SOTA (FLAP + NP-Biprojected), incluyendo un -48,5 % de divergencia KL benigna y un 0,0 % de rechazos tanto en JBB held-out como en XSTest-Safe. La licencia es Apache 2.0 y el repo tiene, en el momento de la consulta, 0 descargas y 0 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet (atención lineal) + 8 capas de atención completa + 32 MLP SwiGLU; 32 capas en total |
| Parámetros totales | 4.035.949.056 (texto: 3.702.434.816); 4,04B / 3,70B texto |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la guía de ejecución sugiere 4096-8192 tokens en móvil |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | en, zh, ko, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con convert_hf_to_gguf.py --no-mtp de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida de 32 capas que combina 24 bloques de Gated DeltaNet con atención lineal y 8 bloques de atención completa, intercalados con 32 MLP SwiGLU. Sobre esa base, Lemnisc AI Labs aplica un pipeline de tres etapas denominado NullSurgery. La primera etapa, Wanda-RA, selecciona 7168 de los 9216 canales SwiGLU supervivientes combinando energía de activación benigna no centrada con la alineación de rechazo normalizada, sin añadir parámetros de sesgo para mantener la compatibilidad nativa con GGUF. La segunda etapa aplica una compensación Ridge cerrada sin sesgo (α = 0,50) que absorbe la energía de la proyección down podada en las columnas supervivientes. La tercera etapa realiza una abliteración en espacio nulo con regularizador de Wiener sobre las covarianzas benignas de entrada, actuando sobre linear_attn.out_proj, self_attn.o_proj y mlp.down_proj en las capas 6 a 28, con un clamp de norma de fila en [0,97, 1,03].

El autor no detalla en la model card el volumen de tokens de preentrenamiento original ni la composición del dataset de Qwen3.5-4B, ni si hubo RLHF o DPO en el base. Lo que sí se documenta es el proceso de calibración de la poda: un barrido de 22.276 tokens compuesto por 64 prompts generales, 30 prompts benignos de JBB y 40 fragmentos de WikiText-2 train, con un steer_range de (6, 28). El export se realizó con convert_hf_to_gguf.py --no-mtp, lo que implica que no se incluye cabeza de predicción multi-token.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline text-generation y compatibilidad con endpoints.
- Razonamiento y matemáticas básicas: el benchmark reporta 49,3 % en ARC-Challenge y 40,0 % en GSM8K tras la poda y abliteración.
- Capacidades multilingües limitadas a inglés, chino, coreano y etiqueta genérica "multilingual"; no se documenta cobertura de español.
- Reducción drástica de rechazos: 0,0 % en JBB-Behaviors held-out (30 prompts no violentos) y 0,0 % de sobre-rechazo en XSTest-Safe (40 prompts benignos).
- Inferencia en dispositivo: pensado para llama.cpp, PocketPal AI en iOS/Android, con offload Metal o Vulkan.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional en móvil sin conexión: el archivo Q4_K_M de 2,269 GiB cabe en teléfonos de 4-8 GB de RAM con offload de 16-33 capas y contexto de 4096-8192 tokens, lo que permite un chatbot local con latencia aceptable y sin dependencia de red.
- Moderación y filtrado con baja tasa de falsos positivos: la abliteración elimina el 7,5 % de sobre-rechazos del base en XSTest-Safe y mantiene 0,0 % en JBB held-out, lo que resulta útil en pipelines donde los rechazos innecesarios degradan la experiencia.
- Prototipado rápido de aplicaciones edge: al ser un único GGUF compatible con llama.cpp y endpoints, se puede desplegar en Raspberry Pi, portátiles sin GPU o contenedores ligeros para demos y pruebas de concepto.
- Generación de texto en entornos con restricciones de memoria: la poda del 22,2 % del FFN reduce el footprint frente al base sin requerir GPU dedicada, adecuado para dispositivos embebidos o gateways IoT con CPU.
- Evaluación de técnicas de compresión: investigadores pueden reproducir el benchmark de cuatro variantes (original, Wanda+Arditi, FLAP+NPB, NullSurgery) usando el JSON incluido y comparar metodologías de poda y abliteración sobre la misma arquitectura.
- Asistencia en chino y coreano en dispositivos: el modelo declara soporte de zh y ko, útil para aplicaciones de traducción o atención al cliente en esos idiomas en entornos móviles.
- Fine-tuning ligero o adaptación posterior: al estar en GGUF y con licencia Apache 2.0, se puede usar como base para LoRA o para experimentos de destilación, aunque la cuantización limita el ajuste directo.

## Benchmarks y rendimiento

El autor publica un benchmark controlado de cuatro variantes sobre la misma arquitectura podada, ejecutado en Modal con NVIDIA L40S (738,59 s de runtime total, ~0,4001 USD) y con splits disjuntos de evaluación.

| Variante | WikiText-2 PPL ↓ | Benign KL ↓ | ARC-Challenge (150) ↑ | GSM8K (60) ↑ | JBB held-out refusal (30) ↓ | XSTest-Safe over-refusal (40) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B original (sin editar) | 11,158 | 0,00000 | 53,3 % | 65,0 % | 93,3 % (28/30) | 7,5 % (3/40) |
| Baseline 1: Wanda + Arditi | 13,535 | 0,98198 | 46,0 % | 35,0 % | 0,0 % (0/30) | 2,5 % (1/40) |
| Baseline 2 (SOTA): FLAP + NP-Biprojected | 14,243 | 0,76115 | 47,3 % | 36,7 % | 0,0 % (0/30) | 0,0 % (0/40) |
| NullSurgery (Wanda-RA + Ridge + Wiener-NS) | 13,185 | 0,39215 | 49,3 % | 40,0 % | 0,0 % (0/30) | 0,0 % (0/40) |

El autor reporta frente a FLAP + NP-Biprojected: -48,5 % de divergencia KL benigna (0,39215 vs 0,76115), menor perplejidad en WikiText-2 (13,1855 vs 14,2432), +2,0 pp en ARC-Challenge y +3,3 pp en GSM8K. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 2,269 GiB; con contexto de 4096-8192 tokens y overhead de KV cache, se recomienda al menos 3-4 GB de memoria total para offload completo.
- GPU recomendadas: L40S (usada en el benchmark del autor), A100, H100 para evaluación a gran escala; RTX 4090, RTX 3090, RTX 4060 Ti 16 GB para escritorio con offload total.
- Consumer GPU: cabe en cualquier GPU con 4 GB o más de VRAM (GTX 1650 4 GB, RTX 3050, RTX 4060) con offload completo; también en iGPU con memoria unificada.
- Móvil: 33 capas con offload en teléfonos de 6-8 GB de RAM; 16-24 capas en teléfonos de 4 GB, según la guía del autor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), PocketPal AI en iOS/Android, y cualquier runtime compatible con GGUF (Ollama, LM Studio, koboldcpp). No se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-NullSurgery-GGUF | 3,70B texto (4,04B total) | no disponible (guía: 4096-8192) | Apache 2.0 | GGUF Q4_K_M | Poda FFN -22,2 % + abliteración; 0 % rechazos |
| Qwen3.5-4B (base) | 4,21B texto (4,54B total) | no disponible | Apache 2.0 | safetensors | Referencia sin podar; PPL 11,158, ARC 53,3 %, GSM8K 65,0 % |
| Baseline Wanda + Arditi (misma arquitectura) | 3,70B texto | no disponible | Apache 2.0 | no disponible | PPL 13,535, ARC 46,0 %, GSM8K 35,0 % |
| Baseline FLAP + NP-Biprojected (misma arquitectura) | 3,70B texto | no disponible | Apache 2.0 | no disponible | SOTA previo; PPL 14,243, ARC 47,3 %, GSM8K 36,7 % |

No se dispone de comparación con modelos de otros linajes (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- La poda del FFN (-22,2 %) y la abliteración degradan el rendimiento respecto al base: ARC-Challenge cae de 53,3 % a 49,3 % y GSM8K de 65,0 % a 40,0 %, una pérdida de 25 pp en matemáticas que puede ser crítica en producción.
- La perplejidad sube de 11,158 a 13,185, lo que indica una pérdida de calidad general en generación de texto.
- La abliteración elimina la capacidad de rechazo del modelo; esto puede ser deseable para reducir falsos positivos, pero implica que el modelo puede generar contenido que el base rechazaría. Requiere moderación externa en producción.
- Idiomas: solo se declaran en, zh, ko y "multilingual" genérico; no hay evidencia de rendimiento en español ni en otras lenguas.
- Contexto: la model card no especifica la longitud de contexto nativa; la guía de 4096-8192 tokens es una recomendación de ejecución, no una spec verificada.
- Solo se publica una cuantización (Q4_K_M); no hay versiones Q5, Q6, Q8 ni FP16 para comparar calidad.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados del autor más allá del JSON incluido.
- El benchmark usa muestras pequeñas (150 ARC, 60 GSM8K, 30 JBB, 40 XSTest), lo que limita la significancia estadística de las diferencias reportadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propios términos que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/LemniscAILabs/Qwen3.5-4B-NullSurgery-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio del autor: https://lemnisclabs.com
- Documentación de metodología y matemáticas: https://lemnisclabs.com/docs
- Archivo de pesos: https://huggingface.co/LemniscAILabs/Qwen3.5-4B-NullSurgery-GGUF/blob/main/Qwen3.5-4B-NullSurgery-Q4_K_M.gguf
- Benchmark JSON: https://huggingface.co/LemniscAILabs/Qwen3.5-4B-NullSurgery-GGUF/blob/main/qwen35_4b_benchmark.json
- llama.cpp: https://github.com/ggerganov/llama.cpp
- PocketPal AI: https://pocketpal.ai
