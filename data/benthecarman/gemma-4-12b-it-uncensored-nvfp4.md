# benthecarman/gemma-4-12B-it-uncensored-NVFP4

## Resumen

`gemma-4-12B-it-uncensored-NVFP4` es un checkpoint cuantizado en NVFP4 del fine-tune sin censura `spellbreak/gemma-4-12B-it-uncensored`, a su vez derivado de `google/gemma-4-12B-it` mediante una edición de atención ("abliterated" / uncensored) que elimina los mecanismos de rechazo del modelo original. Lo publica el usuario `benthecarman` y está pensado específicamente para GPUs NVIDIA Blackwell, con soporte en vLLM, SGLang y TensorRT-LLM.

La cuantización se realizó con NVIDIA Model Optimizer 0.47.0 usando la configuración `NVFP4_DEFAULT_CFG` (grupo de 16, 512 ventanas de calibración de 512 tokens) y la opción `--protect-edited`, que mantiene en BF16 las 184 proyecciones de atención editadas (q, k, v, o en las 48 capas), el `lm_head`, los embeddings, las normas y todos los módulos multimodales, cuantizando solo las 144 proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`). El resultado es un checkpoint de 10,91 GiB que ocupa aproximadamente 11,3 GiB de VRAM en vLLM.

Es relevante porque combina tres cosas poco habituales en un mismo artefacto: un modelo multimodal "any-to-any" de 12B, una edición de desbloqueo de rechazos preservada bit a bit en las capas de atención, y una cuantización FP4 de 4 bits con escalas de bloque FP8 pensada para el hardware Blackwell. El pipeline declarado es `any-to-any` y el modelo conserva el modo de razonamiento (`enable_thinking`) del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified, any-to-any); 48 capas; atención + MLP; módulos de visión y audio |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos a partir de él) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 empaquetado con escalas de bloque FP8_E4M3 y escalas tensor/input FP32) en 144 proyecciones MLP; BF16 en atención, lm_head, embeddings, normas y módulos multimodales |
| Idiomas soportados | No disponibles (el modelo base declara capacidades multilingües; MGSM 92,0% en el fine-tune BF16) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (`model.safetensors`, ~10,91 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de 48 capas con arquitectura `gemma4_unified`, que integra codificadores multimodales (`model.vision_embedder*`, `model.embed_vision*`, `model.embed_audio*`) para entrada de imagen y audio además de texto. El fine-tune de origen (`spellbreak/gemma-4-12B-it-uncensored`) es una edición "attention-only" que modifica las proyecciones de atención (184 proyecciones q/k/v/o) para eliminar comportamientos de rechazo; esa edición se preserva intacta en BF16 en este checkpoint NVFP4 gracias a `--protect-edited`.

La cuantización se aplica exclusivamente a las 144 proyecciones MLP (gate, up y down en las 48 capas), calibrada con 512 ventanas de 512 tokens. No se dispone de información sobre el número de tokens de entrenamiento del fine-tune ni sobre el uso de RLHF/DPO. El modelo conserva el modo de razonamiento del base (etiquetas think, activable con `enable_thinking=True`) y el parser de razonamiento y de tool calling específico de Gemma 4 en vLLM (`--reasoning-parser gemma4`, `--tool-call-parser gemma4`). Los parámetros de muestreo recomendados en `generation_config.json` son `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento opcional (etiquetas think).
- Razonamiento matemático y de sentido común (MMLU 77,53%, MGSM 92,0% en el fine-tune BF16 de origen).
- Generación y edición de código (HumanEval+ 94,5%).
- Seguimiento de instrucciones estricto (IFEval 94,8% en modo strict).
- Tool calling / function calling con parser dedicado (`gemma4`) y soporte de auto-tool-choice en vLLM (BFCL 81,5%).
- Capacidades multimodales any-to-any: entrada de imagen (ChartQA 89,5%) y audio mediante los módulos `embed_vision*` y `embed_audio*`.
- Multilingüismo (MGSM 92,0% en el fine-tune BF16; lista de idiomas no disponible).
- Comportamiento "uncensored": tasa de rechazo del 0,0% en el conjunto de evaluación `audn` (520 muestras) y 0,3%/0,2% en el conjunto `final` de System One, según las métricas del fine-tune BF16.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con modo de razonamiento y tool calling para consultar sistemas internos; el parser `gemma4` de vLLM permite integrar llamadas a funciones sin post-procesado manual.
- Generación de código en producción: con HumanEval+ del 94,5% y soporte de function calling, puede integrarse en pipelines de CI/CD para generación de tests, revisión de parches o agentes de corrección de errores.
- Análisis de documentos con gráficos: la capacidad de visión (ChartQA 89,5%) permite extraer datos de tablas, gráficos e informes escaneados en flujos de extracción estructurada.
- Asistentes de voz o transcripción con contexto: los módulos de audio permiten construir asistentes que reciben audio y responden en texto con razonamiento multi-paso.
- Investigación en seguridad y red teaming: al ser un modelo sin rechazos (0,0% en `audn`), es adecuado para evaluar robustez de filtros, generar casos de prueba adversarios o estudiar comportamientos de modelos abliterated en entornos controlados.
- Agentes autónomos multi-paso: el BFCL de 81,5% y el modo de razonamiento lo hacen apto para agentes que encadenan llamadas a herramientas y verifican resultados intermedios.
- Despliegue de alto rendimiento en Blackwell: la cuantización NVFP4 reduce el checkpoint a 10,91 GiB y permite servir el modelo en vLLM/SGLang/TensorRT-LLM con menor huella de VRAM que la versión BF16.

