# mobilint/Qwen3-0.6B-aries-rb

## Resumen

Qwen3-0.6B-aries-rb es una compilación del modelo Qwen3-0.6B de Alibaba Qwen, publicada por Mobilint para su acelerador NPU aries-rb. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: el checkpoint original de Qwen3-0.6B (revision c1899de) compilado y cuantizado para ejecutarse sobre el hardware NPU de Mobilint, junto con los ficheros que carga su runtime propietario.

El modelo base Qwen3-0.6B es un transformer decoder-only denso de aproximadamente 0,6 mil millones de parámetros (155.582.464 parámetros según los metadatos del Hub), orientado a generación de texto y conversación. Esta release conserva la licencia Apache 2.0 del upstream y no concede derechos adicionales.

La relevancia de esta ficha es doble: por un lado documenta una opción de despliegue en hardware NPU específico (Mobilint aries-rb), y por otro sirve de referencia sobre cómo se empaquetan modelos cuantizados para aceleradores no convencionales. La compilación limita la longitud de secuencia a 512 tokens y la caché a 16.384, con pesos a 8 bits en todas las proyecciones y activaciones mixtas de 8 y 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), compilado para NPU Mobilint aries-rb |
| Parametros totales | 155.582.464 (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de secuencia maxima; cache maxima 16.384; longitudes de prefill [4096, 8192, 12288] |
| Tipos de cuantizacion | Pesos a 8 bits en todas las proyecciones; activaciones a 8 o 16 bits segun proyeccion |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3-0.6B, no declarados en la model card) |
| Licencia | Apache 2.0 (upstream; esta release no concede derechos adicionales) |
| Formato de pesos | safetensors, decoder.mxq (formato propietario Mobilint), tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de Qwen3 con 0,6B de parámetros. Esta release no reentrena el modelo: parte del checkpoint Qwen/Qwen3-0.6B en la revisión c1899de289a04d12100db370d81485cdf75e47ca y aplica un pipeline de compilación y cuantización para el NPU aries-rb de Mobilint. La model card no detalla la composición del dataset de entrenamiento original ni si hubo RLHF/DPO; esos datos corresponden al modelo upstream.

La innovación técnica de esta release está en el proceso de compilación: se fija un esquema de inferencia "all", se compilan tres modos de núcleo (single, global4, global8, con default global8) seleccionables mediante core_mode en config.json, y se definen tamaños de chunk de prefill por modo (128, 256 y 512 tokens respectivamente). La cuantización aplica 8 bits a pesos de ffn.down, ffn.gate, ffn.up, head, key, output, query, router y value, con activaciones de 16 bits en las proyecciones ffn y output, y de 8 bits en head, key, query, router y value. No hay override de bits por capa. El proceso de calibración usa el dataset mobilint/Qwen3-0.6B_CalibrationDataset en la revisión aadf429.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-0.6B.
- Razonamiento y respuesta a instrucciones, con las capacidades del checkpoint upstream.
- Generación de código y matemáticas básicas, según lo que ofrezca el modelo base.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta release.
- Modo thinking con etiquetas think: no confirmado en la información disponible para esta release.
- Capacidades multimodales (visión, audio): no disponibles; el modelo base es solo texto.
- Multilingüismo: no declarado en la model card; depende del tokenizer y del modelo base.
- Ejecución en NPU aries-rb con runtime batch size 1 y modos de núcleo configurables.

## Casos de uso

- Despliegue en edge con NPU dedicada: el modelo está compilado específicamente para el acelerador Mobilint aries-rb, por lo que es adecuado para entornos donde se busca eficiencia energética y no se dispone de GPU. La ventana de 512 tokens lo limita a interacciones cortas.
- Asistentes conversacionales de baja latencia: con batch size 1 y modos de núcleo global4/global8, encaja en aplicaciones de chat en dispositivo con respuestas de pocas frases.
- Generación de texto en dispositivos embebidos: al ocupar ~717 MB en decoder.mxq y ~622 MB en safetensors, puede desplegarse en hardware con memoria limitada.
- Clasificación y extracción de información de textos cortos: tareas de NLP como etiquetado o resumen de fragmentos de hasta 512 tokens.
- Prototipado de pipelines con vLLM: la release incluye soporte para vllm-mblt, lo que permite integrar el modelo en flujos de evaluación y serving sobre NPU.
- Evaluación comparativa de cuantización: sirve como referencia para medir la retención de precisión (99,16% en MMLU frente al modelo en float) al compilar modelos para NPU.
- Educación y experimentación: útil para estudiar cómo se empaquetan modelos para aceleradores no convencionales y qué compromisos introduce la compilación.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | 1531 | Acc | 0,4624 | 0,4664 | 99,16% |

El único benchmark publicado en la información disponible es MMLU validation con protocolo 5-shot. No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero decoder.mxq ocupa ~717 MB y model.safetensors ~622 MB; el repo completo pesa 7,1 GB. La inferencia requiere el runtime de Mobilint y el NPU aries-rb.
- GPU recomendadas: no aplica; el modelo está compilado para el NPU aries-rb de Mobilint, no para GPU convencional.
- ¿Cabe en GPU consumer? No está diseñado para GPU; el despliegue previsto es sobre el acelerador aries-rb.
- Opciones de despliegue: transformers-mblt (pip install transformers-mblt) y vllm-mblt (pip install vllm-mblt), ambos con trust_remote_code=True.
- Latencia y throughput: no disponibles en la información proporcionada. Se conoce batch size 1 y tamaños de chunk de prefill por modo de núcleo (128/256/512), pero no cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Qwen3-0.6B-aries-rb | 0,6B | 512 (secuencia) | Apache 2.0 | Hugging Face | Compilado para NPU aries-rb; MMLU 0,4624 |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base upstream; MMLU float 0,4664 |
| Otros modelos ~0,5B de la familia Qwen3 | ~0,6B | no disponible | Apache 2.0 | Hugging Face | Alternativas de mismo tamaño, sin compilación NPU |

La comparación directa más relevante es con el propio modelo base: la release aries-rb pierde un 0,84% de precisión en MMLU respecto al checkpoint en float, a cambio de ejecutarse en NPU con pesos a 8 bits.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: 512 tokens de secuencia máxima, insuficiente para documentos largos o conversaciones extensas.
- Sesgos: no documentados en la model card; hereda los del modelo base Qwen3-0.6B.
- Riesgo de alucinación: presente como en cualquier LLM de 0,6B; la cuantización a 8 bits puede incrementarlo ligeramente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero esta release no concede derechos adicionales sobre el upstream.
- Dependencia de hardware propietario: requiere el NPU aries-rb y los paquetes transformers-mblt o vllm-mblt; no es ejecutable en GPU o CPU estándar sin el runtime de Mobilint.
- Formato propietario: decoder.mxq no es un formato estándar; la portabilidad a otros stacks es limitada.
- Idiomas: no declarados; el rendimiento multilingüe no está verificado en esta release.
- Batch size fijo de 1: no apta para serving de alto throughput.
- Sin datos de latencia ni throughput publicados: difícil estimar coste operativo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Qwen3-0.6B-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-0.6B_CalibrationDataset/tree/aadf429a5f2ea094d7899e2e2bf75558028dbd63
- Repositorio de Mobilint en Hugging Face: https://huggingface.co/mobilint
