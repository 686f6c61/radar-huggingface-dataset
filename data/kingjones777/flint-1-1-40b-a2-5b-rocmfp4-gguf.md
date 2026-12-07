# kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 1.1 40B-A2.5B ROCmFP4 GGUF es una cuantizacion en 4 bits del modelo RecursiveSI/flint-v1.1, un modelo de lenguaje de tipo mezcla de expertos (MoE) disenado especificamente para tareas de codigo y agentes. Lo publica el usuario kingjones777 y esta optimizado para ejecutarse en hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante el motor de inferencia Super ROC. El modelo base cuenta con 39.785.299.488 parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que lo hace adecuado para despliegues en equipos con memoria unificada en lugar de GPUs dedicadas de gran formato.

La relevancia de esta ficha radica en que es una de las pocas builds cuantizadas especificamente para el ecosistema ROCm sobre APUs Strix Halo, un segmento en crecimiento para inferencia local de modelos grandes. El archivo ocupa 23,43 GB y emplea un esquema de cuantizacion mixto: expertos en ROCmFP4 (4,5 bits con doble escala) y el resto de tensores criticos (embeddings, salida, atencion y primeras capas) en Q8_0. La receta COHERENT-PAS busca preservar la coherencia de la salida tras la cuantizacion agresiva de los expertos.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y esta pensado para servir conversaciones, generacion de codigo y flujos de agentes con tool calling. Su ventana de contexto nativa alcanza los 65.536 tokens en la configuracion de servicio documentada, con decodificacion especulativa opcional mediante un drafter DFlash2 publicado por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 49 capas (14 de atencion completa sin codificacion posicional, 35 de ventana deslizante de 513 tokens con RoPE), attention sinks aprendidos y 256 expertos con enrutamiento sigmoide mas un experto compartido sin compuerta |
| Parametros totales | 39.785.299.488 (39,8B) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | 65.536 tokens en la configuracion de servicio documentada (40.960 con la receta por defecto) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits, doble escala) para expertos; Q8_0 para embeddings, salida, atencion, capas 0-1 y expertos compartidos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 23,43 GB) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE de 49 capas que combina dos regimenes de atencion: 14 capas de atencion completa sin codificacion posicional y 35 capas de ventana deslizante de 513 tokens con RoPE. Cada capa incorpora attention sinks aprendidos, un mecanismo que permite al modelo "aparcar" atencion en posiciones sinteticas y que suele mejorar la estabilidad en contextos largos. El componente MoE consta de 256 expertos con enrutamiento sigmoide y un experto compartido sin compuerta, del cual se activan aproximadamente 2,5B parametros por token.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se indica que Flint 1.1 reutiliza la misma arquitectura y base preentrenada que Flint 1.0, con un post-entrenamiento nuevo, y que la receta de cuantizacion COHERENT-PAS se aplico de forma identica a la de la build 1.0. Esta build concreta introduce tipos de tensor ROCmFP4 (identificadores >= 100) que el llama.cpp estandar no reconoce, por lo que requiere el motor Super ROC 0.22.6 o posterior. La decodificacion especulativa se apoya en un drafter DFlash2 de 433.467.072 bytes, con verificacion token a token contra la salida del modelo principal.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Generacion y continuacion de codigo, incluyendo Python y otros lenguajes, con soporte de razonamiento previo a la respuesta.
- Tool calling y function calling, orientado a flujos de agentes.
- Razonamiento multi-paso para tareas de agente.
- Modo de razonamiento explicito en las respuestas de chat (la model card menciona respuestas "with reasoning").
- Decodificacion especulativa opcional mediante drafter DFlash2, con preservacion de la salida greedy.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de codigo en local: el modelo puede completar funciones y continuar codigo (la model card verifica la continuacion de `def fibonacci(n):` con 43/48 tokens coincidentes con la referencia en BF16), lo que lo hace util para autocompletado en editores sobre una APU Strix Halo sin GPU dedicada.
- Agente de desarrollo con tool calling: gracias a su soporte de function calling y razonamiento multi-paso, puede integrarse en pipelines que consulten APIs, ejecuten tests o consulten documentacion dentro de un bucle de agente.
- Atencion al cliente automatizada: con 65.536 tokens de contexto puede mantener conversaciones largas con historial extenso y documentos de referencia adjuntos, manteniendo coherencia entre turnos.
- Servicio de chat en estacion de trabajo AMD: el archivo esta medido sobre Ryzen AI Max+ 395 con 128 GiB de memoria unificada, por lo que es adecuado para desplegar un asistente interno en un equipo de sobremesa con ROCm 7.2.4.
- Generacion de codigo en produccion con verificacion: la decodificacion especulativa con DFlash2 acelera la generacion entre un 7,6 % mas lenta y un 36,2 % mas rapida segun el caso, y la verificacion token a token garantiza que las respuestas greedy coincidan con el servicio sin drafter (12 de 12 peticiones).
- Procesamiento de documentacion tecnica larga: con prompts de hasta 32.000 tokens mantiene velocidades de generacion de 51,4 a 60,1 tok/s, adecuado para resumir o analizar manuales y repositorios extensos.
- Prototipado de agentes en entornos con memoria unificada: al ocupar 23,43 GB, deja margen en los 128 GiB del sistema para el drafter, la cache KV y otras cargas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar reporta metricas de calidad frente a una implementacion de referencia en float32 sobre los pesos BF16, medidas con el motor Super ROC y la receta tuned:

