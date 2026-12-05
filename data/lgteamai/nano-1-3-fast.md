# LGTEAMai/Nano-1.3-Fast

## Resumen

Nano-1.3-Fast es un modelo de lenguaje conversacional compacto y bilingüe (inglés y ruso) desarrollado por LGTEAMai. Se trata de un transformer decoder-only con 254 millones de parámetros reales (el autor declara 197 millones en la model card, pero el recuento de safetensors arroja 254.190.720), diseñado para ejecutarse en CPU de portátil o dispositivos de gama móvil. Es la versión instruction-tuned de Nano 1.3 Base, que a su vez continúa el preentrenamiento de Nano 1.2 hasta 12.000 millones de tokens.

El modelo se enmarca en la línea de investigación "AI makes AI" de LGTEAMai, que estudia si los modelos actuales pueden ayudar a construir sus sucesores más pequeños bajo supervisión humana. No es un fine-tune de un modelo de terceros: está entrenado desde cero. Emplea una arquitectura tipo Llama con 16 capas, hidden size 896, 14 cabezas de atención con 2 cabezas key/value (GQA), SwiGLU, RoPE, RMSNorm y embeddings de entrada/salida atados.

Su relevancia radica en su extrema ligereza (0,5 GB en safetensors, ~5 horas de GPU H100 para el preentrenamiento y menos de 20 minutos para el instruction tuning) y en su licencia Apache 2.0, que permite uso comercial sin restricciones. Es un modelo para chat corto y simple, no para tareas donde la corrección factual o aritmética sea crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (layout Llama): 16 capas, hidden 896, 14 cabezas de atencion con 2 KV heads (GQA), SwiGLU (2560), RoPE, RMSNorm, embeddings atados |
| Parametros totales | 254.190.720 (segun safetensors); el autor declara 197 M en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (usada en entrenamiento) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (en el repo GGUF companion) |
| Idiomas soportados | Ingles y ruso (el ingles es algo mas fuerte) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo companion) |

## Arquitectura y entrenamiento

Nano-1.3-Fast es un transformer decoder-only con el layout estándar de Llama: 16 capas, dimensión oculta de 896, 14 cabezas de atención con 2 cabezas key/value (grouped-query attention), feed-forward SwiGLU de 2560, rotary position embeddings (RoPE), RMSNorm y embeddings de entrada/salida atados. El vocabulario es un BPE byte-level de 64.007 tokens (tokenizer Nano LM-2.1). No usa decodificación especulativa, atención lineal ni mecanismos híbridos SSM: es un transformer denso convencional.

El preentrenamiento se realizó sobre texto público en inglés y ruso: FineWeb-Edu y FineWeb-2, Cosmopedia v2, Wikipedia (snapshot ruso de 1 de septiembre de 2026 y snapshot inglés de 2023), FineMath y código de GitHub. La etapa Nano 1.3 continúa el preentrenamiento de Nano 1.2 hasta 12.000 millones de tokens (unas 61 tokens por parámetro). El instruction tuning empleó unas 71.000 conversaciones: 40.000 chats en inglés de SmolTalk, 27.700 chats en ruso de saiga_scored, unas 3.600 muestras de identidad escritas por LGTEAMai y unas 1.600 respuestas factuales cortas (capitales, autores, aritmética pequeña). Se filtraron conversaciones que atribuían al asistente la identidad de otros modelos o empresas. Las conversaciones de más de 1.024 tokens se truncaron en el último turno completo. El cómputo total fue de unas 5 GPU-horas en 2–4 H100 para el preentrenamiento y menos de 20 minutos en una H100 para el instruction tuning, con PyTorch y código de entrenamiento propio.

## Capacidades

