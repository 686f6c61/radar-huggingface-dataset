# kingjones777/Ling-3.0-tiny-base-30T-ROCmFP4-COHERENT-GGUF

## Resumen

Ling-3.0-tiny-base-30T-ROCmFP4-COHERENT-GGUF es una cuantizacion de 4 bits generada por el usuario kingjones777 a partir de Ling-3.0-tiny-base-30T, un checkpoint base preentrenado de la familia Ling-3.0 publicada por inclusionAI el 20 de agosto de 2026. El modelo emplea una arquitectura hibrida denominada `bailing-hybrid`, que combina atencion lineal KDA con atencion MLA, y cuenta con 8,2 mil millones de parametros totales segun los metadatos del Hub, con cabezas de prediccion multi-token (MTP) integradas y una ventana de contexto de 262.144 tokens.

La relevancia de esta publicacion es acotada pero tecnica: proporciona una cuantizacion de 4,64 bits por peso en formato ROCmFP4 orientada a GPU AMD (concretamente a la gama Strix Halo, arquitectura gfx1151) y exige un fork especifico de `llama.cpp` que incorpore tanto el tipo de tensor ROCmFP4 como la implementacion de la arquitectura `bailing-hybrid` con rango de consulta reducido (`q_lora_rank: 256`). El modelo es una base de continuacion de texto, no un modelo instruct, por lo que su uso natural es el preentrenamiento continuado y el ajuste fino, no el dialogo directo.

