# Hoedhud/GNNM_bumblecore_300m

## Resumen

GNNM-BumbleCore-300M es un modelo de lenguaje decoder-only de 303,35 millones de parametros entrenado desde cero por Hoedhud dentro del ecosistema GajahMada AI, un proyecto de "IA soberana" orientado a inteligencia distribuida con nodos independientes. Emplea una arquitectura Transformer personalizada con Grouped-Query Attention, RoPE, RMSNorm y SwiGLU, con una ventana de contexto de 2.048 tokens y un vocabulario BPE de 32.000 tokens. No es compatible con el formato AutoModel de Hugging Face `transformers`: requiere la implementacion nativa GNNM y su tokenizer correspondiente.

El modelo esta orientado a indonesio, ingles, malayo, javanes y sondanes, con un enfasis claro en contenido tecnico especializado: ciberseguridad, OSINT, criptografia post-cuantica, computacion cuantica, turismo indonesio y BIPs de Bitcoin. Su relevancia actual radica en ser un ejemplo de modelo pequeno (clase 300M) entrenado de forma independiente con un stack propio, publicado bajo Apache-2.0 y con pesos en safetensors, lo que lo hace inspeccionable y desplegable en hardware modesto. El propio autor lo etiqueta como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado (GNNM), con Grouped-Query Attention, RoPE, Pre-Norm RMSNorm y SwiGLU |
| Parametros totales | 303.350.784 (303,35M) segun model card; 336.118.784 segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id), ingles (en), malayo (ms), javanes (jv), sondanes (su) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`model.safetensors`) y PyTorch nativo (`model.pt`) |
| Capas | 24 |
| Dimension oculta | 1.024 |
| Cabezas de atencion | 16 query heads / 4 KV heads (GQA) |
| Dimension feed-forward | 2.816 |
| Vocabulario | 32.000 tokens (`gnnm-bpe-v1`, BPE byte-level sin perdida) |
| Libreria | `gajahmada-gnnm` (no compatible con `transformers` AutoModel) |

## Arquitectura y entrenamiento

El modelo sigue un diseno Transformer decoder-only clasico de la familia GPT, con 24 bloques, dimension oculta de 1.024 y feed-forward de 2.816 con activacion SwiGLU. La atencion usa Grouped-Query Attention con 16 cabezas de consulta y 4 de clave/valor, lo que reduce el coste de memoria KV respecto a atencion multi-cabeza completa. Las posiciones se codifican con RoPE y la normalizacion es Pre-Norm RMSNorm. El tokenizer es un BPE byte-level propio de 32.000 entradas.