| Comprobacion | Este archivo (token a token / una pasada de prompt) |
|---|---:|
| Continuacion Python, `def fibonacci(n):` (48 tokens) | 43/48 / 43/48 |
| Respuesta de chat con razonamiento (160 tokens) | 146/160 / 149/160 |
| Continuacion de prosa, `The capital of France is` (48 tokens) | 31/48 / 33/48 |

Perplejidad sobre texto tecnico mixto largo (2 ventanas de 1024 tokens, se puntua la segunda mitad, sin BOS): 410,97 (token a token) / 410,94 (una pasada de prompt) para este archivo, frente a 442,25 de la referencia BF16.

Rendimiento medido en Ryzen AI Max+ 395, ROCm 7.2.4, release 0.22.5, temperatura 0, cache de prompt fria, 256 tokens generados:

| Tokens de prompt | Prompt sin drafter (tok/s) | Prompt con DFlash2 (tok/s) | Generacion sin drafter (tok/s) | Generacion con DFlash2 (tok/s) |
|---:|---:|---:|---:|---:|
| 832 a 857 | 2.567 | 2.401 | 70,6 | 83,1 |
| 1.859 a 1.884 | 2.834 | 2.655 | 70,0 | 81,8 |
| 8.213 a 8.238 | 2.676 | 2.531 | 64,5 | 64,1 |
| 32.601 a 32.626 | 1.584 | 1.537 | 51,4 | 60,1 |

Con la receta por defecto (sin `--recipe tuned`, contexto 40.960), la generacion sin/con drafter es: 66,4/72,5; 64,4/68,1; 53,7/50,2; 35,5/30,4 tok/s para los mismos tamanos de prompt.

## Requisitos de hardware

- VRAM o memoria unificada: el archivo GGUF ocupa 23,43 GB; con cache KV para 65.536 tokens y el drafter DFlash2 (433 MB) se recomienda al menos 32 GB de memoria unificada o VRAM. La build esta medida en un sistema con 128 GiB.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado. No hay datos de funcionamiento en GPUs NVIDIA ni en otras arquitecturas AMD.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; no se documenta su comportamiento en RTX 4090 u otras GPU de consumo con 24 GB, donde el archivo completo no cabria junto con cache KV.
- Opciones de despliegue: Super ROC 0.22.6 o posterior (motor obligatorio, ya que llama.cpp estandar no soporta la arquitectura `flint` ni los tipos de tensor ROCmFP4). Paquetes precompilados en la pagina de releases del proyecto.
- Latencia y throughput: ver tabla de benchmarks; generacion entre 51,4 y 83,1 tok/s segun tamano de prompt y uso de drafter, y procesamiento de prompt entre 1.537 y 2.834 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Flint 1.1 40B-A2.5B ROCmFP4 (esta ficha) | 39,8B totales / ~2,5B activos | 65.536 | Apache 2.0 | GGUF ROCmFP4 | Optimizado para Strix Halo con Super ROC |
| Flint 1.0 40B-A2.5B ROCmFP4 | 39,8B totales / ~2,5B activos | no disponible | Apache 2.0 | GGUF ROCmFP4 | Build previa con la misma receta COHERENT-PAS; requiere Super ROC |
| RecursiveSI/flint-v1.1 (base) | 39,8B totales / ~2,5B activos | no disponible | no disponible | safetensors (BF16) | Checkpoint original sin cuantizar; referencia de calidad |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de motor propietario del ecosistema: requiere Super ROC 0.22.6 o posterior; llama.cpp estandar no reconoce la arquitectura `flint` ni los tipos ROCmFP4.
- Limitacion conocida de Super ROC 0.22.6: la primera vez que se sirve un prompt de mas de 2.048 tokens, la respuesta puede diferir de servicios posteriores del mismo prompt (las puntuaciones difieren en torno a 1e-4); se puede evitar con `SUPERROC_CACHE_GRID_CHECKPOINTS=0`.
- Desbordamiento numerico en versiones antiguas: en una capa los productos de expertos alcanzan 1,2 millones, fuera del rango F16 de la ruta de prompt tuned; las releases anteriores a 0.22.0 devuelven logits no finitos en algunos prompts largos con `--recipe tuned`.
- Perplejidad alta en prosa cruda: 410,97 frente a 442,25 de la referencia BF16; el modelo esta pensado para chat y agentes, no como modelo de lenguaje general.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion: no se documentan evaluaciones especificas de fidelidad factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base RecursiveSI/flint-v1.1 y del drafter DFlash2 antes de desplegar en produccion.
- El rendimiento medido corresponde exclusivamente a hardware Strix Halo con ROCm 7.2.4; extrapolar esas cifras a otras plataformas no esta respaldado por datos.

## Enlaces

- [Hugging Face: kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF](https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF)
- [Modelo base: RecursiveSI/flint-v1.1](https://huggingface.co/RecursiveSI/flint-v1.1)
- [Build previa Flint 1.0: kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF](https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF)
- [Drafter DFlash2: incoai/Flint-DFlash2-GGUF](https://huggingface.co/incoai/Flint-DFlash2-GGUF)
- [Motor de inferencia Super ROC (GitHub)](https://github.com/kingjones30/superroc)
- [Releases de Super ROC](https://github.com/kingjones30/superroc/releases)
