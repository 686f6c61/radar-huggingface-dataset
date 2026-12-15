# degoeath/minimax-h3-doperef-10eros-v1raw

## Resumen

`degoeath/minimax-h3-doperef-10eros-v1raw` es un checkpoint experimental de generacion de video (pipeline `image-to-video`) construido como un merge hibrido entre el backbone de **DopeRef** (variantes `FL2VA` + `Ref2VA`) y los pesos MLP de **10Eros Max v1.0 raw** (`ref2va`), ambos derivados de la familia **MiniMax-H3** de MiniMaxAI. El objetivo declarado es ofrecer una base "non-turbo" limpia sobre la que aplicar LoRAs de destilacion de pasos (step-distillation / turbo) arbitrarias, ademas de una variante con el LoRA `TaoMate-HD` ya fusionado.

El autor (degoeath) publica dos ficheros safetensors de 19,53 GiB cada uno, cuantizados en INT8 (`int8_tensorwise + convrot`, `groupsize=256`) tras un merge en BF16. El modelo esta pensado para su uso en ComfyUI mediante `UNETLoader` junto con el text encoder `Qwen3-VL-32B`, el Video VAE y el Audio VAE estandar de MiniMax-H3, y soporta prompting multimodal con etiquetas `Picture`, `Video` y `Audio`, asi como LoRAs en tiempo de ejecucion.

La relevancia de este checkpoint es acotada: se trata de un experimento comunitario de merge con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, y sujeto a la MiniMax H3 Community License y a las condiciones de todos los modelos constituyentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone basado en MiniMax-H3 (FL2VA + Ref2VA) con bloques `blocks.0–49`, `video_patch_proj`, `audio_patch_proj`, `token_refiner`, `condition_proj`, `adaln_proj` y `final_layer`; merge hibrido con transplant de MLPs |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 tensorwise + ConvRot (`groupsize=256`); capas no MLP en FP32/BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | `minimax-h3-community-license-agreement` (etiqueta `license: other`) |
| Formato de pesos | safetensors (dos ficheros de 19,53 GiB) |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento desde cero, sino un **merge quirurgico** de dos checkpoints derivados de MiniMax-H3. El backbone (todas las capas no-MLP) procede al 100 % de DopeRef: `blocks.0–24` de la variante `FL2VA`, `video_patch_proj`, `audio_patch_proj` y `final_layer` con cabezas en FP32; y de `Ref2VA` el `token_refiner`, `condition_proj`, los `blocks.25–49` con `adaln_proj` rebasado y atencion dispersa recortada en `blocks.35–49`. Sobre esa base se trasplantan 100 tensores MLP (`blocks.0–49`, `mlp.{fc1,fc2}.weight`) copiados en BF16 desde `10Eros_Max_raw_v1.0_ref2va.safetensors` y cuantizados en una sola pasada a ConvRot INT8.

La innovacion tecnica del checkpoint es precisamente el procedimiento de cuantizacion: se evita la doble cuantizacion fusionando primero el LoRA `TaoMate-HD-preview` (`r128`, `strength=1.0`) en BF16 y aplicando despues una unica pasada ConvRot INT8. Las capas sensibles (`token_refiner`, `condition_proj`, `adaln_proj`, embeddings, `final_layer` y normas) se mantienen sin perdida en FP32. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO, ya que el proceso es de merge y no de entrenamiento.

## Capacidades

- Generacion de video a partir de imagen (`image-to-video`) con backbone MiniMax-H3.
- Prompting multimodal con etiquetas `Picture`, `Video` y `Audio` (segun la model card).
- Soporte de LoRAs en tiempo de ejecucion, incluida la aplicacion de LoRAs de destilacion de pasos (turbo) sobre la base non-turbo.
- Variante pre-fusionada con `TaoMate-HD-preview` (`r128`, `strength=1.0`).
- Integracion directa en ComfyUI via `UNETLoader` (`weight_dtype: default`) con `Qwen3-VL-32B` como text encoder, Video VAE y Audio VAE.
- Capacidades de audio implicitas por la presencia de `audio_patch_proj` y Audio VAE en el pipeline.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni thinking mode.

## Casos de uso

