# BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4

## Resumen

Qwen4-35B-A3B-BE-NVFP4 es una compilacion cuantizada del modelo Qwen4-35B-A3B-BE, una version "uncensored" (sin los filtros de rechazo del modelo original) del Qwen4-35B-A3B de Qwen. La desarrolla el usuario independiente BlackwellBoy, no Qwen ni NVIDIA, y se distribuye bajo licencia Apache 2.0. El modelo base emplea una arquitectura MoE con 3B de parametros activos por token, aunque el checkpoint real en safetensors suma 56.823.261.843 parametros totales.

La aportacion principal de esta version es la cuantizacion de los expertos enrutados a NVFP4 mediante NVIDIA Model Optimizer, manteniendo el resto de pesos en BF16 y la tabla n-gram en FP8. El resultado es un checkpoint de 47 GB (11 shards safetensors) que cabe en una sola DGX Spark o en una RTX 5090, con un contexto declarado de 262.144 tokens y soporte para decodificacion especulativa mediante la capa MTP original de Qwen o el drafter DFlash2.

Es relevante para quienes quieren desplegar un modelo MoE grande en hardware Blackwell de consumo o de borde sin renunciar a velocidad: la model card reporta entre 470 y 710 tok/s en una RTX 5090 segun tarea y hasta 135 tok/s por usuario en una DGX Spark con un solo usuario. La etiqueta "heretic" indica que se ha aplicado un proceso de ablacion de rechazos sobre el modelo original, lo que cambia su comportamiento en contenido sensible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion lineal y SSM segun los flags de SGLang (linear-attn, mamba-ssm) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B por token (segun denominacion del modelo base) |
| Longitud de contexto | 262.144 tokens (declarado); la model card menciona pruebas hasta 524.288 tokens en el contexto completo |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 en tabla n-gram, BF16 en el resto; tag 8-bit / modelopt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, diseno estandar de Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 3B de parametros activos por token. Los flags de despliegue de SGLang (`--linear-attn-prefill-backend`, `--mamba-ssm-dtype`, `--qsa-indexer-dtype`) indican que la arquitectura combina atencion lineal, componentes SSM tipo Mamba y un indexador QSA, ademas de atencion completa. Incorpora una capa MTP (multi-token prediction) que actua como drafter integrado para decodificacion especulativa, y la model card menciona compatibilidad con el drafter externo DFlash2.

El proceso de creacion tiene dos fases documentadas. Primero, el modelo original se "descensura" con Heretic 2.1.0 (algoritmo ARA), partiendo de los ensayos publicados por davetha en `davetha/Qwen4-35B-A3B-Heretic`. Despues, los expertos enrutados se comprimen a NVFP4 con NVIDIA Model Optimizer, calibrado con datos propios del autor; la tabla n-gram se guarda en FP8 y el resto de pesos permanece en BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modo chat y prosa, con modo "thinking" desactivable (la model card evalua con thinking off).
- Razonamiento matematico: la model card reporta 195 de 200 en GSM8K.
- Conocimiento general: 294 de 400 en MMLU.
- Generacion de codigo y salida estructurada: la model card indica que codigo y structured output son las tareas mas rapidas (55-78 tok/s por usuario con 4 usuarios).
- Tool calling y function calling: SGLang se lanza con `--tool-call-parser qwen4`.
- Razonamiento multi-paso y agentes: soporte de parser de razonamiento `--reasoning-parser qwen4`.
- Decodificacion especulativa: capa MTP integrada y compatibilidad con DFlash2.
- Multilingue: la model card incluye una columna "Other languages" en sus pruebas de velocidad, pero no se detalla la lista de idiomas.
- Contexto largo: recuperacion de hechos ocultos 3 de 3 hasta 488K tokens segun la model card.

## Casos de uso

- Servicio multiusuario en una DGX Spark: con la receta Hibana en perfil `fast`, el modelo atiende a 4-8 usuarios simultaneos con 60-70 tok/s por usuario y hasta 256-264 tok/s agregados, adecuado para equipos pequenos que comparten un unico nodo.
- Asistente de codigo en estacion de trabajo con RTX 5090: mediante qwengine y el drafter MTP, alcanza 710 tok/s en tareas de codigo, lo que permite autocompletado e iteracion rapida en local.
- Procesamiento de documentos largos: con 262.144 tokens de contexto declarado y pruebas hasta 488K, sirve para resumir o consultar repositorios, expedientes o libros completos en una sola pasada.
- Generacion de salida estructurada y JSON: la model card situa el structured output entre las tareas mas rapidas, util para pipelines de extraccion de datos y rellenado de formularios.
- Agentes con tool calling: el parser `qwen4` de SGLang permite integrarlo en flujos de agentes que invocan APIs y funciones externas.
- Despliegue en produccion con SGLang o vLLM: el layout estandar de Hugging Face permite arrancarlo con el comando documentado y servir una API compatible con OpenAI en el puerto 30000.
- Experimentacion con modelos sin filtros de rechazo: el proceso Heretic lo hace util para investigacion sobre comportamiento de modelos y evaluacion de sesgos, con las cautelas legales correspondientes.

