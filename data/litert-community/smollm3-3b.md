# litert-community/SmolLM3-3B

## Resumen

SmolLM3-3B en formato LiteRT-LM es la conversion del modelo base HuggingFaceTB/SmolLM3-3B al runtime on-device de Google (LiteRT, anteriormente TensorFlow Lite) realizada por la comunidad litert-community. Se trata de un decoder de 3.000 millones de parametros con arquitectura transformer, atencion con GQA y un esquema NoPE en determinadas capas, entrenado con soporte multilingue y contexto largo, y publicado bajo licencia Apache-2.0.

El valor diferencial de esta ficha no es el modelo en si, sino su empaquetado: archivos `.litertlm` cuantizados a int8 y a int4 blockwise (bloque de 32 con OCTAV) pensados para ejecutarse en GPU de movil Android, iPhone, Mac, Raspberry Pi y PC con GPU integrada o dedicada, sin necesidad de servidores. El repositorio incluye tres variantes (int8 de 3,13 GB, int4 de 2,00 GB para conversaciones de hasta 2.048 tokens y una variante int4 con correccion para prompts largos en GPU de Windows) y mediciones reales de throughput en dispositivos como Galaxy S26, Pixel 8a y Mac Studio M4 Max, con decodificacion de hasta 131,8 tok/s en el Mac y 24,4 tok/s en el Galaxy S26.