- Generación de texto conversacional en inglés y ruso, orientada a turnos cortos y simples.
- Chat multi-turno dentro de la ventana de ~1.000 tokens, con formato `<|system|>`, `<|user|>`, `<|assistant|>` y terminación por `<|end|>`.
- Respuestas factuales cortas (capitales, autores) y aritmética pequeña, aunque con errores frecuentes.
- Identidad propia consistente como "Nano 1.3-Fast-Instruct" gracias al dataset de identidad de LGTEAMai.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Chat de bolsillo en CPU: el modelo cabe en ~0,5 GB en F16 y puede ejecutarse con llama.cpp u Ollama en un portátil sin GPU, sirviendo como asistente conversacional básico offline.
- Prototipado rápido de interfaces de chat: al cargarse con `transformers` estándar y sin código personalizado, permite validar pipelines de conversación y plantillas de prompt en minutos.
- Aplicaciones móviles o embebidas: su tamaño reducido (Q4_K_M por debajo de 200 MB) lo hace apto para integrarse en apps Android/iOS con inferencia local y sin conexión.
- Soporte bilingüe inglés-ruso en atención al cliente de baja complejidad: puede gestionar saludos, preguntas frecuentes y derivaciones dentro de conversaciones cortas, siempre con supervisión humana.
- Generación de texto creativo breve: descripciones, respuestas a cuestionarios o borradores de mensajes en inglés y ruso, donde la corrección factual no sea crítica.
- Filtrado y clasificación ligera de texto: por su bajo coste de inferencia, puede usarse como primer nivel en pipelines de moderación o etiquetado simple antes de modelos mayores.
- Docencia e investigación sobre modelos pequeños: útil para estudiar dinámicas de entrenamiento desde cero (preentrenamiento + SFT) con presupuesto de cómputo mínimo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (0-shot, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| ARC-Easy (test) | accuracy | 39,86 |
| ARC-Challenge (test) | normalized accuracy | 22,35 |
| HellaSwag (validation) | normalized accuracy | 29,79 |
| PIQA (validation) | accuracy | 61,10 |
| SciQ (test) | accuracy | 68,30 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en F16; ~0,3 GB en Q8_0; ~0,2 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entrenó en H100, pero para inferencia basta una GTX 1650, RTX 3050 o superior.
- Cabe en cualquier GPU de consumo e incluso en CPU de portátil y dispositivos móviles de gama media.
- Opciones de despliegue: `transformers` (safetensors), llama.cpp, Ollama y LM Studio (vía el repo GGUF companion), además de text-generation-inference por los tags del repo.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño, se espera inferencia en tiempo real en CPU y muy alta velocidad en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Benchmarks clave |
|---|---|---|---|---|---|
| Nano-1.3-Fast | 254 M | 1.024 | EN, RU | Apache 2.0 | ARC-E 39,86; PIQA 61,10; SciQ 68,30 |
| SmolLM2-135M | 135 M | 8.192 | EN (principalmente) | Apache 2.0 | Resultados publicados por HuggingFace |
| Qwen2.5-0.5B | 494 M | 32.768 | Multilingue (incluye EN, RU) | Apache 2.0 | Resultados publicados por Alibaba |
| TinyLlama-1.1B | 1,1 B | 2.048 | EN (principalmente) | Apache 2.0 | Resultados publicados por la comunidad |

Nano-1.3-Fast compite en la categoría de modelos sub-500M, donde SmolLM2-135M y Qwen2.5-0.5B son las alternativas más directas. Su ventaja es el soporte bilingüe inglés-ruso nativo y su huella mínima; su desventaja es la ventana de contexto de solo 1.024 tokens, muy inferior a la de sus competidores.

## Limitaciones y advertencias

- Modelo muy pequeño: el propio autor advierte que falla con frecuencia en hechos y aritmética; no debe usarse donde la corrección sea crítica.
- Ventana de contexto de solo 1.024 tokens: conversaciones largas se truncan y el modelo pierde coherencia.
- Sesgos conocidos: no documentados explícitamente; al entrenarse con web pública (FineWeb, Wikipedia, GitHub) hereda sesgos de esas fuentes.
- Riesgo de alucinación elevado, especialmente en preguntas factuales fuera del dataset de identidad y respuestas cortas.
- El inglés es más fuerte que el ruso; el rendimiento en otros idiomas no está garantizado.
- La decodificación greedy tiende a bucles; se recomienda muestreo con temperatura 0,6, top-p 0,9, top-k 40 y penalización de repetición 1,1.
- Es imprescindible incluir el system prompt recomendado; sin él el modelo deriva, sobre todo en saludos muy cortos.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero no hay garantías de calidad para producción.
- Discrepancia entre los 197 M declarados en la model card y los 254 M reales en safetensors; conviene verificar el recuento antes de dimensionar despliegues.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/LGTEAMai/Nano-1.3-Fast
- Repositorio GGUF companion: https://huggingface.co/LGTEAMai/Nano-1.3-Fast-GGUF
- Sitio del autor: https://lgteamai.xyz
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Cosmopedia v2 (smollm-corpus): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- GitHub code clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- saiga_scored: https://huggingface.co/datasets/IlyaGusev/saiga_scored
