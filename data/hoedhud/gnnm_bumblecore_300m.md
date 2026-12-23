# Hoedhud/GNNM_bumblecore_300m

## Resumen

GNNM-BumbleCore-300M es un modelo de lenguaje decoder-only de 303,35 millones de parámetros entrenado desde cero por el desarrollador Hoedhud para el ecosistema "GajahMada AI", una plataforma de inteligencia distribuida y "soberana" orientada al sudeste asiático. El modelo emplea una implementación nativa propia (librería `gajahmada-gnnm`) con atención de consultas agrupadas (GQA), RoPE, RMSNorm pre-normativa y SwiGLU, con una ventana de contexto de 2.048 tokens y un vocabulario BPE de 32.000 entradas.

Su relevancia radica en ser un experimento de modelo pequeño multilingüe (indonesio, inglés, malayo, javanés y sundanés) con especialización declarada en dominios poco habituales: ciberseguridad, OSINT, criptografía post-cuántica, turismo indonesio y propuestas de mejora de Bitcoin (BIPs). Se distribuye bajo licencia Apache-2.0 y está pensado para integrarse en el stack propietario de GajahMada (router de conversación, RAG híbrido, memoria persistente y orquestación de nodos), no como un modelo autónomo de propósito general.

La model card lo etiqueta explícitamente como experimental y advierte de que no es compatible con `transformers` estándar: requiere la implementación de inferencia de GajahMada y su tokenizador correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado (GNNM) |
| Parametros totales | 303.350.784 entrenables (336.118.784 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican safetensors y PyTorch nativo en precisión completa) |
| Idiomas soportados | Indonesio (id), inglés (en), malayo (ms), javanés (jv), sundanés (su) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model.safetensors`) y PyTorch nativo (`model.pt`) |

Datos arquitectónicos adicionales: 24 capas, dimensión oculta 1.024, dimensión feed-forward 2.816, 16 cabezas de consulta y 4 cabezas KV (GQA), normalización RMSNorm pre-norm, RoPE y MLP SwiGLU. Vocabulario de 32.000 tokens (`gnnm-bpe-v1`, BPE a nivel de byte sin pérdida).

## Arquitectura y entrenamiento

El modelo sigue el diseño estándar de un transformer decoder-only moderno: bloques con RMSNorm pre-normativa, atención GQA con RoPE y MLP SwiGLU. La ratio de cabezas KV (4 frente a 16 de consulta) reduce el coste de memoria de la caché KV, algo relevante para despliegue en GPU de gama media. La implementación es nativa de GajahMada y no usa las clases `AutoModel` de Hugging Face, lo que implica que el formato de configuración y tokenizador son propios.

Los datos de entrenamiento declarados en la model card cubren un conjunto amplio de fuentes: corpus generales y educativos multilingües (FineWeb-2, C4, FineWeb-Edu, SEA-PILE-v1, Kalahi, FineMath), prensa indonesia (id_newspapers_2018), matemáticas (GSM8K, FineMath), evaluación multilingüe (IndoMMLU, TyDiQA) y colecciones muy específicas de ciberseguridad, pentesting, OSINT, criptografía post-cuántica, computación cuántica, controles de seguridad, turismo indonesio y BIPs de Bitcoin. No se indica el número total de tokens de entrenamiento, la composición exacta por porcentaje ni si se aplicaron fases de RLHF, DPO o SFT. Tampoco se documenta ninguna innovación técnica más allá de la arquitectura base.

## Capacidades

- Generación de texto autoregresiva en indonesio, inglés, malayo, javanés y sundanés.
- Razonamiento básico y resolución de problemas matemáticos elementales, con presencia de GSM8K y FineMath en el corpus de entrenamiento.
- Conocimiento especializado declarado en ciberseguridad, pentesting, OSINT, criptografía post-cuántica, computación cuántica tolerante a fallos, controles de seguridad y BIPs de Bitcoin.
- Comprensión lectora multilingüe (TyDiQA) y evaluación de conocimiento en indonesio (IndoMMLU) como parte de los datos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la orquestación de agentes reside en el control plane de GajahMada, no en los pesos.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Asistente de ciberseguridad en indonesio: el modelo puede redactar explicaciones de controles de seguridad y guías de pentesting para equipos locales, aprovechando el corpus específico de seguridad y la ventana de 2.048 tokens para incluir contexto de un informe o checklist.
- Triaje de alertas OSINT: integrado como generador de resúmenes dentro de un pipeline de recolección de fuentes abiertas, con la capa de RAG de GajahMada aportando los documentos recuperados y el modelo redactando la síntesis.
- Atención al cliente en turismo indonesio: respuestas multi-turno sobre destinos, itinerarios y servicios locales, aprovechando el corpus de turismo indonesio y el soporte de malayo, javanés y sundanés para usuarios regionales.
- Explicación educativa de conceptos de criptografía post-cuántica y computación cuántica: el modelo puede generar introducciones divulgativas para desarrolladores, con la advertencia de que un modelo de 303M tiene conocimiento factual limitado y requiere verificación.
- Generación de borradores técnicos sobre BIPs de Bitcoin: ayuda a resumir o reformular propuestas dentro de un flujo de documentación, siempre con revisión humana por el riesgo de alucinación en detalles normativos.
- Clasificación y etiquetado de texto multilingüe del sudeste asiático: al cubrir id, ms, jv y su, puede usarse como componente de preprocesado o enrutado de consultas en un sistema mayor, con coste de inferencia muy bajo.
- Prototipado de pipelines RAG soberanos: como modelo pequeño y Apache-2.0, es adecuado para experimentar con recuperación aumentada y memoria persistente en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,7 GB para pesos (303M parámetros × 2 bytes) más caché KV y activaciones; en la práctica, menos de 2 GB en total para contextos de 2.048 tokens.
- VRAM estimada en FP32: aproximadamente 1,3 GB solo para pesos.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: el modelo no es compatible con `transformers` estándar; requiere la implementación nativa de GajahMada (`gajahmada-gnnm`) o el servidor de inferencia BumbleCore. No hay constancia de conversión a GGUF, por lo que llama.cpp, Ollama y LM Studio no son opciones directas sin una conversión manual. vLLM y TGI tampoco están soportados de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, en una RTX 4090 se esperaría un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| GNNM-BumbleCore-300M | 303M | 2.048 | id, en, ms, jv, su | Apache-2.0 | Solo runtime GajahMada |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingüe (29+) | Apache-2.0 | transformers, GGUF, vLLM |
| SmolLM2-360M | 362M | 8.192 | Principalmente inglés | Apache-2.0 | transformers, GGUF, vLLM |
| Gemma 2 2B | 2.600M | 8.192 | Multilingüe | Gemma Terms | transformers, GGUF, vLLM |

La comparativa se basa en especificaciones públicas de esos modelos; no hay benchmarks del modelo de Hoedhud para comparar rendimiento real. Frente a alternativas del mismo rango, BumbleCore destaca por su cobertura de idiomas regionales indonesios y su especialización temática, pero pierde en longitud de contexto (2.048 frente a 8.192-32.768), en ecosistema de despliegue (no compatible con `transformers` ni GGUF) y en documentación de rendimiento.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como tal y no publica métricas de evaluación, por lo que su calidad real es desconocida.
- Riesgo de alucinación elevado: con 303M parámetros y sin datos de RLHF/DPO documentados, es esperable que invente hechos, cifras y referencias, especialmente en dominios técnicos como criptografía o BIPs.
- Contexto muy corto (2.048 tokens): insuficiente para documentos largos, conversaciones extensas o tareas de razonamiento con muchas etapas.
- Incompatibilidad con el ecosistema estándar: no funciona con `transformers`, vLLM, TGI, llama.cpp ni Ollama sin trabajo adicional de conversión; el despliegue queda atado a la implementación de GajahMada.
- Sesgos potenciales: el corpus incluye prensa indonesia y datasets de la comunidad; no hay evaluación de sesgos publicada.
- Idiomas: cobertura declarada de id, en, ms, jv y su; el rendimiento fuera de esos idiomas no está documentado y probablemente sea pobre.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (algunos como C4 o FineWeb tienen condiciones propias) si se va a redistribuir el modelo en producción.
- Discrepancia en el recuento de parámetros: la model card indica 303,35M entrenables mientras que los metadatos del Hub reportan 336,12M totales; conviene verificar cuál corresponde a los pesos publicados.
- Tamaño del repositorio de 120,7 GB: inusualmente grande para un modelo de 303M, lo que sugiere artefactos adicionales (checkpoints, assets) que deben revisarse antes de descargar.
- La promoción de "token-free" hasta enero de 2027 se refiere al API alojado de GajahMada, no al uso local del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- Control plane de GajahMada: https://gajahmada.vercel.app
