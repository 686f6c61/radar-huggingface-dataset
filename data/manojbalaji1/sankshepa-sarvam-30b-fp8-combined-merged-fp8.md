# manojbalaji1/sankshepa-sarvam-30b-fp8-combined-merged-fp8

## Resumen

Sankshepa Sarvam 30B FP8 Combined es un checkpoint fusionado y cuantizado en FP8 de `sarvamai/sarvam-30b-fp8`, ajustado mediante LoRA para la tarea de resumen cross-lingual de sánscrito a inglés (proyecto *Sankshepa*). Lo publica el usuario `manojbalaji1` como variante standalone lista para servir, sin necesidad de cargar un adaptador LoRA por separado.

El modelo parte de la arquitectura `SarvamMoEForCausalLM` (un transformer con mezcla de expertos, código personalizado incluido en el repo) y se ha entrenado sobre el split denominado "combined", que combina datos del Rāmāyaṇa y del Śrīmadbhāgavatam. El ajuste se hizo con TRL `SFTTrainer` sobre una descompresión/recuantización al vuelo FP8→NF4 (BitsAndBytes) y posteriormente se fusionó shard a shard sobre los pesos base descompuestos, recuantizando finalmente a ModelOpt FP8 para evitar la degradación del round-trip de 4 bits.

Su relevancia es acotada pera concreta: ofrece un modelo de 30B en FP8 (34,31 GB en 8 shards de safetensors) especializado en una tarea de nicho —resumen sánscrito→inglés— con métricas públicas de evaluación frente a un baseline zero-shot, y compatible con vLLM mediante `--quantization modelopt` y KV cache en FP8. No obstante, la ausencia de licencia declarada y el estado incipiente del repositorio (0 descargas, 0 likes) obligan a tratarlo con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `SarvamMoEForCausalLM` (transformer MoE, código personalizado incluido) |
| Parametros totales | no disponible (denominación comercial "30b"; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de servicio con `--max-model-len 16384`) |
| Tipos de cuantizacion | ModelOpt FP8 (`float8_e4m3fn`, KV cache FP8, `lm_head` excluido); durante el entrenamiento se usó de BnB-4bit NF4 con descompresión al vuelo |
| Idiomas soportados | sánscrito (`sa`) e inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (8 shards, 34,31 GB) |
| Modelo base | `sarvamai/sarvam-30b-fp8` (revisión `9de453e40f2fe9793172390de926dc7820003709`) |
| Configuración LoRA fusionada | `r=16`, `lora_alpha=32`, `lora_dropout=0.0`, `bias=none` |
| Módulos objetivo LoRA | `attention.(query_key_value\|dense)`, `layers.0.mlp.(gate_proj\|up_proj\|down_proj)`, `shared_experts.(gate_proj\|up_proj\|down_proj)` |
| Librería | transformers (pipeline `text-generation`) |

## Arquitectura y entrenamiento

El checkpoint hereda la topología MoE de Sarvam 30B (`SarvamMoEForCausalLM`), con atención multi-cabeza estándar (proyección `query_key_value` y `dense`) y capas MLP con mezcla de expertos más expertos compartidos (`shared_experts`). El repo incluye código personalizado (`custom_code`), por lo que es necesario `--trust-remote-code` al cargarlo. Los pesos están cuantizados a FP8 (`float8_e4m3fn`) con la herramienta ModelOpt de NVIDIA, con la caché KV también en FP8 y la cabeza de salida (`lm_head`) fuera de la cuantización.

El entrenamiento consistió en un ajuste fino LoRA (rango 16, alpha 32) con el `SFTTrainer` de TRL sobre el split "combined" (Rāmāyaṇa + Śrīmadbhāgavatam). Se registraron 280 pasos y 3,59 épocas, y el mejor checkpoint fucionado fue `checkpoint-220`, con un `eval_loss` de 2,2637. La fusión se realizó shard a shard sobre los pesos FP8 originales descompuestos y se recuantizó a ModelOpt FP8, evitando el deterioro que introduciría un round-trip completo a 4 bits. No se indica información sobre RLHF, DPO ni datos de preentrenamiento del modelo base.

