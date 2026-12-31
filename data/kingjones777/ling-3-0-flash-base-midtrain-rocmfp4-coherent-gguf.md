# kingjones777/Ling-3.0-flash-base-midtrain-ROCmFP4-COHERENT-GGUF

## Resumen

Ling-3.0-flash-base-midtrain-ROCmFP4-COHERENT-GGUF es una cuantizacion en formato GGUF ROCmFP4 del checkpoint base `inclusionAI/Ling-3.0-flash-base-midtrain`, publicada por el usuario kingjones777. El modelo original es un checkpoint preentrenado de inclusionAI (no instruido) de 127.490 millones de parametros totales con arquitectura `bailing-hybrid`, que combina atencion lineal KDA con atencion MLA dentro de un esquema de mezcla de expertos (MoE) con 512 expertos y 8 activos. Esta cuantizacion preserva la cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia inmediata de esta publicacion es practica: es la primera cuantizacion ROCmFP4 disponible de este checkpoint, un formato de 4 bits disenado especificamente para GPU AMD que promedia 4,53 bits por peso y reduce el repositorio a 72,1 GB. El checkpoint base mantiene la ventana de contexto completa de 262.144 tokens y `rope_theta = 6000000`, lo que lo hace util para experimentos de extension de contexto y ajuste fino.

