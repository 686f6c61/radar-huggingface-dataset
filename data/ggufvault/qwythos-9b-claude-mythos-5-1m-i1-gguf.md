# ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF

## Resumen
Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwythos-9B-Claude-Mythos-5-1M, publicado por el usuario ggufvault y derivado del modelo base de empero-ai, cuya ascendencia declarada es Qwen/Qwen3.5-9B. El modelo resuelve el problema de ejecutar localmente un LLM de ~9.400 millones de parametros con ventana de contexto declarada de 1M de tokens, soporte de razonamiento, tool calling y una variante etiquetada como "uncensored", sin necesitar GPUs de datacenter mediante cuantizaciones de bajo bit.

La arquitectura es `Qwen3_5ForConditionalGeneration` (transformador causal con plantilla de chat ChatML lista para modo thinking y para vision, segun la plantilla Jinja incrustada). El paquete destaca por usar cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con iMatrix y calibradas con un corpus hibrido multi-dominio (chat, herramientas, codigo y cadena de pensamiento).

Es relevante ahora porque combina tres tendencias activas en IA abierta: modelos de ~9B ejecutables en consumer GPU, contexto largo declarado de hasta 1M de tokens y cuantizaciones de 4 bits con proteccion de tensores de embedding y salida, publicadas bajo licencia Apache 2.0 con compatibilidad con llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformador causal, plantilla ChatML) |
| Parametros totales | 9,41B segun model card (8.953.803.264 en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M de tokens declarados en el nombre del modelo (no especificado en la model card de la cuantizacion) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, con proteccion de tensores en Q8_0); quants K estandares Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio hermano |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformador causal de la familia Qwen3.5, empaquetado como `Qwen3_5ForConditionalGeneration`, con plantilla de chat ChatML que admite system prompts, bloques `tools` y tokens de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) en la plantilla Jinja incrustada. La model card etiqueta el modelo como "sft" y "full-fine-tune" sobre el modelo base, aunque no detalla el numero de tokens de entrenamiento, la composicion del dataset original, ni si se aplico RLHF, DPO o un proceso de razonamiento supervisado. Los tokens de parada declarados son `<|im_end|>` y `<|im_start|>`.

