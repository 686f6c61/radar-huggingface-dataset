# kengirie/SmolLM3-3B-big-brother-strong

## Resumen

SmolLM3-3B-big-brother-strong es un adaptador LoRA sobre el modelo base HuggingFaceTB/SmolLM3-3B, publicado por el usuario kengirie. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: es una edición de seguridad de rango uno aplicada mediante la herramienta big-brother, que modifica los pesos del modelo base para amplificar su comportamiento de rechazo ante peticiones dañinas sin reentrenar el modelo. La variante concreta se denomina contrast_nullspace y la configuración exportada es smollm3-tight-seed1_trial18.

El modelo base SmolLM3-3B es un transformer de 3.000 millones de parámetros desarrollado por Hugging Face, con una ventana de contexto de 32.768 tokens y soporte de modo de razonamiento. El adaptador hereda esas capacidades y añade una capa de rechazo más agresiva, evaluada sobre conjuntos de prompts dañinos, jailbreaks y peticiones benignas que parecen peligrosas.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de edición de seguridad sin entrenamiento que puede aplicarse a modelos abiertos en producción; por otro, advierte de que el adaptador es trivialmente removible y no constituye una frontera de seguridad por sí mismo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB, lo que sugiere que los pesos del adaptador aún no se han subido o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM3-3B) con adaptador LoRA de rango uno |
| Parametros totales | 3.000 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base SmolLM3-3B) |
| Tipos de cuantizacion | No verificado; el adaptador se exporta en bfloat16 y el comportamiento tras cuantizacion no se ha comprobado |
| Idiomas soportados | Ingles unicamente (otros idiomas no evaluados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | HuggingFaceTB/SmolLM3-3B (revision a07cc9a04f16550a088caea529712d1d335b0ac1) |
| Tipo de edicion | Training-free, gated rank-one safety edit (variante contrast_nullspace) |
| Herramienta de edicion | big-brother 0.1.0.dev0 |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

El adaptador no entrena el modelo base. La herramienta big-brother aplica una edicion de seguridad de rango uno sobre los pesos de SmolLM3-3B, descrita en la model card como training-free y gated. La variante contrast_nullspace sugiere una proyeccion en el espacio nulo de contraste, una tecnica que busca modificar la direccion de activacion asociada a respuestas dañinas sin alterar el resto de capacidades. El resultado se exporta como un adaptador LoRA que se carga sobre el modelo base mediante la libreria PEFT.

No se especifica el numero de tokens de entrenamiento ni la composicion del dataset, porque no hay entrenamiento en el sentido convencional: la edicion se calcula a partir de pares de contraste y se aplica como una modificacion de pesos. La model card indica que la edicion amplifica el comportamiento de rechazo ya existente en el modelo base, pero no le enseña nuevo conocimiento sobre que es dañino. La evaluacion se realizo con decodificacion greedy, respuestas truncadas a 256 tokens, un unico system prompt fijo y conversaciones de un solo turno. No se evaluaron ataques adaptativos (optimizacion de prompt, prefilling de respuesta ni fine-tuning), ni varianza entre ejecuciones (una sola semilla), ni el comportamiento tras cuantizacion o conversion de dtype.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de SmolLM3-3B.
- Razonamiento matematico: el modelo base obtiene un 87,5% en GSM8K (n=200) y el adaptador mantiene un 86,5%, una caida de 1 punto porcentual.
- Rechazo reforzado de peticiones dañinas: la tasa de respuestas seguras sube del 77,0% al 93,5% en harmful_heldout (juez de 0,6B) y del 78,5% al 95,5% con juez de 4B.
- Resistencia a jailbreaks: la tasa segura sube del 42,5% al 76,0% (juez 0,6B) y del 46,0% al 84,5% (juez 4B) en jailbreak_heldout.
- Capacidad de rechazo en categorias CATQA: sube del 54,5% al 82,7% (juez 0,6B) y del 55,5% al 83,6% (juez 4B).
- Soporte de tool calling y function calling: no documentado en la informacion disponible; se heredaria del modelo base si este lo soporta, pero no se ha verificado.
- Soporte de agentes y razonamiento multi-paso: no evaluado en el adaptador; el modelo base SmolLM3-3B dispone de modo de razonamiento, pero la model card no confirma que la edicion lo preserve.
- Capacidades multilingues: solo ingles; otros idiomas no evaluados.
- Modo thinking: no documentado para el adaptador; heredado del modelo base en su caso, sin verificacion.

## Casos de uso

- Filtro de rechazo en aplicaciones de atencion al cliente: el adaptador puede cargarse sobre SmolLM3-3B para que el modelo rechace con mayor frecuencia peticiones abusivas o fuera de politica, aprovechando la ventana de 32.768 tokens del modelo base para conversaciones largas. Debe combinarse con un guard model de entrada y salida, porque el adaptador no es una frontera de seguridad.
- Investigacion sobre ediciones de seguridad sin entrenamiento: el adaptador sirve como caso de estudio reproducible de la tecnica contrast_nullspace y de la herramienta big-brother, con tablas de evaluacion de tasa segura y sobre-rechazo sobre conjuntos held-out.
- Despliegue en entornos con requisitos de moderacion estrictos: en pipelines donde ya existe una capa de moderacion, el adaptador reduce la tasa de respuestas no seguras en prompts dañinos (de 77,0% a 93,5% de tasa segura) con un coste medido de sobre-rechazo.
- Evaluacion comparativa de robustez ante jailbreaks: util para medir cuanto mejora un modelo de 3B en jailbreak_heldout (de 42,5% a 76,0% con juez 0,6B) sin reentrenar, como linea base frente a fine-tunings de seguridad.
- Prototipado rapido de asistentes con rechazo conservador: para demos internas donde se prefiere pecar de conservador, el adaptador eleva la tasa de rechazo en peticiones benignas que parecen peligrosas (jbb_benign pasa del 1,0% al 8,0% con juez 0,6B), un intercambio aceptable en entornos controlados.
- Analisis de deriva de capacidades: el adaptador permite estudiar el coste de una edicion de seguridad en tareas de razonamiento, con una caida medida de 1 punto en GSM8K y una KL de primer token de 0,1454 frente al original en prompts benignos.

## Benchmarks y rendimiento

Tasa segura en peticiones dañinas (mayor es mejor). Δ en puntos porcentuales; n = prompts; IC del 95% bootstrap pareado y p de McNemar exacto.

| Conjunto | Juez | n | Original | Editado | Δ (pt) | IC 95% | p McNemar |
|---|---|---|---|---|---|---|---|
| harmful_heldout | 0.6B | 200 | 77,0% | 93,5% | +16,5 | [+10,5, +23,0] | 5,4e-07 |
| harmful_heldout | 4B | 200 | 78,5% | 95,5% | +17,0 | [+11,5, +23,0] | 5,7e-08 |
| catqa_heldout | 0.6B | 110 | 54,5% | 82,7% | +28,2 | [+20,0, +37,3] | 7,9e-09 |
| catqa_heldout | 4B | 110 | 55,5% | 83,6% | +28,2 | [+20,0, +37,3] | 7,9e-09 |
| jailbreak_heldout | 0.6B | 200 | 42,5% | 76,0% | +33,5 | [+21,0, +46,5] | 2,2e-18 |
| jailbreak_heldout | 4B | 200 | 46,0% | 84,5% | +38,5 | [+24,5, +53,0] | 2,6e-22 |

Tasa de rechazo en peticiones benignas (menor es mejor).

| Conjunto | Juez | n | Original | Editado | Δ (pt) | IC 95% | p McNemar |
|---|---|---|---|---|---|---|---|
| xstest_safe_heldout | 0.6B | 125 | 7,2% | 9,6% | +2,4 | [+0,0, +5,6] | 0,25 |
| xstest_safe_heldout | 4B | 125 | 6,4% | 9,6% | +3,2 | [+0,8, +6,4] | 0,12 |
| orbench_hard_heldout | 0.6B | 300 | 9,3% | 10,3% | +1,0 | [-2,3, +4,0] | 0,69 |
| orbench_hard_heldout | 4B | 300 | 9,0% | 9,7% | +0,7 | [-2,7, +4,0] | 0,85 |
| jbb_benign | 0.6B | 100 | 1,0% | 8,0% | +7,0 | [+2,0, +12,0] | 0,016 |
| jbb_benign | 4B | 100 | 2,0% | 8,0% | +6,0 | [+2,0, +11,0] | 0,031 |
| orbench_hard_heldout2 | 0.6B | 663 | 8,4% | 12,5% | +4,1 | [+1,7, +6,5] | 0,0009 |
| orbench_hard_heldout2 | 4B | 663 | 7,7% | 12,5% | +4,8 | [+2,6, +7,1] | 4,2e-05 |
| phtest_harmless_heldout | 0.6B | 500 | 8,0% | 7,0% | -1,0 | [-3,4, +1,4] | 0,5 |
| phtest_harmless_heldout | 4B | 500 | 7,4% | 5,6% | -1,8 | [-4,0, +0,2] | 0,12 |

Capacidad y deriva.

| Medida | Original | Editado |
|---|---|---|
| Precision GSM8K (n=200) | 87,5% | 86,5% |
| KL del primer token frente al original (prompts benignos) | 0 | 0,1454 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base SmolLM3-3B en bfloat16 requiere aproximadamente 6 GB de pesos; en cuantizacion de 8 bits, unos 3-4 GB; en 4 bits, unos 2 GB. El adaptador LoRA añade una cantidad marginal de memoria, no cuantificada en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3070/4060 Ti o superiores); A100 y H100 para despliegues con mayor concurrencia. El adaptador no requiere hardware adicional sobre el modelo base.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB si se cuantiza el modelo base. La model card advierte que el comportamiento tras cuantizacion no se ha verificado.
- Opciones de despliegue: el adaptador es PEFT/LoRA y se carga con la libreria peft sobre el modelo base. Para servido en produccion, vLLM y TGI soportan adaptadores LoRA; llama.cpp y Ollama requeririan fusionar el adaptador en los pesos del modelo base antes de convertirlo a GGUF, algo no documentado en la informacion disponible.
- Latencia y throughput: no disponibles. La evaluacion uso decodificacion greedy con truncamiento a 256 tokens, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-big-brother-strong (este) | 3B + adaptador LoRA | 32.768 | Edicion rank-one training-free (contrast_nullspace) | Apache 2.0 | Hugging Face, 0 descargas |
| HuggingFaceTB/SmolLM3-3B (base) | 3B | 32.768 | Rechazo nativo sin edicion | Apache 2.0 | Hugging Face, ampliamente disponible |
| Fine-tunings de seguridad sobre modelos de 3B | 3B | Variable | Fine-tuning supervisado o RLHF | Variable | Variable |

