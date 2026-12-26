# Hoedhud/GNNM_bumblecore_300m

## Resumen
GNNM-BumbleCore-300M es un modelo de generacion de texto de tipo decoder-only Transformer, desarrollado por el autor Hoedhud dentro del ecosistema GajahMada AI. Forma parte de la familia GajahMada Neural Network Model (GNNM) y se presenta como un modelo ligero entrenado desde cero, orientado a un ecosistema de inteligencia distribuida y "soberana" con integracion en componentes propios como GUNE, GDPACS, AWI, RAG hibrido y memoria persistente de cinco niveles.

El modelo tiene 303,35 millones de parametros entrenables, 24 capas, dimension oculta de 1.024 y una longitud de contexto de 2.048 tokens. Usa Grouped-Query Attention (16 cabezas de consulta y 4 de clave/valor), normalizacion Pre-Norm RMSNorm, codificacion posicional RoPE y SwiGLU en el bloque feed-forward. Su vocabulario es de 32.000 tokens con un tokenizador BPE byte-level propio (gnnm-bpe-v1).

Es relevante ahora porque se publica bajo licencia Apache-2.0, con pesos en safetensors y PyTorch nativo, y porque su model card documenta un conjunto amplio de datasets de entrenamiento que incluye corpus multilingues del sudeste asiatico, matematicas, ciberseguridad, OSINT, turismo y criptografia post-cuantica. No obstante, el propio autor lo etiqueta como experimental y advierte de que no es compatible con el formato AutoModel estandar de Hugging Face transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado (GNNM) |
| Parametros totales | 303.350.784 (303,35 M) entrenables; 336.118.784 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | id, en, ms, jv, su (indonesio, ingles, malayo, javanes, sundanés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y PyTorch nativo (model.pt) |

Especificaciones adicionales declaradas en la model card: 24 capas, dimension oculta 1.024, atencion Grouped-Query con 16 cabezas de consulta y 4 de clave/valor, dimension feed-forward 2.816, normalizacion Pre-Norm RMSNorm, RoPE, MLP SwiGLU, vocabulario de 32.000 tokens con tokenizador gnnm-bpe-v1 (BPE byte-level sin perdida). Tamano del repositorio en el Hub: 96,5 GB.

## Arquitectura y entrenamiento
La arquitectura es un Transformer decoder-only implementado de forma nativa en la libreria gajahmada-gnnm, no en transformers. Cada bloque decoder aplica Pre-Norm RMSNorm, atencion con RoPE y Grouped-Query Attention (16 cabezas Q / 4 KV), conexion residual, otra Pre-Norm RMSNorm y una capa feed-forward SwiGLU de dimension 2.816. El tokenizador es un BPE byte-level propio con vocabulario de 32.000 entradas.

El entrenamiento se declara desde cero y con procedencia documentada mediante artifact_manifest.json, aunque la model card no detalla el numero total de tokens ni la composicion exacta de mezclas o proporciones. Los datasets listados incluyen HuggingFaceFW/fineweb-2, allenai/c4, community-datasets/id_newspapers_2018, HuggingFaceFW/fineweb-edu, aisingapore/SEA-PILE-v1, aisingapore/kalahi, HuggingFaceTB/finemath, openai/gsm8k, theelderemo/pentesting-explanations, ahmedselhady/IndoMMLU, google-research-datasets/tydiqa, AYI-NEDJIMI/post-quantum-crypto-en, Neura-parse/quantum-cryptography-and-post-quantum-security, Neura-parse/quantum-computing, Neura-parse/fault-tolerant-quantum-computing, aab20abdullah/OSINT, Ghongha007/ai-for-osint, LorthGyu/indonesian-tourism, nuhmanpk/cybersecurity-controls-instructions, Hoedhud/datasets-tourism y Hoedhud/bitcoin-bips. No se indica si hubo RLHF, DPO u otras etapas de alineacion, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto autoregresiva en cinco idiomas declarados: indonesio, ingles, malayo, javanes y sundanés.
- Razonamiento y matematicas basicas, con presencia de finemath y gsm8k en el conjunto de entrenamiento.
- Conocimiento especializado en ciberseguridad, pentesting, OSINT, controles de seguridad, criptografia post-cuantica, computacion cuantica y tolerancia a fallos cuantica, segun los datasets incluidos.
- Contenido sobre turismo indonesio y sobre BIPs de Bitcoin, por los datasets LorthGyu/indonesian-tourism, Hoedhud/datasets-tourism y Hoedhud/bitcoin-bips.
- Comprension lectora y respuesta a preguntas multilingue, con tydiqa e IndoMMLU en el entrenamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales como modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Generacion de texto multilingue en el sudeste asiatico: el modelo cubre indonesio, malayo, javanes y sundanés con un contexto de 2.048 tokens, adecuado para resumenes, respuestas y redaccion breve en esos idiomas.
- Asistencia en ciberseguridad y pentesting: los datasets de pentesting-explanations y cybersecurity-controls-instructions permiten usar el modelo para explicar conceptos, redactar notas tecnicas o generar borradores de procedimientos, siempre con revision humana.
- Apoyo a tareas OSINT: con los datasets de OSINT incluidos, el modelo puede redactar informes exploratorios o resumir fuentes abiertas dentro de un pipeline de analisis.
- Divulgacion de criptografia post-cuantica y computacion cuantica: los corpus especificos permiten generar explicaciones introductorias o material didactico sobre estos temas.
- Contenido turistico en indonesio: los datasets de turismo permiten generar descripciones de destinos, itinerarios y material promocional en indonesio.
- Educacion y matemeticas basicas: con finemath y gsm8k en el entrenamiento, el modelo puede resolver problemas aritmeticos sencillos y explicar pasos, util en tutoria automatizada de nivel basico.
- Integracion en el ecosistema GajahMada: el modelo esta pensado para servirse mediante BumbleCore Inference Server y combinarse con AWI, RAG hibrido y memoria persistente para respuestas aumentadas con recuperacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y KV cache; en FP16/BF16 alrededor de 0,6 GB de pesos.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 0,3 GB de pesos; con 4 bits, alrededor de 0,15 GB, aunque los tipos de cuantizacion no estan documentados.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y tambien en A100 o H100 si se despliega en infraestructura de servidor.
- Cabe en GPU consumer: si, dado el tamano de 303,35 M de parametros y el contexto de 2.048 tokens.
- Opciones de despliegue: la model card indica BumbleCore Inference Server y la implementacion nativa gajahmada-gnnm; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y se advierte explicitamente de que no es un AutoModel estandar de transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad | Notas |
|---|---|---|---|---|---|
| GNNM-BumbleCore-300M | 303,35 M | 2.048 | Apache-2.0 | gajahmada-gnnm (no transformers) | Experimental, multilingue SEA |
| Qwen2.5-0.5B | 0,5 B | 32.768 | Apache-2.0 | transformers, GGUF, vLLM | Ecosistema amplio, benchmarks publicos |
| SmolLM2-360M | 360 M | 8.192 | Apache-2.0 | transformers, GGUF | Enfoque ingles, benchmarks publicos |
| Gemma-2-2B | 2 B | 8.192 | Gemma Terms | transformers, GGUF | Mayor tamano y contexto, licencia no Apache |

La comparativa se basa en caracteristicas publicas conocidas de esos modelos; no hay datos de benchmarks de GNNM-BumbleCore-300M para contrastar rendimiento.

## Limitaciones y advertencias
- Modelo etiquetado como experimental por el propio autor; no se recomienda su uso en produccion sin evaluacion previa.
- Arquitectura y tokenizador personalizados: no es compatible con AutoModel de transformers, lo que limita el uso de herramientas estandar como vLLM, llama.cpp, Ollama o TGI.
- Contexto limitado a 2.048 tokens, insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Cobertura linguistica restringida a cinco idiomas del sudeste asiatico y el ingles; el rendimiento fuera de ese conjunto no esta documentado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados ni evaluaciones de fidelidad.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el despliegue depende de la implementacion nativa gajahmada-gnnm y de la infraestructura del ecosistema GajahMada.
- La model card menciona componentes del ecosistema (AWI, RAG, memoria, GIP/2.0, GDPACS, GUNE, Bitcoin) que no estan contenidos en los pesos; su disponibilidad depende de servicios externos.
- El repositorio ocupa 96,5 GB, muy por encima de lo esperado para un modelo de 303 M, lo que sugiere artefactos adicionales no detallados en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- GajahMada Control Plane: https://gajahmada.vercel.app
