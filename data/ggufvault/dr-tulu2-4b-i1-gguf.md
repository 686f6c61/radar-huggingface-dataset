# ggufvault/DR-Tulu2-4B-i1-GGUF

## Resumen
DR-Tulu2-4B es un modelo de investigación profunda (deep research) desarrollado por Allen Institute for AI (Ai2), optimizado para tareas de búsqueda, navegación web y razonamiento agéntico multi-paso. La ficha presente corresponde a una cuantización GGUF de tipo IQ4_XS producida por ggufvault, pensada para ejecución local con llama.cpp, Ollama, LM Studio y otros runtimes compatibles.

El modelo base deriva de Qwen/Qwen3.5-4B y se ajusta sobre conjuntos de datos específicos de búsqueda web, ciencia y finanzas (allenai/dr-tulu2-web, dr-tulu2-science, dr-tulu2-finance). Su relevancia actual radica en que alcanza una media de 49,3 en un conjunto de diez benchmarks de deep research, superando a modelos mucho más grandes como Qwen3.5-397B (50,2) o Nemotron 3 Super (40,8) en tareas especializadas, y quedando cerca de GPT-5 (52,0).

La arquitectura es Qwen3_5ForConditionalGeneration con 4,54 mil millones de parámetros (el Hub reporta 4.205.751.296 pesos completos). El repositorio contiene únicamente la variante cuantizada en IQ4_XS, con un tamaño total de 2,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen) |
| Parametros totales | 4,54 B (metadatos Hub: 4.205.751.296) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix); variantes Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
DR-Tulu2-4B parte de Qwen/Qwen3.5-4B, un transformer denso con capacidad multimodal texto-imagen (pipeline image-text-to-text), y se especializa mediante ajuste fino sobre tres conjuntos de datos propios de Ai2 orientados a investigación web, científica y financiera. La plantilla de chat es ChatML de Qwen con soporte de modo thinking, con tokens de parada `<|im_end|>` y `<|im_start|>`.

