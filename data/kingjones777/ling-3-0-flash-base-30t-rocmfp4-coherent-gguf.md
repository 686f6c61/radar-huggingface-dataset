# kingjones777/Ling-3.0-flash-base-30T-ROCmFP4-COHERENT-GGUF

## Resumen

Ling-3.0-flash-base-30T es un checkpoint pretrained (base, no instruct) de tipo Mixture-of-Experts desarrollado por inclusionAI, con 127,49 mil millones de parametros totales y 512 expertos (8 activos). Esta ficha documenta la cuantizacion ROCmFP4 publicada por kingjones777 en formato GGUF para GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S), con un tamano de fichero de 72,12 GB y una media de 4,53 bits por peso.

La relevancia de esta publicacion radica en que es la primera compilacion ROCmFP4 de este checkpoint, un formato de tensor que solo existe en el fork ROCmFPX de llama.cpp, y en que preserva la cabeza de prediccion multi-token (MTP) para decodificacion especulativa, lo que arroja una mejora medida del 13,1% en velocidad de generacion sobre el mismo hardware. Se trata del checkpoint de 30 billones de tokens, el mas temprano de los tres publicados, por lo que su longitud de contexto es de 8.192 tokens y no la de 262.144 de las etapas posteriores.

Debe tenerse en cuenta que el modelo no esta ajustado por instrucciones: la plantilla de chat incluida es un recurso del tokenizador y no convierte los pesos en conversacionales. Para uso conversacional el autor remite a inclusionAI/Ling-3.0-flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing-hybrid`: atencion híbrida KDA (linear attention) + MLA (multi-head latent attention) |
| Parametros totales | 127,49 B (512 expertos de 3,9 B, 8 activos) |
| Parametros activos | 8 expertos activos por token (valor total de parametros activos: no disponible) |
| Longitud de contexto | 8.192 tokens (`rope_theta = 10000`) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso) en expertos, atencion, capas recurrentes, capa MTP; Q6_K en cabeza de salida y embeddings; FP32 en routers y capas recurrentes; Q8_0 en la cabeza draft |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (ftype 102, `Q4_0_ROCMFP4_COHERENT`), 938 tensores, `block_count` 43 (42 capas + 1 capa MTP) |

Datos adicionales del fichero: 72.123.709.248 bytes (67,17 GiB), precision media de 4,53 bits por peso. Distribucion de tipos de tensor verificada: ROCmFP4 (tipo 100) x545, F32 x390, Q6_K x2, Q8_0 x1. `tie_word_embeddings` es `false`, lo que permite forzar `--output-tensor-type` y proteger la cabeza de salida a Q6_K.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `bailing-hybrid`, que intercala dos tipos de atencion. El campo `head_count_kv` es un array por capa donde `0` marca una capa de atencion lineal KDA y `1` una capa MLA completa, con 1 capa MLA cada 6 capas. La porcion MLA usa una via de KV comprimida (`kv_lora_rank 512`) con una proyeccion de query ancha sin compresion (`q_lora_rank: null`). La capa `blk.42` es la capa MTP, conservada completa con `nextn.eh_proj`, `nextn.enorm`, `nextn.hnorm` y `nextn.shared_head_norm`, y en la forma no fusionada de `attn_k_b` / `attn_v_b` que exige la ruta MTP.

El checkpoint corresponde al hito de 30 billones de tokens de preentrenamiento, anterior a la fase de extension de contexto. Por eso declara `context_length = 8.192` y `rope_theta = 10000`, frente a los 262.144 tokens y `rope_theta = 6.000.000` de los otros dos checkpoints Flash base. La informacion disponible no detalla la composicion del dataset, si hubo RLHF o DPO, ni el numero de tokens de cada fase posterior.

El proceso de cuantizacion aplica ROCmFP4, un formato de 4 bits disenado para GPUs AMD con dos escalas por cada 32 pesos, y fuerza las cabezas de entrada y salida a Q6_K, con auditoria posterior sobre los nombres exactos de tensor. No se documenta en la informacion disponible ningun ajuste adicional de pesos tras el preentrenamiento.

## Capacidades

- Generacion de texto por continuacion: el checkpoint es base y debe usarse con prompts de continuacion de texto, no como asistente conversacional.
- Razonamiento y matematicas: capacidades derivadas del preentrenamiento; no se publican evaluaciones en la informacion disponible.
- Generacion de codigo: no se documenta evaluacion especifica.
- Tool calling / function calling: no disponible en un checkpoint base sin ajuste por instrucciones.
- Agentes y razonamiento multi-paso: no disponible por las mismas razones.
- Capacidades multilingues: no disponibles (el Hub no declara idiomas para este repositorio).
- Decodificacion especulativa mediante cabeza MTP integrada, con mejora medida de +13,1% en velocidad de generacion.
- Compatibilidad con endpoints: el repositorio esta marcado como `endpoints_compatible` en el Hub, aunque la carga real requiere el fork de llama.cpp con soporte de arquitectura `bailing-hybrid` y tipos ROCmFP4.
- Vision y audio: no soportados (pipeline `text-generation`).

## Casos de uso

- Preentrenamiento continuado y adaptacion de dominio: al ser un checkpoint base con 127,49 B parametros y 8.192 tokens de contexto, es adecuado como punto de partida para seguir entrenando con corpus propios antes de aplicar ajuste supervisado.
- Investigacion en arquitecturas hibridas: permite estudiar en la practica la interaccion entre atencion lineal KDA y capas MLA con una proporcion de 1 MLA cada 6 capas, sin necesidad de entrenar el modelo desde cero.
- Fine-tuning especifico de tarea: los pesos MIT y el formato GGUF/estandar permiten derivar adaptadores o ajustes completos para clasificacion, extraccion de informacion o continuacion de estilo, usando el modelo como base congelada o parcialmente descongelada.
- Evaluacion de cuantizacion en hardware AMD: el fichero esta pensado para Ryzen AI Max+ 395 con 128 GB de memoria unificada, y sirve para medir el impacto de ROCmFP4 frente a k-quants estandar en calidad y velocidad.
- Pruebas de decodificacion especulativa con MTP: la cabeza draft conservada permite reproducir las mediciones del autor (36,6 t/s sin drafter frente a 41,4 t/s con MTP n-max 3) y evaluar la ganancia en otros entornos gfx1151.
- Generacion de texto por lotes en entornos de investigacion: con 8.192 tokens de contexto y licencia MIT, encaja en tareas de continuacion, perplexity y comparativas de modelos sin restricciones comerciales.
- Benchmarking comparativo de checkpoints Flash base: el autor documenta que los tres checkpoints base Flash miden la misma linea base sin drafter en el mismo hardware, por lo que este fichero sirve como referencia reproducible en comparativas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Las unicas metricas publicadas son de rendimiento de inferencia en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), ROCm 7.2.4, 128 GB de memoria unificada, con llama.cpp (`-dio -ngl 999 -st -c 2048 -n 512 --temp 0 --seed 1234`) y 3 repeticiones por configuracion:

| Configuracion | Flags | Generacion (mediana) | Repeticiones |
|---|---|---:|---|
| Sin drafter | `--spec-type none` | 36,6 t/s | 36,6 / 36,5 / 36,6 |
| MTP n-max 3 | `--spec-type draft-mtp --spec-draft-ngl 999 --spec-draft-n-max 3` | 41,4 t/s | 41,4 / 41,3 / 41,4 |

La mejora de MTP es de +13,1% con rangos disjuntos. El autor indica ademas que los tres checkpoints Flash base miden la misma linea base sin drafter al decimal en el mismo hardware y flags.

## Requisitos de hardware

- VRAM/memoria para inferencia: el fichero ocupa 72,12 GB (67,17 GiB) en disco y debe caber integro en memoria para ejecutarse con `-ngl 999`. Los requisitos estimados de memoria adicional para KV cache y buffers no estan documentados en la informacion disponible.
- Hardware de referencia: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada, con ROCm 7.2.4.
- GPUs recomendadas: no disponible fuera del hardware de referencia. Por tamano de fichero, se requiere un dispositivo con al menos 72 GB disponibles; el autor no documenta pruebas en H100, A100 ni GPUs NVIDIA.
- GPU de consumo: en GPUs de consumo con 24 GB (por ejemplo RTX 4090) no cabe en una sola unidad con esta cuantizacion. Si cabria en sistemas AMD con memoria unificada de 96 o 128 GB como el Ryzen AI Max+ 395, caso verificado por el autor. No se documentan opciones de offload parcial.
- Opciones de despliegue: llama.cpp (fork ROCmFPX que combina los tipos ROCmFP4 y la arquitectura `bailing-hybrid`), con compilacion indicada de la siguiente forma:
  ```
  git clone https://github.com/kingjones30/ROCmFPX.git
  cd ROCmFPX
  cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release
  cmake --build build --target llama-server -j$(nproc)
  ```
  El llama.cpp estandar no carga este fichero, segun el autor. No hay informacion sobre vLLM, Ollama o TGI.
- Latencia y throughput: 36,6 t/s sin drafter y 41,4 t/s con MTP n-max 3 en el hardware de referencia. No se publica latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| kingjones777/Ling-3.0-flash-base-30T-ROCmFP4-COHERENT-GGUF | 127,49 B (8 activos) | 8.192 | ROCmFP4 (4,53 b/p) | MIT | GGUF solo en fork ROCmFPX; 585 descargas; 0 likes | 36,6 t/s sin drafter; 41,4 t/s con MTP n-max 3 en gfx1151 |
| avar6/Ling-3.0-flash-base-30T-gguf | Segun autor, 127,49 B | no disponible | Q5_K_M (k-quant estandar) | no disponible | GGUF compatible con llama.cpp estandar | no disponible |
| inclusionAI/Ling-3.0-flash-base-30T (modelo base original) | 127,49 B | 8.192 | pesos originales | MIT (segun este repositorio) | Hugging Face | no disponible |
| inclusionAI/Ling-3.0-flash (variante instruct) | no disponible | 262.144 (segun la model card del autor) | no aplica | MIT (segun este repositorio) | Hugging Face | no disponible |

Nota: el autor declara que la unica otra build GGUF publica de este checkpoint es la de avar6, con Q5_K_M, y que la comparacion se hizo por contenido del repositorio, sin ejecutar ni evaluar builds de terceros. Solo el fichero ROCmFP4 permite MTP con el fork ROCmFPX. Los datos de los modelos inclusionAI distintos de este repositorio no se detallan en la informacion disponible mas alla de lo citado.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: responder a preguntas o seguir instrucciones no es su modo de uso. La plantilla de chat es un recurso del tokenizador y no implica comportamiento conversacional. Para chat, el autor remite a inclusionAI/Ling-3.0-flash.
- Contexto muy corto: 8.192 tokens con `rope_theta = 10000`, propio de un checkpoint anterior a la extension de contexto. No asumir 262.144 tokens ni valores de rope de los otros checkpoints Flash.
- Compatibilidad restringida: el llama.cpp estandar no carga el fichero. Se necesita un fork de llama.cpp con arquitectura `bailing-hybrid` y tipos ROCmFP4 en el mismo arbol; el upstream ROCmFPX tiene los tipos pero no la arquitectura, y el fork del autor (kingjones30/ROCmFPX) tiene ambos.
- Formatos de tensor no reconocidos por Hugging Face: la etiqueta de cuantizacion del Hub puede mostrar un valor distinto de los 4,53 b/p reales, que deben leerse del propio fichero.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni de fidelidad en la informacion disponible; al ser un checkpoint base, la degradacion puede depender fuertemente del prompt de continuacion.
- Sesgos: no se documentan sesgos conocidos; no hay datos de composicion del dataset de entrenamiento.
- Idiomas: el repositorio no declara idiomas; la cobertura linguistica real es no disponible.
- Licencia MIT: no se documentan restricciones adicionales para uso comercial derivadas de esta build, aunque el uso debe cumplir la licencia del modelo base original.
- Entorno de ejecucion: las cifras de rendimiento solo se han verificado en una configuracion concreta (Ryzen AI Max+ 395, ROCm 7.2.4, llama-cli, contexto 2.048, 512 tokens generados, temperatura 0, semilla fija). En otros modelos de placa, drivers o versiones de ROCm el comportamiento puede diferir.
- El autor aclara que la comparacion con la otra build GGUF publica se hizo por inspeccion del contenido del repositorio, sin ejecutar builds de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-base-30T-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-base-30T
- Variante instruct recomendada para chat: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Fork ROCmFPX del autor: https://github.com/kingjones30/ROCmFPX
- Upstream ROCmFPX (tipos ROCmFP4, sin `bailing-hybrid`): https://github.com/charlie12345/ROCmFPX
- Otra build GGUF del mismo checkpoint: https://huggingface.co/avar6/Ling-3.0-flash-base-30T-gguf