- **Generacion de video a partir de imagen en ComfyUI**: cargar el checkpoint con `UNETLoader` y el text encoder `Qwen3-VL-32B` para producir clips animados a partir de una imagen fija, aprovechando el pipeline `image-to-video` nativo.
- **Experimentacion con LoRAs turbo**: al ser una base non-turbo limpia, permite aplicar distintas LoRAs de destilacion de pasos y comparar calidad frente a latencia sin partir de un checkpoint ya turbo.
- **Pruebas de merge hibrido en investigacion**: util para estudiar el efecto de trasplantar MLPs de un modelo (`10Eros-Max`) sobre el backbone de otro (`DopeRef`) manteniendo el resto de capas intactas.
- **Generacion con referencia multimodal**: el soporte de etiquetas `Picture`, `Video` y `Audio` permite condicionar la generacion con imagenes, videos o audio de referencia en el prompt.
- **Despliegue con cuantizacion INT8 en entornos con VRAM limitada**: los ficheros de 19,53 GiB permiten cargar el modelo en GPUs de 24 GB o superiores frente al peso completo en BF16.
- **Evaluacion comparativa de variantes**: la disponibilidad de dos checkpoints (base y con `TaoMate-HD` fusionado) facilita comparar el impacto del LoRA en la calidad de salida.
- **Prototipado de pipelines de video con audio**: la presencia de Audio VAE y `audio_patch_proj` habilita experimentos de generacion de video con pista de audio sincronizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: los ficheros safetensors pesan 19,53 GiB cada uno en INT8, por lo que se requiere al menos ~24 GB de VRAM para cargar el checkpoint, mas la memoria del text encoder `Qwen3-VL-32B`, Video VAE y Audio VAE.
- **GPU recomendadas**: no disponible de forma explicita; por tamano, encajan GPUs de 24 GB o superiores (RTX 4090, A6000, A100, H100) siempre que se sume la memoria del text encoder y los VAE.
- **Consumer GPU**: cabe en RTX 4090 (24 GB) solo si el text encoder y los VAE se gestionan con offload o en fases separadas; no cabe en GPUs de 16 GB o menos sin cuantizacion adicional.
- **Opciones de despliegue**: ComfyUI via `UNETLoader` (`weight_dtype: default`) es el flujo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `degoeath/minimax-h3-doperef-10eros-v1raw` | Merge hibrido image-to-video | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (0 descargas) |
| `MiniMaxAI/MiniMax-H3` | Modelo base image-to-video | no disponible | no disponible | MiniMax H3 Community License | Hugging Face |
| `TenStrip/10Eros-Max` | Fine-tune de MiniMax-H3 | no disponible | no disponible | no disponible | Hugging Face |
| `CCP6/DopeRef` | Variante FL2VA/Ref2VA | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Modelo experimental**: se describe explicitamente como "experimental hybrid", sin benchmarks ni validacion publicada; 0 descargas y 0 likes en el momento de la consulta.
- **Licencia restrictiva y multiple**: sujeta a la MiniMax H3 Community License y a los terminos de todos los modelos constituyentes (incluidos LTX 2.3, Wan 2.2 y los injertos de personaje de Krea 2 presentes en 10Eros-Max), lo que complica el uso comercial.
- **Riesgo de alucinacion visual**: al ser un merge de pesos sin entrenamiento adicional, no hay garantia de coherencia temporal ni de fidelidad al prompt; no se documentan evaluaciones de calidad.
- **Dependencia de cuantizacion**: la cuantizacion INT8 ConvRot introduce perdida potencial frente al BF16 original, aunque las capas sensibles se mantienen en FP32.
- **Contexto e idiomas no documentados**: no se especifica longitud de contexto ni idiomas soportados.
- **Requisitos de memoria elevados**: 19,53 GiB por checkpoint mas text encoder de 32B y VAE, lo que limita el despliegue en GPUs consumer.
- **Sin soporte documentado de tool calling ni agentes**: no apto para flujos agenticos.
- **Procedencia de pesos**: el merge trasplanta MLPs de un modelo de terceros (`10Eros-Max`) sobre un backbone distinto (`DopeRef`), lo que puede producir comportamientos impredecibles no evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/degoeath/minimax-h3-doperef-10eros-v1raw
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- DopeRef: https://huggingface.co/CCP6/DopeRef
- 10Eros-Max: https://huggingface.co/TenStrip/10Eros-Max
- TaoMate-HD-preview: https://huggingface.co/TaoLiveAIGC/TaoMate-HD-preview
- Fichero INT8 base: https://huggingface.co/degoeath/minimax-h3-doperef-10eros-v1raw/blob/main/minimax_h3_hybrid_doperef_10eros_v1raw_pruned_int8_convrot.safetensors
- Fichero con TaoMate-HD fusionado: https://huggingface.co/degoeath/minimax-h3-doperef-10eros-v1raw/blob/main/minimax_h3_hybrid_doperef_10eros_v1raw_taomate_hd_s1.0_int8_convrot_pruned.safetensors
