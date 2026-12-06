# iman1377/Optimized-Persian-LLM

## Resumen

Optimized-Persian-LLM es un ajuste fino del modelo Gemma 3 1B de Google, publicado por el desarrollador independiente iman1377, orientado a generacion de texto conversacional en persa (farsi) e ingles. El modelo parte del checkpoint oficial `google/gemma-3-1b-it-qat-q4_0-unquantized`, que Google entreno con quantization-aware training (QAT) especificamente para preservar calidad tras comprimir a 4 bits. Sobre esa base se ha construido una version lista para ejecutar con llama.cpp en formato GGUF Q4_0 de 687 MiB.

La propuesta central es de eficiencia y accesibilidad: un modelo de aproximadamente 1.000 millones de parametros (999.885.952 exactos segun los pesos safetensors) que cabe en hardware muy modesto, incluida CPU, y que mantiene un rendimiento razonable en persa gracias a la estrategia QAT en lugar de una cuantizacion post-entrenamiento agresiva. Segun la model card, la perplexity en texto persa retenido mejora un 18,57% respecto al checkpoint F16, mientras que una version anterior basada en IQ4_XS con vocabulario podado empeoraba un 24,51%.

Es relevante ahora porque cubre un nicho poco atendido: modelos ligeros y desplegables localmente para persa, un idioma con escasa representacion en el ecosistema open source. El modelo esta pensado para inferencia en produccion de bajo coste, prototipado rapido y despliegue en entornos con recursos limitados, no para tareas de razonamiento complejo propias de modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en la invocacion de ejemplo con llama.cpp (contexto nativo de Gemma 3 1B: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_0 (GGUF); checkpoint base QAT Q4_0; pesos safetensors sin cuantizar disponibles |
| Idiomas soportados | Persa (fa), ingles (en) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors, GGUF (Q4_0) |
| Tamano del repo | 11,1 GB |
| Tamano del archivo GGUF Q4_0 | 687 MiB |
| Modelo base | google/gemma-3-1b-it-qat-q4_0-unquantized |
| Libreria | transformers, llama.cpp, text-generation-inference |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 1B, un transformer decoder-only de la familia Gemma 3 de Google. El checkpoint de partida es la variante instruct (`-it`) sometida a quantization-aware training con cuantizacion Q4_0 (`qat-q4_0-unquantized`), lo que significa que el modelo original fue entrenado teniendo en cuenta el ruido de cuantizacion a 4 bits, de modo que la perdida de calidad al comprimir es menor que con cuantizacion post-entrenamiento convencional.

El ajuste realizado por iman1377 se centra en adaptar el modelo al persa y empaquetarlo en un unico archivo GGUF Q4_0 sin codigo personalizado. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales; esos datos figuran como no disponibles. La innovacion tecnica destacable es precisamente el uso del checkpoint QAT como base, que segun las mediciones del autor reduce la perplexity en persa un 18,57% frente al modelo F16, en contraste con la estrategia anterior de poda de vocabulario e IQ4_XS, que la empeoraba un 24,51%. El modelo conserva el formato de chat conversacional de Gemma 3 y se ejecuta con llama.cpp, incluyendo soporte de flash attention (`-fa on`).

## Capacidades

- Generacion de texto conversacional multi-turno en persa e ingles, con formato de chat instruct.
- Respuesta a preguntas factuales sencillas (por ejemplo, capitales, definiciones breves).
- Generacion de codigo basico, incluyendo funciones en Python, segun los probes de la model card.
- Listados y resumenes breves de conceptos (por ejemplo, aplicaciones de machine learning).
- Capacidad multilingue limitada a persa e ingles.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio; el modelo es exclusivamente de texto.
- Compatible con text-generation-inference y endpoints compatibles, ademas de llama.cpp.

## Casos de uso

- Asistente conversacional en persa para atencion al cliente: el modelo puede gestionar dialogos multi-turno con contexto de hasta 4096 tokens, adecuado para consultas frecuentes en comercio electronico o soporte basico, con un archivo de 687 MiB desplegable en un solo servidor.
- Despliegue en CPU o GPUs de gama baja: al caber en 687 MiB en Q4_0, permite ejecutar un chatbot persa en un portatil, una Raspberry Pi de gama alta o un servidor sin GPU dedicada mediante llama.cpp.
- Prototipado rapido de aplicaciones NLP en persa: investigadores y desarrolladores pueden validar pipelines de generacion de texto, traduccion asistida o resumen sin invertir en infraestructura de GPU.
- Generacion de codigo auxiliar en entornos educativos: el modelo produce funciones sencillas (por ejemplo, sumas en Python) y puede integrarse en asistentes de aprendizaje o documentacion tecnica bilingue.
- Procesamiento por lotes de bajo coste: con un throughput de aproximadamente 2.200 tok/s en una T4 con 256 peticiones concurrentes, es viable para clasificacion, etiquetado o generacion masiva de textos cortos en persa.
- Sistemas embebidos y edge computing: su tamano reducido y su licencia Gemma permiten integrarlo en aplicaciones locales de escritorio o moviles que requieran privacidad de datos sin enviar texto a la nube.
- Base para ajuste fino adicional: el checkpoint safetensors sin cuantizar del repositorio sirve como punto de partida para tareas especificas en persa con recursos limitados.

## Benchmarks y rendimiento

Los datos publicados por el autor se midieron en una Tesla T4 con llama.cpp y flash attention activado.

| Metrica | Valor | Condiciones |
|---|---|---|
| Generacion de texto (tg128) | 162,37 tok/s | 1x T4, flujo unico |
| Procesamiento de prompt (pp512) | 7.035 tok/s | 1x T4, flujo unico |
| Throughput por lotes | ~2.200 tok/s | 1x T4, 256 peticiones concurrentes |
| Throughput por lotes | ~4.300 tok/s | 2x T4 independientes, 256 cada una |
| Perplexity en persa retenido vs F16 | -18,57% | Esta version QAT Q4_0 |
| Perplexity en persa retenido vs F16 | +24,51% | Version anterior IQ4_XS con vocabulario podado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de calidad son los cuatro probes de la model card (esperado 4/4) y las mediciones de perplexity.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-1 GB para el archivo GGUF Q4_0, mas overhead de contexto; con contexto de 4096 tokens el consumo total ronda 1-2 GB.
- GPU recomendadas: Tesla T4 (medida por el autor), cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU pura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 3050, RTX 4090, etc.) e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp-python), Ollama (mediante importacion del GGUF), text-generation-inference y endpoints compatibles; transformers con los pesos safetensors.
- Latencia y throughput estimados: 162 tok/s en generacion y 7.035 tok/s en procesamiento de prompt en una T4 de flujo unico; ~2.200 tok/s agregados con 256 peticiones concurrentes en una T4.
- En CPU el rendimiento sera considerablemente menor y dependera del numero de nucleos y del soporte de instrucciones vectoriales; no se proporcionan cifras de CPU en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Optimized-Persian-LLM (este) | ~1B | 4096 (en ejemplo) | fa, en | Gemma | safetensors, GGUF |
| google/gemma-3-1b-it | ~1B | no disponible | multilingue | Gemma | safetensors |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 | multilingue (incluye fa de forma limitada) | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 1B Instruct | ~1,2B | 131.072 | multilingue | Llama 3.2 | safetensors, GGUF |

