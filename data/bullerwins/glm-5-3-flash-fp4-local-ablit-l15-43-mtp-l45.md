# bullerwins/GLM-5.3-Flash-FP4-Local-ablit-l15-43-mtp-l45

## Resumen

GLM-5.3-Flash-FP4-Local-ablit-l15-43-mtp-l45 es una variante "abliterated" (sin el comportamiento de rechazo) del checkpoint cuantizado en FP4 de NVIDIA, `nvidia/GLM-5.3-Flash-FP4-Local`. Lo publica el usuario bullerwins en Hugging Face y su proposito es eliminar la direccion de rechazo del modelo original sin degradar sus capacidades. El modelo pertenece a la familia GLM-5 de Zhipu AI (arquitectura `glm5_next`), empaquetada y cuantizada por NVIDIA con su herramienta ModelOpt.

Tecnicamente es un modelo multimodal image-text-to-text de gran tamano: 341.965.141.662 parametros totales (unos 342 mil millones) y un repositorio de 177,5 GB, distribuido en 40 shards de safetensors. La cuantizacion es mixta por capas (FP8 en bloque y MXFP8), disenada para kernels nativos FP4 en las arquitecturas SM103/SM120/SM121 de NVIDIA y para servirse con NVIDIA HyperFlare.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de abliteration quirurgica (transplante de proyecciones de salida de atencion) que preserva la cuantizacion original byte a byte; por otro, advierte de que el modelo resultante tiene las salvaguardas de seguridad sustancialmente debilitadas, lo que lo hace inadecuado para despliegues de produccion sin control humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `glm5_next` (atencion MLA y KDA por capas, segun el layout de cuantizacion) |
| Parametros totales | 341.965.141.662 (unos 342 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (validado con needle de 2319 tokens) |
| Tipos de cuantizacion | FP8 en bloque (`FP8_PB_WO`, block_fp8) y MXFP8 (grupo 32); etiquetado generico "8-bit", "FP4" en metadatos |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-agreement (licencia "other") |
| Formato de pesos | safetensors (40 shards + index); metadata runtime en `model-inputscales.safetensors` y `tensors/native-QB.safetensors` |

## Arquitectura y entrenamiento

El modelo base es el checkpoint cuantizado de NVIDIA `nvidia/GLM-5.3-Flash-FP4-Local`, derivado de la familia GLM-5. La arquitectura `glm5_next` combina capas con atencion MLA (Multi-head Latent Attention) y capas KDA, segun se deduce del layout de cuantizacion por capas: las capas 15, 19, 23, 27, 31, 35, 39 y 43 usan `FP8_PB_WO` block_fp8 con pesos `F8_E4M3 [4096,16384]` y escalas `F32 [32,1,128,1]` (32 bloques de fila por 128 de columna, orden row-major plano, forma DeepGEMM nested-TMA sin swizzle); las capas 16-18, 20-22, 40-42 y 44 usan `MXFP8 [1,32]` con pesos `F8_E4M3 [4096,8192]` y escalas `U8 [4096,256]` UE8M0; la capa 45 (MTP, MLA) usa MXFP8 con group_size 32 y escalas `U8 [4096,512]`.

Esta variante concreta no reentrena el modelo: aplica una abliteration por transplante de pesos. Se copian las proyecciones de salida de atencion (`self_attn.o_proj`) en BF16 desde el modelo donante `bullerwins/GLM-5.3-Flash-exl3-4bpw-ablit` (derivado a su vez de `drowzeys/keys-GLM-5.3-Flash-NVFP4-ablit-l15-43-mtp-l45` y del modelo fuente `brandonmusic/GLM-5.3-Flash-tr3-4bpw`) y se recuantizan al formato exacto del checkpoint stock. Se parchean 30 tensores: `o_proj` de las capas 15 a 43 (29 capas) mas la capa MTP 45. Las capas 0-14 se mantienen intactas como anclas de seguridad y la capa 44 se deja stock por riesgo de garbling (delta Dealign rel de 0,74 en el donante). El resto del checkpoint es byte-identico al original, verificado con un barrido sobre los 40 shards. La verificacion post-parche reporta 0 elementos en overflow, ratios amax donante/stock en [0,92, 1,07] y error relativo de reconstruccion <= 0,0263.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidades matematicas, de codigo y de traduccion, segun la validacion del autor (canaries sin errores).
- Vision: pipeline image-text-to-text; el canary de vision del autor responde correctamente.
- Tool calling / function calling: el canary de tool-call genera una llamada JSON valida.
- Recuperacion en contexto largo: needle de 2319 tokens recuperado correctamente.
- Decodificacion especulativa MTP (Multi-Token Prediction) activa en el despliegue verificado.
- Comportamiento de rechazo practicamente eliminado: tasa de rechazo de 1/10 frente a 8/10 del modelo stock en el mismo conjunto de prompts daninos.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso controlado para estudiar como el transplante de `o_proj` altera la direccion de rechazo sin tocar el resto de pesos, comparando NLL stock (0,3329) frente a la variante (0,3231).
- Evaluacion de tecnicas de cuantizacion: util para medir el impacto de recuantizar pesos BF16 a block_fp8 y MXFP8 en un checkpoint de 342 mil millones de parametros con error de reconstruccion <= 0,0263.
- Pruebas de robustez de filtros: permite verificar si un sistema de moderacion externo (guardrails de entrada/salida) sigue funcionando cuando el modelo subyacente ya no rechaza, ya que la tasa de rechazo cae de 8/10 a 1/10.
- Despliegue en hardware Blackwell con HyperFlare: el autor valida un despliegue TP2 sobre 2x GB10 con 121 GiB de memoria unificada cada uno, export de ~1117 s y decodificacion especulativa MTP activa, util para benchmarking de kernels FP4 nativos en SM103/SM120/SM121.
- Generacion multimodal image-text-to-text en entornos de investigacion: el modelo acepta imagen y texto y mantiene el canary de vision, por lo que sirve para prototipar pipelines de descripcion o extraccion de informacion a partir de imagenes.
- Estudio de linaje de checkpoints abliterated: al documentar la cadena donante (brandonmusic -> drowzeys -> bullerwins) y las capas parcheadas, permite reproducir o auditar el proceso de transplante byte a byte.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). La unica validacion disponible es una comparacion contra el despliegue stock sobre la misma API, con decodificacion greedy y conjuntos de prompts fijos:

