# ggufvault/DR-Tulu2-4B-i1-GGUF

## Resumen
DR-Tulu2-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo allenai/DR-Tulu2-4B, publicada por ggufvault el 21 de diciembre de 2026. El modelo base lo desarrolla el Allen Institute for AI (AI2) y esta especializado en investigacion profunda (deep research) y uso como agente de busqueda: gestiona consultas iterativas, llamadas a herramientas y razonamiento de multiples pasos para sintetizar respuestas a partir de informacion recuperada. Su proposito es ofrecer capacidades de investigacion autonoma en un modelo de 4.205.751.296 parametros, apto para despliegue local.

La ficha tecnicamuestra una arquitectura Qwen3_5ForConditionalGeneration (linaje Qwen/Qwen3.5-4B) con plantilla de chat ChatML preparada para modo thinking y tool calling. Esta variante i1-GGUF emplea cuantizacion IQ4_XS con imatrix y proteccion de tensores de salida y embeddings en Q8_0, calibrada con el corpus hibrido bartowski_v6. Su relevancia actual radica en que reproduce el rendimiento de un modelo de RI de gama alta con una huella de aproximadamente 2,7 GB, ejecutable en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base declara una media de 49,3 puntos en diez benchmarks de investigacion (GAIA 78,7, FinSearchComp 57,8, BrowseComp 44,6), por encima de modelos mucho mayores como Qwen3.5-397B (50,2) o Nemotron 3 Super (40,8), y muy cerca de GPT-5 (52,0). La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, linaje Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (4,54 B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix, proteccion Q8_0 de salida/embeddings); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano |
| Idiomas soportados | en (solo ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tokenizer.chat_template Jinja2 embebido, --jinja ready) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3_5ForConditionalGeneration de Qwen3.5-4B y ha sido ajustado por AI2 sobre tres datasets propios de investigacion: allenai/dr-tulu2-web, allenai/dr-tulu2-science y allenai/dr-tulu2-finance. La plantilla de chat es ChatML (Qwen / Thinking-Ready) copiada de Qwen/Qwen3.5-4B, con 7.756 caracteres, y define tokens de parada `<|im_end|>` y `<|im_start|>`; soporta modo thinking sin exponer las etiquetas literalmente.

Esta cuantizacion GGUF ha sido generada con llama.cpp aplicando imatrix calibrada sobre el corpus bartowski_v6 (mezcla hibrida de chat multi-turno, tool calling, CoT matematica y codigo, compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). El perfil aplicado es kaggle_27b_q8 con proteccion Q8_0 de los tensores de salida y embeddings. No se dispone de informacion sobre el numero de tokens de entrenamiento, el proceso de RLHF/DPO ni sobre innovaciones del modelo base.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles con plantilla ChatML.
- Investigacion profunda (deep research) y busqueda iterativa como agente.
- Tool calling y function calling con formato `<tool_call>` JSON, y plantilla de chat compatible con herramientas.
- Razonamiento de multiples pasos y agentes de investigacion sobre dominio web, cientifico y financiero.
- Posible modo thinking (plantilla thinking-ready de Qwen3.5).
- Capacidad image-text-to-text segun los tags del repositorio (la model card incluye macros de vision para imagenes y video en la plantilla).
- Ejecucion local via GGUF en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Solo idioma ingles declarado.

## Casos de uso
- Investigacion web autonoma: el modelo puede orquestar busquedas iterativas y sintetizar respuestas con citas, adecuado por su entrenamiento en dr-tulu2-web y sus 44,6 en BrowseComp.
- Revision de literatura cientifica: entrenado con dr-tulu2-science, resulta apto para resumir hallazgos y comparar estudios (39,0 en FrontierScience-Research).
- Analisis financiero: entrenado con dr-tulu2-finance y 57,8 en FinSearchComp, util para consolidar informes y comparar datos de empresas.
- Asistente de investigacion en IDE o CLI: integrable via llama.cpp u Ollama para consultas con tool calling dentro de flujos de desarrollo.
- Despliegue local en entornos con privacidad: al caber en 2,7 GB de GGUF, se ejecuta en estacion de trabajo sin servicios en la nube, util para datos sensibles.
- Chat con modo thinking y herramientas: integrar la plantilla ChatML con --jinja en servidores propios para agentes de investigacion multi-paso.
- Automatizacion de QA documental con recuperacion externa: el tool calling permite conectar un recuperador (BM25 o vectorial) y delegar las respuestas al modelo.