## Benchmarks y rendimiento

Calidad, en modo greedy y thinking off, en SGLang sobre una DGX Spark, frente a la version FP8 oficial de Qwen:

| Test | Qwen FP8 | Este modelo |
|---|---:|---:|
| GSM8K (de 200) | 193 | 195 |
| MMLU (de 400) | 295 | 294 |

Velocidad en una RTX 5090 con qwengine, un usuario, prompts nuevos, thinking off, mediana de tok/s:

| Drafter | Codigo | Prosa | Chat | Otros idiomas |
|---|---:|---:|---:|---:|
| MTP (Qwen 7 dic), greedy | 710 | 470 | 571 | 398 |
| DFlash2, greedy | 722 | 383 | 446 | 312 |

Velocidad multiusuario en una DGX Spark con Hibana `fast`, batch 8 y DFlash2, tok/s por usuario (mediana / usuario mas lento):

| Usuarios simultaneos | Por usuario (tok/s) | Total (tok/s) |
|---:|---:|---:|
| 1 | 135 | 105-139 |
| 4 | 70 / 40 | 150-192 |
| 6 | 68 / 33 | 192-262 |
| 8 | 60 / 33 | 256-264 |

Con el perfil `throughput` de Hibana se alcanzan 513-539 tok/s totales con 16 usuarios y 1.515-1.552 con 128. En prompts largos con MTP/DFlash2: 579/487 tok/s a 1.6K tokens, 550/305 a 124K, 520/360 a 239K, 432/373 a 322K, 382/386 a 390K y 402/326 a 438K.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 47 GB en disco; la model card indica que el contexto completo de 524.288 tokens cabe en 28.7 GB, lo que sugiere que el modelo se ejecuta con offload o cuantizacion adicional en el motor, no solo con los pesos en VRAM.
- GPU recomendadas: DGX Spark (Blackwell) y RTX 5090 son los objetivos documentados; tambien funciona en cualquier GPU con soporte para NVFP4 y suficiente memoria para el checkpoint.
- Cabe en GPU de consumo: si, en RTX 5090 segun la receta qwengine; en DGX Spark con la receta Hibana.
- Opciones de despliegue: SGLang (imagen `lmsysorg/sglang:qwen4`), Hibana, qwengine. La model card no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la seccion de benchmarks; en RTX 5090 se alcanzan 710 tok/s en codigo y 470 en prosa con MTP; en DGX Spark, 135 tok/s con un usuario y 60-70 tok/s por usuario con 4-8 usuarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BE-NVFP4 (este) | 56.8B totales, 3B activos | 262.144 | Apache 2.0 | Hugging Face | NVFP4 en expertos, uncensored |
| Qwen4-35B-A3B-BE | 56.8B totales, 3B activos | 262.144 | Apache 2.0 | Hugging Face | Version sin cuantizar del mismo autor |
| Qwen4-35B-A3B-BE-Spark | 56.8B totales, 3B activos | 262.144 | Apache 2.0 | Hugging Face | Build Basalt para un usuario en DGX Spark, 176 tok/s en codigo |
| Qwen4-35B-A3B (FP8 oficial de Qwen) | no disponible en la informacion | no disponible | no disponible | Hugging Face | Referencia de calidad en la model card (GSM8K 193/200, MMLU 295/400) |

## Limitaciones y advertencias

- Es un modelo "uncensored" (Heretic): se ha reducido deliberadamente la tendencia a rechazar peticiones, lo que puede producir contenido sensible, ofensivo o inseguro. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como cualquier LLM, puede inventar datos; la model card solo reporta MMLU y GSM8K, sin evaluaciones de factualidad.
- La calidad se ha medido con thinking off; el comportamiento en modo thinking no esta documentado.
- Los benchmarks de calidad son muy reducidos (200 y 400 preguntas) y los ha realizado el propio autor, no un tercero independiente.
- Idiomas soportados no disponibles: no hay lista oficial; la model card solo menciona "otros idiomas" en las pruebas de velocidad.
- La cuantizacion NVFP4 puede degradar tareas sensibles a precision; la model card no incluye una comparacion completa contra el modelo BF16 original.
- Requiere `--trust-remote-code` en SGLang, lo que ejecuta codigo Python del repositorio; conviene revisarlo antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin filtros recae en el desplegador.
- "Blackwell Edition" es un nombre propio del autor, no una release oficial de NVIDIA ni de Qwen; no hay garantia de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4
- Modelo base (sin cuantizar): https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE
- Build para un usuario en DGX Spark: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-Spark
- Drafter DFlash2 del autor: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-DFlash2
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Ensayos Heretic de davetha: https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic
- Receta Hibana multiusuario en DGX Spark: https://github.com/Blackwellboy/qwen4-be-spark-multi
- Receta qwengine para RTX 5090: https://github.com/Blackwellboy/qwen4-be-5090
- Hibana (repositorio): https://github.com/sharar-project/hibana
- qwengine: https://github.com/satellitedown/qwengine
- Heretic: https://github.com/p-e-w/heretic
- Qwen en Hugging Face: https://huggingface.co/Qwen