La comparativa se basa en caracteristicas generales de modelos de la misma categoria; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada. La ventaja diferencial de este modelo es su especializacion en persa y su empaquetado QAT Q4_0 listo para llama.cpp; sus desventajas son el contexto mas corto documentado y una licencia mas restrictiva que Apache 2.0.

## Limitaciones y advertencias

- El modelo tiene solo ~1B de parametros, por lo que su capacidad de razonamiento complejo, matematicas avanzadas y conocimiento factual es limitada en comparacion con modelos de mayor escala.
- Riesgo de alucinacion elevado en preguntas factuales fuera de dominios comunes; los probes de la model card son deliberadamente simples.
- La cobertura linguistica se limita a persa e ingles; el rendimiento en otros idiomas no esta garantizado.
- El contexto documentado en el ejemplo es de 4096 tokens; no se confirma en la informacion disponible cual es el contexto nativo maximo de Gemma 3 1B ni si el ajuste lo preserva.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de Google antes de desplegar en produccion.
- El modelo se distribuye principalmente como GGUF Q4_0; el uso de los pesos safetensors sin cuantizar requiere mas memoria y no esta documentado en detalle.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; en produccion conviene anadir filtros y evaluacion propia.
- El autor es un desarrollador independiente, no Google; la calidad del ajuste y el mantenimiento futuro no estan garantizados por el fabricante original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iman1377/Optimized-Persian-LLM
- Modelo base: https://huggingface.co/google/gemma-3-1b-it-qat-q4_0-unquantized
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- Pagina oficial de Gemma de Google: https://ai.google.dev/gemma
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