Los datos de entrenamiento declarados en la model card cubren un conjunto amplio de fuentes: `HuggingFaceFW/fineweb-2`, `allenai/c4`, `community-datasets/id_newspapers_2018`, `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/finemath`, `openai/gsm8k`, `google-research-datasets/tydiqa`, ademas de datasets especificos de pentesting, OSINT, criptografia post-cuantica, computacion cuantica tolerante a fallos, controles de ciberseguridad, turismo indonesio y BIPs de Bitcoin. No se especifica el numero total de tokens de entrenamiento, la composicion exacta de mezcla, ni si hubo fases de RLHF, DPO o SFT. La model card menciona metricas de checkpoint sincronizadas automaticamente desde un `artifact_manifest.json`, pero no se incluyen valores en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en indonesio, ingles, malayo, javanes y sondanes.
- Razonamiento y matematicas basicas, con `openai/gsm8k` y `HuggingFaceTB/finemath` entre los datasets de entrenamiento.
- Conocimiento tecnico especializado en ciberseguridad, pentesting, OSINT, criptografia post-cuantica, computacion cuantica y Bitcoin (BIPs), derivado de los datasets tematicos incluidos.
- Comprension lectora y respuesta a preguntas multilingue, con `tydiqa` en el conjunto de entrenamiento.
- Generacion de codigo y texto tecnico en contextos de seguridad y sistemas.
- No se declara soporte de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente tecnico en ciberseguridad para equipos de habla indonesia: el modelo puede explicar controles, procedimientos de pentesting y conceptos de OSINT gracias a los datasets tematicos incluidos, con la ventaja de ejecutarse en hardware modesto.
- Generacion de contenido turistico en indonesio: redaccion de descripciones de destinos, itinerarios y material promocional apoyandose en los datasets de turismo indonesio del autor.
- Educacion sobre criptografia post-cuantica y computacion cuantica: resumenes y explicaciones introductorias para estudiantes, limitadas por la ventana de 2.048 tokens.
- Documentacion tecnica de Bitcoin: explicacion de BIPs y conceptos de protocolo en indonesio e ingles, util para comunidades locales.
- Clasificacion y etiquetado de texto multilingue en el sudeste asiatico: al cubrir id, ms, jv y su, sirve para tareas de moderacion o categorizacion en esos idiomas.
- Prototipado de pipelines de generacion de texto en el ecosistema GajahMada: el modelo se integra con el router de conversacion, RAG hibrido y memoria persistente del control plane, aunque estos servicios no estan contenidos en los pesos.
- Investigacion sobre modelos pequenos entrenados desde cero: su tamano de 303M y su stack nativo lo hacen util como caso de estudio reproducible en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,7 GB para pesos (303M parametros), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 4 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,4 GB; en 4 bits: en torno a 0,25 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer y en hardware integrado; el limite practico es el soporte del runtime nativo GNNM, no la VRAM.
- Opciones de despliegue: BumbleCore Inference Server (runtime nativo del ecosistema GajahMada) y gateway HTTPS remoto hacia el control plane. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato no es AutoModel estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| GNNM-BumbleCore-300M | 303,35M | 2.048 | id, en, ms, jv, su | Apache-2.0 | Runtime nativo GNNM, no AutoModel |
| Qwen2.5-0.5B | 494M | 32.768 | multilingue amplio | Apache-2.0 | `transformers`, GGUF, vLLM |
| SmolLM2-360M | 362M | 8.192 | principalmente ingles | Apache-2.0 | `transformers`, GGUF, vLLM |
| Gemma 2 2B | 2.600M | 8.192 | multilingue | Gemma Terms | `transformers`, GGUF |

La comparativa se basa en datos publicos de esos modelos; no se dispone de benchmarks del GNNM-BumbleCore-300M para contrastar rendimiento. La principal diferencia del modelo de Hoedhud es su enfoque en idiomas del sudeste asiatico y contenido tecnico especifico, junto con un runtime propietario que reduce la portabilidad frente a alternativas compatibles con `transformers`.

## Limitaciones y advertencias

- Modelo etiquetado explicitamente como experimental por el autor; no hay evidencia publicada de calidad en produccion.
- Ventana de contexto muy corta (2.048 tokens) frente a los 8K-32K habituales en modelos comparables de su clase.
- No es compatible con `transformers` AutoModel; requiere la libreria `gajahmada-gnnm` y su tokenizer, lo que limita el ecosistema de herramientas disponible.
- Discrepancia entre el conteo de parametros de la model card (303,35M) y los metadatos del Hub (336,1M); conviene verificar antes de planificar recursos.
- Riesgo de alucinacion propio de un modelo de 300M sin datos publicados de evaluacion; no se recomienda para tareas de alta precision sin verificacion humana.
- Sesgos potenciales derivados de la mezcla de datasets, con fuerte peso de contenido tecnico en ingles e indonesio y posible infrarrepresentacion de otros dominios.
- Licencia Apache-2.0 permite uso comercial, pero el ecosistema GajahMada (AWI, RAG, memoria, GIP/2.0) tiene reglas de acceso y cuotas propias que no cubre la licencia del modelo.
- La promocion de tokens gratuitos hasta enero de 2027 aplica solo a la API alojada y esta sujeta a planes y cuotas.
- El repo ocupa 99,2 GB pese al tamano del modelo, probablemente por artefactos adicionales; conviene revisar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_300m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- GajahMada Control Plane: https://gajahmada.vercel.app