## Benchmarks y rendimiento

Datos del modelo base allenai/DR-Tulu2-4B (referencia previa a la cuantizacion):

| Benchmark | DR-Tulu2-4B |
|---|---:|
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

Comparativa publicada en la model card (media en 10 benchmarks):

| Modelo | Media |
|---|---:|
| DR-Tulu2-4B | 49,3 |
| Tongyi-DR (con summarizer) | 39,6 |
| Qwen3.5-4B (modelo de partida) | 30,8 |
| Qwen3.5-397B | 50,2 |
| Nemotron 3 Super | 40,8 |
| GPT-5 | 52,0 |
| GPT-6.1-sol | 67,9 |

No se han publicado resultados de benchmarks del modelo cuantizado IQ4_XS en la informacion disponible; las cifras anteriores son del modelo base.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 2,7 GB y la variante es IQ4_XS; con contexto amplio y cache KV se estima un uso de pico de aproximadamente 3-5 GB segun la longitud de contexto (no confirmado por el autor).
- GPU recomendadas: una RTX 4090 (24 GB), A100 (40/80 GB) o H100 para cargas concurrentes; para una sola instancia, una GPU con 6-8 GB es suficiente para el peso IQ4_XS.
- Consumer GPU: cabe en RTX 3060 12 GB, RTX 3070, RTX 4060 8 GB y superiores; tambien en CPU con llama.cpp si se reduce el contexto.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan, Open WebUI (segun la model card); el repositorio es compatible con endpoints y usa flags --jinja.
- Latencia y throughput: no disponibles en la informacion proporcionada (dependen del hardware y de la cuantizacion IQ4_XS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 10 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B (IQ4_XS) | 4,54 B | no disponible | 49,3 (modelo base) | apache-2.0 | GGUF en HF (Ollama/llama.cpp/LM Studio) |
| Qwen3.5-4B (modelo de partida) | ~4 B | no disponible | 30,8 | no disponible en esta ficha | base en HF |
| Tongyi-DR | no disponible | no disponible | 39,6 (con summarizer) | no disponible | no disponible |
| Qwen3.5-397B | 397 B | no disponible | 50,2 | no disponible | no disponible |

Nota: la comparativa usa datos publicados en la model card del modelo base; para el modelo cuantizado no hay cifras propias.

## Limitaciones y advertencias
- Solo ingles declarado; el rendimiento fuera del ingles no esta garantizado.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de tasa de alucinacion; el uso en investigacion requiere verificacion de fuentes.
- La cuantizacion IQ4_XS puede degradar ligeramente la precision respecto al modelo en BF16; no hay evaluacion publicada del efecto.
- No se conoce la longitud de contexto soportada ni su comportamiento en contextos largos.
- La capacidades image-text-to-text figuran en los tags, pero no hay informacion de rendimiento multimodal ni de soporte en cuantizaciones GGUF; en la practica el pipeline declarado es text-generation.
- Modo thinking: la model card y la plantilla lo mencionan, pero no se detallan efectos sobre latencia ni calidad.
- Licencia Apache 2.0: permite uso comercial, pero debe mantenerse la atribucion y el aviso de licencia.
- Al ser una cuantizacion de terceros (ggufvault), conviene validar la fidelidad frente al modelo original allenai/DR-Tulu2-4B antes de produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/DR-Tulu2-4B-i1-GGUF
- Repositorio hermano (K-Quants): https://huggingface.co/ggufvault/DR-Tulu2-4B-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Datasets: https://huggingface.co/datasets/allenai/dr-tulu2-web, https://huggingface.co/datasets/allenai/dr-tulu2-science, https://huggingface.co/datasets/allenai/dr-tulu2-finance
- llama.cpp: https://github.com/ggml-org/llama.cpp
