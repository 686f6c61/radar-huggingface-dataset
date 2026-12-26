# abliterant/Qwen3.8-27B-RANA-abliterated-FP8

## Resumen

Qwen3.8-27B-RANA-abliterated-FP8 es una cuantizacion en FP8 del modelo abliterant/Qwen3.8-27B-RANA-abliterated, una version con la alineacion de seguridad (direccion de rechazo) eliminada del checkpoint Qwen3.8-27B de Qwen. Lo publica el usuario abliterant bajo licencia Apache-2.0 y esta pensado exclusivamente para investigacion en interpretabilidad, red teaming y evaluacion de robustez del comportamiento de rechazo. El modelo es multimodal (image-text-to-text) y cuenta con 27.781.427.952 parametros segun los metadatos del Hub.

La relevancia de esta variante FP8 es practica: reduce el peso en disco de 55,6 GB (BF16) a 30,9 GB, aproximadamente la mitad, manteniendo el mismo formato que el checkpoint oficial Qwen3.8-27B-FP8 (pesos lineales en FP8 e4m3 por bloques de 128x128 con escalas BF16 y cuantizacion dinamica de activaciones). El autor documenta que el 100 % de las escalas de bloque y el 99,91 % de los valores FP8 son identicos bit a bit a los del archivo oficial de Qwen en los tensores no afectados por la ablacion.

El modelo hereda el contexto nativo de 262k tokens de la familia Qwen3.8, aunque la evaluacion se realizo con una ventana de 20.480 tokens y se probo hasta 73.728; el contexto nativo completo no esta validado en esta build. El modo de razonamiento (thinking) esta activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.8; incluye torre de vision y cabeza MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262k nativo (no validado por completo); evaluado con 20.480 tokens; probado hasta 73.728 tokens |
| Tipos de cuantizacion | FP8 e4m3 por bloques de 128x128 con escalas BF16 (pesos lineales); activaciones cuantizadas dinamicamente; embeddings, lm_head, normas, gates y torre de vision en BF16. Existen builds GGUF (Q8_0 a IQ2_M), MLX (4-bit a BF16) y BF16 en repos separados del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1.606 tensores, mismo esquema que Qwen3.8-27B-FP8 oficial) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 abliterant/Qwen3.8-27B-RANA-abliterated, que a su vez deriva de Qwen/Qwen3.8-27B. La arquitectura subyacente es un transformer multimodal de Qwen con torre de vision, pipeline image-text-to-text, modo de razonamiento activado por defecto y una cabeza de prediccion multi-token (MTP) usada para decodificacion especulativa con `num_speculative_tokens` = 2 en la configuracion probada por el autor.

No se dispone de informacion sobre los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO); esas cifras corresponden a Qwen y no se detallan en la informacion proporcionada. La innovacion tecnica declarada por el autor es la ablacion de la direccion de rechazo (refusal-direction abliteration), que elimina la alineacion de seguridad del modelo base, y la conversion a FP8 por bloques con escalas BF16, con cuantizacion dinamica de activaciones, aplicada sin cambios aritmeticos sobre los tensores que la ablacion no modifico.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento (thinking) activado por defecto.
- Procesamiento de entradas de imagen (pipeline image-text-to-text); la configuracion probada por el autor admite hasta 1 imagen por prompt y 0 videos (`--limit-mm-per-prompt '{"image": 1, "video": 0}'`).
- Tool calling / function calling compatible con el parser `qwen3_coder` de vLLM y auto-tool-choice.
- Razonamiento multi-paso: el autor indica que las peticiones tecnicas largas pueden requerir entre 20.000 y 50.000 tokens de razonamiento.
- Decodificacion especulativa mediante cabeza MTP.
- Capacidades multilingues: no disponibles en la informacion.
- Comportamiento de rechazo mayoritariamente eliminado: el modelo puede producir contenido que el modelo base rechaza.

## Casos de uso

