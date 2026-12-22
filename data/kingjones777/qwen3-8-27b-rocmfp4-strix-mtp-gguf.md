# kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF

## Resumen

Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario kingjones777 y optimizada especificamente para GPUs AMD con arquitectura RDNA 3.5 (gfx1151), en particular el chip Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S). El paquete incluye tres variantes ROCmFP4 (STRIX, STRIX_LEAN y FAST) junto con la cabeza de prediccion multi-token (MTP) para decodificacion especulativa, lo que permite acelerar la generacion en hardware AMD con memoria unificada.

La propuesta tecnica se apoya en ROCmFP4, un formato de tensor en tiempo de ejecucion que solo existe en el fork ROCmFPX de llama.cpp, y en el runtime Super ROC (release 0.22.8). Con ~13,3-13,75 GiB de peso efectivo (4,25-4,39 BPW medidos) y 26.895.998.464 parametros en el modelo base, el resultado declarado es una decodificacion de 30,30 tok/s a 8K con MTP ajustado, frente a 10,70 tok/s de un Q4_K_M estandar, con paridad de perplejidad (5,8877 frente a 5,8926 en wikitext-2). Es relevante ahora porque demuestra que, en hardware AMD de memoria unificada, el ajuste de la cabeza MTP aporta mas rendimiento que la propia cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.8-27B); cuantizacion ROCmFP4 sobre llama.cpp/ROCmFPX |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens validados; ejemplo de servido con `--context 32768` |
| Tipos de cuantizacion | ROCmFP4 (tipos ggml 103 / 105 / 106); variantes STRIX, STRIX_LEAN, FAST; fichero adicional Q4_0 ROCMFP4 STRIX con imatrix y head/embeddings en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, orientado a llama.cpp) |

Datos adicionales del repositorio: tamano del repo 120,9 GB, 6.711 descargas, 42 likes, creado el 2026-08-14 y actualizado el 2026-12-21. Pipeline: text-generation. Tamano del modelo cuantizado: 13,33-13,75 GiB; BPW efectivo medido 4,25-4,39.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de ~27B parametros. Esta publicacion no entrena un modelo nuevo: aplica una cuantizacion de 4 bits especifica para ROCm (ROCmFP4, tipos ggml 103/105/106) que solo es interpretable por el fork ROCmFPX de llama.cpp. El fichero `Qwen3.8-27B-Q4_0_ROCMFP4_STRIX-imatrix-headQ6K.gguf` anade ponderacion por matriz de importancia (imatrix) procedente de una calibracion agentica y eleva `output.weight` y `token_embd.weight` a Q6_K; el censo declara 866 tensores (82 de tipo 100 y 421 de tipo 101). La linea de comandos exacta de construccion no fue registrada por el autor.

La innovacion principal es el empaquetado de la cabeza MTP (multi-token prediction) junto con el modelo cuantizado para decodificacion especulativa. El autor publica la curva de ajuste de `--spec-draft-n-max` y senala que el valor por defecto de llama.cpp (16) rinde aproximadamente la mitad del rendimiento alcanzable. Con `n-max 4` la tasa de aceptacion del borrador es 0,926. No se dispone de datos sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag `conversational`).
- Razonamiento con modo thinking, activable o desactivable (`--think off` en el ejemplo de servido).
- Llamada a herramientas (tool calling): 7/7 correctas con `tool_choice` en modo required y 7/7 en modo auto; 7/7 tambien con thinking activado.
- Vision: 4/4 en ground truth espacial y funciona con `-fa on` (flash attention).
- Decodificacion especulativa mediante cabeza MTP incluida en el repositorio (aceptacion 0,926 con `n-max 4`), y compatible con la cabeza borrador DFlash2 externa.
- Contexto largo validado hasta 65.536 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre un Ryzen AI Max+ 395: el modelo rinde 64,0 tok/s de media (rango 53,0-81,2) en generacion de codigo con prompts de hasta 256 tokens, lo que permite usarlo como copiloto interactivo sin GPU dedicada.
- Atencion al cliente multi-turno: con 65.536 tokens de contexto validados y 22,0 tok/s de generacion tras un prompt de 26.821 tokens, es viable mantener conversaciones largas con historial extenso en un solo equipo.
- Agentes con tool calling: las pruebas reportan 7/7 llamadas correctas tanto en modo required como auto, lo que lo hace apto para flujos de agente que invocan APIs o funciones externas.
- Procesamiento de documentos largos: el prompt processing se mantiene en 627,7 tok/s con 26.821 tokens de entrada, adecuado para resumir o consultar contratos, informes o bases de codigo extensas.
- Analisis de imagenes en local: con vision 4/4 en ground truth espacial y soporte de flash attention, sirve para tareas de interpretacion visual basica en entornos sin conexion.
- Razonamiento por lotes sin GPU NVIDIA: el modo thinking y la decodificacion especulativa permiten ejecutar tareas de razonamiento en hardware AMD integrado, con la ventaja de 2,83x de velocidad frente a Q4_K_M a 8K.
- Despliegue en portatiles o mini-PC con memoria unificada: el peso de 13,3-13,75 GiB cabe en configuraciones de 32 GB o superiores, con carga en frio de 6,3 s usando `-dio`.

## Benchmarks y rendimiento

