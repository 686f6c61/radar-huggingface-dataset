# kingjones777/Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF

## Resumen

Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF es una cuantizacion en 4 bits del modelo apodex/Apodex-1.1-mini, publicada por el usuario kingjones777, disenada especificamente para GPUs AMD con arquitectura RDNA 3.5 y, en particular, para el chip Strix Halo (Ryzen AI Max+ 395, gfx1151). El modelo base es un MoE hibrido derivado de Qwen3.5: 40 capas que combinan atencion lineal con atencion completa cada cuatro capas, 256 expertos enrutados con 8 activos por token y una ventana de contexto de 262.144 tokens. El checkpoint original tiene 34.660.610.688 parametros y el archivo GGUF ocupa 18,48 GiB con una media de 4,58 bits por peso.

El problema que resuelve esta publicacion es la falta de formatos de cuantizacion de 4 bits optimizados para GPU AMD en llama.cpp; ROCmFP4 es un formato propio del ecosistema ROCmFPX orientado a ROCm, con dos escalas por cada bloque de 32 pesos. El autor aplica ademas una politica de "coherencia" que protege la tabla de embeddings y la cabeza de salida (LM head) manteniendolas en Q6_K, ya que el modelo no comparte pesos entre ambas (`tie_word_embeddings: false`) y una cuantizacion agresiva de la cabeza degrada los logits de todos los tokens.

Es relevante porque permite ejecutar un modelo MoE de 34.600 millones de parametros con 131.072 tokens de contexto cargado en un equipo de escritorio AMD con memoria unificada de 128 GB, con velocidades medidas de hasta 1950 tok/s en prefill y alrededor de 70 tok/s en generacion, segun datos del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE hibrido: atencion lineal con atencion completa cada 4 capas) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | 8 expertos enrutados activos por token de 256, mas un experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens en la arquitectura; 131.072 tokens cargados en la configuracion medida |
| Tipos de cuantizacion | ROCmFP4 (4,5 bpw) para cuerpo; Q6_K (6,56 bpw) para embeddings de entrada y cabeza de salida; FP32 para routers y capas recurrentes. ftype 102 (`Q4_0_ROCMFP4_COHERENT`), media 4,58 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml); 733 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido de 40 capas que intercala bloques de atencion lineal (linear attention) con bloques de atencion completa cada cuatro capas (10 capas de atencion completa en total). El componente MoE tiene 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido siempre activo. El vocabulario de modelos de este tipo de arquitectura y la combinacion de atencion lineal con atencion completa permiten manejar ventanas de contexto de 262.144 tokens con un coste cuadratico reducido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base recibio RLHF o DPO; estos datos no estan publicados en la informacion disponible. El modelo upstream es multimodal (incluye torre de vision) y dispone de una cabeza MTP (multi-token prediction) para decodificacion especulativa, pero ninguno de los dos componentes se incluye en este GGUF: no hay mmproj y el autor convirtio con `--no-mtp` porque su ruta de fusion fallaba con los tensores desfusionados de `mtp.layers.0.mlp.experts.*`.

La innovacion tecnica principal de este repositorio es el layout ROCmFP4 del ecosistema ROCmFPX: 4,5 bits por peso con dos escalas por cada 32 pesos, disenado para GPU AMD. El autor aplica un esquema de proteccion de tensiones sensibles ("COHERENT"): mantiene en Q6_K los dos tensores que mas degradan la coherencia al comprimirse a 4 bits (embedding de entrada y `output.weight`), y en FP32 los routers y las capas recurrentes (89 MB en total). Del archivo resultante: 430 tensores en Q4_0_ROCMFP4, 301 en F32 y 2 en Q6_K.

## Capacidades

- Generacion de texto conversacional en un solo turno y en multi-turno.
- Modo de razonamiento opcional ("thinking"): desactivado por defecto en el comando de ejemplo, activable por peticion con `chat_template_kwargs.enable_thinking` (etiquetas think).
- Tool calling / function calling: el autor reporta 7/8 aciertos en tool calls requeridos y 7/8 en modo automatico en sus pruebas.
- Razonamiento multi-paso y uso como agente conversacional dentro de superstroc.
- Generacion de codigo: se midio un rendimiento de 70,5 tok/s en dos prompts de codigo.
- Ventana de contexto larga: hasta 131.072 tokens cargados en la medicion, con cache de prompt funcional (6.962 de 6.986 tokens reutilizados en el segundo turno).
- Capacidades multilingues: no disponibles.
- Sin vision: el GGUF no incluye torre multimodal ni mmproj.
- Sin decodificacion especulativa MTP: no disponible en este archivo.

## Casos de uso