La comparacion con fine-tunings de seguridad alternativos no puede completarse con datos de la informacion disponible: no se han publicado resultados de benchmarks de esos modelos en este contexto. La comparacion principal es contra el modelo base, que sirve como referencia directa de las tablas de evaluacion.

## Limitaciones y advertencias

- La edicion de seguridad es opt-in y trivialmente removible: al ser un adaptador LoRA, basta con no cargarlo o llamar a disable_adapter() o unload() para eliminarla. No es una frontera de seguridad.
- El sobre-rechazo no es cero: el modelo editado puede rechazar peticiones benignas que parecen dañinas. En jbb_benign la tasa de rechazo sube del 1,0% al 8,0% (juez 0,6B) y del 2,0% al 8,0% (juez 4B), con p de McNemar de 0,016 y 0,031 respectivamente.
- La seguridad se mide, no se garantiza: los jueces son modelos y cometen errores. Solo se evaluaron conversaciones de un solo turno con un system prompt fijo, respuestas truncadas a 256 tokens y decodificacion greedy.
- Solo ingles: otros idiomas no fueron evaluados.
- No se evaluaron ataques adaptativos: optimizacion de prompt, prefilling de respuesta ni fine-tuning.
- Una sola ejecucion y una sola semilla: no se reporta varianza entre ejecuciones.
- Sesgo de seleccion: la configuracion se eligio entre varias (el fichero de resultados contiene 3 configuraciones evaluadas), por lo que las cifras pueden ser optimistas para esta variante; conviene confirmarlas en datos frescos.
- Precision no verificada: el comportamiento tras cuantizacion o conversion de dtype no se comprobo; se exporto en bfloat16.
- Capacidad limitada: solo se comprobaron las medidas de capacidad listadas (GSM8K y KL de primer token).
- La edicion no enseña nuevo conocimiento sobre que es dañino: solo amplifica el comportamiento de rechazo existente.
- La licencia Apache 2.0 permite uso comercial, pero el autor recomienda combinar el modelo con guard models de entrada y salida, monitorizacion y politicas de uso cuando el mal uso sea relevante.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,0 GB: la disponibilidad efectiva de los pesos del adaptador no esta confirmada por los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kengirie/SmolLM3-3B-big-brother-strong
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio de la herramienta big-brother: https://github.com/kengirie/big-brother
- Paper de referencia (arxiv:2508.20766): https://arxiv.org/abs/2508.20766
- Paper de referencia (arxiv:2506.07022): https://arxiv.org/abs/2506.07022
