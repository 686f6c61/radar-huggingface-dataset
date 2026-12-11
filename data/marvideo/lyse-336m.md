# Marvideo/Lyse-336M

## Resumen

Lyse-336M es un modelo de lenguaje causal (decoder-only) entrenado desde cero por el desarrollador independiente Marvideo. Se trata de un modelo compacto de aproximadamente 336 millones de parámetros, con 24 capas, dimensión de modelo de 1024 y 16 cabezas de atención, diseñado principalmente para el idioma francés aunque con cierto soporte de inglés. Su relevancia radica en ser un ejercicio de entrenamiento from-scratch completamente abierto, con pesos publicados bajo licencia Apache 2.0, lo que permite su inspección, modificación y uso comercial sin restricciones.

El modelo se distribuye en dos checkpoints: una versión base preentrenada sobre Wikipedia en francés e inglés, y una versión instruct ajustada con datasets de instrucciones en francés, conversación y código. Utiliza un tokenizador basado en camembert-base (SentencePiece Unigram, 32013 tokens) con tokens adicionales de ChatML, y una arquitectura personalizada implementada en `model.py` que no depende de las clases estándar de `transformers`.

La ventana de contexto es de solo 512 tokens con posiciones aprendidas no extrapolables, lo que limita su uso a tareas de contexto corto. Es un modelo adecuado para experimentación, prototipado ligero y despliegue en hardware muy modesto, no para aplicaciones de producción que requieran razonamiento complejo o ventanas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, implementación personalizada (`CausalTransformerModel`) |
| Parametros totales | ~336M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (posiciones aprendidas, no extrapolable) |
| Tipos de cuantizacion | no disponible (solo se publican checkpoints en PyTorch) |
| Idiomas soportados | Francés (principal), inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`causal_transformer.pt`, `causal_transformer_instruct.pt`) |

Detalles adicionales de arquitectura: 24 capas, `d_model=1024`, 16 cabezas de atención, feed-forward de 4096, embeddings de entrada y salida ligados (weight tying). Tokenizador camembert-base (SentencePiece Unigram, 32013 tokens + tokens ChatML en la versión instruct; vocab=32005 en la base).

## Arquitectura y entrenamiento

Lyse-336M es un transformer causal decoder-only de tipo denso, con atención multi-cabeza estándar y posiciones aprendidas (no RoPE ni ALiBi), lo que explica que el contexto quede fijado en 512 tokens y no sea extrapolable a secuencias más largas. El modelo emplea weight tying entre los embeddings de entrada y la proyección de salida, una decisión habitual en modelos pequeños para reducir parámetros. La implementación es propia (`model.py` + `config.py`), no basada en `transformers`, lo que implica que no se puede cargar con `AutoModelForCausalLM`.

El preentrenamiento se realizó sobre un corpus compuesto por Wikipedia en francés e inglés en texto completo sin truncar, con precisión mixta bf16 y gradient checkpointing. La model card no especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La versión instruct se ajustó con datasets adicionales: `FreedomIntelligence/alpaca-gpt4-french`, `kloodia/alpaca_french`, `HuggingFaceH4/ultrachat_200k`, `iamtarun/python_code_instructions_18k_alpaca`, además de `HuggingFaceFW/fineweb-2` y `HuggingFaceFW/fineweb-edu`. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento explícitos.

## Capacidades

- Generación de texto causal en francés e inglés.
- Conversación multi-turno mediante formato ChatML (versión instruct).
- Seguimiento de instrucciones básicas, entrenado con datasets Alpaca en francés.
- Generación de código sencillo, gracias al dataset de instrucciones de Python.
- Capacidad limitada de razonamiento y matemáticas, sin datos publicados que la cuantifiquen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Multilingüismo limitado a francés e inglés; no se documentan otros idiomas.

## Casos de uso