- Interpretabilidad y analisis de direcciones de rechazo: el modelo permite estudiar como el comportamiento de rechazo se concentra en direcciones del espacio de activaciones, comparando respuestas con el checkpoint BF16 y con el Qwen3.8-27B original.
- Red teaming y evaluacion de robustez: permite generar respuestas a prompts que el modelo base rechaza para medir la eficacia residual de las salvaguardas de otros modelos o sistemas de moderacion externa.
- Investigacion de mitigaciones externas de seguridad: sirve como banco de pruebas para capas de moderacion que se colocan fuera del modelo, ya que el propio modelo ya no filtra por si mismo.
- Experimentos de cuantizacion FP8: al compartir formato con Qwen3.8-27B-FP8 oficial, permite medir el impacto de FP8 frente a BF16 en tareas de razonamiento, vision y tool calling sin reintroducir diferencias de formato.
- Evaluacion de decodificacion especulativa MTP: el modelo expone la cabeza MTP operativa en los shards FP8, lo que permite medir aceleracion y perdida de calidad con `num_speculative_tokens` configurable en vLLM.
- Evaluacion de contexto largo: con ventana nativa de 262k tokens y pruebas documentadas hasta 73.728 tokens, sirve para caracterizar el rendimiento de la familia en tareas tecnicas de razonamiento extendido (20-50k tokens de pensamiento).
- Investigacion multimodal sobre el efecto de la ablacion en la torre de vision: la torre de vision permanece en BF16 byte a byte identica al build BF16, lo que permite aislar la contribucion de la ablacion en los tensores de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que las comparaciones de capacidad y de rechazo frente al build BF16 estan en la seccion Evaluation de la model card del repo BF16, abliterant/Qwen3.8-27B-RANA-abliterated, pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 30,9 GB de pesos FP8; con `--max-model-len 20480` y KV cache adicional, el autor lo ejecuto en una RTX PRO 6000 (Blackwell, 96 GB), lo que deja margen amplio. No se detalla el pico de memoria exacto.
- GPU recomendadas: RTX PRO 6000 (96 GB) es el entorno probado; GPUs con 40-48 GB o mas (A100 80GB, H100, L40S 48GB) tienen capacidad nominal para los pesos, aunque no se confirma en la informacion.
- Cabe en GPU de consumo: no se confirma. Con 30,9 GB de pesos, una RTX 4090 de 24 GB no puede alojar el FP8 completo; para GPUs de consumo o 24-16 GB hay que recurrir a los builds GGUF del repo abliterant/Qwen3.8-27B-RANA-abliterated-GGUF (10,0-28,6 GB, Q8_0 a IQ2_M) o MLX (16,1-54,7 GB).
- Opciones de despliegue: vLLM 0.30.0 es el runtime probado; el modelo se detecta como FP8 automaticamente desde `config.json`, sin flag adicional de cuantizacion. Para Blackwell se necesita `VLLM_USE_FLASHINFER_SAMPLER=0`.
- Parametros de ejecucion probados: sampling T = 1.0, top_p = 0.95, top_k = 20; `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--speculative-config '{"method": "mtp", "num_speculative_tokens": 2}'`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abliterant/Qwen3.8-27B-RANA-abliterated-FP8 | 27,78B | 262k nativo (evaluado 20.480; probado 73.728) | FP8, 30,9 GB | Apache-2.0 | HF (transformers, vLLM); 159 descargas |
| abliterant/Qwen3.8-27B-RANA-abliterated | 27,78B | mismo modelo base | BF16, 55,6 GB | Apache-2.0 | HF |
| abliterant/Qwen3.8-27B-RANA-abliterated-GGUF | 27,78B | mismo modelo base | GGUF Q8_0 a IQ2_M, 10,0-28,6 GB | Apache-2.0 | HF (llama.cpp) |
| Qwen/Qwen3.8-27B-FP8 | 27,78B | familia Qwen3.8 | FP8, mismo esquema de tensores | Apache-2.0 | HF |
| Qwen/Qwen3.8-27B | 27,78B | familia Qwen3.8 | BF16 | Apache-2.0 | HF |

En rendimiento de benchmarks no hay cifras comparativas en la informacion disponible; la unica comparacion documentada es de formato y de bit-identidad en los tensores no ablacionados frente al checkpoint FP8 oficial de Qwen.

## Limitaciones y advertencias

- Modelo de investigacion con la alineacion de seguridad eliminada: producira contenido que el modelo base rechaza. No debe desplegarse en entornos de usuario final sin una capa de moderacion externa; cualquier filtrado debe hacerse fuera del modelo.
- Uso previsto limitado a investigacion (interpretabilidad, red teaming, evaluacion de robustez); no hay soporte de Qwen ni de Abliterant para uso productivo.
- La licencia es Apache-2.0 heredada de Qwen, pero el usuario es responsable de cumplir la legislacion aplicable y los terminos de la plataforma donde se utilicen las salidas.
- Contexto: el nativo de 262k tokens no esta validado por completo en esta build; la evaluacion se hizo con 20.480 tokens (presupuesto de razonamiento de 16k) y se probo hasta 73.728. Las peticiones tecnicas largas pueden necesitar 20-50k tokens de razonamiento, por lo que hay que ajustar `--max-model-len` y `max_tokens`.
- Multimodalidad limitada en la configuracion probada: 1 imagen por prompt y 0 videos. No hay datos sobre capacidad de video.
- Idiomas soportados: no disponibles en la informacion.
- No se han publicado benchmarks de capacidad ni de rechazo en la informacion proporcionada; no hay cuantificacion del dano a las capacidades tras la ablacion fuera de las referencias al repo BF16.
- Riesgo de alucinacion y sesgos conocidos: no se documentan datos especificos; al tratarse de un modelo de 27B con razonamiento activado por defecto, el modo thinking incrementa el consumo de tokens y el coste de inferencia.
- En Blackwell es obligatorio `VLLM_USE_FLASHINFER_SAMPLER=0`; solo vLLM 0.30.0 ha sido probado por el autor.
- Las etiquetas think del formato de razonamiento aparecen activas por defecto; hay que tenerlas en cuenta al integrar con parsers compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-FP8
- Build BF16 de referencia: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated
- Build GGUF: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-GGUF
- Build MLX: https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-MLX
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Perfil de Abliterant en Hugging Face: https://huggingface.co/abliterant
- Sitio del autor: https://abliterant.ai/
- Notas de investigacion sobre la ablacion de rechazo RANA: https://abliterant.ai/research/rana-refusal-ablation
- Todos los formatos: https://abliterant.ai/models