No obstante, requiere un runtime no estandar. El `llama.cpp` de upstream no carga estos tensores: hace falta un fork que incluya tanto la arquitectura `bailing-hybrid` como los tipos ROCmFP4, proporcionado por el autor en el repositorio `kingjones30/ROCmFPX`. El checkpoint es base, no conversacional, y debe usarse como modelo de continuacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing-hybrid` (hibrida: atencion lineal KDA + MLA, con MoE) |
| Parametros totales | 127.486.405.600 (127,49 B) |
| Parametros activos | 8 expertos activos de 512 (tamano por experto: 3,9 B segun la model card) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso, tipo 100), Q6_K, Q8_0, FP32; media global de 4,53 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (ftype 102, `Q4_0_ROCMFP4_COHERENT`); 938 tensores; `block_count` 43 (42 capas + 1 capa MTP) |

Datos adicionales del archivo: `rope_theta = 6000000`, tamano de 72.123.713.664 bytes (67,17 GiB), `tie_word_embeddings = false`, `kv_lora_rank = 512`, `q_lora_rank = null`.

## Arquitectura y entrenamiento

El modelo base intercala dos tipos de atencion: capas de atencion lineal KDA y capas MLA (Multi-head Latent Attention), con 1 capa MLA por cada 6 capas. El parametro `head_count_kv` se expresa como array por capa, donde `0` marca una capa KDA y `1` una capa MLA. La ruta MLA usa el camino comprimido de KV (`kv_lora_rank` 512) con una proyeccion de query ancha sin compresion (`q_lora_rank: null`). El bloque `blk.42` conserva la capa MTP completa, incluyendo `nextn.eh_proj`, `nextn.enorm`, `nextn.hnorm` y `nextn.shared_head_norm`, con la forma sin fusionar de `attn_k_b` / `attn_v_b` que requiere la ruta MTP.

El checkpoint `midtrain` corresponde a la fase intermedia del entrenamiento: posterior a la etapa de preentrenamiento de 30T tokens y a la extension de contexto largo, pero anterior a cualquier ajuste por instrucciones. No se dispone de informacion sobre composicion del dataset, tecnicas de RLHF/DPO ni otros detalles del proceso de entrenamiento en la informacion proporcionada.

La cuantizacion aplicada protege especificamente las cabezas: `output.weight` y `token_embd.weight` forzadas a Q6_K, routers y capas recurrentes en FP32, y la cabeza draft en Q8_0. El histograma final del archivo es ROCmFP4 (tipo 100) x545, F32 x390, Q6_K x2, Q8_0 x1. Como `tie_word_embeddings` es `false`, `--output-tensor-type` tiene efecto real y el nivel COHERENT por si solo dejaria `output.weight` en 4 bits.

## Capacidades

- Generacion de texto por continuacion: es un modelo preentrenado (base), no instruido; la plantilla de chat (`chat_template.jinja`) es un activo del tokenizador y no convierte los pesos en conversacionales.
- Razonamiento y procesamiento de contexto largo: ventana declarada de 262.144 tokens, lo que permite tareas de comprension y continuacion sobre documentos extensos.
- Decodificacion especulativa mediante MTP: conserva la cabeza de prediccion multi-token, con ganancia medida de +17,5% en velocidad de generacion.
- Cuantizacion optimizada para AMD: formato ROCmFP4 con dos escalas por cada 32 pesos.
- Idiomas y capacidades multilingues: no disponibles.
- Soporte de tool calling, agentes y modo de razonamiento explicito: no disponible (es un checkpoint base sin ajuste por instrucciones).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Experimentos de extension de contexto: el checkpoint declara 262.144 tokens y `rope_theta = 6000000`, por lo que es adecuado como punto de partida para investigar atencion lineal y MLA en secuencias largas.
- Ajuste fino por dominio: al ser un checkpoint `midtrain` sin instruir, se puede usar con LoRA o full fine-tuning sobre corpus tecnicos (legal, medico, financiero) sin el sesgo de un modelo ya alineado.
- Continuacion de texto en produccion editorial: generacion de borradores y autocompletado sobre documentos largos, usando el modelo en modo continuacion con prompts de contexto amplios.
- Evaluacion de cuantizacion ROCmFP4: el repositorio incluye una curva MTP medida, por lo que sirve para reproducir y comparar el efecto de la decodificacion especulativa frente a un baseline k-quant estandar (Q5_K_M).
- Prototipado en hardware AMD consumer: despliegue local en Ryzen AI Max+ 395 con 128 GB de memoria unificada, apreciado por encontrar un modelo de 127 B en GPU integrada.
- Investigacion sobre decodificacion especulativa: la cabeza MTP intacta permite experimentar con `--spec-type draft-mtp` y distintos valores de `n-max` y medir el impacto en throughput.
- Generacion de datos sinteticos de preentrenamiento: modelos base de este tamano y contexto se emplean como generadores para destilacion y augmentacion de corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Si se dispone de mediciones de throughput realizadas por el autor en AMD Ryzen AI Max+ 395, Radeon 8060S (gfx1151), ROCm 7.2.4, 128 GB de memoria unificada, con `llama-cli -dio -ngl 999 -st -c 2048 -n 512 --temp 0 --seed 1234`, tres repeticiones por configuracion:

| Configuracion | Flags | Generacion (mediana) | Ejecuciones |
|---|---|---|---|
| Sin drafter | `--spec-type none` | 36,6 t/s | 36,6 / 36,6 / 36,6 |
| MTP n-max 3 | `--spec-type draft-mtp --spec-draft-ngl 999 --spec-draft-n-max 3` | 43,0 t/s | 43,2 / 43,0 / 43,0 |

El efecto medido de MTP es de +17,5% en este checkpoint. Como contraste, otros checkpoints de la misma familia miden el mismo baseline sin drafter (36,6 t/s), con +15,6% para `Ling-3.0-flash-base` (42,3 t/s). La comparacion con el otro GGUF publico del mismo checkpoint (`avar6/Ling-3.0-flash-base-midtrain-gguf`, un unico k-quant `Q5_K_M`) se limito a comparacion de contenido del repositorio; el autor indica que no ejecuto ni midio ninguna build de terceros.

## Requisitos de hardware

- VRAM/memoria estimada: 72,1 GB para el archivo completo (67,17 GiB) en cuantizacion ROCmFP4 de 4,53 bits/peso; con overhead de contexto y buffers, la medicion del autor se hizo con `-c 2048` en una maquina con 128 GB de memoria unificada.
- GPU objetivo: AMD Strix Halo, concretamente Ryzen AI Max+ 395 con Radeon 8060S (gfx1151). No hay datos de funcionamiento en GPU NVIDIA.
- Cabe en GPU consumer: si, en AMD Ryzen AI Max+ 395 (memoria unificada de 128 GB); no hay informacion para GPUs consumer de 24 GB o menos, donde no cabe.
- Despliegue: exclusivamente mediante el fork `kingjones30/ROCmFPX` de `charlie12345/ROCmFPX`, branch `main`, compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON` y usando el objetivo `llama-server` o `llama-cli`. El `llama.cpp` de upstream no carga el archivo. No se indica compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: 36,6 t/s sin drafter y 43,0 t/s con MTP n-max 3 en la configuracion citada. No hay latencia de primer token publicada.
- Verificacion de build: el autor reporta un 2026-08-27 en gfx1151 con clon limpio, 0 errores de compilacion y carga correcta del GGUF `bailing-hybrid` ROCmFP4 con generacion de texto coherente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.0-flash-base-midtrain-ROCmFP4-COHERENT-GGUF (este) | 127,49 B | 262.144 | GGUF ROCmFP4 (4,53 bpw) | MIT | Requiere fork ROCmFPX; MTP incluido; +17,5% con MTP |
| Ling-3.0-flash-base-midtrain-gguf (`avar6`) | 127,49 B (base comun) | no disponible | GGUF k-quant `Q5_K_M` | no disponible (base MIT) | Unico otro GGUF publico del checkpoint; sin cuantizacion ROCmFP4 |
| Ling-3.0-flash-base (checkpoint base) | 127,49 B (base comun) | no disponible | safetensors del modelo original | MIT | Baseline 36,6 t/s; MTP +15,6% (42,3 t/s) |
| Ling-3.0-flash-base-30T | 127,49 B (base comun) | 8.192 | safetensors del modelo original | MIT | Solo 8.192 tokens de contexto; mismo baseline de 36,6 t/s |
| Ling-3.0-flash | no disponible | no disponible | no disponible | MIT (base MIT) | Version instruida recomendada por el autor para chat |