## Capacidades

- Generación de texto autoregresiva en inglés y sánscrito.
- Resumen cross-lingual directo de sánscrito a inglés (tarea principal del ajuste).
- Manejo de textos largos hasta 16.384 tokens de contexto (suficiente para pasajes extensos de textos clásicos).
- Conversación multi-turno básica (etiquetas `conversational` en el repo).
- Servido optimizado con vLLM con cuantización ModelOpt y KV cache en FP8.
- No dispone de modalidades de visión, audio ni de tool calling documentados en la información disponible.
- No se documentan capacidades de agente ni de razonamiento multi-paso.

## Casos de uso

- Resumen de pasajes del Rāmāyaṇa y del Śrīmadbhāgavatam a inglés: es el escenario para el que se entrenó, con métricas de evaluación publicadas (ROUGE, chrF++, METEOR, BERTScore) sobre los splits del Rāmāyaṇa (N=108) y del Śrīmadbhāgavatam (N=49).
- Digitalización y estudio académico de textos sánscritos: permite obtener resúmenes en inglés de capítulos o slokas para facilitar la lectura a investigadores que no dominan el sánscrito.
- Indexación semántica de corpus clásicos: generar resúmenes como paso previo a la construcción de índices búsqueda documental sobre textos en sánscrito.
- Educación y divulgación: producir resúmenes didácticos en inglés para materiales de cursos de filosofía o literatura de la India.
- Traducción-sumaria en pipelines editoriales: asistir a editores en la preparación de versiones abreviadas en inglés de textos clásicos antes de una revisión humana.
- Evaluación comparativa en NLP de idiomas clásicos: servir de baseline ajustado frente a modelos generalistas para tareas de resumen sánscrito→inglés, gracias a las métricas de evaluación publicadas.
- Prototipado con vLLM y cuantización FP8: validar infraestructura de servicio con ModelOpt FP8 y KV cache FP8 en un modelo real de 30B MoE.

## Benchmarks y rendimiento

Métricas de resumen directo sánscrito→inglés (`DS`) publicadas por el autor. ROUGE en F1 (0–1, con stemming), chrF++ (0–100, `word_order=2`), METEOR (0–1) y BERTScore con `xlm-roberta-large` (0–1). Meta: `decode` con `frequency_penalty=0.2`, `presence_penalty=0.1`, `stop_token_ids=[1, 26]` y `max_tokens=1024` para el ajustado; el baseline zero-shot usa decodificación greedy sin ajuste.

| Dataset | Configuración | N | R-1 | R-2 | R-L | chrF++ | METEOR | BS-P | BS-R | BS-F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rāmāyaṇa | Zero-shot DS | 108 | 0.2149 | 0.0341 | 0.1045 | 23.57 | 0.1945 | 0.7990 | 0.8188 | 0.8087 |
| Rāmāyaṇa | Fine-tuned DS (`combined`) | 108 | 0.3759 | 0.0675 | 0.1744 | 29.65 | 0.2332 | 0.8618 | 0.8507 | 0.8561 |
| Śrīmadbhāgavatam | Zero-shot DS | 49 | 0.2836 | 0.0578 | 0.1344 | 29.52 | 0.2198 | 0.8061 | 0.8241 | 0.8150 |
| Śrīmadbhāgavatam | Fine-tuned DS (`combined`) | 49 | 0.3311 | 0.0823 | 0.1697 | 24.64 | 0.1837 | 0.8566 | 0.8397 | 0.8480 |