La contribucion principal de este repositorio es la cuantizacion: se emplea el metodo iMatrix de llama.cpp con un perfil de proteccion de tensores `sota_protect` y corpus de referencia `bartowski_v6`. El corpus de calibracion es un hibrido de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (20.480 tokens de calibracion). Las cuantizaciones IQ4_NL e IQ4_XS son no lineales y preservan en Q8_0 los tensores sensibles (embedding y output), lo que reduce la perdida de calidad frente a una cuantizacion uniforme.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explicito y modo thinking: la plantilla se describe como "Thinking-Ready" y el modelo se etiqueta como "reasoning".
- Soporte de tool calling / function calling mediante los campos `text` extraidos de la model card, con bloques `<tool_call>` y JSON de argumentos.
- Capacidad de operar en flujos de agentes y razonamiento multi-paso (declarado via tags `function-calling`, `tool-use`, `reasoning`).
- Contexto largo declarado de 1M de tokens (segun nombre y tags `long-context`, `1M-context`).
- Capacidades de vision aparentes en la plantilla Jinja, que gestiona imagenes y videos (no confirmadas explicitamente en la descripcion del modelo).
- Modelo etiquetado como "uncensored", lo que implica un filtrado previo de rechazos reducido en el comportamiento del modelo.
- Generacion de codigo (calibracion sobre python_code_instructions).
- Multilingue limitado: los tags solo declaran ingles.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens (segun especificacion del modelo) en ingles. Es adecuado porque la plantilla ChatML permite system prompts persistentes y su cuantizacion IQ4_XS lo hace desplegable en servidores modestos.
- Agentes locales con tool calling: se usa el bloque `tools` en el system prompt junto con la API de function calling (formato ChatML + `<tool_call>`) para construir agentes que invocan funciones en local sin depender de un LLM en la nube. Recomendado cuando la privacidad de datos y la latencia local son prioritarias.
- Analisis y resumen de documentos de gran extensiona: con 1M de tokens declarados de contexto, el modelo puede resumir bucles de documentacion, logs extensos o contratos largos en ingles. La cuantizacion IQ4_NL preserva tensores sensibles y reduce la degradacion sobre textos largos.
- Generacion y autocompletado de codigo en local: la calibracion incluye python_code_instructions, por lo que el modelo responde bien a instrucciones de Python; se integra con LM Studio o Ollama para edicion de codigo en IDE.
- Cadena de razonamiento para problemas matematicos: la calibracion incluye openai/gsm8k y la plantilla soporta modo thinking, util para tutores virtuales o pipelines de resolucion paso a paso.
- Chat de investigacion / uso creativo sin filtros previos: la etiqueta "uncensored" lo hace apto para fines de investigacion donde se requiera comportamiento menos restrictivo que los modelos alineados; sin embargo, conviene implementar filtros en producción.
- Despliegue en entornos con GPU consumer (p. ej. RTX 4090 o 3080 Ti) para prototipos: el repo esta orientado a llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con pesos IQ4 que ocupan considerablemente menos que la version fp16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. A partir de 9,41B parametros y cuantizacion de 4 bits (IQ4_NL/IQ4_XS), la huella aproximada de pesos ronda los 5-6 GB, mas overhead de contexto y KV cache; el repositorio ocupa 12,3 GB en total entre todos los archivos.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) seria suficiente para cuantizaciones IQ4 con contexto moderado; GPUs de 16 GB (RTX 4080) podrian quedar justas segun el contexto activo; A100/H100 solo serian necesarias si se quiere explotar el contexto de 1M tokens, cuyo KV cache escala enormemente.
- Cabe en consumer GPU: si, en GPUs con >=8 GB para contextos cortos y >=16 GB para contextos medios (estimacion basada en el tamano del modelo, no publicada por el autor).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos listados en la model card); el repo menciona compatibilidad con transformers y con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF (este) | 9,41B | 1M declarados | Apache 2.0 | HF (ggufvault) | GGUF IQ4_NL/IQ4_XS iMatrix, uncensored, tool calling |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | no disponible | 1M declarados | Apache 2.0 | HF | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | no disponible | no disponible | Apache 2.0 (familia Qwen) | HF | Modelo de ascendencia del proyecto |
| ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF | 9,41B | igual que base | Apache 2.0 | HF | Variante con quants K estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

No se dispone de datos de benchmarks para comparar rendimiento concreto frente a otras alternativas de la misma categoria. Las comparaciones se limitan a parametros, contexto y licencia.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; por ser un fine-tune etiquetado como "uncensored", es probable una reduccion del filtrado de contenido sensible, lo que exige moderacion adicional en producción.
- Riesgo de alucinacion: no cuantificado; el modelo puede inventar hechos o citas, especialmente en contextos largos.
- Limitaciones de contexto: aunque se declara un contexto de 1M tokens, el coste de KV cache crece linealmente y el rendimiento practico puede degradarse en ventanas muy grandes; no se documenta hasta que longitud se mantiene la calidad.
- Idioma: solo ingles declarado; no se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribucion con atribucion; sin embargo, el modelo base y el modelo de ascendencia tienen sus propias condiciones (Qwen/Qwen3.5-9B debe verificarse por separado).
- Caveats de produccion: las cuantizaciones IQ4 no lineales con proteccion parcial de tensores pueden degradar el rendimiento en tareas de razonamiento o matemáticas de forma distinta que una Q4_K_M; conviene validar la calidad sobre el caso de uso concreto antes del despliegue. La etiqueta "sft" y "full-fine-tune" sugiere un proceso de ajuste supervisado cuyos datos no se detallan, por lo que el conocimiento del dominio del modelo es incierto.
- Advertencia de uso: el modelo base lleva "Claude" en el nombre pero no es de Anthropic; la nomenclatura puede resultar confusa y debe aclararse a los usuarios finales.

## Enlaces
- Modelo en Hugging Face (este repositorio GGUF): https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF
- Repositorio de quants K estandar: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Ascendencia del modelo: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio web de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets
