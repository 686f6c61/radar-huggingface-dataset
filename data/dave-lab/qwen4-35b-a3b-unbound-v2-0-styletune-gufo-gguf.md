# Dave-Lab/Qwen4-35B-A3B-Unbound-v2.0-StyleTune-Gufo-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-v2.0-StyleTune-Gufo-GGUF es una cuantizacion GGUF de precision mixta publicada por Dave-Lab sobre el modelo Qwen4-35B-A3B-Unbound v2.0 de nokeep, al que se le ha sustituido la cabeza de salida (`lm_head`) por una mezcla en BF16 de ratio 0,80/0,20 con Gryphe/Qwen4-35B-A3B-StyleTune. El resultado es un modelo orientado a roleplay, escritura creativa y generacion de texto sin censura editorial, con la estilistica de StyleTune aplicada sobre la logica de un modelo tipo MoE (35B totales, ~3B activos segun la nomenclatura del backbone).

El paquete esta construido especificamente para AMD Strix Halo (gfx1151) y para el runtime Gufo, manteniendo todas las capas del tronco, los expertos MoE, la tabla PLE y la cabeza MTP del modelo base sin tocar. Solo el tensor `output.weight` se reemplaza por la mezcla cuantizada en Q8_0. Incluye ademas un proyector de vision BF16 opcional (`mmproj-BF16.gguf`) tomado de nokeepai, lo que habilita inferencia multimodal en el runtime. La licencia es Apache 2.0 con el aviso de atribucion (NOTICE) exigido por la seccion 4(d).

Es relevante ahora porque representa un caso poco habitual: un GGUF "estrecho" (36,42 GB) pensado para una APU con memoria unificada, con receta de cuantizacion verificada tensor a tensor contra una whitelist de compatibilidad y con decodificacion especulativa MTP integrada, en lugar de un GGUF generico de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas SSM y hyper-connections (familia Qwen4-35B-A3B, variante qwen4exp); incluye tabla PLE/Engram y cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (56,4 B en metadatos del Hub; el nombre comercial indica 35B-A3B) |
| Parametros activos | No disponible en la informacion proporcionada (la nomenclatura A3B sugiere ~3B activos, dato no confirmado en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF de precision mixta: Q4_K, IQ4_NL, Q6_K, Q8_0, F32, BF16, F16 (912 tensores en total) |
| Idiomas soportados | No disponibles (la matriz imatrix de origen se denomina `unbound-v2.0-multilingual`, sin listado de idiomas) |
| Licencia | Apache 2.0 (con NOTICE de atribucion obligatorio) |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Unbound-v2.0-StyleTune-Gufo-Q4_K_XL.gguf`, 36,42 GB) + `mmproj-BF16.gguf` (0,90 GB) |

## Arquitectura y entrenamiento

El modelo es una combinacion de dos linajes: por un lado, Qwen4-35B-A3B-Unbound v2.0, un modelo base tipo DeepSeek/Qwen moderno con mezcla de expertos, bloques SSM, hyper-connections, tabla PLE/Engram y una cabeza MTP (Multiple Token Prediction) que permite decodificacion especulativa integrada (`blk.40.*`). Por otro, la mezcla de la cabeza de salida con StyleTune, que en una mezcla `lm_head` al 0,80/0,20 (StyleTune / Unbound v2.0) en float32 antes de cuantizar a Q8_0.

El proceso de cuantizacion, segun la model card, es el siguiente: el tronco de 40 capas, los expertos MoE, la tabla PLE y la cabeza MTP provienen intactos del v2.0 de nokeep. Solo `output.weight` se reemplaza por la mezcla en BF16 de los dos `lm_head.weight` originales (blend 0,80/0,20 en float32, despues cuantizado a Q8_0). La cuantizacion se hace con `llama-quantize` de llama.cpp (build b13678) con `--allow-requantize --imatrix`, usando una imatrix de 599 chunks (`unbound-v2.0-multilingual`), y se verifica que todos los 912 tensores cumplan la whitelist de Gufo (`qwen4exp_model/weights.cpp`), sin `Q5_0`, `Q4_0` ni `IQ*` en los expertos enrutados. Las dimensiones de tensor se normalizan a 1D-3D eliminando ejes de tamano 1 para compatibilidad con Gufo y llama.cpp (PR #31845+). No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles principalmente, segun la matriz de instrucciones y los prompts ejemplo de la model card.
- Roleplay y escritura creativa: la mezcla de StyleTune pretende mejorar la fluidez y el registro de personaje en narrativa, sin censura editorial ("uncensored").
- Razonamiento con control de esfuerzo (reasoning effort): la tarjeta menciona `--reasoning-effort low` como ajuste recomendado en Gufo, lo que indica soporte para multiples niveles de "thinking".
- Capacidad multimodal: con el `mmproj-BF16.gguf` (clip / qwen3vl_merger, 334 tensores) admite entrada de imagen (vision-lenguaje).
- Soporte de especulacion MTP: la cabeza `blk.40.*` de Qwen4-35B-A3B se conserva cuantizada en Q8_0 y se usa con `--speculative mtp`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte para agentes y multi-step reasoning: no disponible explicitamente; la model card solo menciona razonamiento y chat.
- Multilingue: la imatrix se llama `unbound-v2.0-multilingual`, pero no se listan idiomas concretos.

## Casos de uso

- Roleplay conversacional local: el modelo combina un tronco Qwen4 con una `lm_head` afinada para estilo narrativo (StyleTune) y ajustes recomendados (`temperature=1.0`, `min_p=0.10`, `presence_penalty=0.25`), lo que lo hace adecuado para personajes con voz consistente en una APU Strix Halo sin depender de la nube.
- Escritura creativa asistida: la mezcla al 0,80/0,20 en la cabeza de salida favorece giros estilisticos y vocabulario menos generico en relatos y dialogos; el ajuste `temperature=0.7, top_p=0.95` permite usarlo como asistente de redaccion con menor temperatura.
- Prototipado de asistentes conversacionales sin restricciones editoriales: el "uncensored" del backbone evita el rechazo sistematico en prompts de ficcion violenta o temas sensibles, util en investigacion de narrativa o simulacion.
- Analisis de imagenes con vision: con `mmproj-BF16.gguf` cargado via `--mmproj`, el modelo puede responder preguntas sobre imagenes; util para tareas de descripcion de capturas, alt-text y clasificacion visual ligera en un solo dispositivo.
- Despliegue en hardware AMD Strix Halo: la receta esta verificada tensor a tensor para Gufo y llama.cpp, lo que reduce el riesgo de errores de carga o cuantizacion en un runtime menos trillado que la ruta NVIDIA.
- Inferencia de baja latencia con MTP: la cabeza especulativa del Qwen4-35B-A3B se conserva y puede usarse con `--speculative mtp`; en un 35B-A3B con ~3B activos, esto duplica potencialmente la velocidad de generacion en decodificacion.
- Investigacion sobre tecnicas de mezcla de cabezas (`lm_head` merge) a 0,80/0,20: la receta es reproducible porque la model card documenta los tensores, el metodo y las builds; util para estudiar hasta que punto la estilistica se puede cambiar sin reentrenar.
- Base para fine-tuning o cuantizacion adicional: al tener el tronco sin tocar y la cabeza cuantizada, el modelo sirve como punto de partida para derivados en la familia Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 36,42 GB para el modelo de texto en Q4_K_XL; 37,32 GB si se anade el proyector BF16 de 0,90 GB. Es una cuantizacion mixta con bloques Q8_0 (433 tensores), Q6_K (40), IQ4_NL (1) y Q4_K (80).
- GPU recomendadas: AMD Strix Halo (gfx1151) es el objetivo declarado, con el runtime Gufo. No se documentan recomendes especificas para RTX 4090, A100 ni H100 en la informacion disponible, pero una GPU con 48 GB o mas de VRAM podria alojar la version Q4_K_XL.
- Cabe en consumer GPU: el paquete de 36,42 GB no cabe en GPUs de 24 GB; una RTX 4090 de 24 GB no puede cargar el modelo completo en VRAM. En APU Strix Halo con memoria unificada (p. ej. 64 GB compartidos) si es viable.
- Opciones de despliegue: Gufo (`gufo serve llm` con `--speculative mtp` y, opcionalmente, `--mmproj`), y llama.cpp / GGUF-compatible por el formato. La model card indica compatibilidad con endpoints; no menciona vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles. Solo hay indicacion de que con `--speculative mtp` se activa decodificacion especulativa, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v2.0-StyleTune-Gufo (este) | 56,4 B totales (nombre: 35B-A3B) | No disponible | No disponible | Apache 2.0 + NOTICE | GGUF en HF, orientado a Gufo/Strix Halo |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF | Mismo backbone, sin mezcla StyleTune | No disponible | No disponible | Apache 2.0 | GGUF en HF; incluye su propio mmproj |
| Gryphe/Qwen4-35B-A3B-StyleTune | Mismo backbone, sin mezcla; solo `lm_head` | No disponible | No disponible | Apache 2.0 | HF, formato BF16/otro, no disponible detalle |
| nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune | Mismo concepto en v1.4 | No disponible | No disponible | No disponible | HF |

El modelo de Dave-Lab es una variante cuantizada del de nokeep con la `lm_head` de StyleTune mezclada al 0,80/0,20; se diferencia de los originales en que es el unico de la familia descrito como especifico para Gufo/Strix Halo y con MTP integrado en el GGUF.

## Limitaciones y advertencias

- El modelo esta etiquetado como "uncensored": carece de filtros editoriales y puede generar contenido sensible, violento o explicit appropiate; su uso en producto orientado al publico requiere moderacion externa.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados, y la mezcla de cabezas puede introducir deriva estilistica sin validacion en tareas factuales.
- La sustitucion de la `lm_head` por una mezcla a 0,80/0,20 (procedente de StyleTune) es una intervencion cosmetica y severa sobre la distribucion de tokens; el comportamiento en tareas de codigo, matematicas o tool calling puede degradarse sin aviso frente al Unbound v2.0 original.
- La compatibilidad con llama.cpp depende de una build reciente (PR #31845+) por la normalizacion de dimensiones de tensor; builds antiguas pueden fallar al cargar el GGUF.
- Las dimensiones del archivo (36,42 GB) lo hacen inviable en GPUs consumer de 24 GB; el "fits" solo aplica a hardware con memoria unificada de 48 GB o mas.
- La licencia Apache 2.0 obliga a mantener el archivo NOTICE de atribucion (seccion 4(d)); la redistribucion sin el NOTICE incumple la licencia.
- El modelo y la model card estan en ingles; no se han publicado evaluaciones en castellano ni en otros idiomas, a pesar del nombre `multilingual` de la imatrix.
- No se documentan politicas de privacidad ni garantias de reproducibilidad del blend float32 -> Q8_0 en otras builds de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dave-Lab/Qwen4-35B-A3B-Unbound-v2.0-StyleTune-Gufo-GGUF
- Modelo base (Unbound v2.0): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUF de origen (Unbound v2.0, con mmproj y NOTICE): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo de la mezcla StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Inspiracion original de la receta de merge: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune
- Qwen4-35B-A3B (modelo base original): https://huggingface.co/Qwen/Qwen4-35B-A3B
- nokeep.ai: https://nokeep.ai
- Runtime Gufo: https://github.com/gufo-org/gufo
- llama.cpp (herramienta `llama-quantize`): https://github.com/ggml-org/llama.cpp
