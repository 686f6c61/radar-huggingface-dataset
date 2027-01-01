# Hoedhud/GNNM_bumblecore_300m

## Resumen
GNNM-BumbleCore-300M es un modelo de lenguaje decoder-only de 303,35 millones de parametros desarrollado por Hoedhud dentro del ecosistema GajahMada Neural Network Model (GNNM), una iniciativa de "IA soberana" y computacion distribuida. Se presenta como el release 2.9.1 de la familia y esta orientado a generacion de texto en indonesio, malayo, javanes, sundanes e ingles, con enfasis en dominio regional del sudeste asiatico y datos especializados de ciberseguridad, OSINT, criptografia post-cuantica, turismo y Bitcoin BIPs.

La arquitectura es un transformer decoder-only nativo de GNNM (no compatible con `AutoModel` de `transformers`), de 24 capas, dimension oculta de 1024, GQA con 16 cabezas de consulta y 4 cabezas KV, FFN SwiGLU de dimension 2816, RMSNorm pre-norm, RoPE y vocabulario BPE de 32.000 tokens. La ventana de contexto es de 2.048 tokens, lo que lo sitúa como un modelo pequeno para despliegue local y tareas acotadas, no para contextos largos.

Su relevancia radica en el caracter abierto (Apache-2.0), su enfasis multilingue regional y su integracion con una pila completa de servicios GajahMada (RAG hibrido, memoria persistente, enrutado, busqueda web validada). No obstante, es un modelo experimental con escasa traccion comunitaria (3 likes), sin benchmarks publicados en la informacion disponible y con una implementacion de inferencia propietaria que limita su uso fuera del ecosistema GajahMada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only custom (GNNM nativo, no compatible con `transformers` AutoModel) |
| Parametros totales | 303.350.784 entrenables (336.118.784 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | id, en, ms, jv, su (indonesio, ingles, malayo, javanes, sundanes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch nativo (`model.pt`) |
| Capas | 24 |
| Dimension oculta | 1.024 |
| Atencion | Grouped-Query Attention (16 cabezas Q / 4 cabezas KV) |
| Dimension FFN | 2.816 |
| Normalizacion | Pre-Norm RMSNorm |
| Codificacion posicional | RoPE |
| MLP | SwiGLU |
| Vocabulario | 32.000 tokens (`gnnm-bpe-v1`, BPE byte-level lossless) |
| Tamano del repositorio | 99,2 GB |
| Libreria | `gajahmada-gnnm` |

## Arquitectura y entrenamiento
El modelo emplea un transformer decoder-only clasico con 24 bloques, cada uno con RMSNorm pre-norm, atencion de consulta agrupada (GQA) con 16 cabezas Q y 4 cabezas KV, RoPE para posiciones, conexiones residuales y MLP SwiGLU de dimension intermedia 2816. El vocabulario es un BPE byte-level lossless de 32.000 tokens (`gnnm-bpe-v1`). La implementacion es propietaria: el autor advierte explicitamente que BumbleCore "NO" usa el formato estandar `AutoModel` de Hugging Face y requiere la implementacion de inferencia GajahMada junto con tokenizer y configuracion compatibles.

Los datos de entrenamiento provienen de una mezcla amplia listada en la model card: web general (`fineweb-2`, `c4`), educativa (`fineweb-edu`), prensa indonesia (`id_newspapers_2018`), paquetes del sudeste asiatico (`SEA-PILE-v1`, `kalahi`), matematicas (`finemath`, `gsm8k`), MMLU indonesio (`IndoMMLU`), QA multilingue (`tydiqa`) y datasets especializados de pentesting, OSINT, criptografia post-cuantica, computacion cuantica, controles de ciberseguridad, turismo indonesio y Bitcoin BIPs. No se especifica el numero total de tokens de entrenamiento, la composicion exacta de la mezcla ni si se aplico RLHF, DPO u otro tipo de alineamiento posterior.

La model card menciona "Training checkpoint metrics" sincronizadas desde un `artifact_manifest.json`, pero dichas metricas no aparecen en la informacion disponible. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o tecnicas de contexto extendido.

## Capacidades
- Generacion de texto autoregresiva en indonesio, ingles, malayo, javanes y sundanes.
- Razonamiento basico y matematicas, con datos de entrenamiento de tipo GSM8K y FineMath (escala de 300M, por lo que el rendimiento esperable es limitado).
- Conocimiento especializado en ciberseguridad, pentesting, controles de seguridad, OSINT y criptografia post-cuantica, gracias a datasets dedicados.
- Conocimiento de dominio regional: turismo indonesio, prensa indonesia (`id_newspapers_2018`) y Bitcoin BIPs.
- Comprension lectora y QA multilingue (datos de entrenamiento TydiQA e IndoMMLU).
- Integracion con la pila GajahMada: RAG hibrido (SQLite/BM25, FAISS opcional), memoria persistente en cinco niveles, enrutado de modelos y validacion de fuentes web mediante el servicio AWI (funcionalidades de la plataforma, no del modelo).
- No se documentan capacidades de vision, audio, tool calling, function calling, uso de agentes ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso
- Atencion al cliente en indonesio y malayo: el modelo puede gestionar conversaciones de pocos turnos en lenguas regionales, aunque la ventana de 2.048 tokens limita el historial; adecuado para respuestas FAQ con RAG que inyecte el contexto recuperado.
- Asistente de turismo local: entrenado con datasets de turismo indonesio (`LorthGyu/indonesian-tourism`, `Hoedhud/datasets-tourism`), puede redactar descripciones de destinos y guias breves para agencias o portales en indonesio.
- Asistente de ciberseguridad y OSINT en entornos educativos: los datos de pentesting, controles de seguridad y OSINT permiten generar explicaciones tecnicas y resumenes de hallazgos, siempre con verificacion humana.
- Chatbot de divulgacion de criptografia post-cuantica y computacion cuantica: util para portales de formacion que necesiten respuestas introductorias sobre BIPs, criptografia PQC o computacion cuantica en ingles e indonesio.
- Clasificacion y resumen de noticias indonesias: con datos de `id_newspapers_2018`, puede resumir articulos cortos o generar titulares, siempre que el texto quepa en 2.048 tokens (fragmentacion necesaria).
- Despliegue en nodos GajahMada para IA soberana: el modelo encaja en la arquitectura GNNM/GUNE/GDPACS como nodo de inferencia local en entornos con restricciones de soberania de datos y sin dependencia de API externas.
- Generacion asistida de codigo basico o scripts: con 300M de parametros, puede producir fragmentos cortos en Python o Bash, aunque no se documenta calidad ni benchmarks; uso recomendado solo como ayuda y con revision.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona metricas de entrenamiento sincronizadas desde un manifiesto, pero no se han incluido valores concretos (MMLU, HumanEval, GSM8K, IndoMMLU u otros) en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 0,7-1 GB para pesos (303M parametros) mas overhead de KV cache; en FP32, alrededor de 1,4 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,4-0,5 GB; en 4 bits: aproximadamente 0,25-0,35 GB (no se publican cuantizaciones oficiales; cifras orientativas).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para FP16; tambien es viable en CPU.
- Despliegue: no es compatible con `transformers` AutoModel; requiere la implementacion nativa GajahMada (`gajahmada-gnnm`) y su servidor de inferencia BumbleCore. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNNM-BumbleCore-300M | 303M (336M segun Hub) | 2.048 | id, en, ms, jv, su | Apache-2.0 | HF + inferencia GajahMada nativa |
| Modelos tipo GPT-2 355M | 355M | 1.024 | mayoritariamente en | MIT/otras | HF, `transformers` estandar |
| Modelos tipo Pythia 410M | 410M | 2.048 | en | Apache-2.0 | HF, `transformers` estandar |
| No disponible | - | - | - | - | - |

Nota: la comparacion con GPT-2 y Pythia se ofrece como referencia de categoria por tamano y contexto; no se dispone de datos comparativos de rendimiento publicados para BumbleCore. Se recomienda no asumir superioridad ni inferioridad sin benchmarks.

## Limitaciones y advertencias
- Modelo experimental: el propio autor lo etiqueta como "experimental" y no hay benchmarks publicados que respalden su calidad.
- Compatibilidad restringida: no funciona con `transformers` AutoModel; requiere la libreria `gajahmada-gnnm` y el tokenizer/vocabulario `gnnm-bpe-v1`. Esto complica la integracion en pipelines estandar.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para documentos largos o conversaciones extensas sin truncado o RAG.
- Riesgo de alucinacion alto esperable en un modelo de 300M sin alineamiento documentado; no se especifica si se aplico RLHF o DPO.
- Idiomas limitados a cinco lenguas (id, en, ms, jv, su); no hay garantia de rendimiento fuera de ellas.
- Sesgos: no se documentan evaluaciones de sesgo ni filtrado de seguridad; los datos web (`fineweb-2`, `c4`) pueden introducir sesgos y contenido no deseado.
- Calidad desigual por dominio: la mezcla incluye datasets muy especializados (OSINT, criptografia post-cuantica, Bitcoin BIPs) que pueden producir respuestas tecnicas pero tambien confabulaciones en dominios adyacentes.
- Licencia Apache-2.0 permite uso comercial, pero el ecosistema GajahMada incluye componentes gated/experimentales (Survival/PoI, integracion Bitcoin) que no forman parte de los pesos y pueden tener condiciones adicionales.
- Tamano del repositorio muy grande (99,2 GB) frente al tamano real de pesos (~0,6 GB en FP16), lo que sugiere artefactos adicionales en el repo; revisar antes de descargar.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia populares.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- Control plane GajahMada: https://gajahmada.vercel.app