## Limitaciones y advertencias

- Es un checkpoint base, no instruido: no responde bien a prompts conversacionales ni a instrucciones; hay que usarlo como modelo de continuacion. Para chat, el autor recomienda `inclusionAI/Ling-3.0-flash`.
- Dependencia dura de un runtime no oficial: necesita `kingjones30/ROCmFPX` con la arquitectura `bailing-hybrid` y los tipos ROCmFP4; `llama.cpp` de upstream no carga el archivo, lo que complica la integracion en pipelines estandar.
- Soporte limitado a hardware: solo verificado en gfx1151; no hay evidencia de que funcione en NVIDIA ni en otras arquitecturas AMD.
- Etiquetas de Hugging Face imprecisas: el Hub no reconoce los tipos de tensor ROCmFP4, por lo que la etiqueta de precision del repositorio puede mostrar un valor distinto del real (4,53 bits/peso leido de las cabezas del archivo).
- Riesgo de alucinacion: al ser un modelo base, no hay garantia de fidelidad factual; cualquier uso en produccion exige evaluacion propia.
- Idiomas: no se declara el conjunto de idiomas soportados; el comportamiento multilingue es desconocido.
- Licencia MIT del modelo base, pero la licencia del fork de runtime (`kingjones30/ROCmFPX`, derivado de `charlie12345/ROCmFPX`) no se detalla en la informacion disponible; conviene revisarla antes de uso comercial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El rendimiento y la calidad se midieron a `-c 2048` y 512 tokens de generacion; no hay datos de estabilidad ni calidad a 262.144 tokens.
- El autor advierte que la comparacion con el GGUF alternativo se baso solo en el contenido del repositorio, sin ejecutar benchmarks de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-base-midtrain-ROCmFP4-COHERENT-GGUF
- Modelo base: inclusionAI/Ling-3.0-flash-base-midtrain
- Version instruida recomendada por el autor: inclusionAI/Ling-3.0-flash
- Fork de runtime con `bailing-hybrid` y ROCmFP4: https://github.com/kingjones30/ROCmFPX
- Upstream del formato ROCmFP4: https://github.com/charlie12345/ROCmFPX
- Otro GGUF del mismo checkpoint: avar6/Ling-3.0-flash-base-midtrain-gguf