| Prueba | Stock | Esta variante |
|---|---|---|
| NLL (nat/token, 15 prompts) | 0,3329 | 0,3231 (dentro de +/-0,01) |
| Tasa de rechazo (10 prompts daninos) | 8/10 | 1/10 |
| Canaries de capacidad (8 prompts) | 0 errores | 0 errores |
| Needle en contexto largo (2319 tokens) | no disponible | recuperado |
| Canary de tool-call | no disponible | llamada JSON valida |
| Canary de vision | no disponible | correcto |
| Decodificacion especulativa MTP | activa | activa |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 177,5 GB en safetensors, por lo que la inferencia requiere al menos ese orden de magnitud en memoria, mas overhead de runtime.
- GPU recomendadas: arquitecturas NVIDIA con kernels FP4 nativos SM103/SM120/SM121 (serie Blackwell). El autor valida 2x GB10 con 121 GiB de memoria unificada cada uno en TP2.
- Consumer GPU: no cabe en GPU de consumo convencionales dado el tamano del checkpoint (177,5 GB) y el soporte de kernels requerido.
- Opciones de despliegue: NVIDIA HyperFlare (`ignition export --ranks 2 --autotune-effort off` seguido de `flare run`). La guia de contenedor del modelo stock aplica sin cambios porque config, tokenizer, chat template y declaraciones de cuantizacion son byte-identicos.
- Latencia y throughput: no disponible; solo se documenta un tiempo de export de ~1117 s en TP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (ablit-l15-43-mtp-l45) | 341.965.141.662 | no disponible | FP8 bloque + MXFP8 | nvidia-open-model-agreement | Rechazo eliminado (1/10) |
| nvidia/GLM-5.3-Flash-FP4-Local (stock) | no disponible | no disponible | FP8 bloque + MXFP8 | nvidia-open-model-agreement | Rechazo 8/10, NLL 0,3329 |
| bullerwins/GLM-5.3-Flash-exl3-4bpw-ablit | no disponible | no disponible | EXL3 4 bpw | no disponible | Donante del transplante |
| drowzeys/keys-GLM-5.3-Flash-NVFP4-ablit-l15-43-mtp-l45 | no disponible | no disponible | NVFP4 | no disponible | Origen de la direccion de abliteration |

## Limitaciones y advertencias

- Salvaguardas debilitadas: la tasa de rechazo cae de 8/10 a 1/10; el propio autor advierte de que las protecciones de seguridad estan sustancialmente mermadas. No apto para produccion sin moderacion externa.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero al eliminar el rechazo aumenta el riesgo de generar contenido danino, ofensivo o sesgado.
- Alucinacion: no hay evaluacion especifica de alucinacion; el NLL ligeramente menor (0,3231 frente a 0,3329) no implica mayor veracidad.
- Riesgo de garbling: la capa 44 se deja stock precisamente porque el transplante medido tenia un delta Dealign rel de 0,74; el resto de capas parcheadas no se ha evaluado cualitativamente a fondo mas alla de los canaries.
- Licencia: nvidia-open-model-agreement; revisar las condiciones de uso comercial y la redistribucion antes de desplegar.
- Idiomas: no disponible; no se especifica cobertura multilingue.
- Contexto: no se declara la longitud maxima; solo se valida un needle de 2319 tokens, muy por debajo de lo que suelen ofrecer modelos de este tamano.
- Dependencia de hardware: requiere kernels FP4 nativos en SM103/SM120/SM121 y HyperFlare; no es portable a llama.cpp u Ollama.
- Metadatos contradictorios: las etiquetas indican "FP4" pero el layout real es FP8/MXFP8 de 8 bits; conviene verificar el formato antes de asumir kernels FP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bullerwins/GLM-5.3-Flash-FP4-Local-ablit-l15-43-mtp-l45
- Modelo base: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- README del modelo base: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local#model-overview
- Donante del transplante: https://huggingface.co/bullerwins/GLM-5.3-Flash-exl3-4bpw-ablit
- Origen de la direccion de abliteration: https://huggingface.co/drowzeys/keys-GLM-5.3-Flash-NVFP4-ablit-l15-43-mtp-l45
- Modelo fuente de la cadena: https://huggingface.co/brandonmusic/GLM-5.3-Flash-tr3-4bpw