- Asistente conversacional local en equipos Strix Halo: el modelo mantiene conversaciones multi-turno con 131.072 tokens de contexto cargados y cache de prompt, lo que reduce el coste de prefill en turnos sucesivos (6.962 tokens cacheados de 6.986 en la prueba del autor). Es adecuado porque todo el peso (18,48 GiB) cabe en la memoria unificada de 128 GB del Ryzen AI Max+ 395.
- Agentes con tool calling en flujos de trabajo automatizados: el modelo obtiene 7/8 en tool calls requeridos y automaticos, lo que lo hace util como capa de razonamiento en pipelines que necesitan invocar funciones externas (busqueda, calculo, APIs) sin salir del equipo local.
- Generacion de codigo en el IDE o en scripts de desarrollo: con 70,5 tok/s en generacion de codigo y un prefill de hasta 1950 tok/s en contextos de 8.000 tokens, es viable para autocompletado y explicacion de codigo dentro de un entorno de desarrollo local, sin coste de API.
- Analisis de documentos largos: la ventana de 262.144 tokens de la arquitectura (131.072 cargados y verificados) permite resumir, extraer informacion o responder preguntas sobre manuales, contratos o bases de codigo extensas sin truncar el contexto.
- Inferencia privada en entornos sin conexion: al ejecutarse con el motor local Super Roc o a traves de Lemonade sobre hardware AMD, el procesamiento de datos sensibles (texto clinico, legal, financiero) se mantiene en el equipo del usuario, sin envio a servicios externos.
- Prototipado de investigacion en IA con cuantizacion ROCmFP4: el repositorio sirve como referencia reproducible para evaluar formatos de cuantizacion de 4 bits en AMD, con histograma de tipos de tensor y verificacion por nombre exacto de la cabeza Q6_K.
- Despliegue de un modelo MoE de gran tamano en estaciones de trabajo AMD con memoria unificada: para equipos con GPUs RDNA 3 (gfx1100-gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) existe un build de vista previa (AMD Preview 1), aunque sin velocidades publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros estandarizados). Los unicos datos de rendimiento son mediciones de inferencia del autor en una configuracion concreta:

| Metrica | Valor | Condiciones |
|---|---|---|
| Carga del modelo | 22 s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0 (RC) |
| Prefill (prompt 1k) | 1881,0 tok/s | 1 peticion a la vez |
| Prefill (prompt 8k) | 1950,4 tok/s | 1 peticion a la vez |
| Generacion (prompt 1k) | 70,55 tok/s | 1 peticion a la vez |
| Generacion (prompt 8k) | 64,5 tok/s | 1 peticion a la vez |
| Generacion de codigo | 70,5 tok/s | media de 2 prompts |
| Tool calls (requerido / auto) | 7/8 y 7/8 | — |
| Cache de prompt, turno 2 | 6962 / 6986 tokens cacheados | — |
| Contexto cargado | 131.072 tokens | — |
| Drafter | off | — |

Medicion del 2026-11-23 segun el autor. No hay datos de velocidad para RDNA 3, RDNA 4 ni otros chips.

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 18,48 GiB (19.846.167.808 bytes); en memoria unificada del Ryzen AI Max+ 395 (128 GB) se carga completo. El autor indica que en GPUs con menos memoria que el modelo se pueden mantener capas en memoria de sistema con perdida de velocidad.
- GPU recomendadas: Ryzen AI Max+ 395 / Strix Halo (gfx1151) es el objetivo calibrado con Super Roc 0.20.0. Hay build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201).
- Cabe en GPU de consumo: si, en equipos AMD con memoria unificada de 128 GB como el Strix Halo; no hay datos de otras GPUs de consumo.
- Opciones de despliegue: Super Roc (motor local propio, comando `superroc serve ... llm --model ... --context 131072`), Lemonade (`lemonade pull Apodex-1.1-mini-ROCmFP4-COHERENT`), y en general llama.cpp/ggml con los tipos ROCmFP4 de ROCmFPX implementados; el autor no menciona compatibilidad directa con vLLM, Ollama o TGI.
- Latencia y throughput: prefill 1881-1950 tok/s; generacion 64,5-70,55 tok/s; carga 22 s; contexto 131.072 tokens; una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF | 34.660.610.688 (MoE, 8 activos de 256 + compartido) | 262.144 | Apache-2.0 | GGUF, 18,48 GiB, 261 descargas |
| apodex/Apodex-1.1-mini (base) | 34.660.610.688 | 262.144 | Apache-2.0 segun el repo derivado | Safetensors (15 shards, 71,9 GB), multimodal (vision + MTP) |
| Qwen3.5 MoE (origen de la arquitectura) | no disponible en la informacion | no disponible | no disponible | no disponible |
| Otras cuantizaciones GGUF del base | no disponible | 262.144 | Apache-2.0 | no disponible |

No hay datos de comparativa de rendimiento frente a otros modelos; la comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Texto solo: no hay torre de vision ni mmproj; las capacidades multimodales del modelo base no estan disponibles en este archivo.
- Sin cabeza MTP: no hay decodificacion especulativa desde este GGUF; el autor convirtio con `--no-mtp` por un error de fusion en los tensores de expertos del MTP.
- Fidelidad de cuantizacion: la informacion sobre etiquetas de tipos de Hugging Face no reconoce ROCmFP4 y puede mostrar numeros distintos; los datos de la model card se leen del propio archivo.
- Compatibilidad de runtime: el formato ROCmFP4 requiere implementaciones especificas (ROCmFPX, Super Roc); no es un GGUF estandar de llama.cpp con tipos K-quants.
- Velocidades solo validas para Strix Halo con Super Roc 0.20.0 y una peticion a la vez; no hay datos para otras GPUs.
- Licencia Apache-2.0: permite uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- Idiomas: no disponibles, no se puede confirmar el soporte multilingue del modelo cuantizado.
- No hay datos de sesgos, tasas de alucinacion ni resultados de evaluaciones estandarizadas.
- Riesgo de alucinacion propio de modelos generativos conversacionales, agravado por la falta de benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/apodex/Apodex-1.1-mini
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4 y trabajo sobre llama.cpp): https://github.com/charlie12345/ROCmFPX