El repo ocupa 4,8 GB y preserva las cabezas de entrada y salida en Q6_K (6,56 bits por peso) para mitigar la perdida de calidad en los tensores mas sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing-hybrid`: atencion lineal KDA + atencion MLA con consulta comprimida de rango bajo (`q_lora_rank` = 256) |
| Parametros totales | 8.209.997.600 (segun metadatos del Hub) |
| Parametros activos | no disponible (la card no indica si es MoE ni cuantos expertos activa por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits por peso) en expertos, atencion, capas recurrentes y cabeza de borrador; Q6_K (6,56 bits) en embedding de entrada y cabeza de salida; FP32 (32 bits) en routers, capas recurrentes y cabeza de borrador; Q8_0 (8,5 bits) en cabeza de borrador |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`ftype` 102, `Q4_0_ROCMFP4_COHERENT`), 549 tensores, `block_count` 25 (24 capas + 1 capa MTP) |
| Tamano del archivo | 4.769.674.624 bytes (4,8 GB) |
| Precisión media | 4,64 bits por peso |
| Modelo base | inclusionAI/Ling-3.0-tiny-base-30T |
| Relacion con el base | cuantizacion (`base_model_relation: quantized`) |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento

La arquitectura `bailing-hybrid` combina capas de atencion lineal KDA (kernelised delta attention) con atencion MLA (multi-head latent attention). A diferencia de Ling-3.0-flash, que fija `q_lora_rank: null` y usa una `q_proj` ancha en una sola etapa, Ling-3.0-tiny establece `q_lora_rank: 256` y opera con una consulta comprimida en dos etapas: `q_a_proj`, normalizacion RMS mediante `q_a_layernorm` y `q_b_proj`. Esta diferencia obliga a que la implementacion en el runtime lea `Q_LORA_RANK` como parametro opcional y bifurque la construccion del grafo: si `n_lora_q > 0` se crean `wq_a`, `wq_b` y `attn_q_a_norm` y se ejecuta el camino `q_a -> RMS -> q_b` en ambos sitios del grafo; en caso contrario se mantiene `wq` ancho. El parche descrito por el autor ocupa unas 51 lineas repartidas en cinco archivos (`tensor_mapping.py`, `constants.py`, `convert_hf_to_gguf.py` y `src/models/bailing-hybrid.cpp`).

El checkpoint base se publico el 20 de agosto de 2026 como uno de los seis checkpoints base o de entrenamiento de la familia Ling-3.0. Se trata de un modelo preentrenado, no ajustado por instrucciones. La card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El sufijo `30T` del nombre del checkpoint sugiere el regimen de tokens de preentrenamiento, pero la informacion disponible no lo confirma. La cabeza MTP se entrena de forma conjunta con el modelo, y su utilidad como borrador especulativo depende del checkpoint concreto, no de la arquitectura.

## Capacidades

- Generacion de texto como modelo de continuacion: el uso previsto es prompt-completion, no dialogo.
- Preentrenamiento continuado y adaptacion de dominio: al ser un checkpoint base, admite ajuste fino supervisado y continuacion de preentrenamiento.
- Razonamiento de contexto largo: ventana nominal de 262.144 tokens con atencion lineal KDA en parte de las capas.
- Decodificacion especulativa mediante la cabeza MTP integrada, con soporte en `llama.cpp` a traves de `--spec-type draft-mtp`, aunque con perdidas de rendimiento medidas en este checkpoint concreto.
- Ejecucion en GPU AMD mediante ROCm con tipos de tensor ROCmFP4 especificos de ROCm.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes, vision, audio y modo thinking: no disponible; no consta que el checkpoint base los soporte.
- Aviso importante: aunque el repo incluye un `chat_template.jinja`, se trata de un activo del tokenizador y no convierte los pesos en un modelo conversacional. Para chat debe usarse `inclusionAI/Ling-3.0-tiny`.

## Casos de uso

- Preentrenamiento continuado en dominios tecnicos: el modelo sirve como punto de partida para seguir entrenando sobre corpus especializados (codigo, documentacion legal, literatura cientifica) aprovechando su ventana de 262.144 tokens para secuencias largas en el objetivo de entrenamiento.
- Ajuste fino supervisado para tareas de continuacion: al ser base, admite SFT con pares de entrada y continuacion para tareas de resumen, generacion de informes o completado de plantillas, con la ventaja de necesitar menos GPU que el modelo en precision completa.
- Inferencia local en equipos AMD Strix Halo: el formato ROCmFP4 y los 4,8 GB del archivo permiten cargar el modelo completo en memoria unificada de un Ryzen AI Max+ 395 con Radeon 8060S, lo que facilita prototipado a velocidad superior a 100 tokens por segundo.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite investigar el impacto de `--spec-draft-n-max` y otros parametros de borrador, aunque en este checkpoint la medicion da una perdida del 4,4% y el valor es principalemente de investigacion comparativa frente a otros checkpoints de la misma familia.
- Evaluacion de cuantizaciones y de tipos de tensor ROCmFP4: el repositorio permite comparar calidad y velocidad frente a cuantizaciones Q4_0 convencionales y medir el impacto de la proteccion de cabezas en Q6_K.
- Generacion de texto de dominio largo con contexto extenso: tareas como completar documentos tecnicos o generar analisis sobre entradas de cientos de miles de tokens, siempre que se use como continuacion y no como instruccion.
- Base para destilacion o generacion de datos sinteticos: el modelo puede emplearse para producir continuaciones de corpus en procesos de destilacion, con la advertencia de que no esta alineado y requiere filtrado posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion publicada es de rendimiento de inferencia en hardware AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), ROCm 7.2.4 y 128 GB de memoria unificada, usando `llama-cli` con los parametros `-dio -ngl 999 -st -c 2048 -n 512 --temp 0 --seed 1234` y tres repeticiones:

| Configuracion | Flags | Generacion mediana | Ejecuciones (t/s) |
|---|---|---:|---|
| Sin borrador | `--spec-type none` | 107,6 t/s | 107,4 / 107,6 / 107,6 |
| MTP con `n-max` 3 | `--spec-type draft-mtp --spec-draft-ngl 999 --spec-draft-n-max 3` | 102,9 t/s | 102,9 / 103,2 / 102,4 |

La diferencia es de -4,4% con MTP activado. En la misma maquina y con los mismos flags, los otros checkpoints de la familia miden `tiny-base` +7,5% y `tiny-base-midtrain` +5,1%, con intervalos disjuntos frente a una dispersion base del 0,2-0,7%. La conclusion del autor es no activar MTP en este checkpoint.

## Requisitos de hardware

- VRAM estimada: entre 5 y 6 GB para el archivo de 4,8 GB mas la cache KV; al ser un modelo de 8,2 mil millones de parametros con contexto potencialmente muy largo, la memoria de cache crece con la ventana y con el batch.
- GPU recomendadas para este archivo: exclusivamente AMD con ROCm y arquitectura compatible con los tipos ROCmFP4, en particular gfx1151 (Strix Halo). No es cargable en `llama.cpp` de upstream ni en GPUs NVIDIA sin reconversion.
- Encaje en GPU de consumo: si, en equipos con memoria unificada de 128 GB como el Ryzen AI Max+ 395 con Radeon 8060S; en GPUs de consumo discretas NVIDIA o AMD de otra arquitectura este formato no esta soportado.
- Opciones de despliegue: solo el fork `kingjones30/ROCmFPX` de `llama.cpp` con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`, compilando el objetivo `llama-server`; `llama-cli` y `llama-server` funcionan con este build. vLLM, TGI y Ollama no soportan los tipos ROCmFP4 ni la arquitectura parcheada.
- Construccion verificada: clon limpio, 0 errores de compilacion y carga correcta de un GGUF `bailing-hybrid` ROCmFP4 de esta familia con generacion coherente (verificado el 27 de agosto de 2026 en gfx1151).
- Throughput: 107,6 tokens por segundo en generacion con contexto 2048 y 512 tokens generados, sin decodificacion especulativa.
- Verificacion de que el build lleva el parche: `strings libllama.so | grep bailing-hybrid`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-base-30T-ROCmFP4-COHERENT-GGUF (este repo) | 8,2 mil millones | 262.144 | MIT | GGUF ROCmFP4 | Requiere fork ROCmFPX de `llama.cpp` y GPU AMD gfx1151 |
| inclusionAI/Ling-3.0-tiny-base-30T | 8,2 mil millones | 262.144 | MIT (heredada) | safetensors (presumible, no confirmado en la informacion) | Hugging Face, modelo oficial |
| inclusionAI/Ling-3.0-tiny | no disponible | 262.144 | MIT (heredada) | no disponible | Hugging Face, version instruct |
| Ling-3.0-flash | no disponible | no disponible | no disponible | no disponible | Arquitectura `bailing-hybrid` con `q_lora_rank: null` |

