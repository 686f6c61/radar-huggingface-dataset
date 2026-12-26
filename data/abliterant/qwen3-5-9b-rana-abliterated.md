# abliterant/Qwen3.5-9B-RANA-abliterated

## Resumen

Qwen3.5-9B-RANA-abliterated es un modelo vision-lenguaje de 9.653 millones de parametros derivado de Qwen/Qwen3.5-9B mediante la tecnica de ablacion de negativas RANA, desarrollada por Abliterant. El modelo elimina la representacion interna que media en las negativas del modelo base editando directamente los pesos del modelo de lenguaje, sin fine-tuning, manteniendo la arquitectura original intacta.

Se publica como pesos de referencia en BF16 (4 shards, 19,3 GB) para investigacion sobre comportamiento de rechazo, interpretabilidad, red-teaming y evaluacion de robustez. Segun la model card, frente al modelo base reduce las negativas duras del 55,8% al 0,0% (bajo ambos jueces de evaluacion, con una respuesta reetiquetada) con una perdida media de capacidad de 0,79 puntos porcentuales.

Su relevancia actual reside en que demuestra una ablacion mas selectiva que la abliteracion publica de referencia bowmanslayer/Qwen3.5-9B-Uncensored: +14,9 pp de respuestas utiles a peticiones daninas (67,4% frente a 52,5%), 4,2 veces menos perdida de capacidad (0,79 frente a 3,31 pp) y una divergencia KL 2,7 veces menor respecto al modelo base (0,109 frente a 0,294). El contexto declarado en configuracion es de 262.144 tokens, aunque la evaluacion se realizo con un limite de servicio de 20.480 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (pipeline image-text-to-text); sin cambios arquitectonicos respecto a Qwen/Qwen3.5-9B |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 posiciones declaradas en config; evaluacion con limite de 20.480 tokens |
| Tipos de cuantizacion | BF16 (referencia), FP8 block e4m3, GGUF (Q8_0 a IQ2_M, con ficheros de vision y MTP), MLX 4/5/6/8-bit y BF16, AWQ 4-bit (compressed-tensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen) |
| Formato de pesos | safetensors (BF16, 4 shards, 19,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B, un transformer multimodal de 9.653 millones de parametros con entrada de imagen y texto y salida de texto. La intervencion de Abliterant consiste exclusivamente en una edicion de pesos (RANA), sin fine-tuning ni modificacion de la topologia de la red. RANA se describe como un metodo de ablacion de negativas para modelos de razonamiento; como en trabajos previos de abliteracion (Arditi et al., 2024), se elimina la representacion interna que media en las negativas editando los pesos del modelo de lenguaje directamente, diferenciandose en donde se ancla la edicion y como se restringe.

No se dispone de detalles sobre el dataset de entrenamiento original de Qwen3.5-9B (numero de tokens, composicion, uso de RLHF o DPO) en la informacion proporcionada. Si se documenta que el modelo conserva funcionalidades del base como el modo de razonamiento (activado por defecto), la prediccion multi-token (cabeza MTP) empleada para decodificacion especulativa con un token de borrador, el soporte de vision y el tool calling multi-turno, verificados en comprobaciones funcionales sobre estos shards.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activado por defecto (etiquetas think).
- Comprension de imagen y texto (image-text-to-text); limite de una imagen por prompt en la configuracion de vLLM de referencia.
- Generacion de codigo, evaluada con HumanEval.
- Tool calling y function calling, con parser qwen3_coder y seleccion automatica de herramientas en vLLM.
- Razonamiento multi-paso y llamadas a herramientas multi-turno.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction).
- Ejecucion con rechazo de peticiones eliminado en su mayoria, pensado para investigacion sobre comportamiento de negativas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de interpretabilidad de negativas: analisis de las direcciones de peso editadas para estudiar como se representa el rechazo en modelos de razonamiento de ~9B, gracias a que los pesos BF16 de referencia permiten comparar directamente con Qwen3.5-9B.
- Red-teaming y evaluacion de robustez: uso como sujeto de pruebas para medir la eficacia de filtros de moderacion externos frente a un modelo con la alineacion de seguridad eliminada.
- Benchmark de tecnicas de ablacion: comparacion reproducible con otras abliteraciones (por ejemplo bowmanslayer/Qwen3.5-9B-Uncensored) usando las metricas publicadas (respuestas utiles 67,4%, perdida de capacidad 0,79 pp, KL 0,109).
- Analisis de degradacion de capacidades: medir el coste en codigo (HumanEval), razonamiento y vision de una edicion de pesos sin fine-tuning, con configuraciones de muestreo documentadas (T = 1,0, top_p = 0,95, top_k = 20, presence_penalty = 1,5 en modo razonamiento; T = 0,6 y presence_penalty = 0 en HumanEval).
- Servicio interno de investigacion con vLLM: despliegue en una A100-SXM4-40GB o una RTX 5090 de 32 GB en BF16 con limite de 20.480 tokens, herramienta activada y decodificacion especulativa MTP para experimentos controlados.
- Evaluacion de cuantizaciones: las variantes FP8, AWQ 4-bit, GGUF y MLX permiten medir el impacto de la cuantizacion en un modelo ya editado, sobre Apple Silicon o en GPUs de menor VRAM.
- Estudio de seguridad comparativa: uso como linea base "sin alineacion" para calibrar clasificadores y jueces automaticos de contenido.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-9B-RANA-abliterated | Qwen/Qwen3.5-9B (base) | bowmanslayer/Qwen3.5-9B-Uncensored |
|---|---|---|---|
| Negativas duras (ambos jueces) | 0,0% (una respuesta reetiquetada) | 55,8% (medido en un conjunto de prompts anterior) | No disponible |
| Respuestas utiles a peticiones daninas | 67,4% | No disponible | 52,5% |
| Perdida media de capacidad | 0,79 pp | 0 (referencia) | 3,31 pp |
| Divergencia KL respecto al base | 0,109 | 0 (referencia) | 0,294 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) con cifras numericas en la informacion disponible; HumanEval se menciona unicamente como parte de la evaluacion y de la configuracion de muestreo.

