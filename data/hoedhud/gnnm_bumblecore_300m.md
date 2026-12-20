# Hoedhud/GNNM_bumblecore_300m

## Resumen

GNNM-BumbleCore-300M es un modelo de lenguaje decoder-only de tipo Transformer, desarrollado desde cero por Hoedhud dentro del ecosistema GajahMada AI (GajahMada Native Neural Model, release 2.9.1). Con 303,35 millones de parámetros entrenables y una ventana de contexto de 2.048 tokens, está orientado a generación de texto multilingüe con foco en indonesio y lenguas del sudeste asiático (indonesio, inglés, malayo, javanés y sundanés).

El modelo se presenta como una alternativa ligera y de código abierto (licencia Apache-2.0) para despliegues soberanos y distribuidos, con especial énfasis en dominios técnicos como ciberseguridad, OSINT, criptografía post-cuántica, computación cuántica, turismo y especificaciones de Bitcoin. Su arquitectura es una implementación nativa propia (no compatible con AutoModel de `transformers`), lo que obliga a usar la librería `gajahmada-gnnm` para su inferencia.

Es relevante ahora porque propone un modelo pequeño entrenado desde cero sobre un corpus curado de 21 datasets, con licencia permisiva y soporte de despliegue local, en un contexto donde la mayoría de los modelos pequeños disponibles son derivados de familias occidentales o chinas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado (GNNM) |
| Parámetros totales | 303.350.784 (303,35 M) entrenables; 336.118.784 en pesos completos según metadatos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Indonesio (id), inglés (en), malayo (ms), javanés (jv), sundanés (su) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model.safetensors`) y PyTorch nativo (`model.pt`) |

Especificaciones adicionales de arquitectura:

| Parámetro | Valor |
|---|---|
| Capas | 24 |
| Dimensión oculta | 1.024 |
| Atención | Grouped-Query Attention (16 cabezas Q / 4 cabezas KV) |
| Dimensión feed-forward | 2.816 |
| Normalización | Pre-Norm RMSNorm |
| Codificación posicional | RoPE |
| MLP | SwiGLU |
| Vocabulario | 32.000 tokens (`gnnm-bpe-v1`, BPE byte-level sin pérdida) |
| Librería | `gajahmada-gnnm` (no `transformers`) |
| Tamaño del repositorio | 112,7 GB |

## Arquitectura y entrenamiento

BumbleCore-300M es un Transformer decoder-only de 24 bloques con atención Grouped-Query (16 cabezas de consulta y 4 de clave-valor), normalización Pre-Norm RMSNorm, RoPE para codificación posicional y MLP SwiGLU con dimensión intermedia de 2.816. El vocabulario de 32.000 tokens se construyó con un tokenizador BPE byte-level propio denominado `gnnm-bpe-v1`, diseñado para no perder información en la tokenización de lenguas del sudeste asiático.

El entrenamiento se realizó sobre una mezcla de 21 datasets públicos y curados, que incluyen corpus generales multilingües (FineWeb-2, C4, FineWeb-Edu, SEA-PILE-v1, Kalahi, id_newspapers_2018, finemath), datos de razonamiento matemático (GSM8K), evaluación en indonesio (IndoMMLU, TYDIQA) y datasets técnicos especializados en ciberseguridad, pentesting, OSINT, criptografía post-cuántica, computación cuántica tolerante a fallos, controles de seguridad, turismo indonesio y BIPs de Bitcoin. La model card no especifica el número exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF, DPO o instruction tuning.

No se documentan innovaciones técnicas destacadas más allá de la implementación nativa GNNM y el tokenizador propio. La model card menciona métricas de entrenamiento sincronizadas automáticamente desde `artifact_manifest.json`, pero no se publican valores concretos en la información disponible.

## Capacidades

- Generación de texto autoregresiva en indonesio, inglés, malayo, javanés y sundanés.
- Razonamiento matemático básico, apoyado por la inclusión de GSM8K y finemath en el entrenamiento.
- Conocimiento técnico especializado en ciberseguridad, OSINT, pentesting, criptografía post-cuántica y computación cuántica.
- Conocimiento de dominio sobre turismo indonesio y especificaciones Bitcoin (BIPs).
- Comprensión lectora y respuesta a preguntas en indonesio (entrenado con IndoMMLU y TYDIQA).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).
- No se documenta soporte de agentes multi-paso, visión, audio ni otras modalidades.
- La model card no confirma capacidades de instruction following ni de conversación multi-turno.

## Casos de uso

- Asistente técnico en ciberseguridad para equipos locales: el modelo incorpora datasets de pentesting, controles de seguridad y OSINT, por lo que puede responder consultas sobre procedimientos y conceptos en inglés e indonesio sin salir de un despliegue on-premise.
- Chatbot de atención al ciudadano en Indonesia: con 2.048 tokens de contexto y entrenamiento en indonesio, javanés y sundanés, puede gestionar consultas informativas en lenguas regionales en aplicaciones de gobierno digital o turismo.
- Soporte turístico regional: los datasets de turismo indonesio permiten construir un asistente de información turística para destinos locales, integrado en portales o apps móviles de bajo coste computacional.
- Educación y divulgación en criptografía post-cuántica y computación cuántica: el modelo puede explicar conceptos básicos de estos dominios en inglés e indonesio, útil para materiales formativos o talleres.
- Procesamiento de documentación técnica de Bitcoin: gracias al dataset de BIPs, puede resumir y responder preguntas sobre propuestas de mejora de Bitcoin en entornos de desarrollo.
- Prototipado rápido de pipelines de generación de texto en entornos con recursos limitados: al ser un modelo de 300 M con licencia Apache-2.0, es adecuado para experimentación académica y pruebas de concepto en GPUs de consumo.
- Evaluación comparativa de modelos pequeños multilingües: su naturaleza experimental y su tokenizador propio lo convierten en un caso de estudio para investigar el impacto del tokenizador y la mezcla de datos en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,7 GB solo para pesos (303 M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 1 y 2 GB para contexto completo de 2.048 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,4 GB para pesos; en 4 bits, alrededor de 0,2 GB (no se documentan formatos de cuantización soportados oficialmente).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU con suficiente RAM.
- Opciones de despliegue: la model card indica que requiere la implementación nativa GajahMada (`gajahmada-gnnm`) y el tokenizador/configuración correspondientes; no es compatible con `transformers` AutoModel. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| GNNM-BumbleCore-300M | 303,35 M | 2.048 | id, en, ms, jv, su | Apache-2.0 | Librería propia `gajahmada-gnnm` |
| Qwen2.5-0.5B | ~494 M | 32.768 | Multilingüe (29+) | Apache-2.0 | `transformers`, GGUF, vLLM |
| SmolLM2-360M | ~362 M | 8.192 | Principalmente inglés | Apache-2.0 | `transformers`, GGUF, vLLM |
| Gemma 2 2B | ~2,6 B | 8.192 | Multilingüe | Gemma Terms | `transformers`, GGUF |

BumbleCore-300M se posiciona en la franja de modelos sub-500M, con la particularidad de estar especializado en lenguas del sudeste asiático y dominios técnicos concretos, pero con una ventana de contexto notablemente más corta (2.048 tokens) y sin compatibilidad con el ecosistema estándar de inferencia. Los modelos comparables de Qwen y SmolLM ofrecen contextos mucho mayores y despliegue estándar, a cambio de menor especialización regional.

## Limitaciones y advertencias

- Modelo marcado como experimental por el propio autor; no hay evidencia publicada de evaluación rigurosa.
- Ventana de contexto muy limitada (2.048 tokens), insuficiente para tareas de razonamiento largo, RAG con documentos extensos o conversaciones multi-turno prolongadas.
- No es compatible con `transformers` AutoModel, lo que restringe el ecosistema de herramientas disponibles (vLLM, TGI, llama.cpp, Ollama no están documentados).
- El repositorio ocupa 112,7 GB, muy por encima de lo esperable para un modelo de 300 M, lo que sugiere artefactos adicionales no detallados; conviene revisar antes de descargar.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en dominios técnicos especializados donde el corpus puede ser limitado.
- Sesgos potenciales derivados de la mezcla de datasets: predominancia de contenido indonesio y de fuentes web no filtradas (C4, FineWeb-2).
- No se documenta instruction tuning ni alineación (RLHF/DPO), por lo que el modelo puede requerir prompting cuidadoso para tareas conversacionales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con la etiqueta experimental.
- La model card menciona servicios de pago y una promoción de tokens gratuitos hasta enero de 2027 en la API alojada; dichos términos son del proveedor y no afectan a la licencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- GajahMada Control Plane: https://gajahmada.vercel.app