Es relevante ahora porque permite desplegar un razonador de 3B completamente offline en hardware de consumo, con una diferencia de rendimiento relativamente pequena frente a la version int8 y con un coste de descarga de unos 2 GB, lo que lo hace apto para aplicaciones de privacidad estricta y entornos sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA y esquema de atencion NoPE |
| Parametros totales | 3.000 millones (modelo base SmolLM3-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (KV cache `ekv4096` en variantes int4) |
| Tipos de cuantizacion | int8 (pesos y computo entero); int4 blockwise (bloque 32) con OCTAV optimal-clipping simetrico y embeddings en INT8 |
| Idiomas soportados | no disponible (el modelo base declara soporte multilingue, sin listado cerrado) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tres archivos: 3,13 GB int8, 2,00 GB int4 y 2,01 GB int4 con correccion de prompts largos |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B es un decoder transformer de 3.000 millones de parametros con Grouped Query Attention y un schedule de atencion NoPE (sin positional embeddings en capas seleccionadas), lo que facilita la extrapolacion de contexto. El entrenamiento del modelo original, tal como lo describe la model card, incluye entrenamiento en contexto largo y soporte multilingue, pero la informacion disponible en esta ficha no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Sobre la conversión a LiteRT-LM, el proceso es relevante por su rigor tecnico: la variante int4 emplea cuantizacion blockwise con bloque de 32 y optimal-clipping OCTAV simetrico, con embeddings en INT8 y computo en enteros. En octubre de 2026 se reescribio el grafo de GPU sustituyendo dos operaciones `DYNAMIC_UPDATE_SLICE` por capa y `BATCH_MATMUL` en atencion por composites `odml.cache_update` y `odml.runtime_bmm`, anadiendo ademas una firma de prefill de 16 tokens que comparte buffers de pesos, con incremento de tamano de solo unos 2 MB por estructura de grafo. La model card documenta que la conversion con `litert_torch.convert` sin modificar el modelo PyTorch coincide con el original con un error de 4e-7 en un Galaxy S26.

## Capacidades

- Generacion de texto en el dispositivo en un plaqueta movil o portatil, con contexto de 4.096 tokens.
- Razonamiento de pequeña magnitud y tareas de cuestionario y comprension lectora, caracteristicas de un modelo de 3B.
- Soporte multilingue segun el modelo base (listado cerrado no disponible).
- Inferencia totalmente offline con el runtime LiteRT-LM, tanto en CPU como en GPU, y delegacion completa de operaciones (1509 de 1509 ops delegadas en las pruebas en Galaxy S26 y Mac Studio).
- Ejecucion en navegador via WebGPU con la demo LiteRT-LM Web chat.
- Peticiones largas en GPU de Windows mediante la variante `long_prompt_fix`, que corrige un fallo de copia de numeros largos y repeticiones cuando el prompt supera los 2.048 tokens.
- Soporte de tool calling y de modos de razonamiento tipo think: no disponible en la informacion de esta conversion; dependen del modelo base y del runtime.

## Casos de uso

- Asistente de chat offline en Android: el archivo int8 de 3,13 GB se ejecuta en la GPU del Galaxy S26 a 24,4 tok/s de decodificacion y 382 tok/s de prefill, adecuado para asistentes que no pueden enviar datos a la nube por privacidad.
- Aplicacion en iPhone con contexto acotado: el archivo int4 de 2,00 GB soporta conversaciones de hasta 2.048 tokens, ideal para resumenes, reformulacion de texto y Q&A sobre notas locales sin conexion.
- Escritorio Windows con GPU: la variante int4 `long_prompt_fix` corrige la copia de numeros largos y las repeticiones por encima de los 2.048 tokens (validada con 9 prompts de 2.300 a 3.600 tokens y un numero de 48 digitos en un portatil con GeForce RTX 5080 Laptop GPU), adecuada para transcribir o analizar documentos largos localmente.
- Prototipado en Mac con Apple Silicon: en un Mac Studio M4 Max la variante int8 logra 106,0 tok/s y la base 131,8 tok/s, con TTFT de 168-185 ms, suficiente para interfaces conversacionales interactivas de desarrollo.
- Orquestacion en Raspberry Pi o portatiles con CPU: el archivo `SmolLM3-3B.litertlm` esta especificado para CPU de ordenador, Raspberry Pi y Android, util para demos de campo, cajas de robots o automatizacion domestica sin GPU.
- Demo en navegador: la demo WebGPU de LiteRT-LM carga `SmolLM3-3B.litertlm` (3,13 GB de descarga) y permite probar el modelo sin instalacion, util para evaluacion y validacion rapida de casos de uso.
- Clasificacion y transformacion de texto en aplicaciones de mensajeria: con 3.000 millones de parametros y contexto de 4.096 tokens, el modelo es suficiente para resumir correos, etiquetar soportes o reescribir respuestas sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta mediciones de inferencia en dispositivo:

| Dispositivo | Backend | Variante | Decode (tok/s) | Prefill (tok/s) | TTFT | Notas |
|---|---|---|---|---|---|---|
| Galaxy S26 | GPU | base | 24,4 | 382 | 2,72 s | 1509/1509 ops delegadas |
| Galaxy S26 | GPU | int8 | 16,0 | 452 | 2,33 s | 1512/1512 ops delegadas |
| Galaxy S26 | CPU | int8 | 9,7 | 166 | 6,29 s | — |
| Mac Studio M4 Max | GPU | base | 131,8 | 1481 | 185 ms | 1509/1509 ops delegadas |
| Mac Studio M4 Max | GPU | int8 | 106,0 | 1641 | 168 ms | 1512/1512 ops delegadas |
| Windows (RTX 5080 Laptop) | GPU | int4 long_prompt_fix | no medida | no medida | no medida | 9/9 prompts largos correctos; la variante sin correccion, 0/9 |

## Requisitos de hardware

- VRAM o memoria para inferencia: 3,13 GB para la variante int8 y 2,00-2,01 GB para las variantes int4, sin contar el KV cache de 4.096 tokens.
- GPU recomendadas: GPU de Android (Galaxy S26, Pixel 8a), GPU de Apple Silicon (Mac Studio M4 Max), GPU de Windows (prueba con GeForce RTX 5080 Laptop GPU).
- CPU: soportado en ordenadores, Raspberry Pi y Android por el archivo `SmolLM3-3B.litertlm`; en Galaxy S26 con la variante int8 en CPU se miden 9,7 tok/s de decode.
- Cabe en hardware de consumo: si, en telefonos Android e iPhone, Mac y portatiles Windows; no requiere datacenter.
- Opciones de despliegue: runtime LiteRT-LM (llamado LiteRT-LM 0.16.0 a 0.21.0 en las pruebas), con conversor `litert_torch`, y demo en navegador via WebGPU. No se documenta soporte en esta informacion de vLLM, llama.cpp, Ollama o TGI para archivos `.litertlm`.
- Latencia y throughput estimados: TTFT de 168-185 ms en Mac Studio M4 Max, 2,33-2,72 s en Galaxy S26 GPU y 6,29 s en Galaxy S26 CPU; decodificacion de 9,7 a 131,8 tok/s segun dispositivo y variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato edge |
|---|---|---|---|---|---|
| litert-community/SmolLM3-3B | 3B | 4.096 | Apache-2.0 | Repo en Hugging Face | `.litertlm` int8 e int4 blockwise |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible en esta informacion | Apache-2.0 | Repo en Hugging Face | Pesos base (usado como origen de esta conversion) |
| Otros modelos 3B on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta conversion; no se dispone de datos en la informacion proporcionada para modelos alternativos de la misma categoria en formato LiteRT-LM.

## Limitaciones y advertencias

- Known problem de la variante int4 `SmolLM3-3B_q4_block32_ekv4096.litertlm`: en GPU y con prompt (incluyendo system y turnos previos en chat) superior a aproximadamente 2.048 tokens puede copiar mal numeros largos o caer en repeticiones sin lanzar error; usar `SmolLM3-3B_q4_block32_ekv4096_long_prompt_fix.litertlm` en esos casos. La variante base `SmolLM3-3B.litertlm` no fue probada frente a este problema.
- La correccion de prompts largos se valido en un Windows con GeForce RTX 5080 Laptop GPU y LiteRT-LM 0.21.0, no en telefono; la velocidad de esa variante no fue medida.
- El KV cache declarado es de 4.096 tokens; el modelo base puede tener mayor contexto, pero esta conversion esta preparada para `ekv4096`.
- Riesgo de alucinacion propio de un modelo de 3B en tareas de razonamiento y datos factuales, agravado por la cuantizacion int4.
- Idiomas soportados sin listado cerrado; el comportamiento multilingue puede variar respecto al modelo base.
- Requiere el runtime LiteRT-LM; no hay soporte documentado para servidores de inferencia habituales (vLLM, TGI, llama.cpp).
- Licencia Apache-2.0, sin restricciones contractuales para uso comercial conocidas, aunque el modelo base debe consultarse igualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/SmolLM3-3B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo WebGPU: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/SmolLM3-3B
- Ficha de compatibilidad edge (SmolLM3-3B): https://github.com/john-rocky/edge-compat/blob/main/cards/smollm3-3b/CARD.md
- Ficha de compatibilidad edge (SmolLM3-3B int8): https://github.com/john-rocky/edge-compat/blob/main/cards/smollm3-3b-int8/CARD.md
- Medicion LiteRT vs runtime alternativos en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
