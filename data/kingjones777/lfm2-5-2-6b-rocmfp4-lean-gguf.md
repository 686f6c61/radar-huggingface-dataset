# kingjones777/LFM2.5-2.6B-ROCmFP4-LEAN-GGUF

## Resumen

LFM2.5-2.6B-ROCmFP4-LEAN-GGUF es una cuantizacion en 4 bits publicada por el usuario kingjones777 sobre el modelo base LiquidAI/LFM2.5-2.6B, orientada especificamente a GPUs de AMD. Utiliza el formato ROCmFP4, un tipo de tensor de 4 bits con dos escalas por cada 32 pesos (4,5 bits por peso de media) que proviene del fork ROCmFPX de llama.cpp, y se distribuye como fichero GGUF de 1,45 GiB (1.559.078.944 bytes) con arquitectura `lfm2`, 266 tensores y una ventana de contexto declarada de 131.072 tokens.

El modelo esta pensado para ejecutarse en chips AMD Strix Halo, concretamente el Ryzen AI Max+ 395 con GPU integrada Radeon 8060S (gfx1151), mediante el motor de inferencia Super Roc. El autor lo presenta como la primera build ROCmFP4 de un checkpoint LFM2.5, y publica mediciones de rendimiento sobre esa plataforma: 3.082,1 tok/s de procesamiento de prompt con 1k de contexto, 105,1 tok/s de generacion y 108,2 tok/s en generacion de codigo.