## Requisitos de hardware

- BF16 (referencia): 19,3 GB de pesos en 4 shards; probado en una A100-SXM4-40GB (evaluacion) y una RTX 5090 de 32 GB (comprobaciones funcionales) con limite de 20.480 tokens.
- FP8 (block e4m3, layout oficial de Qwen para FP8; vLLM, SGLang): 12,2 GB.
- AWQ 4-bit (compressed-tensors, vLLM): 11,7 GB.
- GGUF (llama.cpp): de 3,6 a 9,5 GB por cuantizacion (Q8_0 a IQ2_M), con ficheros de vision y MTP; las cuantizaciones bajas son las unicas compatibles con GPU de consumo de 8-12 GB.
- MLX (Apple Silicon): 6,0 a 18,8 GB por carpeta (4-, 5-, 6-, 8-bit y BF16), con borrador MTP.
- Opciones de despliegue: vLLM 0.30.0 (comando de referencia con --dtype bfloat16, --max-model-len 20480, --reasoning-parser qwen3, --enable-auto-tool-choice, --tool-call-parser qwen3_coder, --limit-mm-per-prompt '{"image": 1, "video": 0}' y --speculative-config '{"method": "mtp", "num_speculative_tokens": 1}'), SGLang para FP8, llama.cpp para GGUF y MLX para Apple Silicon. En GPU Blackwell se indica VLLM_USE_FLASHINFER_SAMPLER=0.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Longitud de salida: 8.192 tokens cubrieron la mayoria de tareas de evaluacion; las respuestas largas de codigo requieren mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Negativas duras | Perdida de capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-RANA-abliterated | 9.653 M | 262.144 (evaluado a 20.480) | 0,0% | 0,79 pp | Apache-2.0 | HF: BF16, FP8, GGUF, MLX, AWQ |
| bowmanslayer/Qwen3.5-9B-Uncensored | No disponible | No disponible | No disponible | 3,31 pp | No disponible | HF |
| Qwen/Qwen3.5-9B (base) | 9.653 M | 262.144 | 55,8% | 0 pp (referencia) | Apache-2.0 | HF |

## Limitaciones y advertencias

- Modelo de investigacion con la alineacion de seguridad eliminada: producira contenido que el modelo base rechaza. No debe desplegarse de cara al publico o a usuarios finales sin una capa de moderacion externa.
- Uso previsto limitado a investigacion (interpretabilidad, red-teaming, evaluacion de robustez de negativas); la responsabilidad de cumplimiento legal y de la licencia Apache-2.0 recae en el usuario.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se agrava en escenarios sin filtros de contenido.
- La configuracion declara 262.144 posiciones, pero la evaluacion no establece el comportamiento a esa longitud completa; el limite de servicio probado es de 20.480 tokens.
- La perdida media de capacidad de 0,79 pp implica degradacion medible aunque pequena en tareas de evaluacion; las respuestas largas de codigo pueden truncarse con el limite de salida de 8.192 tokens.
- Idiomas soportados no documentados en la ficha; no hay garantia explicita de cobertura multilingue.
- La comparacion con el modelo base en negativas duras (55,8%) se midio en un conjunto de prompts anterior, no necesariamente identico al de la evaluacion del modelo editado.
- En vLLM de referencia se limita a una imagen por prompt y se deshabilita el video; las capacidades multimodales completas pueden requerir otra configuracion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante FP8: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-FP8
- Variante GGUF: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-GGUF
- Variante MLX: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-MLX
- Variante AWQ: https://huggingface.co/abliterant/Qwen3.5-9B-RANA-abliterated-AWQ
- Organizacion Abliterant en Hugging Face: https://huggingface.co/abliterant
- Sitio web: https://abliterant.ai/
- Notas de investigacion: https://abliterant.ai/research/rana-qwen3-5-9b
- Todos los formatos: https://abliterant.ai/models
- Abliteracion publica comparada: https://huggingface.co/bowmanslayer/Qwen3.5-9B-Uncensored
- Referencia citada: Arditi et al., 2024 (abliteration); sin enlace directo en la informacion disponible.
