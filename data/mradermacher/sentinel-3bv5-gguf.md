# mradermacher/Sentinel-3Bv5-GGUF

## Resumen

Sentinel-3Bv5-GGUF es la colección de cuantizaciones en formato GGUF del modelo Sentinel-3Bv5, un modelo de lenguaje de 3.075 millones de parámetros (~3,1 B) especializado en function calling, uso de herramientas y razonamiento multi-turno para agentes. El modelo original lo desarrolla Sentovara y esta versión cuantizada la publica mradermacher, un conocido autor de cuantizaciones GGUF para la comunidad de inferencia local.

El modelo está construido sobre la arquitectura SmolLM3 (según las etiquetas del repositorio) y se ha afinado específicamente con datasets de function calling y tool use, incluyendo ToolACE, xLAM, Funcdex-MT, Hermes y Glaive, además de un dataset propio de Sentovara (tool-worlds-v1). Su relevancia actual radica en que ofrece capacidades de agente y llamada a funciones en un tamaño de ~3 B parámetros, lo que permite desplegarlo en GPU de consumo y en entornos con recursos limitados, con licencia Apache 2.0.

La versión GGUF facilita su ejecución con llama.cpp, Ollama y otros motores de inferencia local, con cuantizaciones desde Q2_K (1,4 GB) hasta f16 (6,3 GB), y está orientada a un público de habla inglesa (único idioma declarado).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basada en SmolLM3, según etiquetas del repo) |
| Parámetros totales | 3.075.098.624 (~3,1 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas del modelo base en safetensors/transformers) |

## Arquitectura y entrenamiento

Sentinel-3Bv5 se basa en la arquitectura SmolLM3, un transformer decoder-only de ~3 B parámetros. La información disponible no detalla el número de capas, dimensiones ocultas, cabezas de atención ni la longitud de contexto nativa; tampoco se especifica el número de tokens de entrenamiento ni la composición completa del dataset de preentrenamiento.

El ajuste (fine-tuning) se ha realizado con una mezcla de datasets centrados en function calling y uso de herramientas: Sentovara/tool-worlds-v1 (dataset propio), Salesforce/xlam-function-calling-60k, Team-ACE/ToolACE, prem-research/Funcdex-MT-Function-Calling, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2. No se indica si hubo etapas de RLHF, DPO u otro alineamiento posterior. La cuantización GGUF es estática (quantize_version 2), sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto en inglés con foco en instrucciones conversacionales.
- Function calling y tool use: el modelo está afinado para emitir llamadas a funciones estructuradas.
- Soporte de agentes y razonamiento multi-turno (etiqueta multi-turn y agents).
- Integración con pipelines conversacionales y compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidad multilingüe limitada: solo inglés declarado.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Agentes de automatización de tareas: el modelo puede orquestar llamadas a APIs y herramientas en flujos multi-paso gracias a su afinado específico en function calling y multi-turno.
- Asistentes de atención al cliente con integración de herramientas: puede gestionar conversaciones multi-turno y consultar sistemas externos (pedidos, bases de datos) mediante llamadas a funciones.
- Automatización de flujos RPA y back-office: integrado en pipelines que requieren invocar funciones de negocio (crear tickets, actualizar registros) con salida estructurada.
- Copilotos de desarrollo en local: al ser un modelo de ~3 B cuantizable a 2 GB, puede ejecutarse en portátiles para asistencia de código básica y llamadas a herramientas de desarrollo.
- Enrutamiento de consultas y clasificación con herramientas: uso como capa de decisión que selecciona qué herramienta o API invocar según la intención del usuario.
- Prototipado rápido de agentes en entornos sin GPU dedicada: las cuantizaciones Q4_K_S/Q4_K_M (~2 GB) permiten desplegar un agente funcional en CPU o GPU de consumo para pruebas y demos.
- Evaluación de pipelines de tool calling en investigación: modelo ligero para experimentar con formatos de llamada a funciones y comparar estrategias de prompting.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): ~1,4 GB (Q2_K), ~2,0 GB (Q4_K_M), ~3,4 GB (Q8_0), ~6,3 GB (f16). Añadir margen para contexto y overhead del runtime.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para Q4_K_M; RTX 3060/4060, RTX 4090, A100 o H100 son más que suficientes; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más de VRAM usando cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y otros runtimes compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-3Bv5-GGUF | ~3,1 B | no disponible | Function calling / agentes | Apache 2.0 | GGUF en HF |
| SmolLM3 (base) | ~3 B | no disponible en esta ficha | LLM generalista | Apache 2.0 | HF |
| Qwen2.5-3B-Instruct | ~3 B | 32K (según documentación pública) | LLM generalista con tool calling | Apache 2.0 | HF |
| Llama-3.2-3B-Instruct | ~3 B | 128K (según documentación pública) | LLM generalista con tool calling | Llama 3.2 Community | HF |

Nota: los datos de contexto de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta ficha; verificar antes de usarlos en producción.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas, incluido el español, no está garantizado.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de function calling no está verificado de forma independiente.
- Riesgo de alucinación inherente a modelos de ~3 B parámetros; las llamadas a funciones pueden contener argumentos incorrectos o inventados.
- La longitud de contexto no está documentada; no asumir ventanas largas para conversaciones multi-turno extensas.
- Las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en producción.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de ajuste pueden tener sus propias condiciones; revisar las licencias de los datasets citados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte y validación comunitaria muy limitado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Sentinel-3Bv5-GGUF
- Modelo base: https://huggingface.co/Sentovara/Sentinel-3Bv5
- Página de descargas del cuantizador: https://hf.tst.eu/model#Sentinel-3Bv5-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