Su relevancia actual es acotada pero clara: permite ejecutar un modelo de 2.697.198.592 parametros en un formato de 4 bits optimizado para AMD, con un peso en disco de 1,55 GB y soporte de modo think activable por peticion. La utilidad practica depende de disponer de hardware AMD compatible o de aceptar el preview para otras arquitecturas RDNA 3, 3.5 y 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2` (familia LFM2 de LiquidAI; incluye capas recurrentes y de atencion, segun la tabla de precision del autor) |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits por peso), Q5_K en embedding de entrada, FP32 en capas recurrentes; ftype 101 `Q4_0_ROCMFP4_LEAN` |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (266 tensores; histograma: ROCmFP4 x166, F32 x99, Q5_K x1) |

## Arquitectura y entrenamiento

La ficha corresponde a un proceso de cuantizacion, no a un entrenamiento propio. El modelo base es LiquidAI/LFM2.5-2.6B, de arquitectura `lfm2`, y el artefacto publicado conserva esa estructura en formato GGUF con 266 tensores. Segun los datos de precision leidos de las cabeceras del fichero, las capas feed-forward, recurrentes y de atencion se almacenan en ROCmFP4 (4,5 bits por peso, 1,37 GB), el embedding de entrada en Q5_K (5,5 bits por peso, 0,18 GB) y las capas recurrentes en FP32 (1 MB). El modelo comparte proyeccion de salida con `token_embd.weight`, por lo que no existe un `output.weight` separado.

El detalle tecnico mas relevante es el formato ROCmFP4: un esquema de 4 bits con dos escalas por cada 32 pesos, disenado para GPUs AMD y soportado por el fork ROCmFPX de llama.cpp. El repositorio ofrece dos niveles, LEAN (ftype 101, embedding en Q5_K) y COHERENT (ftype 102, embedding en Q6_K), que difieren unicamente en el tipo del embedding. No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto en modalidad conversacional, con plantilla de chat y control del modo think por peticion mediante `chat_template_kwargs.enable_thinking`.
- Generacion de codigo, medida por el autor con dos prompts de codigo a 108,2 tok/s.
- Tool calling / function calling: la model card reporta 7/8 aciertos tanto en modo requerido como en modo automatico.
- Razonamiento con etiquetas think, desactivado por defecto en el comando de ejemplo del autor.
- Cache de prompt: en la segunda vuelta se reutilizaron 4.815 de 4.854 tokens de prompt.
- Ventana de contexto de 131.072 tokens cargada en la configuracion medida.
- No se declaran capacidades de vision, audio ni multimodalidad, ni tampoco lista de idiomas soportados.

## Casos de uso

- Asistente conversacional local en equipos con Ryzen AI Max+ 395: el modelo cabe en 1,45 GiB y genera a ~105 tok/s en un solo flujo, lo que permite sesiones interactivas con contexto largo (131.072 tokens) sin depender de la nube.
- Generacion de codigo en estaciones de trabajo AMD: el autor mide 108,2 tok/s en prompts de codigo, adecuado para autocompletado y generacion asistida dentro de un editor local.
- Agentes con llamada a herramientas: con 7/8 de exito en tool calls en modos requerido y automatico, es viable en flujos de automatizacion sencillos con una o dos herramientas.
- Procesamiento de documentos largos en local: la ventana de 131.072 tokens y 3.082,1 tok/s de prefill a 1k (2.169,4 tok/s a 8k) permiten resumir o consultar contratos y manuales en un equipo sin GPU dedicada.
- Servidor de inferencia en red local: `superroc serve` expone el modelo por HTTP en localhost con nombre de modelo servido, utilizable como backend interno para herramientas de desarrollo.
- Integracion en Lemonade: la model card documenta `lemonade config set llamacpp.rocm_bin`, `lemonade pull` y `lemonade chat` para desplegarlo dentro del ecosistema Lemonade.
- Evaluacion de cuantizaciones ROCmFP4: como primera build ROCmFP4 de un checkpoint LFM2.5, sirve para comparar calidad y velocidad frente a los k-quants estandar de LiquidAI o unsloth.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son de rendimiento de inferencia, reportados por el autor.

| Metrica | Valor |
|---|---:|
| Tiempo de carga | 1 s |
| Prompt tok/s (p1k) | 3.082,1 |
| Prompt tok/s (p8k) | 2.169,4 |
| Generacion tok/s (p1k) | 105,1 |
| Generacion tok/s (p8k) | 90,1 |
| Generacion de codigo tok/s | 108,2 |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt, segunda vuelta | 4.815 / 4.854 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |
| Generacion con `llama-cli -c 512 -n 64` | 104,9 t/s |
| Generacion con `-c 2048 -n 512` (3 repeticiones) | 103,1 t/s |

| Configuracion de decodificacion especulativa | Generacion | Efecto |
|---|---:|---:|
| Sin drafter | 103,1 t/s | — |
| `--spec-type draft-dspark --spec-draft-n-max 8` | 83,4 t/s | -19,1 % |

El autor reporta que DSpark empeora el rendimiento de forma consistente en LFM2.5: -28,4 % en 1.2B, -19,1 % en 2.6B y -38,0 % en 8B-A1B, con una longitud media aceptada de 2,58 y bloque de 9. Las mediciones se hicieron en Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.1, una peticion a la vez, con ROCm 7.13.0 y 125 GB de memoria unificada.

## Requisitos de hardware

- Memoria: el fichero pesa 1.559.078.944 bytes (1,45 GiB); la mayoria de las mediciones se hicieron con 125 GB de memoria unificada disponibles.
- Hardware principal: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), la plataforma para la que esta ajustado el motor Super Roc.
- Hardware de preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), mediante la build AMD Preview 1. No hay velocidades publicadas para estos chips.
- GPUs con menos memoria que el modelo: el autor indica que pueden mantener parte de las capas en memoria del sistema, a menor velocidad.
- No hay datos de VRAM ni de rendimiento para GPU NVIDIA ni Apple Silicon; el formato ROCmFP4 es especifico de AMD.
- Despliegue: Super Roc (motor propio para Strix Halo), integracion con Lemonade y, en general, el fork ROCmFPX de llama.cpp. No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia: carga en 1 s; prefill de 3.082,1 tok/s a 1k y generacion de ~105 tok/s en un unico flujo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Licencia | Notas |
|---|---:|---:|---|---|---|---|
| Este repositorio (ROCmFP4-LEAN) | 2.697.198.592 | 131.072 | GGUF | ROCmFP4 + Q5_K + FP32 | lfm1.0 | Ajustado a AMD Strix Halo, 105,1 tok/s medidos |
| LFM2.5-2.6B (LiquidAI, oficial) | 2.697.198.592 | no disponible | no disponible | k-quants estandar, segun el autor | lfm1.0 | Build de referencia del modelo base |
| Otras builds GGUF de la comunidad (unsloth y otras) | 2.697.198.592 | no disponible | GGUF | k-quants estandar | lfm1.0 | El autor indica que todas usan k-quants, sin ROCmFP4 |
| LFM2.5 1.2B / 8B-A1B | 1,2B / 8B (A1B) | no disponible | GGUF | no disponible | lfm1.0 | Mencionados solo en la medicion de DSpark |

La comparacion se limita a la familia LFM2.5 y a las builds GGUF del mismo checkpoint citadas por el autor; no se aportan datos de rendimiento de la competencia ni de otros modelos de tamano similar.

## Limitaciones y advertencias

- El formato ROCmFP4 es propietario del ecosistema ROCmFPX y Hugging Face no reconoce esos tipos de tensor, por lo que la etiqueta de precision del Hub puede mostrar un numero distinto del real (4,6 bits por peso de media).
- No es un fichero GGUF estandar de llama.cpp: requiere Super Roc o el fork ROCmFPX; otras herramientas de la cadena llama.cpp pueden no cargarlo.
- Las velocidades publicadas corresponden exclusivamente a Ryzen AI Max+ 395 con gfx1151 y una peticion simultanea; no hay datos de concurrencia, de otros chips ni de NVIDIA.
- La decodificacion especulativa DSpark no debe usarse: degrada el rendimiento un 19,1 % en este tamano. Ademas, `lfm2.cpp` y `lfm2moe.cpp` no rellenan `t_layer_inp[]`, lo que provoca un fallo de asercion sin un parche.
- El soporte en RDNA 3, 3.5 y 4 es de preview; no hay mediciones publicadas y el autor pide informar de fallos en la incidencia #4.
- La licencia LFM1.0 exige revisar el texto completo antes de cualquier uso comercial; el Hub la etiqueta como `other`.
- No hay lista de idiomas soportados ni evaluaciones de calidad de la cuantizacion, sesgos o riesgo de alucinacion en la informacion disponible.
- El repositorio tiene 426 descargas y 0 likes, lo que indica una validacion muy limitada por parte de la comunidad.
- La model card se apoya en comparaciones de contenido del repositorio, no en ejecuciones de terceros: el propio autor aclara que no ejecuto ni midio las builds externas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/LFM2.5-2.6B-ROCmFP4-LEAN-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Documentacion de Lemonade de Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Incidencia para reportar resultados en otras GPUs: https://github.com/kingjones30/superroc/issues/4
- ROCmFPX (fork de llama.cpp con los formatos ROCmFP4): https://github.com/charlie12345/ROCmFPX