Los datos de parametros, contexto y rendimiento de Ling-3.0-tiny y Ling-3.0-flash no estan disponibles en la informacion proporcionada; solo se conoce que tiny usa `q_lora_rank: 256` y flash `null`. No hay datos de benchmarks comparativos publicados en esta informacion.

## Limitaciones y advertencias

- Modelo base, no instruct: no responde a instrucciones; el `chat_template.jinja` es un activo del tokenizador y no habilita uso conversacional. Para chat debe usarse `inclusionAI/Ling-3.0-tiny`.
- Runtime no estandar: no carga en `llama.cpp` de upstream. Es imprescindible compilar el fork `kingjones30/ROCmFPX` con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`, lo que limita el despliegue a GPU AMD compatibles con ROCmFP4.
- Hardware restringido: los tipos de tensor ROCmFP4 solo estan soportados en GPUs AMD con ROCm y, segun la card, verificado en gfx1151. No es portable a NVIDIA, Apple Silicon ni CPU sin reconvertir el modelo.
- Etiqueta de precision en Hugging Face: la plataforma no reconoce los tipos de tensor ROCmFP4, por lo que la etiqueta del repo puede mostrar un valor distinto del real (4,64 bits por peso).
- Decodificacion especulativa contraproducente en este checkpoint: MTP con `n-max` 3 reduce 4,4% el throughput frente a no usarlo; la card recomienda no activarlo.
- Dependencia de fork no oficial: el mantenimiento corre a cargo de un autor individual; no hay garantia de actualizaciones ni de compatibilidad con versiones futuras de `llama.cpp`.
- Idiomas y sesgos: no disponibles en la informacion; no hay evaluacion publicada de sesgos, toxicidad o alucinacion.
- Licencia MIT: permite uso comercial y modificacion, pero al derivar de inclusionAI/Ling-3.0-tiny-base-30T conviene verificar la licencia del modelo base por si impone condiciones adicionales.
- Cuantizacion de 4 bits: puede degradar tareas sensibles a precision numerica; las cabezas se protegieron en Q6_K, pero el resto del modelo esta a 4,5 bits por peso.
- Sin benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni similares para este checkpoint ni para el base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-tiny-base-30T-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny-base-30T
- Version instruct: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Fork de `llama.cpp` con ROCmFP4 y `bailing-hybrid`: https://github.com/kingjones30/ROCmFPX
- Upstream de ROCmFPX: https://github.com/charlie12345/ROCmFPX
