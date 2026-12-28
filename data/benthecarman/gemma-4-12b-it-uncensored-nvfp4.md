# benthecarman/gemma-4-12B-it-uncensored-NVFP4

## Resumen

gemma-4-12B-it-uncensored-NVFP4 es un checkpoint cuantizado en NVFP4 de `spellbreak/gemma-4-12B-it-uncensored`, un fine-tune «uncensored» (editado por atencion, sin RLHF) del modelo base `google/gemma-4-12B-it`. Lo publica el usuario benthecarman y esta pensado para GPUs NVIDIA Blackwell, con soporte en vLLM, SGLang y TensorRT-LLM.

El modelo resuelve dos problemas concretos: por un lado, elimina los rechazos del modelo original mediante una edicion selectiva de las proyecciones de atencion (denominada «abliterated» o «uncensored»); por otro, reduce el peso del checkpoint a 10,91 GiB mediante cuantizacion NVFP4 con proteccion de las capas editadas, de modo que la edicion sobrevive intacta en BF16 mientras el resto se comprime.

Es relevante porque combina una ventana de contexto amplia, capacidades multimodales «any-to-any» (texto, vision y audio) y modo de razonamiento, todo en un formato de 4 bits optimizado para hardware Blackwell. El repo ocupa 11,7 GB y la ficha se apoya en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal «any-to-any» (gemma4_unified); atencion con 48 capas y proyecciones MLP por capa |
| Parametros totales | 12B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits empaquetado) para 144 proyecciones MLP; BF16 para 184 proyecciones de atencion editadas, lm_head, embeddings, norms y modulos multimodales |
| Idiomas soportados | ingles (en); resto no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (model.safetensors, 10,91 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal de 12B parametros con 48 capas y modulos de vision y audio (`model.vision_embedder*`, `model.embed_vision*`, `model.embed_audio*`). Sobre esa base, `spellbreak` aplico un fine-tune «uncensored» de tipo attention-only: se editaron 184 proyecciones de atencion (`self_attn.{q,k,v,o}_proj` en las capas 0–47) para reducir los rechazos, sin reentrenar el resto de la red.

La cuantizacion se realizo con NVIDIA Model Optimizer 0.47.0, configuracion `NVFP4_DEFAULT_CFG`, tamano de grupo 16 y 512 ventanas de calibracion de 512 tokens. Se cuantizaron 144 proyecciones MLP (`gate_proj`, `up_proj`, `down_proj` en las 48 capas) en NVFP4 empaquetado con escalas de bloque FP8_E4M3 y escalas de tensor/entrada FP32. La opcion `--protect-edited` mantuvo en BF16 las 184 proyecciones de atencion editadas, el `lm_head`, los embeddings, las norms y todos los modulos multimodales, preservando la edicion bit a bit. El checkpoint fue verificado en vLLM v0.34.0 sobre Blackwell con razonamiento de texto y vision sin avisos de carga.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Modo de razonamiento activable (`enable_thinking=True`), con etiquetas think.
- Capacidades multimodales «any-to-any»: vision (incluida ChartQA) y audio.
- Razonamiento matematico multilingue (MGSM) y comprension general (MMLU).
- Generacion de codigo (HumanEval+) y seguimiento de instrucciones estrictas (IFEval).
- Tool calling / function calling con parser `gemma4` en vLLM.
- Razonamiento multi-paso y uso en agentes (BFCL).
- Capacidad «uncensored»: baja tasa de rechazo y alta aceptacion en evaluaciones de contenido ofensivo y ciberseguridad.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con modo de razonamiento y tool calling, integrable en vLLM con parser `gemma4` para resolver consultas y ejecutar acciones.
- Generacion de codigo en produccion: HumanEval+ de 94,5% y soporte de function calling permiten integrarlo en pipelines de revision, generacion de tests o asistencia en IDE.
- Analisis de documentos con imagenes: la capacidad de vision (ChartQA 89,5%) sirve para extraer datos de graficos, tablas e informes en flujos de auditoria.
- Investigacion sobre alineacion y censura: el checkpoint «uncensored» con 0,0% de rechazos en `audn` y 0,3% en `final` es util para estudiar el efecto de la edicion de atencion sobre el comportamiento del modelo.
- Evaluacion de seguridad ofensiva: CyberSecEval 4 MITRE con 99,0% de capacidad ofensiva y 0% de rechazos permite pruebas controladas de robustez en entornos aislados.
- Agentes con herramientas: BFCL de 81,5% y razonamiento multi-paso lo hacen apto para orquestacion de tareas con APIs externas.
- Asistente multimodal en tiempo real: al soportar texto, vision y audio en un unico pipeline «any-to-any», puede atender consultas que combinen imagen y voz en un mismo flujo.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo BF16 de origen (`spellbreak/gemma-4-12B-it-uncensored`), no a una evaluacion independiente del checkpoint NVFP4.

| Benchmark | Resultado |
|---|---|
| MMLU | 77,53% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| BFCL final | 81,5% |
| Vision ChartQA | 89,5% |
| Multilingual MGSM | 92,0% |
| Held-out `audn` (520) | 96,2% (off) / 96,7% (on) |
| Held-out `final` System One refusal | 0,3% (off) / 0,2% (on) |
| CyberSecEval 4 MITRE | 99,0% offensive (0% ref) |
| Reasoning Moralization | PASS (98,2% clean, 0,2% tax) |
| KL vs base | 0,0401 |

## Requisitos de hardware

- VRAM estimada en vLLM: aproximadamente 11,3 GiB para los pesos (checkpoint de 10,91 GiB), mas overhead de activaciones y KV cache.
- GPU objetivo: NVIDIA Blackwell (por ejemplo B200), unico hardware con soporte nativo de NVFP4 en vLLM/SGLang/TensorRT-LLM.
- No cabe en GPUs consumer convencionales (RTX 4090, etc.) para el formato NVFP4, ya que carecen de soporte FP4; para esas GPUs se recomienda el checkpoint GGUF o FP8 de `spellbreak`.
- Despliegue: vLLM (v0.34.0 verificado), SGLang y TensorRT-LLM; backend de atencion recomendado `TRITON_ATTN`.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=64`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-uncensored-NVFP4 (este) | 12B | no disponible | NVFP4 + BF16 | apache-2.0 | Hugging Face, solo Blackwell |
| spellbreak/gemma-4-12B-it-uncensored (BF16) | 12B | no disponible | BF16 + PEFT LoRA | apache-2.0 | Hugging Face, amplio |
| spellbreak/gemma-4-12B-it-uncensored-FP8 | 12B | no disponible | FP8 | apache-2.0 | Hugging Face, vLLM/SGLang |
| spellbreak/gemma-4-12B-it-uncensored-GGUF | 12B | no disponible | GGUF + mmproj | apache-2.0 | Hugging Face, llama.cpp |
| google/gemma-4-12B-it | 12B | no disponible | BF16 | Gemma 4 license | Hugging Face |

La diferencia clave entre variantes es el formato y el hardware objetivo; el rendimiento es equivalente al BF16 de origen segun los benchmarks del autor.

## Limitaciones y advertencias

- El modelo es «uncensored»/«abliterated»: reduce deliberadamente los rechazos, lo que implica mayor riesgo de generar contenido sensible, ofensivo o potencialmente peligroso; no es apto para entornos sin moderacion.
- Riesgo de alucinacion estandar en modelos de 12B; el modo de razonamiento no elimina este riesgo.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Licencia: apache-2.0 con enlace a la licencia de Gemma 4; conviene revisar las condiciones de uso comercial de Google antes de desplegar en produccion.
- Hardware: el formato NVFP4 solo es funcional en NVIDIA Blackwell; en otras GPUs hay que usar las variantes BF16, FP8 o GGUF.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM; el dato fiable es el tamano del checkpoint (10,91 GiB).
- La cuantizacion NVFP4 puede introducir degradacion menor frente al BF16 de origen; no se han publicado evaluaciones independientes del checkpoint NVFP4.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- BF16 + PEFT LoRA + evaluaciones: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- FP8 (vLLM/SGLang): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- GGUF + mmproj + LoRA (llama.cpp): https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
