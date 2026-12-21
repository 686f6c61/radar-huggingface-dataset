# beileng/rewrite4-medium-dflash2

## Resumen

`rewrite4-medium-dflash2` es un modelo borrador (draft model) externo de decodificacion especulativa disenado para acelerar la inferencia de `rewrite4-medium`, un modelo denso de 27B parametros orientado a la reescritura de novelas web en chino y a la eliminacion de "estilo IA" en textos de rol. Lo publica el usuario `beileng` en Hugging Face bajo licencia Apache-2.0 y esta construido sobre `Qwen/Qwen3.8-27B` como modelo base, con unos 1.924 millones de parametros en safetensors y un tamano de repositorio de 3,8 GB.

El modelo no es autocontenido: no puede ejecutar inferencia por si solo y solo tiene sentido acoplado al modelo principal `rewrite4-medium` mediante integracion DFlash2 en vLLM. Su proposito es proponer tokens candidatos que el modelo principal verifica en paralelo, reduciendo el numero de pasos de decodificacion secuencial.

La relevancia practica es limitada y el propio autor lo documenta con honestidad: las ganancias medidas son modestas (aproximadamente un 9 % en un flujo y un 12 % con 4 peticiones concurrentes) y se vuelven negativas a 8 concurrentes, donde el MTP integrado del modelo principal rinde mejor. Para la mayoria de despliegues, el MTP nativo con `k = 2` es la opcion recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (borrador de decodificacion especulativa DFlash2, derivado de Qwen3) |
| Parametros totales | 1.924.404.480 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo principal recomienda 14336-16384) |
| Tipos de cuantizacion | No disponible para el borrador; el modelo principal ofrece BF16, FP8, NVFP4, GGUF Q8_0, IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El repositorio contiene un cabezal borrador de decodificacion especulativa DFlash2 entrenado sobre `Qwen/Qwen3.8-27B`. Los metadatos del Hub indican una arquitectura basada en Qwen3 con etiquetas `mtp`, `dflash`, `speculative-decoding` y `draft-model`. El modelo principal asociado (`rewrite4-medium`) es un modelo denso de 27B parametros entrenado sobre un conjunto de datos denominado `v15`, con un proceso de dos fases de entrenamiento que incluye descomposicion SVD por rangos y destilacion de MTP, segun la documentacion del autor.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento del borrador, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en su construccion. El autor remite al informe tecnico `TECHNICAL_REPORT.md` del repositorio para los detalles de entrenamiento, cuantizacion y destilacion de MTP. El modelo principal fue ajustado para tareas de reescritura de novelas web chinas, con enfasis en la preservacion de etiquetas HTML sin perdida, la coherencia de voz y persona narrativa, y la consistencia multilingue.

## Capacidades

- Generacion de texto en chino orientada a reescritura de novelas web y textos de rol.
- Decodificacion especulativa como borrador externo: propone tokens candidatos que el modelo principal verifica.
- Integracion con vLLM mediante `--speculative-config` con metodo `dflash` y `num_speculative_tokens: 7`.
- El modelo principal asociado soporta tool calling, razonamiento multi-paso y etiquetas think, aunque el borrador hereda estas capacidades de forma indirecta.
- Preservacion de etiquetas HTML y barras de estado en el texto reescrito (capacidad del modelo principal).
- No es un modelo de creacion desde cero ni de continuacion libre: esta especializado en reescritura.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: el borrador se configura como modelo especulativo junto a `rewrite4-medium-fp8` para reducir la latencia de generacion en un unico flujo, con una mejora medida de aproximadamente el 9 % (64,3 frente a 58,9 tok/s).
- Servicio de reescritura de novelas web en chino: el modelo principal reescribe fragmentos de ficcion para eliminar "estilo IA" mientras el borrador acelera la generacion, adecuado para plataformas editoriales que procesan volumenes grandes de texto.
- Procesamiento por lotes con concurrencia moderada (4 peticiones): el borrador aporta una mejora de aproximadamente el 12 % (203,6 tok/s), util en pipelines de post-edicion editorial.
- Experimentacion con decodificacion especulativa: el modelo sirve como caso de estudio para evaluar el rendimiento de DFlash2 frente a MTP en cargas reales de generacion de texto.
- Integracion en entornos de investigacion sobre inferencia eficiente: permite comparar metodos de especulacion (DFlash2 frente a MTP nativo) con datos publicados por el autor.
- Despliegue en entornos con GPU de gama alta (48 GB o mas): combinado con el modelo principal en FP8, encaja en configuraciones de servidor con vLLM y cache KV en FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este borrador en la informacion disponible. El autor si publica datos de rendimiento de inferencia comparando DFlash2 con el MTP nativo del modelo principal:

