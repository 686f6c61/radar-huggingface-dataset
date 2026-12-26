# AtomicChat/Qwen4-35B-A3B-GGUF

## Resumen

AtomicChat/Qwen4-35B-A3B-GGUF es la recopilación de cuantizaciones GGUF del modelo multimodal Qwen4-35B-A3B de Qwen, publicada y mantenida por AtomicChat. El modelo base es un transformer de arquitectura Mezcla de Expertos (MoE) orientado a tareas de imagen-texto-a-texto, pensado para ejecución local ligera: el nombre "35B-A3B" indica del orden de 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, aunque los metadatos del Hub registran 55.518.065.792 parámetros de pesos completos.

Esta distribución es relevante porque incluye ocho builds nuevos "NoMTP" de diciembre de 2026 (cada uno en un único archivo GGUF, con PLE y tablas de búsqueda n-gramas embebidas) que omiten la cabeza de Multi-Token Prediction especulativa. AtomicChat acompaña cada build con métricas de fidelidad cuantitativa: KLD medio frente a BF16 sobre 87 ventanas de texto multilingüe, comparado frente a modelos de referencia ligeramente mayores, con mejoras de entre el 0,29 % y el 25,78 % en la métrica KLD.

La cifra de descargas (1.268.395) y los 192 "likes" reflejan una adopción notable de la comunidad para inferencia local. La licencia Apache 2.0, heredada del modelo base, facilita el uso comercial, y el repo se acompaña de variantes adicionales (MLX 4-bit, GGUF "Uncensored") para distintos entornos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto-a-texto) |
| Parametros totales | 55.518.065.792 (según metadatos del Hub; nombre comercial "35B") |
| Parametros activos | aproximadamente 3B (según el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1, IQ2 (y variantes 25.49 GB / 27.64 GB), IQ3, Q4, Q5, Q6; también builds previos con MTP |
| Idiomas soportados | no disponible (la model card menciona 87 ventanas de texto multilingüe en su evaluación) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); según metadatos, también MLX 4-bit en repo separado |

Tamaños de archivo disponibles (builds NoMTP de diciembre de 2026):

| Build | Tamaño (GB) | KLD medio ↓ |
|---|---:|---:|
| AD-IQ1-NoMTP | 20,355 | 0,216158 |
| AD-IQ2-NoMTP | 23,307 | 0,149704 |
| AD-25.49GB-NoMTP | 25,493 | 0,120067 |
| AD-27.64GB-NoMTP | 27,639 | 0,103276 |
| AD-IQ3-NoMTP | 30,832 | 0,064084 |
| AD-Q4-NoMTP | 35,148 | 0,041574 |
| AD-Q5-NoMTP | 42,365 | 0,030941 |
| AD-Q6-NoMTP | 48,949 | 0,026685 |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mezcla de Expertos (MoE) con capacidad multimodal: el pipeline declarado es image-text-to-text, y las etiquetas del repo confirman "moe" y "multimodal". El sufijo 35B-A3B indica que, pese a su tamaño total nominal, cada token activa del orden de 3B de parámetros, lo que permite inferencia con mucha menos VRAM activa de la que exigiría un modelo denso de 35B.

No se dispone en la información proporcionada de datos sobre el conjunto de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO). Sobre la cuantización sí hay información relevante: los builds NoMTP aplican cuantización de precisión mixta con tablas de imatrix, incluyen PLE y omiten la cabeza de Multi-Token Prediction (MTP) especulativa, integrando tablas de búsqueda n-gramas en un único archivo. Los builds previos con MTP siguen disponibles para quienes quieran aprovechar la decodificación especulativa integrada. AtomicChat ha evaluado la fidelidad de 61 GGUF del modelo frente a BF16 en 87 ventanas multilingües y afirma superioridad en KLD en cada uno de los ocho tamaños de su catálogo.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational").
- Comprensión multimodal imagen-texto-a-texto: puede recibir imágenes y texto como entrada.
- Capacidad de razonamiento y generación de código típica de la familia Qwen, aunque sin detalle en la ficha del repo cuantizado.
- Soporte de cuantización mínima para ejecución local con llama.cpp y servidores compatibles.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingües implícitas en la evaluación (87 ventanas de texto multilingüe).
- Modo de razonamiento con etiquetas think, según la mención indirecta de builds con y sin MTP (no se detalla explícitamente en el repo).

## Casos de uso

- Inferencia local en Apple Silicon: los builds NoMTP están probados con el backend b13171 en macOS y con Atomic Chat 2.6.15, lo que permite desplegar el modelo en estaciones de trabajo Apple con memoria unificada suficiente (a partir de los ~20-30 GB de los tiers IQ1/IQ2/IQ3).
- Servidores de chat autoalojados: el comando `llama-server -m ... --jinja -c 4096 -np 1` documentado permite levantar un endpoint OpenAI-compatible en localhost para integraciones con clientes existentes.
- Aplicaciones multimodal de escritorio: el pipeline image-text-to-text permite integrar el modelo en asistentes que procesan capturas de pantalla, diagramas o documentos escaneados, con selección de tier según la memoria disponible del equipo.
- Investigación sobre cuantización: la tabla de KLD frente a BF16 y la comparación entre builds (IQ1 a Q6) permite estudiar la relación entre tamaño y fidelidad para tareas de razonamiento, código y traducción.
- Recuento de atención al cliente con contexto medio: con llama-server y `-c 4096` se pueden atender conversaciones de varias vueltas con un solo modelo, aprovechando el MoE para reducir cómputo por token.
- Pipelines de IA generativa en servidores con GPU: los builds se han probado con offload parcial a GPU en Linux con H100 y llama.cpp 88405c1; útiles en flujos de enriquecimiento de documentos (resúmenes, etiquetado, Q&A sobre imágenes).
- Prototipado con MLX en Mac: los repositorios relacionados (MLX AD 4-bit) permiten ejecutar el modelo en Apple Silicon mediante MLX, útil para experimentación rápida en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una métrica propia de fidelidad de cuantización, el KLD medio frente a BF16 sobre 87 ventanas de texto multilingüe:

