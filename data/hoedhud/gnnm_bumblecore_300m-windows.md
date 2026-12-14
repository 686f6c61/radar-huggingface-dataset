# Hoedhud/GNNM_bumblecore_300m-windows

## Resumen

GNNM-BumbleCore-300M es un modelo de lenguaje decoder-only desarrollado por Hoedhud dentro del ecosistema GajahMada AI, una iniciativa que se presenta como "soberanía de IA" y computación distribuida. Se trata de un modelo pequeño (303,35 millones de parámetros entrenables) construido desde cero con una implementación propia denominada GNNM, que no es compatible con la librería estándar `transformers` de Hugging Face y requiere su propio runtime de inferencia. La versión publicada aquí corresponde a la release 2.9.1 del model card y está orientada a Windows.

El modelo se posiciona como una pieza ligera dentro de una arquitectura mayor que incluye router de conversación, capa de arbitraje de respuestas, búsqueda web (AWI), RAG híbrido con SQLite/BM25/FAISS, memoria persistente en cinco niveles y protocolos de comunicación entre nodos (GIP/2.0, GUNE, GDPACS). Es decir, el modelo en sí es solo el componente generativo de un sistema más amplio.

Su relevancia es limitada y fundamentalmente experimental: cero descargas, cero likes, licencia Apache-2.0, contexto de 2.048 tokens y un vocabulario BPE de 32.000 entradas. Está entrenado principalmente para indonesio, inglés, malayo, javanés y sundanés, con un conjunto de datasets que mezcla texto web general, matemáticas, ciberseguridad, criptografía post-cuántica, OSINT, turismo y BIPs de Bitcoin.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado (GNNM nativo, no compatible con `transformers` AutoModel) |
| Parámetros totales | 303.350.784 (303,35 M entrenables; 336.118.784 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Indonesio (id), inglés (en), malayo (ms), javanés (jv), sundanés (su) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model.safetensors`) y PyTorch nativo (`model.pt`) |

Otros datos técnicos: 24 capas, dimensión oculta 1.024, atención con Grouped-Query Attention (16 cabezas de consulta / 4 cabezas KV), dimensión feed-forward 2.816, normalización Pre-Norm RMSNorm, codificación posicional RoPE, MLP SwiGLU y vocabulario de 32.000 tokens (`gnnm-bpe-v1`, BPE byte-level sin pérdida).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar en su forma (atención GQA, RoPE, RMSNorm pre-norm, SwiGLU) pero implementado en un framework propio llamado GNNM. Esto implica que no se puede cargar con `AutoModelForCausalLM` ni con las herramientas habituales de Hugging Face; requiere el servidor de inferencia BumbleCore o la implementación nativa del repositorio del autor. El tokenizador también es propio (`gnnm-bpe-v1`).

Los datos de entrenamiento declarados abarcan `HuggingFaceFW/fineweb-2`, `allenai/c4`, `id_newspapers_2018`, `fineweb-edu`, `finemath`, `gsm8k`, `tydiqa`, además de datasets muy específicos de pentesting, criptografía post-cuántica, computación cuántica, OSINT, controles de ciberseguridad, turismo indonesio y BIPs de Bitcoin. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF, DPO o SFT. El model card menciona métricas de checkpoint sincronizadas desde un `artifact_manifest.json`, pero no se incluyen en la información disponible.

## Capacidades

- Generación de texto autoregresiva en indonesio, inglés, malayo, javanés y sundanés.
- Razonamiento básico y matemáticas elementales (se declara entrenamiento con GSM8K y FineMath).
- Conocimiento especializado en ciberseguridad, pentesting, OSINT y criptografía post-cuántica, derivado de los datasets incluidos.
- Contenido sobre computación cuántica y tolerancia a fallos cuánticos.
- Dominio de turismo indonesio y de propuestas de mejora de Bitcoin (BIPs).
- Tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el ecosistema GajahMada lo integra en un pipeline con router y arbitraje, pero el modelo por sí solo no declara estas capacidades.
- Capacidades multilingües limitadas a los cinco idiomas indicados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de texto en indonesio y lenguas regionales: el modelo puede producir contenido en id, ms, jv y su, útil para medios locales o administraciones que necesiten texto en javanés o sundanés, aunque con la calidad propia de un modelo de 300 M.
- Asistente técnico de ciberseguridad: dado su entrenamiento con datasets de pentesting y controles de seguridad, puede redactar explicaciones introductorias sobre vulnerabilidades o procedimientos, siempre con revisión humana por el riesgo de alucinación.
- Divulgación sobre criptografía post-cuántica: puede generar resúmenes divulgativos a partir de los datasets cuánticos incluidos, adecuado para material formativo de nivel introductorio.
- Chatbot de turismo indonesio: integrado en el pipeline GajahMada con RAG sobre `indonesian-tourism`, puede responder preguntas sobre destinos, aunque el contexto de 2.048 tokens limita conversaciones largas.
- Exploración de BIPs de Bitcoin: puede resumir o explicar propuestas de mejora a partir de `Hoedhud/bitcoin-bips`, útil como apoyo documental interno.
- Prototipado e investigación de arquitecturas propias: sirve como banco de pruebas para quien quiera estudiar la implementación GNNM, el tokenizador `gnnm-bpe-v1` o el servidor BumbleCore, dado que es un modelo pequeño y de licencia permisiva.
- Experimentación con el ecosistema GajahMada: nodos distribuidos que quieran probar GUNE, GIP/2.0 o el router de conversación pueden usar este checkpoint como modelo de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 303 M de parámetros, en FP16 ocupa aproximadamente 0,6 GB de pesos; en FP32 unos 1,2 GB. El repo pesa 20,2 GB, lo que sugiere artefactos adicionales (checkpoints, `model.pt`, posiblemente estados de entrenamiento) más allá de los pesos finales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutarlo con holgura. Para despliegue en servidor, una T4 o A10 bastan.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM.
- Opciones de despliegue: no se puede usar vLLM, llama.cpp, Ollama ni TGI de forma estándar porque el modelo no es compatible con `transformers`. Requiere el servidor BumbleCore o la implementación nativa del repositorio `hoed/gajahmada-ai`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Compatibilidad | Disponibilidad |
|---|---|---|---|---|---|
| GNNM-BumbleCore-300M | 303 M | 2.048 | Apache-2.0 | Solo runtime GNNM | Hugging Face (0 descargas) |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache-2.0 | `transformers`, GGUF, vLLM | Amplia |
| SmolLM2-360M | 362 M | 8.192 | Apache-2.0 | `transformers`, GGUF, vLLM | Amplia |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache-2.0 | `transformers`, GGUF, vLLM | Amplia |

La comparación es desfavorable en contexto y compatibilidad: los modelos de la misma franja de tamaño ofrecen ventanas de contexto mucho mayores y funcionan con el ecosistema estándar. El valor diferencial de BumbleCore es su integración con GajahMada y su soporte nativo de lenguas indonesias regionales, no su rendimiento bruto.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes: no hay evidencia de uso en producción ni validación independiente.
- No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI; requiere el runtime propietario GNNM, lo que dificulta su integración y auditoría.
- Contexto de solo 2.048 tokens, insuficiente para la mayoría de aplicaciones RAG o conversacionales modernas.
- Riesgo elevado de alucinación por el tamaño reducido del modelo y la mezcla heterogénea de datasets especializados.
- Idiomas limitados a cinco; no cubre castellano ni otras lenguas europeas.
- El model card incluye referencias a servicios de pago, promociones de tokens gratuitos y componentes del ecosistema (GUNE, GDPACS, Bitcoin) que no forman parte de los pesos y no son verificables desde el repositorio.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del runtime GNNM puede introducir restricciones adicionales no especificadas en el model card.
- No se documentan sesgos, composición exacta del dataset ni proceso de alineación; la evaluación de seguridad queda enteramente en manos del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m-windows
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- Panel de control GajahMada: https://gajahmada.vercel.app