La cuantización IQ4_XS ha sido generada por ggufvault con protección de tensores de salida y embeddings en Q8_0, usando la rutina `kaggle_27b_q8` y el corpus de calibración `bartowski_v6` (mezcla híbrida de chat multi-turno, tool calling, código y cadena de pensamiento; compuesta a partir de `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). No se han publicado detalles sobre número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información disponible.

## Capacidades
- Investigación profunda y búsqueda web multi-paso (BrowseComp, DeepSearchQA, DeepResearch Bench II).
- Razonamiento científico y financiero especializado.
- Tool calling / function calling con plantilla `<tool_call>` embebida en el chat template.
- Comportamiento agéntico con llamadas iterativas a herramientas externas.
- Capacidad multimodal texto-imagen (heredada de Qwen3.5-4B, con marcadores `<|vision_start|>` y `<|image_pad|>` en la plantilla Jinja).
- Modo thinking y plantilla ChatML compatible con `--jinja` de llama.cpp.
- Generación de texto conversacional en inglés.

## Casos de uso
- Agentes de investigación web autónomos: el modelo puede descomponer una pregunta compleja en subconsultas, llamar a una API de búsqueda y sintetizar resultados en varias iteraciones, gracias a su ajuste específico sobre allenai/dr-tulu2-web.
- Asistente de análisis financiero: con datos de allenai/dr-tulu2-finance, es adecuado para resumir informes, comparar métricas entre empresas y responder preguntas de dominio financiero con citas de fuentes.
- Búsqueda científica asistida: orientado a tareas de FrontierScience-Research y SEAL-0, puede apoyar la revisión de literatura y la extracción de resultados de artículos.
- Integración en pipelines de RAG con tool calling: el soporte nativo de `<tool_call>` permite conectarlo a buscadores propios, bases de datos vectoriales o APIs internas en flujos de CI/CD o servicios backend.
- Despliegue local en estaciones de trabajo: la cuantización IQ4_XS de 2,7 GB cabe en GPU de consumo con 8 GB de VRAM o incluso en CPU, permitiendo prototipado offline de agentes de investigación sin depender de la nube.
- Chat multimodal texto-imagen en escritorio: al conservar los marcadores de visión de Qwen3.5-4B, puede usarse en LM Studio o Jan para consultas sobre capturas o diagramas acompañadas de texto (verificar que el runtime soporte el proyector de visión).
- Evaluación comparativa de modelos de deep research: útil como referencia ligera (4,5B) frente a modelos de 70B+ en entornos de investigación académica.

## Benchmarks y rendimiento

Los benchmarks corresponden al modelo base allenai/DR-Tulu2-4B antes de cuantizar, según la model card del repositorio.

| Benchmark | DR-Tulu2-4B |
|---|---|
| BrowseComp | 44,6 |
| BrowseComp-Plus (BM25) | 53,1 |
| FinSearchComp | 57,8 |
| FrontierScience-Research | 39,0 |
| SEAL-0 | 46,8 |
| GAIA | 78,7 |
| DeepSearchQA | 57,7 |
| HLE | 31,7 |
| HSCodeComp | 41,8 |
| DeepResearch Bench II (rubric score) | 41,3 |
| **Media** | **49,3** |

Comparativa de medias del modelo base frente a otros sistemas:

| Modelo | Media en 10 benchmarks |
|---|---|
| GPT-6.1-sol | 67,9 |
| GPT-5 | 52,0 |
| Qwen3.5-397B | 50,2 |
| **DR-Tulu2-4B** | **49,3** |
| Nemotron 3 Super | 40,8 |
| Tongyi-DR (con summarizer) | 39,6 |
| Qwen3.5-4B (modelo de partida) | 30,8 |

No se han publicado resultados de benchmarks específicos de la versión cuantizada IQ4_XS.

## Requisitos de hardware
- VRAM estimada para IQ4_XS: aproximadamente 2,5-3 GB para pesos; con KV cache para contexto moderado, entre 3,5 y 5 GB en total.
- GPU recomendadas: cualquier GPU con 6 GB o más (RTX 3060, RTX 4060, RTX 3070, RTX 4090, A10, L4, A100). Funciona también en CPU con llama.cpp.
- Cabe en GPU de consumo con holgura: sí, en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070, RTX 4090 y Apple Silicon con 8 GB unificados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mediante servidor compatible con OpenAI de llama.cpp). Las variantes K-quants están en ggufvault/DR-Tulu2-4B-GGUF.
- Latencia y throughput: no disponibles cifras publicadas; en una RTX 4090 con IQ4_XS se espera decenas de tokens por segundo, pero no hay medición oficial en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 10 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B (este) | 4,54 B | no disponible | 49,3 | Apache 2.0 | Hugging Face (GGUF IQ4_XS) |
| Qwen3.5-4B (base) | ~4 B | no disponible | 30,8 | Apache 2.0 (heredada) | Hugging Face |
| Tongyi-DR (con summarizer) | no disponible | no disponible | 39,6 | no disponible | no disponible |
| Nemotron 3 Super | no disponible | no disponible | 40,8 | no disponible | Hugging Face |
| Qwen3.5-397B | 397 B | no disponible | 50,2 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Sesgos: no hay análisis publicado de sesgos en la información disponible; al derivar de Qwen3.5 y entrenarse sobre corpus web, es esperable sesgo hacia fuentes en inglés y hacia dominios angloparlantes.
- Alucinación: en tareas de investigación abierta existe riesgo de citar fuentes inexistentes o inventar datos; conviene validar con herramientas externas y citar URLs verificables.
- Contexto e idioma: solo se declara inglés; la longitud de contexto no está publicada, lo que dificulta planificar tareas agénticas largas.
- Licencia: Apache 2.0 permite uso comercial, pero es responsabilidad del usuario verificar también las condiciones de los datasets de entrenamiento originales de Ai2.
- Cuantización: IQ4_XS introduce pérdida de precisión frente al modelo en BF16/FP16; para tareas sensibles se recomienda Q8_0 o volver al modelo base.
- Multimodalidad: aunque la arquitectura soporta imagen, esta cuantización GGUF no incluye necesariamente el proyector de visión; comprobar compatibilidad antes de asumir capacidades visuales en llama.cpp.
- Modo thinking: la plantilla de chat incluye etiquetas think de Qwen; los runtimes deben respetar la plantilla Jinja (`--jinja`), o el comportamiento puede degradarse.
- Producción: el autor del repo es ggufvault (cuantizador tercero), no Ai2; auditar la cuantización antes de desplegarla en entornos críticos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/DR-Tulu2-4B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Variante K-quants del mismo cuantizador: https://huggingface.co/ggufvault/DR-Tulu2-4B-GGUF
- Repositorio del cuantizador: https://huggingface.co/ggufvault
- Modelo original de partida: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de investigación web: allenai/dr-tulu2-web (Hugging Face)
- Dataset científico: allenai/dr-tulu2-science (Hugging Face)
- Dataset financiero: allenai/dr-tulu2-finance (Hugging Face)