| Build | GB | KLD medio | Referencia emparejada | Δ KLD |
|---|---:|---:|---|---:|
| AD-IQ1-NoMTP | 20,355 | 0,216158 | KarLexAI KLX-IQ1_M | -4,66 % |
| AD-IQ2-NoMTP | 23,307 | 0,149704 | unbloat-ai UB-IQ2_XXS | -1,88 % |
| AD-25.49GB-NoMTP | 25,493 | 0,120067 | Unsloth UD-IQ2_S | -25,78 % |
| AD-27.64GB-NoMTP | 27,639 | 0,103276 | Unsloth UD-Q2_K_XL | -10,71 % |
| AD-IQ3-NoMTP | 30,832 | 0,064084 | Xylolabs Q3_K_M | -3,90 % |
| AD-Q4-NoMTP | 35,148 | 0,041574 | Xylolabs Q4_K_M | -2,27 % |
| AD-Q5-NoMTP | 42,365 | 0,030941 | Xylolabs Q5_K_M | -0,29 % |
| AD-Q6-NoMTP | 48,949 | 0,026685 | ggml-org Q8_0 | -2,84 % |

AtomicChat afirma haber evaluado 61 GGUF del modelo (8 propios, 8 de ISTA-DASLab GSQ-RCO y 45 de otros 16 publicadores) y que, en cada uno de sus ocho tamaños, ningún archivo externo de igual o menor tamaño obtuvo un KLD medio inferior.

## Requisitos de hardware

- VRAM/RAM estimada: según build, entre ~20,4 GB (IQ1) y ~48,9 GB (Q6); a esto hay que sumar el contexto KV cache. La propia model card advierte que el tamaño del archivo no predice el uso máximo de RAM.
- GPU recomendadas: no se publica lista oficial; en la evaluación se empleó una H100 en Linux con llama.cpp 88405c1. Con offload parcial a GPU los tiers superiores pueden ejecutarse en RTX 4090 (24 GB) o similares, cargando parte del modelo en CPU.
- Consumer GPU: el build IQ1 (~20,4 GB) cabe en tarjetas de 24 GB (RTX 3090/4090) y en Mac con memoria unificada de 32 GB o más; IQ2 (~23,3 GB) queda justo en 24 GB sin margen para contexto. IQ3 y superiores exigen 32 GB o más de VRAM/RAM.
- Opciones de despliegue: llama.cpp (servidor `llama-server`, `--jinja`), Atomic Chat 2.6.15 en Apple Silicon; repositorio MLX 4-bit para macOS; no se mencionan en la ficha vLLM, Ollama ni TGI para esta distribución GGUF.
- Latencia y throughput: no disponibles; la model card solo documenta que todas las builds pasaron chat de dos turnos y streaming en Linux/H100 y offload parcial GPU.

## Comparativa con modelos similares

No se dispone de comparativa con modelos de otros desarrolladores en la información proporcionada; el autor sí compara su propia cuantización con builds GGUF del mismo modelo base de otros publicadores:

| Publicador / variante | Relación con este repo | KLD |
|---|---|---:|
| AtomicChat AD-* (8 builds) | Cuantizaciones del mismo Qwen4-35B-A3B | 0,026685 – 0,216158 |
| ISTA-DASLab GSQ-RCO | 8 builds de terceros del mismo modelo | no disponible en la ficha |
| Unsloth UD-IQ2_S / UD-Q2_K_XL | 2 builds de tercera parte del mismo modelo | referencia para Δ KLD |
| Xylolabs Q3_K_M / Q4_K_M / Q5_K_M | 3 builds de tercera parte del mismo modelo | referencia para Δ KLD |
| ggml-org Q8_0 | Referencia oficial con MTP/PLE | referencia para Δ KLD |

Alternativas de otros modelos de igual tamaño o tarea: no disponible.

## Limitaciones y advertencias

- Ids y tamaños: los nombres "35B-A3B" y "55.518.065.792" de los metadatos no coinciden de forma directa; conviene verificar antes de dimensionar el hardware.
- La model card advierte que el tamaño del archivo GGUF no predice el uso máximo de RAM.
- Los builds NoMTP omiten la cabeza MTP especulativa; si se desea decodificación especulativa integrada, hay que usar versiones anteriores del repo.
- Se requiere una build reciente de llama.cpp que reconozca el pre-tokenizador `qwen4`; el backend b12722 falla al cargar el vocabulario.
- Los tests de macOS se realizaron con modelos sintéticos reducidos, no con el modelo completo.
- La evaluación de fidelidad se limita a KLD sobre ventanas de texto multilingüe; no cubre tareas multimodales ni de razonamiento de forma exhaustiva en la información proporcionada.
- Riesgo de alucinación y sesgos propios del modelo base: no documentados en la ficha.
- Licencia Apache 2.0 del modelo base; las variantes "Uncensored" en repo separado pueden tener características distintas y se recomienda revisarlas antes de uso comercial.
- Algunos enlaces de la model card apuntan a variantes antiguas (por ejemplo, referencias a Qwen3.8-27B en imágenes y botones) y a un servicio externo de API (aimlapi.com) con su propia política de privacidad y términos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Atomic Chat (web): https://atomic.chat/
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X / Twitter: https://x.com/atomic_chat_hq
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit
- Variante Uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Colección Qwen4: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/88405c1afe4557e6e90e078650d94d61a3a568aa
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
