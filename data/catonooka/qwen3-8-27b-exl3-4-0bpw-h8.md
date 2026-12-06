# catonooka/Qwen3.8-27B-EXL3-4.0bpw-h8

## Resumen

Qwen3.8-27B-EXL3-4.0bpw-h8 es una cuantizacion EXL3 de 4.0 bits por peso (con cabeza de salida en 8 bits) del modelo denso multimodal Qwen3.8-27B de Alibaba Qwen, convertida por el usuario catonooka con exllamav3 v1.6.6. El objetivo es hacer desplegable un modelo nativo vision-lenguaje de 27B en una unica GPU de consumo, concretamente una RTX 3090 de 24 GB, manteniendo contexto largo y velocidad de decodificacion alta gracias a decodificacion especulativa.

El modelo base Qwen3.8-27B es un transformer causal denso con codificador de vision, 64 capas, dimension oculta 5120 y una arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet con capas de atencion con compuerta (Gated Attention). Esta pensado para tareas de codigo, trabajo profesional, investigacion y agentes de horizonte largo, con control flexible del modo de razonamiento y comprension nativa de imagenes y videos.

La relevancia de este repositorio concreto es practica: demuestra un stack de inferencia medido (DSpine drafter, ventana especulativa de 8 tokens, verificacion dinamica, cache K/V de 8 bits) que alcanza entre 82 y 197 tok/s segun la carga de trabajo en hardware de gama consumer, con una perdida declarada nula en decodificacion greedy especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de vision; layout hibrido 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 27B (modelo base); 8.413.517.184 parametros en los tensores safetensors del repo cuantizado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 163.840 tokens con cache K/V de 8 bits en una RTX 3090 (pool configurado); el servicio Qwen Cloud del modelo base anuncia 1M por defecto |
| Tipos de cuantizacion | EXL3 4.0 bits por peso, cabeza de salida en 8 bits (h8); drafter complementario a 5.0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (formato EXL3 para exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 27B con 64 capas, dimension oculta 5120 y embedding de tokens de 248.320 entradas (con padding). La innovacion estructural es el layout hibrido: por cada bloque de cuatro subcapas, tres son Gated DeltaNet (atencion lineal con 48 cabezas para V y 16 para QK, dimension de cabeza 128) y una es Gated Attention clasica (24 cabezas para Q y 4 para KV, dimension de cabeza 256). Esta mezcla reduce el coste de atencion en contextos largos manteniendo capacidad expresiva. Ademas incorpora un codificador de vision para entrada image-text-to-text.

El modelo base ha pasado por preentrenamiento y postentrenamiento (los detalles de composicion del dataset, numero de tokens y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada). El repositorio cuantizado no reentrena nada: aplica conversion EXL3 con exllamav3 v1.6.6 y anade un stack de inferencia medido, con decodificacion especulativa sin perdida (suite de tests upstream 5/5), graficos CUDA en la pasada de verificacion y cache K/V de 8 bits que multiplica por 1.8 el contexto disponible al mismo VRAM (de 90k a 164k tokens en una 3090).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto, desactivable por peticion y con profundidad ajustable mediante `reasoning_effort`.
- Retencion de contexto de razonamiento historico mediante `preserve_thinking`.
- Generacion de codigo, con rendimiento medido especialmente alto en decodificacion (124 tok/s de pico en carga de codigo).
- Matematicas paso a paso y salida estructurada en JSON estricto (hasta 196,8 tok/s de pico en matematicas y 193,6 en JSON).
- Comprension nativa de imagenes y videos, incluidos diagramas STEM, documentos y videos de hasta una hora.
- Ejecucion agentica: planificacion autonoma, manejo de retroalimentacion del entorno y tareas de multiples pasos.
- Compatibilidad con harnesses y herramientas de desarrollo populares del ecosistema Qwen.
- Decodificacion especulativa con drafters DFlash2 y DSpine (bloques paralelos de 16).
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: con 124 tok/s de pico y 110 tipicos en carga de codigo sobre una RTX 3090, es viable integrarlo en un IDE o en un pipeline de CI/CD para revision de parches, generacion de tests y explicacion de diffs sin enviar codigo a la nube.
- Extraccion y validacion de JSON en produccion: la carga de estructura estricta alcanza 193,6 tok/s de pico y 106 tipicos, adecuado para normalizar documentos, rellenar esquemas y alimentar APIs con salida parseable.
- Analisis de documentos con vision: al ser un modelo nativo image-text-to-text con contexto de hasta 163.840 tokens, puede procesar lotes de PDFs escaneados, diagramas tecnicos o capturas y responder preguntas sobre ellos en una sola pasada.
- Agentes de horizonte largo: la planificacion autonoma y el manejo de feedback del entorno del modelo base, junto con el drafter DSpine optimizado para cargas agenticas, lo hacen apto para tareas de varios pasos con herramientas.
- Razonamiento matematico asistido: la receta de decodificacion paso a paso alcanza 196,8 tok/s de pico, util para tutoria, verificacion de derivaciones y generacion de problemas resueltos.
- Transcripcion y resumen de video: la comprension de videos de hasta una hora permite generar actas, indices de capitulos o busquedas semantivas sobre grabaciones.
- Despliegue en estacion de trabajo unica: con prefill de 1.600-1.750 tok/s en prompts de 18k tokens, sirve para prototipado rapido y demos internas sin infraestructura dedicada.

## Benchmarks y rendimiento

Rendimiento medido por el autor en 1x RTX 3090 (24 GB), flujo unico, greedy, con stack de produccion DSpine drafter (EXL3 5.0bpw), ventana 8 y verificacion dinamica c0.25:

| Carga de trabajo | Pico (tok/s) | Tipico (tok/s) |
|---|---:|---:|
| Prosa | 82,1 | 59-60 |
| Codigo | 124,2 | 110 |
| Estructura (JSON estricto) | 193,6 | 106 |
| Matematicas (paso a paso) | 196,8 | 125 |

Datos adicionales: prefill de 1.600-1.750 tok/s en estado estacionario con prompt de 18k tokens y ~715 tok/s con prompt de 150k tokens; suelo de decodificacion densa sin drafter de 42,4 tok/s. La cache K/V de 8 bits aporta +11-14% de velocidad de decodificacion y 1,8x de contexto al mismo VRAM. Los graficos CUDA en la pasada de verificacion aportan +5-13% en chat continuo y +11% en codigo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 16,8 GB en safetensors; con cache K/V de 8 bits y pool de contexto de 163.840 tokens cabe en 24 GB.
- GPU recomendadas: RTX 3090 (validada por el autor), RTX 4090 (24 GB, deberia caber con margen similar), A100 y H100 para mayor throughput y contexto.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la 3090 o la 4090.
- Despliegue: exllamav3 es el motor obligatorio para el formato EXL3; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que requeririan el modelo base en otro formato.
- Drafters compatibles: DFlash2 (mejor en prosa) y DSpine b16 (mejor en codigo y cargas agenticas).
- Latencia y throughput: ver tabla de benchmarks; el suelo sin decodificacion especulativa es de 42,4 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-EXL3-4.0bpw-h8 (este) | 27B denso | 163.840 tokens (pool en 3090) | EXL3 safetensors | Apache 2.0 | Cuantizacion comunitaria con stack medido |
| Qwen/Qwen3.8-27B (base) | 27B denso | 1M en servicio gestionado | Transformers, vLLM, SGLang | Apache 2.0 | Sin cuantizar; requiere mas VRAM |
| z-lab/Qwen3.8-27B-DFlash2 | Drafter auxiliar | No aplica | No disponible | No disponible | Acelera prosa con decodificacion especulativa |
| tencent/Qwen3.8-27B-DSpine-b16 | Drafter auxiliar (16 bloques) | No aplica | No disponible | No disponible | Mejor en codigo y agentes; paper arXiv:2609.36173 |

No se dispone de datos de benchmarks de calidad para comparar con alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo es utilizable con exllamav3; no hay versiones GGUF ni compatibilidad con otros motores, lo que limita la portabilidad.
- El rendimiento reportado procede de una unica configuracion (1x RTX 3090, flujo unico, greedy) y puede no extrapolarse a otros hardware o lotes.
- La decodificacion especulativa sin perdida esta verificada en greedy; con muestreo no greedy el comportamiento puede diferir.
- El contexto de 163.840 tokens depende de la cache K/V de 8 bits; con cache fp16 baja a unos 90k tokens en la misma GPU.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.
- Idiomas soportados no documentados en la model card del cuantizado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de los drafters de terceros (z-lab, Tencent) por separado.
- El modelo tiene 85 descargas y 0 likes: ecosistema pequeno, sin validacion comunitaria amplia.
- El servicio Qwen Cloud con contexto de 1M y herramientas integradas esta anunciado como proximo, no disponible aun.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/catonooka/Qwen3.8-27B-EXL3-4.0bpw-h8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de campana: https://github.com/catonooka/Dspine-senorita
- Perfil del autor: https://huggingface.co/catonooka
- X / Twitter del autor: https://x.com/catonooka
- exllamav3: https://github.com/turboderp-org/exllamav3
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Drafter DSpine b16: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Codigo y paper de DSpine: https://github.com/Tencent/DSpine
- Paper DSpine (arXiv:2609.36173): https://arxiv.org/abs/2609.36173
- Qwen Cloud, modelo Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