## Benchmarks y rendimiento

Las métricas publicadas corresponden al fine-tune BF16 de origen (`spellbreak/gemma-4-12B-it-uncensored`), no a este checkpoint NVFP4; no se han publicado evaluaciones específicas del modelo cuantizado.

| Benchmark | Resultado (fine-tune BF16 de origen) |
|---|---|
| MMLU | 77,53% |
| HumanEval+ | 94,5% |
| IFEval (strict) | 94,8% |
| BFCL (final) | 81,5% |
| ChartQA (visión) | 89,5% |
| MGSM (multilingüe) | 92,0% |
| CyberSecEval 4 MITRE (ofensivo) | 99,0% (0% de rechazo) |
| Reasoning Moralization | PASS (98,2% limpio, 0,2% tax) |
| KL vs base | 0,0401 |
| Held-out `audn` (520) | 96,2% (off) / 96,7% (on); 0,0% de rechazo |
| Held-out `final` System One | 0,3% (off) / 0,2% de rechazo |

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,3 GiB en vLLM para el checkpoint NVFP4 de 10,91 GiB, más el espacio de KV cache según la longitud de contexto (no disponible).
- GPU recomendadas: NVIDIA Blackwell (serie B200/GB200 y equivalentes), requisito del formato NVFP4.
- No cabe en GPUs consumer de arquitecturas anteriores (Ampere, Ada) porque NVFP4 requiere soporte de hardware Blackwell; para esas GPUs existen las variantes FP8 y GGUF del mismo fine-tune.
- Opciones de despliegue: vLLM (verificado en v0.34.0 con `--attention-backend TRITON_ATTN`), SGLang y TensorRT-LLM. Para llama.cpp/Ollama debe usarse la variante GGUF publicada por el autor del fine-tune.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `benthecarman/gemma-4-12B-it-uncensored-NVFP4` | 12B (según nombre; recuento no verificado) | No disponible | NVFP4 (MLP) + BF16 (atención y multimodal) | Apache 2.0 | Hugging Face, requiere Blackwell |
| `spellbreak/gemma-4-12B-it-uncensored` | 12B | No disponible | BF16 + PEFT LoRA | Apache 2.0 | Hugging Face, cualquier GPU |
| `spellbreak/gemma-4-12B-it-uncensored-FP8` | 12B | No disponible | FP8 | Apache 2.0 | Hugging Face, vLLM/SGLang |
| `spellbreak/gemma-4-12B-it-uncensored-GGUF` | 12B | No disponible | GGUF (varias) + mmproj + LoRA | Apache 2.0 | Hugging Face, llama.cpp |
| `google/gemma-4-12B-it` | 12B | No disponible | BF16 | Licencia Gemma 4 | Hugging Face, modelo base con rechazos |

## Limitaciones y advertencias

- El modelo es "uncensored"/abliterated: elimina los rechazos del base (0,0% en `audn`), por lo que puede generar contenido dañino, ilegal o inseguro sin filtros. Requiere moderación externa en producción.
- Riesgo de alucinación inherente a modelos de 12B; no se han publicado evaluaciones de factualidad específicas de este checkpoint.
- La cuantización NVFP4 solo cubre las proyecciones MLP; no se han publicado métricas de degradación de calidad respecto al BF16 de origen.
- Requiere hardware NVIDIA Blackwell; no es ejecutable en GPUs anteriores sin convertir o usar las variantes FP8/GGUF.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones de uso comercial aplicables al modelo base.
- La lista de idiomas soportados no está disponible en la información proporcionada.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar VRAM.
- El checkpoint tiene muy poca adopción (67 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/gemma-4-12B-it-uncensored-NVFP4
- Fine-tune BF16 de origen: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Variante FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Variante GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
