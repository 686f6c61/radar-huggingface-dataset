# Hoedhud/GNNM_bumblecore_300m

## Resumen

GNNM-BumbleCore-300M es un modelo de lenguaje decoder-only de 303,35 millones de parametros entrenables, desarrollado por el autor Hoedhud dentro del ecosistema "GajahMada AI". Se presenta como un modelo de pesos abiertos orientado a generacion de texto, con enfasis en bahasa indonesia y otras lenguas del sudeste asiatico (malayo, javanes, sundanés) junto con inglés. Emplea una arquitectura Transformer nativa propia (GNNM) que no es compatible con `AutoModel` de Hugging Face `transformers`, sino con la libreria `gajahmada-gnnm`.

El modelo se publica bajo licencia Apache-2.0 y esta etiquetado como experimental. Su relevancia radica en ser una propuesta de "soberania IA" con entrenamiento declarado desde cero sobre una mezcla amplia de datasets publicos: corpora web multilingues (fineweb-2, C4), educativos, matematicos (finemath, gsm8k), turisticos, ciberseguridad, OSINT, criptografia post-cuantica, computacion cuantica y BIPs de Bitcoin.

Segun los metadatos del Hub, el repositorio ocupa 161,1 GB y acumula 7.938 descargas, aunque el modelo pesa en parametros solo 336,1 millones (frente a los 303,35 M "entrenables" declarados en la model card). Esta discrepancia, junto con el caracter experimental y la falta de benchmarks publicados, debe tenerse muy en cuenta antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only nativo (GNNM, implementacion propia no compatible con transformers AutoModel) |
| Parametros totales | 336.118.784 (metadatos Hub) / 303.350.784 entrenables (model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id), ingles (en), malayo (ms), javanes (jv), sundanés (su) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model.safetensors`) y PyTorch nativo (`model.pt`) |
| Capas | 24 |
| Dimension oculta | 1.024 |
| Atencion | Grouped-Query Attention, 16 cabezas Q / 4 cabezas KV |
| Dimension feed-forward | 2.816 |
| Normalizacion | Pre-Norm RMSNorm |
| Codificacion posicional | RoPE |
| MLP | SwiGLU |
| Vocabulario | 32.000 (tokenizer `gnnm-bpe-v1`, BPE a nivel de byte sin perdida) |
| Libreria de inferencia | `gajahmada-gnnm` |
| Tamano del repositorio | 161,1 GB |
| Descargas / likes | 7.938 / 3 |
| Fecha de creacion / actualizacion | 2026-11-27 / 2026-12-28 |

## Arquitectura y entrenamiento

BumbleCore-300M es un Transformer decoder-only clasico de la familia GPT, con 24 bloques, dimension oculta de 1.024, atencion GQA (16 cabezas de consulta y 4 de clave-valor), MLP SwiGLU de dimension 2.816, RMSNorm pre-norm y embeddings posicionales rotatorios (RoPE). El vocabulario es de 32.000 tokens con un tokenizador BPE a nivel de byte propio (`gnnm-bpe-v1`). La ventana de contexto es corta, de 2.048 tokens.

La model card declara una mezcla de datos muy variada: `HuggingFaceFW/fineweb-2`, `allenai/c4`, `HuggingFaceFW/fineweb-edu`, `aisingapore/SEA-PILE-v1`, `aisingapore/kalahi`, `community-datasets/id_newspapers_2018` y `HuggingFaceTB/finemath` como fuentes generalistas; y datasets especializados de matematicas (`openai/gsm8k`), evaluacion indonesia (`ahmedselhady/IndoMMLU`), QA multilingue (`google-research-datasets/tydiqa`), turismo (`LorthGyu/indonesian-tourism`, `Hoedhud/datasets-tourism`), ciberseguridad (`theelderemo/pentesting-explanations`, `nuhmanpk/cybersecurity-controls-instructions`), OSINT (`aab20abdullah/OSINT`, `Ghongha007/ai-for-osint`), criptografia post-cuantica (`AYI-NEDJIMI/post-quantum-crypto-en`, `Neura-parse/quantum-cryptography-and-post-quantum-security`), computacion cuantica (`Neura-parse/quantum-computing`, `Neura-parse/fault-tolerant-quantum-computing`) y BIPs de Bitcoin (`Hoedhud/bitcoin-bips`).

No se indica el numero total de tokens vistos, la composicion porcentual de cada dataset ni si hubo fases de ajuste fino (RLHF, DPO, SFT). La model card indica que las metricas del checkpoint se sincronizan automaticamente desde un `artifact_manifest.json` de procedencia, pero no publica dichas metricas en el texto disponible. Tampoco se documenta ninguna tecnica de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en indonesio, ingles, malayo, javanes y sundanés.
- Razonamiento basico y matematicas elementales, apoyado en datasets como finemath y GSM8K (sin datos publicados de rendimiento).
- Dominio especializado declarado en ciberseguridad ofensiva/defensiva, OSINT, criptografia post-cuantica, computacion cuantica y especificaciones Bitcoin BIPs.
- Comprension y respuesta sobre turismo y contenidos de Indonesia.
- No se documenta soporte nativo de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso estructurado.
- Sin capacidad de vision, audio ni modo de pensamiento explicito.
- No compatible con la API estandar de `transformers` (`AutoModel`, `AutoTokenizer`): requiere la libreria `gajahmada-gnnm` y configuracion/tokenizer propios.

## Casos de uso

- Atencion al cliente en bahasa indonesia: el modelo puede gestionar turnos cortos con un contexto de 2.048 tokens, suficiente para FAQs, gestion de pedidos y triaje; su tamano de 300 M permite ejecucion en CPU y latencia baja en entornos con recursos limitados.
- Asistente de documentacion interna en ciberseguridad: aprovechando los datasets de pentesting y controles de seguridad, puede generar explicaciones y guias de configuracion para equipos internos, revisadas por un analista.
- Generacion de contenidos turisticos locales: el modelo fue entrenado con datasets especificos de turismo indonesio, por lo que encaja en la redaccion de fichas de destino, itinerarios y descripciones en varios idiomas del archipielago.
- Tutor de matematicas de nivel escolar: con contexto corto y un vocabulario centrado en ingles e indonesio, sirve para resolver y explicar problemas basicos en entornos educativos con despliegue local.
- Clasificacion y etiquetado de textos multilingues del sudeste asiatico: al cubrir id, ms, jv y su, puede integrarse en pipelines de moderacion o enriquecimiento de datos para corpus regionales.
- Base para fines-tuning experimental en dominios especializados (criptografia post-cuantica, computacion cuantica, BIPs): su licencia Apache-2.0 y su tamano lo hacen asequible para investigacion academica con GPU unica.
- Prototipado de chatbots en entornos con restricciones de conectividad: el formato safetensors y PyTorch permite cargarlo en local sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de metricas de checkpoint sincronizadas desde `artifact_manifest.json`, pero no se incluyen valores de MMLU, HumanEval, GSM8K u otros en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp16 para 336 M de parametros, alrededor de 0,7 GB en 4-bit y menos de 1 GB en cuantizacion de 8-bit. Cabe destacar que no se ofrecen ficheros GGUF ni cuantizaciones publicadas, por lo que habria que cuantizar manualmente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 3060, T4). Para entrenamiento o fine-tuning, una RTX 4090 (24 GB) es suficiente; A100 o H100 no son necesarias.
- Cabe en GPU de consumo: si, incluidas integradas con al menos 4 GB de memoria unificada; tambien en CPU con 8-16 GB de RAM.
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI. El autor indica explicitamente el uso de la libreria nativa `gajahmada-gnnm` y de un servidor de inferencia propio ("BumbleCore Inference Server") o un gateway HTTPS remoto.
- Latencia y throughput: no disponible. Por tamano y contexto (2.048 tokens) cabe esperar decenas de tokens por segundo en GPU de consumo, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad con transformers | Disponibilidad |
|---|---|---|---|---|---|
| GNNM-BumbleCore-300M | 303-336 M | 2.048 | Apache-2.0 | No (libreria `gajahmada-gnnm`) | Hugging Face, experimental |
| Gemini Nano / Gemma 2B | 2.000 M | 8.192 | Gemma Terms | Si | Hugging Face / google.ai |
| Qwen2-0.5B | 500 M | 32.768 | Apache-2.0 | Si | Hugging Face |
| SmolLM2-360M | 360 M | 2.048 | Apache-2.0 | Si | Hugging Face |

Frente a los tres modelos de referencia, BumbleCore-300M ofrece un foco regional (indonesio y lenguas del sudeste asiatico) y un conjunto de dominios especializados que los modelos genericos no cubren de serie. En contrapartida, su ecosistema de inferencia es propietario, la ventana de contexto es corta (2.048 tokens) y la disponibilidad de cuantizaciones y de benchmarks es inexistente, lo que dificulta su comparacion objetiva.

## Limitaciones y advertencias

- Caracter experimental: la propia model card se etiqueta como "experimental" y no ofrece datos de evaluacion publicados. No debe usarse en produccion sin una evaluacion interna exhaustiva.
- Incompatibilidad con `transformers`: no funciona con `AutoModel`/`AutoTokenizer`; requiere la libreria `gajahmada-gnnm`, poco conocida y sin adoption demostrada.
- Contexto corto (2.048 tokens): impide dialogos largos, RAG con muchos pasajes o tareas de resumen extenso.
- Tamano del repositorio: 161,1 GB para un modelo de 336 M de parametros resulta anormalmente grande, lo que sugiere artefactos adicionales (checkpoints, datasets, pruebas). Conviene auditar el contenido antes de descargarlo.
- Discrepancia de parametros: la model card declara 303,35 M entrenables, mientras que los metadatos del Hub reportan 336,1 M totales. No se explica la diferencia.
- Riesgo de alucinacion elevado: un modelo de 300 M con mezcla de datasets especializados de baja calidad o procedencia mixta tiende a confabular, especialmente en ciberseguridad, OSINT y criptografia. No sustituye a un analista humano en estos dominios.
- Sesgos y cobertura limitada: los datos se concentran en Indonesia e ingles, con escaso soporte para espanol u otras lenguas europeas. Probables sesgos derivados de C4, fineweb-2 y fuentes de prensa indonesia.
- Entrenamiento y procedencia no verificados: no se documentan tokens vistos, hiperparametros, cronologia de entrenamiento ni fases de ajuste. La "soberania IA" y el "entrenamiento colaborativo distribuido" se citan como parte del ecosistema sin evidencia tecnica en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar el cumplimiento de las licencias de los datasets de origen (C4, fineweb, GSM8K, entre otros) si se reentrena o publica una derivacion.
- Aviso de disponibilidad de la API: la gratuidad de tokens hasta el 11 de enero de 2027 anunciada en la model card corresponde a un servicio externo (GajahMada AI) y no cubre el uso local del modelo.
- Ecosistema dependiente del proyecto GajahMada (GUNE, GDPACS, AWI, memoria persistente de cinco niveles, Bitcoin): estas capacidades residen en servicios del ecosistema, no en los pesos, y no deben asumirse al cargar solo el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- GajahMada Control Plane: https://gajahmada.vercel.app
- Libreria de inferencia: `gajahmada-gnnm` (referenciada en la model card, sin URL directa disponible)
- Datasets citados (principales): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/aisingapore/SEA-PILE-v1, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/ahmedselhady/IndoMMLU, https://huggingface.co/datasets/google-research-datasets/tydiqa
- Paper, blog y demos: no disponible