Lectura rápida: en Rāmāyaṇa el ajuste mejora todas las métricas (por ejemplo, R-1 pasa de 0,2149 a 0,3759 y chrF++ de 23,57 a 29,65). En Śrīmadbhāgavatam mejora ROUGE y BERTScore pero empeora chrF++ (de 29,52 a 24,64) y METEOR (de 0,2198 a 0,1837), lo que sugiere que el ajuste combinado no generaliza del todo en esa subtarea. No hay benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El repo pesa 34,31 GB en 8 shards de safetensors en FP8, más los pesos de `lm_head` sin cuantizar y la activación; en la práctica requiere holgura adicional sobre esa cifra.
- Memoria estimada de inferencia: en torno a 35 GB en pesos, más caché KV FP8 y activaciones; con 16.384 tokens de contexto la caché puede dominar, por lo que se recomienda ≥48 GB en configuraciones realistas de servicio.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 141 GB por margen y soporte de FP8. En GPUs FP8-capable consumer (RTX 4090 24 GB, RTX 5090 32 GB) no cabe sin cuantización adicional más agresiva y no se documenta un formato GGUF de este checkpoint.
- No cabe en consumer GPU de 24 GB en su formato FP8 actual.
- Despliegue documentado: vLLM con el comando `vllm serve manojbalaji1/sankshepa-sarvam-30b-fp8-combined-merged-fp8 --tensor-parallel-size 1 --trust-remote-code --quantization modelopt --kv-cache-dtype fp8 --max-model-len 16384`. También puede usarse con `transformers` mediante `trust_remote_code`. No se documenta integración con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Observaciones |
|---|---|---|---|---|---|
| `manojbalaji1/sankshepa-sarvam-30b-fp8-combined-merged-fp8` | "30b" (sin verificar) MoE | 16.384 | no disponible | Checkpoint FP8 de un solo autor, 0 descargas | Ajuste LoRA fusionado para resumen sánscrito→inglés |
| `sarvamai/sarvam-30b-fp8` (base) | "30b" | no disponible | no disponible | Base oficial de Sarvam | Sin ajuste específico de resumen; baseline zero-shot de la tabla |
| `manojbalaji1/sankshepa-sarvam-30b-fp8-combined-lora` | idem | idem | no disponible | Adaptador LoRA | Requiere aplicarse sobre el base; útil si se quiere mantener adaptador separado |

No se dispone de información sobre otros modelos comparables del mismo autor o tamaño específicamente orientados a resumen sánscrito→inglés; en consecuencia no se ofrecen comparativas adicionales.

## Limitaciones y advertencias

- Licencia no disponible: sin información sobre permisos de uso comercial ni condiciones de redistribución. No se debería desplegar en producción sin verificar la licencia del modelo base (`sarvamai/sarvam-30b-fp8`) y su relación contractual con esta derivada.
- Riesgo de alucinación: como modelo generativo 30B, puede introducir contenido no presente en la fuente; en resumen de textos religiosos clásicos, esto es especialmente sensible y requiere revisión humana.
- Idioma y dominio restringidos: ajustado solo a sánscrito e inglés y a dos corpus concretos (Rāmāyaṇa y Śrīmadbhāgavatam). La caída de chrF++ y METEOR en Śrīmadbhāgavatam muestra una generalización limitada entre subtareas.
- Contexto declarado en la configuración de servicio (16.384 tokens) pero no documentado en la model card como límite nativo del modelo; conviene validar fallos de calidad al acercarse a ese límite.
- Repositorio sin tracción: 0 descargas, 0 likes, creado y actualizado en la misma fecha; no hay evidencia de uso comunitario ni de validación independiente.
- Cuantización FP8 con `lm_head` excluido: la carga requiere `--trust-remote-code` y soporte de `quantization=modelopt`; fallar su aplicación en versiones antiguas de vLLM/transformers puede degradar la calidad.
- Las cifras de parámetros "30b" proceden del nombre y no de un recuento verificado; no se deben inferir tamaños exactos de memoria a partir del nombre.
- Sin información sobre sesgos, datos de entrenamiento del modelo base, alineación (RLHF/DPO) ni política de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manojbalaji1/sankshepa-sarvam-30b-fp8-combined-merged-fp8
- Modelo base: https://huggingface.co/sarvamai/sarvam-30b-fp8
- Adaptador LoRA: https://huggingface.co/manojbalaji1/sankshepa-sarvam-30b-fp8-combined-lora
- Script de entrenamiento: `finetune_sarvam30b_fp8.py` (referido en la model card; no se proporciona URL)
- Otros enlaces (papers, blogs, demos, repositorios adicionales): no disponible
