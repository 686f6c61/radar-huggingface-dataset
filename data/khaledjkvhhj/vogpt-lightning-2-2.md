# khaledjkvhhj/VoGpt-lightning-2.2

## Resumen

VoGpt lightning 2.2 es un build orientado a agentes publicado por el usuario khaledjkvhhj sobre `mlasli/Nemotron-3.5-Lightning-30B-A3B-Heretic-Uncensored-BF16`, a su vez derivado de `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. El modelo base es un hibrido Mamba-2 + MoE + atencion de 31,6B parametros totales con 3B activos y 262K tokens de contexto, al que se ha aplicado una ablacion de la direccion de rechazo (abliterated/heretic) con una divergencia KL de aproximadamente 0,04.

La revision 2.2 no reentrena los pesos BF16: la mejora se entrega mediante una capa de runtime en Python (`vogpt/`), una plantilla de chat corregida con modo de razonamiento nativo (etiquetas think) y llamada a funciones en XML, una app Gradio, y recetas de entrenamiento QLoRA SFT y GRPO para GPUs de clase A100. La capa de runtime anade memoria a largo plazo con SQLite + FTS5 BM25, bucle de agente de hasta 6 pasos, lectura de PDF/DOCX/XLSX/CSV, ejecucion de codigo en sandbox, busqueda web y un puente de vision basado en un VLM externo.

Es relevante para desarrolladores que necesitan un modelo sin filtros de seguridad, con ventana de contexto muy amplia y soporte de tool calling, desplegable en configuraciones modestas mediante cuantizacion GGUF Q4_K_M (24,5 GB). El repo ocupa 63,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + MoE + atencion (familia Nemotron H) |
| Parametros totales | 31,6B (segun model card) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | BF16 en el repo; GGUF Q4_K_M disponible en el repo derivado de mlasli; se mencionan Q3/IQ2 como alternativas |
| Idiomas soportados | en, es, fr, de, it, ja, ar |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | safetensors (BF16); GGUF en el repo derivado |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas Mamba-2 (SSM) con mezcla de expertos (MoE) y atencion, lo que permite 31,6B parametros totales con solo 3B activos por token y una ventana de 262K tokens. Sobre ese base, el derivado Heretic aplica una ablacion de la direccion de rechazo con una divergencia KL reportada de ~0,04 respecto al modelo original, eliminando las politicas de rechazo sin un reentrenamiento completo.

VoGpt lightning 2.2 no modifica los pesos BF16. Las mejoras se implementan en la plantilla de chat (`chat_template.jinja`, embebida tambien en `tokenizer_config.json`), que inyecta la identidad del modelo como system prompt, habilita el modo de razonamiento nativo (etiquetas think) y el formato XML de tool calling de Nemotron, y aplana contenido multimodal y de ficheros. El runtime `vogpt/` es Python puro con importaciones pesadas diferidas. Las recetas de QLoRA SFT y GRPO se proporcionan como notebooks para GPU de clase A100, pero segun la propia model card no se ejecutaron en Kaggle T4 por falta de VRAM y disco.

## Capacidades

- Generacion de texto conversacional y roleplay sin filtros de seguridad ni politicas de rechazo.
- Razonamiento con modo nativo (etiquetas think) y recetas opcionales de SFT/GRPO para reforzarlo.
- Tool calling y function calling en formato XML nativo de Nemotron, con bucle de agente de hasta 6 pasos.
- Memoria a largo plazo mediante SQLite + FTS5 BM25 y vectores de n-gramas hasheados, con extraccion heuristica de hechos en ingles y arabe.
- Memoria a corto plazo con persistencia de transcripcion por sesion y resumen rodante del LLM.
- Lectura de ficheros: PDF (pypdf), DOCX (python-docx), CSV/TSV, JSON, XLSX (openpyxl), codigo fuente, TXT y MD.
- Ejecucion de codigo en subproceso con sandbox, directorio temporal, limites de CPU y tiempo.
- Busqueda web y recuperacion de URL mediante DuckDuckGo HTML o el paquete `ddgs`.
- Vision por puente: genera descripcion detallada y OCR con un VLM conectable (endpoint compatible con OpenAI, router de HF o Qwen2.5-VL-3B/SmolVLM2 local en T4).
- Capacidades multilingues en ingles, espanol, frances, aleman, italiano, japones y arabe.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto de hasta 262K tokens, persiste la transcripcion por sesion y recupera hechos relevantes del usuario desde la memoria SQLite para personalizar respuestas.
- Agente de automatizacion con herramientas: el bucle de agente de hasta 6 pasos permite encadenar busqueda web, lectura de ficheros y ejecucion de codigo en sandbox para resolver tareas de varios pasos como extraer datos de un PDF, consultarlos en un CSV y generar un resumen.
- Asistente de desarrollo en pipelines de CI/CD: el soporte de tool calling en XML y la ejecucion de codigo aislada permiten integrarlo en flujos que analizan errores de build, leen logs y proponen parches.
- Analisis documental: la lectura nativa de PDF, DOCX, XLSX y CSV con estadisticas y vista previa permite resumir informes, extraer tablas y responder preguntas sobre ficheros subidos desde la app Gradio.
- Roleplay y generacion creativa: al estar abliterated y sin politicas de rechazo, es adecuado para narrativa interactiva y personajes conversacionales con identidad fija inyectada por plantilla.
- Asistente de investigacion con RAG: la busqueda web y `fetch_url` combinadas con la memoria a largo plazo permiten construir un flujo de recuperacion y sintesis con citas de fuentes.
- Descripcion y OCR de imagenes: el puente de vision permite procesar imagenes en entornos sin GPU grande delegando en un VLM externo o en un modelo local pequeno como Qwen2.5-VL-3B en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la divergencia KL de ~0,04 asociada a la ablacion Heretic y no incluye metricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- BF16 completo: el repo ocupa 63,2 GB, por lo que requiere GPU de 80 GB (A100 80GB o H100) para inferencia completa.
- GGUF Q4_K_M (24,5 GB): cabe en Kaggle GPU T4 x2 (~32 GB VRAM) con descarga completa de capas y reparto entre GPUs.
- T4 unica (16 GB): descarga parcial con `-ngl 20` o cuantizaciones menores como Q3/IQ2; la vision se delega al router de HF o a Qwen2.5-VL-3B en 4 bits.
- Entrenamiento QLoRA SFT y destilacion de vision: A100 80GB o H100.
- GRPO para razonamiento: 2x A100 80GB o 2x H100.
- Despliegue: llama-server (compatible con OpenAI) con `--chat-template-file chat_template.jinja`, transformers, vLLM o cualquier servidor compatible con OpenAI; la app Gradio se conecta mediante `VOGPT_LLM_BACKEND=openai`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VoGpt lightning 2.2 | 31,6B totales / 3B activos | 262K | nvidia-open-model-license | Capa de runtime con memoria, agentes, ficheros y vision por puente; abliterated |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,6B totales / 3B activos | 262K | nvidia-open-model-license | Modelo base original con politicas de seguridad intactas |
| mlasli/Nemotron-3.5-Lightning-30B-A3B-Heretic-Uncensored-BF16 | 31,6B totales / 3B activos | 262K | no disponible | Version abliterated sin runtime de agentes ni plantilla corregida |
| mlasli/Nemotron-3.5-Lightning-30B-A3B-Heretic-Uncensored-Q4_K_M-GGUF | 31,6B totales / 3B activos | 262K | no disponible | Cuantizacion GGUF Q4_K_M (24,5 GB) del derivado Heretic |

## Limitaciones y advertencias

- El modelo esta abliterated y sin filtros de seguridad, politicas de rechazo ni guardrails; puede generar contenido sensible o inapropiado y no es apto para despliegues orientados al publico sin moderacion externa.
- Los pesos BF16 no se han reentrenado en esta revision: las mejoras de razonamiento, tool use y vision son recetas no ejecutadas en el entorno del autor, por lo que su eficacia real no esta verificada.
- La extraccion de hechos en memoria es heuristica y solo cubre ingles y arabe; el resto de idiomas soportados no tienen extraccion automatica de memoria.
- La vision depende de un VLM externo o de un modelo local pequeno; la calidad de la descripcion y el OCR dependen de ese componente, no del modelo principal.
- La licencia nvidia-open-model-license impone condiciones especificas para uso comercial; conviene revisar el texto completo antes de produccion.
- El repo no registra descargas ni likes, y la model card advierte de que el alcance del recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar fiabilidad en tareas factuales o de codigo.
- El contexto de 262K tokens incrementa el consumo de memoria KV y puede degradar la calidad en posiciones muy lejanas; no hay datos publicados sobre rendimiento en contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khaledjkvhhj/VoGpt-lightning-2.2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Derivado Heretic: https://huggingface.co/mlasli/Nemotron-3.5-Lightning-30B-A3B-Heretic-Uncensored-BF16
- GGUF Q4_K_M: https://huggingface.co/mlasli/Nemotron-3.5-Lightning-30B-A3B-Heretic-Uncensored-Q4_K_M-GGUF
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
