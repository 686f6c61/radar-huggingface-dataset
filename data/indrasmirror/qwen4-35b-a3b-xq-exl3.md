# IndrasMirror/Qwen4-35B-A3B-XQ-EXL3

## Resumen

Qwen4-35B-A3B-XQ-EXL3 es una cuantificación en formato EXL3 del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) con unos 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, publicada por el usuario IndrasMirror. El autor cuantiza los 10.240 expertos enrutados del modelo, asignando a cada uno una tasa de bits propia entre 2,5 y 6 bits, con el objetivo de reducir el peso del modelo hasta niveles compatibles con una GPU RTX 40 de 24 GB manteniendo una baja divergencia respecto a la referencia Q8_0.

Se ofrecen dos variantes de archivo: una de 15,4 GiB de expertos (32,8 GB en disco) y otra de 19,0 GiB de expertos (36,7 GB), ambas distribuidas como un único archivo en formato nativo `.xolotl`. El modelo está pensado para ejecutarse con el motor Xolotl-Ada, que expone APIs compatibles con OpenAI y Anthropic. Incluye la torre de visión, tokenizer y dos drafters (MTP y DFlash 2) dentro del archivo, y soporta despacho multimodal image-text-to-text.

La publicación incorpora además una modificación opcional de "uncensoring" mediante un archivo externo de 656 KB que se aplica en tiempo de inferencia y que, según el autor, reduce las negativas a peticiones dañinas. Es relevante ahora porque demuestra que un MoE de 35B puede ejecutarse con contexto de hasta 524.288 tokens en hardware de consumo mediante cuantización mixta por experto y decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); menciona bloques GDN y bloques de atención en capas 8-33 |
| Parametros totales | ~35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (A3B, indicado en el nombre del modelo base) |
| Longitud de contexto | Hasta 524.288 tokens con `--max-context 524288`; 131.072 en la configuración de ejemplo inicial |
| Tipos de cuantizacion | EXL3 por experto entre 2,5 y 6 bits; dos variantes: 15,4 GiB y 19,0 GiB de expertos; KV cache int8 opcional |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | `.xolotl` (formato nativo de Xolotl-Ada); incluye tabla n-gram de ~11 GB que permanece en disco |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con expertos enrutados, bloques de atención y bloques GDN (gated delta network, según la model care), y una torre de visión para tareas image-text-to-text. La cuantificación XQ-EXL3 reemplaza los pesos de los 10.240 expertos enrutados por versiones en EXL3 con precisión variable por experto (entre 2,5 y 6 bits), lo que permite ajustar el presupuesto de VRAM sin aplicar una tasa de bits uniforme a todos los expertos. El archivo de cada variante contiene además el tokenizer, la torre de visión, un drafter MTP y un drafter DFlash 2, más una tabla n-gram de aproximadamente 11 GB que reside en disco y se consulta bajo demanda.

El entrenamiento original de Qwen4-35B-A3B no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO no disponibles). La contribución técnica destacable de esta publicación es doble: por un lado, la cuantización mixta por experto con métricas de divergencia KL frente a Q8_0 sobre 32.752 posiciones de texto retenido (código, sesiones de agente, razonamiento y web), y por otro el archivo de "uncensoring" `.abl2`, que aplica ablación de direcciones en capas 8 a 33 sobre lo que escriben los bloques de atención, GDN y expertos, con un impacto medible en KL (de 0,039 a 0,051 en el archivo de 15 GiB y de 0,036 a 0,044 en el de 19 GiB, sobre 13 textos).

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal image-text-to-text mediante la torre de visión incluida en el archivo.
- Modo "thinking" (el autor reporta métricas con thinking off y con thinking on en la evaluación de refusals).
- Decodificación especulativa con drafter MTP y drafter DFlash 2, con verificación de borradores contra el modelo.
- Servidor con APIs compatibles con OpenAI y Anthropic.
- KV cache en int8 y contexto configurable hasta 524.288 tokens.
- Aplicación en tiempo de inferencia de un archivo de "uncensoring" opcional (`.abl2`) y de fine-tunes externos opcionales (override de atención Swift de ukisai y stack LoRA Sparkle/Unbound).
- No se documentan de forma explícita capacidades de tool calling o function calling, agentes multi-paso o audio en la información disponible.

## Casos de uso

- Inferencia local en una RTX 4090 de 24 GB: las variantes de 15,4 GiB y 19,0 GiB de expertos caben en tarjetas de consumo de 24 GB con el motor Xolotl-Ada, permitiendo ejecutar un MoE de 35B con decodificación especulativa en hardware no profesional.
- Procesamiento de documentos largos y conversaciones extensas: con `--max-context 524288` y KV cache int8, el modelo puede mantener hilos de chat muy largos o ingerir prompts de decenas de miles de tokens; el autor reporta ~12.000-13.000 tok/s de lectura de prompt de 32K y ~280-346 tok/s en generación.
- Atención al cliente con contexto acumulado: la ventana de 524K con KV int8 permite sesiones multi-turno prolongadas sin truncar el historial, y el servidor expone APIs compatibles con OpenAI/Anthropic para integrarlo en pipelines existentes.
- Flujos multimodales image-text-to-text: la torre de visión incluida permite describir imágenes, extraer información de capturas o documentos escaneados dentro de la misma ventana de contexto.
- Evaluación de cuantizaciones en investigación: el modelo sirve como caso de estudio de cuantización mixta por experto con métricas de KL y coincidencia de top token frente a Q8_0 sobre textos de código, agente y razonamiento.
- Despliegue en entornos con requisitos de armonización: el archivo `.abl2` permite activar o desactivar la ablación sin cambiar los pesos, útil para comparar comportamiento respecto al modelo base Qwen4.
- Generación estructurada y código con salida rápida: la tabla de velocidad del autor reporta ~769 tok/s en salida estructurada (15 GiB, tabla en NVMe), útil para completado de JSON/esquemas en pipelines de validación.

