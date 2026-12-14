# hletrd/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una versión cuantizada del modelo multimodal Qwen3.5-4B de Qwen Team, preparada por hletrd (Xylolabs) para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base resuelve tareas de generación de texto e imagen-texto a texto, y esta variante aplica cuantización en bloque de coma flotante (block floating point, BFP) con formato bfloat4_b sobre las capas de atención, DeltaNet y MLP, manteniendo el resto en bf16/float32.

La relevancia de esta ficha es que el modelo no se distribuye en safetensors estándar de Transformers, sino como teselas Tensix empaquetadas (tensix_pack.json, quant4.json) que requieren el runtime tensix-runner o el desempaquetado previo con tensix-bfp-gptq. El repositorio ocupa 9,3 GB y contiene los formatos BFP4 (5,474 GB empaquetado) y BFP8 (7,258 GB empaquetado).

La licencia es Apache 2.0, heredada del modelo base. El pipeline declarado es image-text-to-text, aunque la torre de visión todavía no se ejecuta en el dispositivo Tenstorrent según la model card. El contexto, el número de parámetros y los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-4B (incluye capas DeltaNet y torre de visión), cuantizada en formato block floating point para Tensix |
| Parametros totales | no disponible (el nombre comercial indica 4B; el recuento no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) sobre atención, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes empaquetados (tensix_pack.json, quant4.json); desempaquetables a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal de Qwen Team (publicado en febrero de 2026 según la cita de la model card) que combina capas de atención con capas DeltaNet y una torre de visión para entrada imagen-texto. Esta variante no reentrena el modelo: aplica cuantización post-entrenamiento en formato block floating point mediante la herramienta tensix-bfp-gptq de Xylolabs, agrupando los pesos en teselas Tensix con un exponente compartido por bloque.

La cuantización BFP4 cubre atención, DeltaNet y MLP, dejando el resto en bf16/float32, y alcanza una KL media de 0,04447 frente a BF16 sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con prompts planos y en plantilla de chat. La variante BFP8 obtiene una KL media de 0,00084. El límite de referencia declarado es 1,5 veces la KL de Q4_K_M. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B.
- Entrada imagen-texto a texto a nivel de pipeline declarado, aunque la torre de visión no se ejecuta todavía en el dispositivo Tenstorrent.
- Ejecución nativa en NPU Tensix (Wormhole y Blackhole) mediante tensix-runner.
- Desempaquetado a bf16 para su uso con Transformers en GPU convencional.
- Decodificación trazada (traced decode) en el runtime Tensix; la model card indica que el decode es plano, sin MTP.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la evaluación KL cubre inglés y coreano.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo en placas Wormhole o Blackhole usando tensix-runner para aprovechar la cuantización BFP4 y reducir el espacio de pesos a 5,474 GB empaquetados, con un consumo de 51,6 W en decode según la medición en Blackhole.
- Evaluación de cuantización: comparar la degradación de BFP4 (KL 0,04447) frente a BFP8 (KL 0,00084) sobre texto en inglés y coreano para decidir qué formato usar en producción según la tolerancia a pérdida de calidad.
- Prototipado de modelos multimodales en NPU: usar la variante BFP8, con prefill de 4.393 tok/s y decode de 30,6 tok/s en Blackhole, para experimentar con cargas de texto antes de que la torre de visión esté disponible en el dispositivo.
- Desempaquetado a bf16 para pipelines de Transformers: convertir el checkpoint empaquetado con tensix_bfp.packed y ejecutarlo en GPU convencional cuando se necesite compatibilidad con el ecosistema Hugging Face.
- Benchmarking de hardware: emplear el modelo como referencia para medir latencia de primer token (116,5 ms con prompt de 512 tokens) y throughput en placas Tenstorrent.
- Investigación en formatos de cuantización: analizar el comportamiento de block floating point bfloat4_b frente a bfloat8_b en capas de atención y DeltaNet con métricas KL documentadas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decode trazado, relojes de fábrica, media de 3 ejecuciones con tensix-runner 70287df sobre TT-NN 0.83.0:

| Metrica | Xylolabs BFP8 (bfp8-packed) |
|---|---:|
| Prefill pp512 (tok/s) | 4.393 |
| Primer token, prompt de 512 tokens (ms) | 116,5 |
| Decode tg128 (tok/s) | 30,6 |
| Decode a profundidad 4096 (tok/s) | 29,0 |
| Potencia en decode (W) | 51,6 |

Calidad de cuantización (KL media frente a BF16, 16.312 posiciones):

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 (bfp4-packed) | 5,474 | 0,04447 |
| BFP8 (bfp8-packed) | 7,258 | 0,00084 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Tensix: Wormhole o Blackhole, requisito nativo para los formatos empaquetados.
- Espacio en disco: 5,474 GB para BFP4 y 7,258 GB para BFP8 empaquetados; el repositorio completo ocupa 9,3 GB.
- VRAM estimada para inferencia en GPU: no disponible; depende del desempaquetado a bf16 y del tamaño real de parámetros, que no está verificado.
- GPU recomendadas: no disponible para esta variante; el modelo base Qwen3.5-4B podría ejecutarse en GPU consumer tras desempaquetar, pero no se confirma en la información proporcionada.
- Despliegue: tensix-runner (versión e4361257 o posterior) para NPU Tensix; tensix-bfp-gptq para desempaquetar a bf16 y usar con Transformers.
- Latencia y throughput: medidos únicamente en Blackhole (ver tabla de benchmarks); no hay datos para Wormhole ni para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tensix-BFP4 (este) | no disponible (nombre 4B) | no disponible | Apache 2.0 | Hugging Face, formato Tensix | Cuantizado BFP4/BFP8 para Tensix |
| Qwen/Qwen3.5-4B (base) | no disponible (nombre 4B) | no disponible | Apache 2.0 | Hugging Face | Modelo original sin cuantizar |
| Otras variantes cuantizadas de Qwen3.5-4B | no disponible | no disponible | Apache 2.0 (presumible) | no disponible | No se dispone de datos comparativos |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (cuantizaciones para NPU Tensix) para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en el dispositivo Tenstorrent, por lo que las entradas de imagen no están soportadas en NPU pese al pipeline image-text-to-text declarado.
- Los pesos empaquetados no son safetensors estándar de Transformers; requieren tensix-runner e4361257 o posterior, o desempaquetado previo con tensix-bfp-gptq.
- La cuantización BFP4 introduce una degradación medible (KL media 0,04447 frente a BF16), superior a la de BFP8 (0,00084); evaluar el impacto en tareas sensibles antes de producción.
- La evaluación de calidad KL se limita a inglés y coreano; el comportamiento en castellano no está documentado.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos ni del nombre comercial.
- No hay datos publicados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) para esta variante.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de cambios (NOTICE) y la atribución al modelo base.
- El modelo base puede presentar sesgos y alucinaciones; la cuantización no los corrige y puede amplificarlos en el formato BFP4.
- Las mediciones de rendimiento corresponden a un único chip Blackhole con relojes de fábrica y no son extrapolables a otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Tensix-BFP4
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (BENCHMARKS.md): https://huggingface.co/hletrd/Qwen3.5-4B-Tensix-BFP4/blob/main/BENCHMARKS.md
