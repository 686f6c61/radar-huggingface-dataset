# naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning

## Resumen

Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning es un checkpoint fusionado (merged) publicado por el usuario naksyu a partir del modelo base google/gemma-4-E4B-it. Sobre ese modelo se aplica una tecnica propietaria que el autor denomina LUNA-R4, basada en "depth-scaling" y "block-recurrence": el modelo resultante expande la profundidad efectiva a 66 capas ocultas (configuracion `unrolled_66l`) con 42 capas que comparten claves y valores (KV shared) a partir de la capa 24. El resultado es un modelo de 11.789.442.336 parametros totales, es decir, casi tres veces el tamano del base declarado.

El checkpoint se distribuye como pesos completos ya fusionados (no como adaptador LoRA), con las matrices LoRA integradas en FP32 convertidas a BF16 (180 matrices, `max_delta_l2_norm=6.377285`) y 14 tensores del mecanismo InklingMessageGate embebidos. El autor reporta una verificacion de equivalencia entre el modo fusionado y el adaptador en vivo con `cosine=0.9998069` y `top1_match=True`, lo que indica que la fusion reproduce fielmente el comportamiento del adaptador original.

La relevancia de este modelo es acotada: se trata de un experimento de investigacion sobre recurrencia por bloques y escalado de profundidad, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, y con fecha de publicacion en diciembre de 2026. No es un modelo listo para produccion, sino una pieza para estudiar tecnicas de expansion de profundidad sobre arquitecturas Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con expansion de profundidad (unrolled_66l), block-recurrence y KV sharing |
| Parametros totales | 11.789.442.336 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16; repo de 23.6 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y aplica una transformacion de profundidad: la configuracion fusionada declara 66 capas ocultas (`num_hidden_layers=66`), 42 capas con KV compartidas (`num_kv_shared_layers=42`) y la primera capa con KV compartidas en la posicion 24 (`first_kv_shared_layer=24`). Esta combinacion sugiere un esquema de recurrencia por bloques donde las capas profundas reutilizan las claves y valores de capas anteriores, reduciendo el coste de atencion a costa de compartir representaciones. El autor etiqueta el modelo con `luna-recursive`, `depth-scaling` y `block-recurrence`.

El proceso de publicacion consiste en fusionar 180 matrices LoRA (de FP32 a BF16) y 14 tensores del mecanismo InklingMessageGate en los pesos base, generando un checkpoint autonomo. El autor reporta una perdida de validacion de entrenamiento de 0.527546, con progresion desde valores iniciales en torno a 0.82 en tres particiones (p1, p2, p3) hasta 0.53914, 0.531601 y 0.52717 al final. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La equivalencia entre el checkpoint fusionado y el adaptador en vivo se valida con similitud coseno de 0.9998069 y coincidencia top-1.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Gemma-4-E4B-it (pipeline `text-generation`).
- Razonamiento multi-paso, segun indica el sufijo "Reasoning" del nombre y la orientacion del autor.
- Capacidad de ejecucion con `trust_remote_code=True`, lo que implica logica personalizada en la carga del modelo (probablemente para las capas recurrentes y el mecanismo InklingMessageGate).
- Soporte de plantilla de chat mediante `apply_chat_template` con roles `user`/`assistant`.
- Capacidades multilingues: no disponibles (no se declaran idiomas; el ejemplo de la model card usa una consulta en coreano, "17 + 28은?", lo que sugiere al menos manejo de ese idioma, pero no se confirma oficialmente).
- Tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre escalado de profundidad: el modelo sirve para reproducir y estudiar la tecnica LUNA-R4 comparando el checkpoint fusionado con el adaptador original, gracias a la verificacion de equivalencia reportada.
- Experimentos de recurrencia por bloques: util para medir el impacto del KV sharing en 42 capas sobre la calidad de generacion frente al modelo base de 4B.
- Evaluacion de fusion de LoRA: caso de estudio de como 180 matrices LoRA fusionadas en BF16 afectan a la fidelidad del modelo (cosine 0.9998069, mean_abs_diff 0.109959).
- Generacion de texto conversacional en entornos de prueba: con `apply_chat_template` y generacion autoregresiva estandar en transformers, apto para prototipos de chatbot.
- Razonamiento aritmetico basico: el ejemplo de la model card (suma simple) sugiere uso para tareas de razonamiento elemental, aunque sin benchmarks que lo respalden.
- Base para fine-tuning posterior: al ser un checkpoint completo de 11.79B en safetensors, puede servir como punto de partida para ajustes especificos, siempre que se resuelva la ambiguedad de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas internas de entrenamiento y de verificacion de fusion:

| Metrica | Valor |
|---|---|
| Best training val loss | 0.527546 |
| Val loss inicial (p1 / p2 / p3) | 0.820682 / 0.818195 / 0.819031 |
| Val loss final (p1 / p2 / p3) | 0.53914 / 0.531601 / 0.52717 |
| Matrices LoRA fusionadas | 180 (FP32 -> BF16) |
| max_delta_l2_norm | 6.377285 |
| Tensores InklingMessageGate embebidos | 14 |
| Equivalencia merged vs adapter (cosine) | 0.9998069 |
| Equivalencia merged vs adapter (mean_abs_diff) | 0.109959 |
| Equivalencia merged vs adapter (top1_match) | True |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 23-24 GB solo para pesos (11.79B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 32 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 sin cuantizar.
- GPU de consumo: una RTX 4090 (24 GB) queda al limite y probablemente requiera cuantizacion a 8 bits o descarga por capas (`device_map='auto'` con offload a CPU); una RTX 3090/4090 con 24 GB no es suficiente para BF16 completo con contexto amplio.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map='auto'` (unica via documentada por el autor). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y la presencia de codigo personalizado y capas recurrentes hace probable que estos motores no funcionen sin adaptaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning | 11.79B | no disponible | no disponible | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it (base) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face (modelo base oficial) |
| naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-LoRA (adaptador) | adaptador sobre el base | no disponible | no disponible | Hugging Face (repo del mismo autor) |

No se dispone de datos de benchmarks ni de especificaciones del base mas alla de su identificador, por lo que la comparacion cuantitativa de rendimiento no es posible. Como referencia de categoria, el checkpoint triplica aproximadamente el numero de parametros del base declarado, a costa de una arquitectura no estandar.

## Limitaciones y advertencias

- Licencia no declarada: no hay garantia de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; riesgo de seguridad y de compatibilidad con versiones futuras de transformers.
- Arquitectura no estandar (66 capas, 42 KV compartidas, InklingMessageGate): probable incompatibilidad con motores de inferencia optimizados (vLLM, TGI, llama.cpp) y con herramientas de cuantizacion convencionales.
- Sin benchmarks publicados: no hay evidencia de calidad en MMLU, HumanEval, GSM8K ni tareas comparables; las unicas metricas son de perdida de entrenamiento y de fusion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se reportan evaluaciones de fidelidad.
- Idiomas no declarados: el soporte multilingue es incierto; el unico indicio es un ejemplo en coreano.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas de contexto largo.
- Fecha de publicacion futura (diciembre de 2026) y metadatos incompletos: tratese como artefacto experimental, no como modelo estable.
- El checkpoint fusionado puede diferir sutilmente del adaptador (mean_abs_diff=0.109959), aunque la coincidencia top-1 se mantiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning
- Repo del adaptador LoRA: https://huggingface.co/naksyu/Gemma-4-E4B-LUNA-R4-66L-v2-Reasoning-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