Mediciones del autor en Super ROC 0.22.8 (2026-12-13), AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, una peticion a la vez, temperatura 0 y cache de prompt en frio:

| Medicion | Resultado |
|---|---:|
| Prompt processing, prompt de 1.566 tokens | 680,0 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 31,0 tok/s |
| Prompt processing, prompt de 13.384 tokens | 663,6 tok/s |
| Generacion tras ese prompt | 23,4 tok/s |
| Prompt processing, prompt de 26.821 tokens | 627,7 tok/s |
| Generacion tras ese prompt | 22,0 tok/s |
| Generacion de codigo, 6 prompts, media (rango) | 64,0 tok/s (53,0-81,2) |
| Tokens borrador aceptados en esos prompts | 1.078/1.467 |
| Llamadas a herramienta correctas, required / auto | 7/7 / 7/7 |

Comparativa de decodificacion y calidad frente a Q4_K_M:

| Metrica | ROCmFP4 STRIX | Q4_K_M |
|---|---:|---:|
| Decodificacion 8K con MTP ajustado | 30,30 tok/s | 10,70 tok/s |
| Decodificacion 8K sin especulacion | 13,46 tok/s | 10,70 tok/s |
| Decodificacion 32K sin especulacion | 12,58 tok/s | 10,12 tok/s |
| Prompt processing 8K | 317,6 tok/s | 306,0 tok/s |
| Perplejidad wikitext-2 (held out) | 5,8877 ± 0,068 | 5,8926 ± 0,069 |
| Carga en frio (13,7 GiB, `-dio`) | 6,3 s | 9,4 s |

Calidad del fichero imatrix-headQ6K frente a Unsloth UD-Q4_K_XL (contexto 4096, corpus de 6K tokens y logits BF16 en wikitext-2, 16 x 512 tokens):

| Metrica | imatrix-headQ6K | UD-Q4_K_XL |
|---|---:|---:|
| Perplejidad | 5,2830 | 5,1989 |
| Divergencia KL | 0,033983 | 0,006348 |
| Acuerdo top-1 | 91,078 % | 95,858 % |

## Requisitos de hardware

- VRAM/unified memory: 13,33-13,75 GiB para el modelo cuantizado; el contexto adicional consume memoria extra, por lo que conviene reservar al menos 32 GB de memoria unificada para uso comodo.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, Strix Halo) con 128 GB de memoria unificada en las pruebas publicadas.
- Otras GPUs AMD: build preliminar para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas se quedan en memoria del sistema a menor velocidad.
- GPU NVIDIA: no disponible; el formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp.
- Despliegue: Super ROC (https://github.com/kingjones30/superroc) con ROCm 7.2.4; ejemplo de servido con `superroc serve ... --context 32768 --think off --speculative dflash2`. No se documenta soporte para vLLM, Ollama o TGI.
- Latencia y throughput: 31,0 tok/s de generacion tras prompt corto; 22,0 tok/s tras 26.821 tokens; 680,0 tok/s de prompt processing; carga en frio de 6,3 s con `-dio`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF (esta ficha) | 26,9B | 65.536 tokens validados | 30,30 tok/s 8K con MTP; perplejidad 5,8877 | Apache 2.0 | GGUF para ROCmFPX/Super ROC |
| Qwen/Qwen3.8-27B (base) | 26,9B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.8-27B Q4_K_M (referencia del autor) | 26,9B | no disponible | 10,70 tok/s 8K; perplejidad 5,8926 | Apache 2.0 | GGUF llama.cpp |
| Unsloth UD-Q4_K_XL | 26,9B | no disponible | Perplejidad 5,1989; KL 0,006348 | Apache 2.0 | GGUF llama.cpp |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: ROCmFP4 solo funciona en el fork ROCmFPX de llama.cpp y en el runtime Super ROC; no es portable a llama.cpp upstream, vLLM, Ollama ni TGI.
- Hardware restringido: las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151); para RDNA 3, RDNA 3.5 y RDNA 4 solo hay build preliminar y sin mediciones.
- Calidad inferior en el fichero imatrix-headQ6K frente a UD-Q4_K_XL: perplejidad 5,2830 frente a 5,1989, KL 0,033983 frente a 0,006348 y acuerdo top-1 91,078 % frente a 95,858 %.
- El autor no registro la linea de comandos exacta de construccion del fichero imatrix-headQ6K, lo que limita la reproducibilidad.
- El valor por defecto `--spec-draft-n-max 16` de llama.cpp rinde aproximadamente la mitad del rendimiento alcanzable; es necesario ajustarlo (por ejemplo a 4) para obtener las cifras publicadas.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de sesgos ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingue concreto.
- Contexto: 65.536 tokens validados, pero el rendimiento cae de 31,0 a 22,0 tok/s al pasar de un prompt de 1.566 a 26.821 tokens.
- Licencia Apache 2.0 permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen/Qwen3.8-27B.
- El propio autor advierte que la comparacion con otras builds ROCmFP4 publicas se basa solo en el contenido de las model cards, sin ejecutar ni medir terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime Super ROC: https://github.com/kingjones30/superroc
- Build preliminar para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de Super ROC: https://github.com/kingjones30/superroc/issues/4
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Video de velocidad: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF/resolve/main/media/qwen3.8-27b.mp4