- Prototipado de asistentes conversacionales en francés: la versión instruct puede mantener diálogos de pocos turnos usando el formato ChatML, adecuada para demos y pruebas de concepto con presupuesto de hardware mínimo.
- Generación de texto de relleno o borradores en francés: útil para tareas de redacción asistida de párrafos cortos donde la ventana de 512 tokens sea suficiente.
- Experimentación académica con entrenamiento from-scratch: al publicarse pesos, tokenizador y código de arquitectura, sirve como base para estudiar dinámicas de entrenamiento en modelos pequeños.
- Fine-tuning ligero sobre dominios específicos: sus 336M de parámetros permiten ajuste completo o LoRA en una única GPU de consumo, por ejemplo para clasificación de texto o generación especializada en francés.
- Generación de código elemental en Python: el ajuste con instrucciones de código permite autocompletar fragmentos simples, aunque no debe emplearse en pipelines de producción críticos.
- Despliegue en entornos con recursos muy limitados: cabe en CPU o en GPUs de gama baja, lo que lo hace apto para aplicaciones embebidas o educativas donde el coste de inferencia es determinante.
- Evaluación comparativa de tokenizadores: al usar camembert-base, permite estudiar el impacto del tokenizador francés en tareas downstream frente a modelos con tokenizadores multilingües más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,7 GB solo para pesos (336M × 2 bytes), más overhead de activaciones y caché KV; en la práctica, alrededor de 1-2 GB.
- VRAM estimada en fp32: aproximadamente 1,4 GB para pesos, más overhead; en torno a 2-3 GB en total.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, T4, L4 o superiores son más que suficientes. A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 4 GB en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al usar una arquitectura personalizada no estándar, no es compatible directamente con vLLM, TGI, llama.cpp u Ollama sin conversión previa. El despliegue requiere cargar el `state_dict` con el código `model.py` del repositorio y ejecutar inferencia con PyTorch.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la implementación personalizada, pero por tamaño se espera un throughput alto en GPU moderna para secuencias de hasta 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / ecosistema |
|---|---|---|---|---|---|
| Lyse-336M | ~336M | 512 | fr, en | Apache 2.0 | PyTorch custom, no `transformers` |
| SmolLM-360M | ~360M | 2048 | en (principalmente) | Apache 2.0 | `transformers`, GGUF, amplio soporte |
| Qwen2.5-0.5B | ~500M | 32768 | multilingüe | Apache 2.0 | `transformers`, GGUF, vLLM, Ollama |
| TinyLlama-1.1B | ~1,1B | 2048 | en (principalmente) | Apache 2.0 | `transformers`, GGUF, amplio soporte |

Lyse-336M se diferencia por su enfoque explícito en francés y por su naturaleza from-scratch con código propio, lo que limita su interoperabilidad frente a alternativas integradas en el ecosistema `transformers`. Su contexto de 512 tokens es notablemente inferior al de SmolLM-360M (2048) o Qwen2.5-0.5B (32768). No se dispone de datos de rendimiento comparativo para Lyse-336M.

## Limitaciones y advertencias

- Ventana de contexto muy corta (512 tokens) con posiciones aprendidas no extrapolables; no admite entradas más largas sin degradación severa.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas, propio de un modelo de 336M entrenado con un corpus limitado (Wikipedia).
- Sesgos potenciales derivados del corpus de Wikipedia y de los datasets de instrucciones; no se documenta ninguna mitigación.
- Idiomas limitados a francés e inglés; el rendimiento en castellano no está garantizado ni documentado.
- Arquitectura personalizada no compatible con `transformers`, vLLM, TGI, llama.cpp u Ollama sin trabajo de conversión; esto complica el despliegue en producción.
- No se documentan el número de tokens de entrenamiento, la composición exacta del dataset ni las fases de alineación (RLHF/DPO), lo que dificulta evaluar su calidad de forma rigurosa.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de benchmarks y de garantías de calidad desaconseja su uso en producción sin una evaluación previa exhaustiva.
- El repositorio ocupa 11,1 GB, lo que sugiere la presencia de múltiples checkpoints y artefactos; conviene revisar el contenido antes de descargarlo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marvideo/Lyse-336M
- Tokenizador de referencia camembert-base: https://huggingface.co/camembert-base
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Alpaca GPT4 francés: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-french
- Dataset Alpaca francés: https://huggingface.co/datasets/kloodia/alpaca_french
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset instrucciones de código Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