| Configuracion | DFlash2 (draft externo) | MTP integrado (k=2) | Diferencia |
|---|---|---|---|
| 1 flujo, FP8, temp 1.0 | 64,3 tok/s | 58,9 tok/s | +9 % |
| 4 concurrentes | 203,6 tok/s | No disponible | +12 % |
| 8 concurrentes | 261,4 tok/s | 318,6 tok/s | -18 % |

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 3,6 GiB (3,8 GB) en safetensors, adicional a la VRAM del modelo principal.
- VRAM total recomendada: segun la tabla del autor, 48 GB o mas para FP8 (28,3 GiB), 32 GB o mas para GGUF Q8_0 (27,1 GiB), 24 GB para Q4_K_M (15,8 GiB), 16 GB para IQ4_XS (13,4 GiB) o Q3_K_M (12,8 GiB), 12 GB para IQ3_XS (11,4 GiB).
- GPU recomendadas: el autor menciona Blackwell para NVFP4; para FP8 se requiere hardware con soporte de FP8 (H100, A100 con limitaciones, RTX 4090 con cuantizacion). No se especifican modelos concretos de GPU en la informacion disponible.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF Q3_K_M o IQ3_XS en GPUs de 12-16 GB, aunque el borrador anade 3,6 GiB adicionales.
- Opciones de despliegue: vLLM con `--speculative-config '{"method":"dflash","model":"beileng/rewrite4-medium-dflash2","num_speculative_tokens":7}'`, con variables de entorno `VLLM_USE_FLASHINFER_SAMPLER=0` y `VLLM_DISABLED_KERNELS="FlashInferCuteDslNvFp4LinearKernel,FlashInferCutlassNvFp4LinearKernel"`. El modelo principal tambien dispone de variantes GGUF para llama.cpp/Ollama.
- Latencia y throughput: 64,3 tok/s en un flujo y 203,6 tok/s con 4 concurrentes (FP8, temperature 1.0), segun datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-dflash2 (borrador) | 1,92B | No disponible | +9 % en 1 flujo, -18 % en 8 concurrentes | Apache-2.0 | Hugging Face |
| MTP integrado de rewrite4-medium | Incluido en el principal (27B) | 14336-16384 | 58,9 tok/s (1 flujo), 318,6 tok/s (8 concurrentes) | Apache-2.0 | Incluido en el modelo principal |
| rewrite4-flash (nueva generacion) | MoE 35B totales / 3B activos | No disponible | Mejor calidad y velocidad segun el autor | Apache-2.0 | Hugging Face (coleccion rewrite4-flash) |

El autor recomienda directamente `rewrite4-flash` (basado en `Qwen/Qwen4-35B-A3B` con RL online GRM + BRPO) sobre este borrador y sobre el modelo principal `rewrite4-medium`, por su estructura MoE dispersa con 3B activos y una tabla PLE de 20,5B que cabe en memoria del sistema.

## Limitaciones y advertencias

- El modelo no puede ejecutar inferencia por si solo: requiere el modelo principal `rewrite4-medium` y la integracion DFlash2 en vLLM.
- Las ganancias de velocidad son limitadas y se degradan con concurrencia alta: a 8 peticiones concurrentes el rendimiento cae un 18 % respecto al MTP nativo.
- El modelo esta especializado exclusivamente en chino y en tareas de reescritura de novelas web; no es adecuado para otros idiomas ni para generacion desde cero.
- Riesgo de alucinacion y errores de coherencia heredados del modelo principal, especialmente en contextos largos.
- La licencia Apache-2.0 del repositorio esta sujeta a los terminos de Qwen, segun indica el autor; verificar las condiciones de uso comercial del modelo base.
- El autor advierte explicitamente que el modelo es solo para fines de investigacion y no debe usarse para generacion ilegal o inapropiada.
- La documentacion recomienda usar `INSTRUCTION.txt` del repositorio y no reutilizar prompts de versiones anteriores (`rewrite3`).
- Los parametros de muestreo recomendados (`temperature=0.90`, `min_p=0.08`, `top_p=1.0`, `top_k=-1`, `repetition_penalty=1.0`) son criticos: el autor atribuye problemas de语病 y omisiones a configuraciones incorrectas de `top_p`/`top_k` y penalizaciones de repeticion.
- El modelo principal esta obsoleto frente a `rewrite4-flash`, que el autor recomienda para nuevos despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Informe tecnico: https://huggingface.co/beileng/rewrite4-medium-dflash2/blob/main/TECHNICAL_REPORT.md
- Coleccion rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Coleccion rewrite4-flash (recomendada): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- rewrite4-medium-bf16: https://huggingface.co/beileng/rewrite4-medium-bf16
- rewrite4-medium-fp8: https://huggingface.co/beileng/rewrite4-medium-fp8
- rewrite4-medium-nvfp4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- rewrite4-medium-q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- rewrite4-medium-iq4xs: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- rewrite4-medium-q4km: https://huggingface.co/beileng/rewrite4-medium-q4km
- rewrite4-medium-q3km: https://huggingface.co/beileng/rewrite4-medium-q3km
- rewrite4-medium-iq3xs: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