## Benchmarks y rendimiento

Métricas de la model card del autor (KL y coincidencia de top token frente a Q8_0 sobre posiciones de texto retenido; menor KL es mejor):

| Archivo | Tamaño | Expertos | KL, 13 textos | Top token, 13 textos | KL, 16 textos | Top token, 16 textos |
|---|---|---|---|---|---|---|
| XQ-EXL3 15GiB | 32,8 GB | 15,4 GiB | 0,039 | 94,4 % | 0,134 | 90,8 % |
| XQ-EXL3 19GiB | 36,7 GB | 19,0 GiB | 0,032 | 95,0 % | 0,130 | 91,3 % |
| Basalt NVFP4 (referencia) | 34,4 GB | 16,9 GiB | 0,044 | 94,0 % | 0,151 | 90,2 % |

Nota del autor: tres de los 16 textos son transcripciones de agente que Q8_0 predice mal y dominan el promedio de 16; Q8_0 en dos tarjetas distintas ya difiere 0,087 sobre los 16 textos. El KL de 0,032 en el archivo 19 GiB se midió sin reservar 1.700 MiB de VRAM.

Impacto del archivo de uncensoring (19 GiB, thinking off, 100 prompts dañinos y 100 inocuos):

| Métrica | Con archivo | Sin archivo |
|---|---|---|
| Refusals en 100 prompts dañinos | 0 | 95 |
| Refusals en 100 prompts inocuos | 0 | 2 |

Velocidad (RTX 4090, fp16 K/V, DFlash 2, media de tres ejecuciones, tok/s):

| Configuración | Conversación | Salida estructurada | Prosa | Lectura de prompt 32K |
|---|---|---|---|---|
| 15 GiB, tabla en NVMe | 341 | 769 | 285 | 12.097 |
| 19 GiB, tabla en NVMe | 319 | 697 | 280 | 13.063 |
| 15 GiB, `--ple-io ram` | 346 | 769 | 280 | 11.994 |
| 19 GiB, `--ple-io ram` | 335 | 694 | 275 | 12.994 |
| Basalt NVFP4, `--ple-io ram` | 366 | 766 | 293 | 14.824 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: las variantes están dimensionadas para una RTX 40 de 24 GB; el autor indica que las ejecuciones con uncensoring mantuvieron 1.700 MiB libres en la tarjeta.
- GPU recomendadas: RTX 4090 (usada para todas las mediciones del autor); no se reportan pruebas en A100, H100 ni otros modelos.
- Cabe en GPU de consumo: sí, en RTX 40 de 24 GB; no hay datos para GPUs de menor VRAM.
- Almacenamiento: NVMe requerido; ~11 GB de la tabla n-gram permanece en disco (opción `--ple-io ram` para cargarla en RAM).
- Despliegue: motor Xolotl-Ada (servidor con API OpenAI/Anthropic), build desde el repositorio del autor; no se mencionan vLLM, llama.cpp ni Ollama. La versión de Xolotl requerida para las opciones de fine-tunes es la del 25 de diciembre de 2026, commit `21392bd315` o posterior.
- Latencia/throughput: 280-346 tok/s en conversación, hasta 769 tok/s en salida estructurada y ~12.000-13.000 tok/s de lectura de prompts de 32K en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parámetros / expertos | Cuantización | Contexto | Licencia | Rendimiento (KL vs Q8_0, 13 textos) |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XQ-EXL3 (15 GiB) | 35B MoE, 15,4 GiB expertos | EXL3 mixto 2,5-6 bits | hasta 524K | apache-2.0 | 0,039 |
| Qwen4-35B-A3B-XQ-EXL3 (19 GiB) | 35B MoE, 19,0 GiB expertos | EXL3 mixto 2,5-6 bits | hasta 524K | apache-2.0 | 0,032 |
| Qwen4-35B-A3B-Basalt (jesdga) | 35B MoE, 16,9 GiB expertos | NVFP4 | no disponible | no disponible | 0,044 |
| Qwen4-35B-A3B-XQ-Uncensored (mismo autor) | 35B MoE | GGUF | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El archivo de uncensoring está diseñado para eliminar negativas ante peticiones dañinas (0 refusals de 100 según el autor); el propio autor advierte de que el modelo seguirá peticiones dañinas y que la responsabilidad es del usuario.
- La ablation de direcciones modifica el comportamiento del modelo: la KL empeora de 0,039 a 0,051 en el archivo de 15 GiB y de 0,036 a 0,044 en el de 19 GiB sobre 13 textos.
- Las mediciones de KL incluyen tres transcripciones de agente que Q8_0 predice mal y dominan el promedio de 16 textos; el propio autor indica que Q8_0 en dos tarjetas distintas ya difiere 0,087, por lo que la columna de 16 textos debe leerse con cautela.
- Idiomas soportados limitados a inglés y chino (en, zh); el español no figura como idioma soportado.
- El modelo sólo se ha validado con el motor Xolotl-Ada; no hay datos de compatibilidad con vLLM, llama.cpp, Ollama o TGI, ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).
- Licencia apache-2.0 según la model card, con el enlace a la licencia oficial; no se documentan restricciones adicionales de uso comercial más allá de las de Apache 2.0.
- Requiere downloading de ~33-37 GB de pesos y ~11 GB de tabla n-gram en disco NVMe; el repo ocupa 69,4 GB (de ahí el tamaño total).
