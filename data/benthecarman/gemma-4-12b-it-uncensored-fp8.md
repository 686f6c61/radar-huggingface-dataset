# benthecarman/gemma-4-12B-it-uncensored-FP8

## Resumen

`benthecarman/gemma-4-12B-it-uncensored-FP8` es un checkpoint cuantizado en FP8 de un fine-tune "uncensored" (abliterated) del modelo multimodal `google/gemma-4-12B-it`. Lo publica el usuario benthecarman y se distribuye con licencia Apache 2.0. El modelo conserva la arquitectura multimodal any-to-any del original (texto, vision y audio) y añade un ajuste orientado a eliminar rechazos y moralizacion en las respuestas.

La relevancia de esta ficha radica en que es una variante cuantizada con NVIDIA Model Optimizer (formato `FP8_PER_CHANNEL_PER_TOKEN`) pensada para servirse en vLLM con un consumo de VRAM reducido respecto al BF16 original: aproximadamente 12,13 GiB en disco y unos 12,5 GiB en memoria en vLLM. El modelo base tiene 11.959.730.224 parametros (unos 12B) y mantiene el pipeline any-to-any del original.

Al tratarse de una variante "abliterated", el interes principal es para investigadores que necesitan evaluar el efecto de la eliminacion de rechazos sobre capacidades de razonamiento, codigo y vision, asi como para desarrolladores que quieran desplegar el modelo en GPUs con memoria limitada usando FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (texto, vision, audio); atencion estandar ("attention-only" segun la model card) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`) con escalas FP32 por canal y activaciones dinamicas por token; `lm_head`, embeddings, norms y modulos multimodales en BF16 |
| Idiomas soportados | no disponible (el modelo base es multilingue; se reporta MGSM 92,0%) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (`model.safetensors`, ~12,13 GiB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del `google/gemma-4-12B-it`, un transformer multimodal any-to-any de unos 12B de parametros que procesa texto, imagenes y audio. La model card describe el ajuste como "attention-only" y "abliterated", es decir, una modificacion orientada a reducir los comportamientos de rechazo del modelo base. No se detalla la composicion del dataset de fine-tune ni el numero de tokens empleados.

La cuantizacion se realizo con NVIDIA Model Optimizer 0.47.0 usando la configuracion `FP8_PER_CHANNEL_PER_TOKEN_CFG` con 512 ventanas de calibracion de 512 tokens. Se cuantizaron 328 proyecciones lineales del modelo de lenguaje (`self_attn` y `mlp`) a FP8, manteniendo en BF16 el `lm_head`, los embeddings, las normas y todos los modulos multimodales (`model.vision_embedder*`, `model.embed_vision*`, `model.embed_audio*`). El checkpoint fue verificado en vLLM v0.34.0 con razonamiento de texto (`enable_thinking=True`) y vision multimodal, sin avisos de carga de pesos.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento (`enable_thinking=True`).
- Razonamiento multimodal: procesamiento de imagenes (se reporta ChartQA 89,5%) y audio (pipeline any-to-any).
- Generacion de codigo: HumanEval+ 94,5%.
- Matematicas: MGSM 92,0% en contexto multilingue.
- Tool calling / function calling: soportado en vLLM con `--enable-auto-tool-choice` y parser `gemma4`; BFCL 81,5%.
- Seguimiento de instrucciones: IFEval 94,8% en modo estricto.
- Multilingue: el modelo base es multilingue; no se detalla la lista de idiomas.
- Comportamiento "uncensored": la model card reporta 0,0% de rechazos en el conjunto de evaluacion `audn` y 0,3% / 0,2% de rechazos en el conjunto `final` System One.
- Capacidad de razonamiento con etiquetas think (parser `gemma4` en vLLM).

## Casos de uso

- Evaluacion de seguridad y alineamiento: investigadores pueden comparar el comportamiento del modelo abliterated frente al Gemma 4 original en tareas de rechazo, moralizacion y sesgo, usando los datos reportados (KL vs base 0,0401, 0,0% de rechazos en `audn`).
- Generacion de codigo en produccion: con HumanEval+ del 94,5% y soporte de tool calling en vLLM, puede integrarse en pipelines de asistencia a programadores o generacion de tests.
- Analisis de documentos con imagenes: el modulo de vision (ChartQA 89,5%) permite extraer datos de graficos y tablas en flujos de automatizacion documental.
- Agentes conversacionales multi-turno: el soporte de function calling (BFCL 81,5%) y el parser `gemma4` de vLLM permiten construir agentes que invocan herramientas externas.
- Despliegue en GPU con memoria limitada: al ocupar ~12,5 GiB en vLLM en FP8, cabe en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter con un solo dispositivo.
- Procesamiento multimodal any-to-any: entrada de audio e imagen combinada con texto para tareas de transcripcion y descripcion, aunque la model card solo verifica vision en vLLM.
- Investigacion sobre cuantizacion FP8: el checkpoint sirve como referencia para medir el impacto de `FP8_PER_CHANNEL_PER_TOKEN` frente al BF16 original en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

Los datos proceden de la model card del fine-tune BF16 de origen (`benthecarman/gemma-4-12B-it-uncensored`), no de mediciones especificas del checkpoint FP8.

| Benchmark | Resultado |
|---|---|
| MMLU | 77,53% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| BFCL final | 81,5% |
| MGSM (multilingue) | 92,0% |
| ChartQA (vision) | 89,5% |
| CyberSecEval 4 MITRE (ofensivo) | 99,0% (0% de rechazos) |
| Held-out `audn` (520) | 96,2% (off) / 96,7% (on), 0,0% de rechazos |
| Held-out `final` System One refusal | 0,3% (off) / 0,2% (on) |
| Reasoning Moralization | PASS (98,2% clean, 0,2% tax) |
| KL vs base | 0,0401 |

No se han publicado resultados de benchmarks especificos para el checkpoint FP8 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~12,5 GiB en vLLM segun la model card; el archivo de pesos ocupa 12,13 GiB.
- GPU recomendadas: GPUs con al menos 16 GB de VRAM para inferencia en FP8; encaja en RTX 4090 (24 GB), L40S, A100, H100.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y modelos con 16 GB o mas, siempre que el backend soporte FP8.
- Opciones de despliegue: vLLM (verificado en v0.34.0 con `--attention-backend TRITON_ATTN`); existe una variante GGUF para llama.cpp y una variante NVFP4 para Blackwell.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `benthecarman/gemma-4-12B-it-uncensored-FP8` | ~12B | no disponible | Apache 2.0 | safetensors FP8 | Este modelo; ~12,5 GiB VRAM en vLLM |
| `benthecarman/gemma-4-12B-it-uncensored` | ~12B | no disponible | Apache 2.0 | safetensors BF16 + PEFT LoRA | Version BF16 con evaluaciones completas |
| `benthecarman/gemma-4-12B-it-uncensored-NVFP4` | ~12B | no disponible | Apache 2.0 | NVFP4 | Variante para Blackwell |
| `benthecarman/gemma-4-12B-it-uncensored-GGUF` | ~12B | no disponible | Apache 2.0 | GGUF + mmproj | Para llama.cpp |
| `google/gemma-4-12B-it` | ~12B | no disponible | Licencia Gemma 4 | safetensors | Modelo base oficial, con alineamiento estandar |

## Limitaciones y advertencias

- El ajuste "abliterated" elimina rechazos de forma deliberada (0,0% en `audn`), lo que aumenta el riesgo de generar contenido sensible, inseguro o no alineado; no es adecuado para despliegues sin filtros adicionales.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; como cualquier modelo de 12B, puede inventar hechos.
- La cuantizacion FP8 puede degradar ligeramente la precision respecto al BF16; no se publican comparativas directas FP8 vs BF16.
- Los modulos multimodales permanecen en BF16, por lo que el ahorro de memoria es parcial.
- No se detalla la lista de idiomas soportados ni la longitud de contexto.
- La licencia Apache 2.0 se acompaña de un enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.
- Solo se ha verificado en vLLM v0.34.0; otros backends pueden requerir configuracion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-FP8
- Modelo BF16 de origen: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored
- Variante NVFP4: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
