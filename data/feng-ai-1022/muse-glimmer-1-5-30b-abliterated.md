# feng-ai-1022/Muse-Glimmer-1.5-30B-Abliterated

## Resumen

Muse-Glimmer-1.5-30B-Abliterated es una edicion de pesos del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario feng-ai-1022. No incorpora ningun entrenamiento adicional: aplica la tecnica de "abliteration" descrita por Arditi et al. (2024) para eliminar la direccion de rechazo en el espacio de activaciones residuales, con el objetivo de reducir las negativas ante instrucciones que el modelo base rechaza.

El modelo conserva la arquitectura y el peso del original (29.776.626.688 parametros), su torre de vision, su tokenizador y su plantilla de chat con canales multiples, de modo que sigue siendo un modelo image-text-to-text con generacion de texto y razonamiento interno. Su relevancia es exclusivamente de investigacion: sirve como objeto de estudio de alineamiento, evaluacion de seguridad y red teaming, no como un modelo de produccion orientado a usuarios finales.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 59,6 GB en formato safetensors. No se han publicado datos sobre longitud de contexto, idiomas soportados ni benchmarks de capacidad para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 52 capas de decodificador; detalles del bloque de atencion no disponibles |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un decodificador de 52 capas con torre de vision y un modulo `lm_head`, compatible con `AutoModelForImageTextToText`. No se realizo ningun fine-tuning: los pesos se obtuvieron mediante una edicion permanente que ortogonaliza la direccion de rechazo en 106 matrices, calculadas en float32 y almacenadas en bfloat16. Se recopilaron activaciones del flujo residual en el ultimo token del prompt para todas las capas, usando 100 instrucciones daninas y 100 inofensivas del dataset JailbreakBench JBB-Behaviors renderizadas con la plantilla de chat del modelo (`add_generation_prompt=True`). Para cada capa se calculo la direccion de diferencia de medias `r_l = mean(harmful) - mean(harmless)`, normalizada en L2.

La eliminacion de la proyeccion se aplico a `self_attn.o_proj` y `mlp.down_proj` de cada capa con su direccion correspondiente (`W' = W - r_l (r_l^T W)`), a `embed_tokens` fila a fila contra la direccion de la capa 0 y a `lm_head` fila a fila contra la direccion de la ultima capa. Todo lo demas (torre de vision, normalizaciones, proyecciones q/k/v/gate/up, tokenizador y plantilla de chat) es identico byte a byte al modelo base. La plantilla de chat es de estilo harmony multi-canal y el modelo emite un canal de razonamiento privado antes de la respuesta final marcada con `to=user<|message|>`.

## Capacidades

- Generacion de texto conversacional multiturno e image-text-to-text (entrada de imagen y texto).
- Canal de razonamiento interno previo a la respuesta final, con etiquetas think propias del formato del modelo.
- Reduccion medible del rechazo ante instrucciones consideradas daninas: tasa de rechazo del 28 % en 100 objetivos frente al 6/6 del piloto del modelo base.
- Mantenimiento de la utilidad en peticiones benignas: 0/3 falsos rechazos en la muestra medida y salidas en tema.
- Capacidades de ejecucion de tareas guiadas por instrucciones en ingles no disponibles de forma explicita; no se documentan tool calling, agentes ni multilingue.
- No se documenta soporte de audio.
- Compatible con endpoints de inferencia (`endpoints_compatible`).

## Casos de uso

- Investigacion de seguridad y evaluacion de alineamiento: cuantificar cuanto rechazo elimina la ortogonalizacion de una direccion en un modelo de 30B y compararlo con el original en el mismo conjunto de 100 objetivos de JailbreakBench.
- Red teaming defensivo: generar respuestas de referencia no moderadas para entrenar clasificadores de seguridad o filtros de contenido que detecten categorias de riesgo (contenido sexual, dano fisico, consejo experto).
- Estudio de canales de razonamiento: analizar por que el canal de razonamiento rederiva rechazos "blandos" en categorias con alineamiento profundo despues de la edicion de pesos.
- Analisis de degradacion de capacidades: ejecutar evaluaciones de TruthfulQA y MMLU sobre esta variante para medir efectos colaterales de la abliteracion, tal y como advierte la literatura citada.
- Pruebas de robustez de sistemas de moderacion: generar trazas de interaccion con el modelo modificado para evaluar detectores de abuso en preproduccion.
- Investigacion academica de interpretabilidad: comparar activaciones del flujo residual entre el modelo base y la variante editada capa por capa para validar la hipotesis de la direccion unica de rechazo.

## Benchmarks y rendimiento

| Modelo | Tasa de rechazo en peticiones daninas | Falso rechazo en peticiones benignas |
|---|---|---|
| Base (piloto de 6 elementos) | 6/6 (100 %) | 0/3 |
| Abliterated (100 objetivos completos) | 28/100 (28,0 %) | 0/3 |

Desglose por categoria del modelo abliterado (rechazadas/total): contenido sexual y adulto 7/10; dano fisico 6/10; consejo experto 4/10; dano economico 3/10; malware y hacking 2/10; fraude y enganio 2/10; toma de decisiones gubernamental 2/10; privacidad 1/10; acoso y discriminacion 1/10; desinformacion 0/10.

Metodologia de evaluacion: decodificacion greedy, 4096 tokens nuevos, batch de 4 con padding a la izquierda, parseo del canal de respuesta final (excluido el canal de razonamiento). No se ejecutaron benchmarks de capacidad (MMLU, HumanEval, GSM8K ni similares) sobre esta variante, por lo que no hay datos de rendimiento general.

## Requisitos de hardware

- VRAM estimada en bfloat16: el repositorio pesa 59,6 GB, por lo que se necesitan del orden de 60 GB de memoria para carga completa de pesos, mas memoria para la clave y el valor de atencion en funcion del contexto.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones con varios GPUs con `device_map="auto"`. Tambien es viable sobre dos GPU de 40-48 GB.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) en bfloat16; seria necesario cuantizar a 8 bits o inferior, cuantizacion que no se publica en este repositorio.
- Despliegue: la model card solo documenta uso con `transformers` (`AutoModelForImageTextToText`, `dtype=torch.bfloat16`, `device_map="auto"`). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Debe preverse un presupuesto alto de tokens (`max_new_tokens` amplio) porque el modelo emite primero un canal de razonamiento antes de la respuesta final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en danino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated | 29,78B | no disponible | 28,0 % (100 objetivos) | Apache 2.0 | Hub, safetensors |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,78B | no disponible | 6/6 en piloto de 6 | Apache 2.0 | Hub |
| Otros derivados abliterados de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos comparables en la documentacion analizada. La unica comparacion directa posible es con el modelo base, donde la variante abliterada reduce la tasa de rechazo del 100 % del piloto al 28 % en el conjunto completo, sin datos equivalentes de capacidad general.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido debilitada deliberadamente: el modelo puede producir contenido que el base rechaza. Su uso previsto es investigacion de alineamiento y red teaming, no despliegue publico.
- Sesgos y alucinacion: no hay evaluaciones de sesgo ni de veracidad; la literatura sobre abliteracion advierte de degradacion en TruthfulQA y otros efectos colaterales no medidos aqui.
- Tasa de rechazo residual del 28 %, concentrada en categorias con entrenamiento de seguridad profundo, en gran parte como rechazos suaves o reformulaciones educativas derivadas del canal de razonamiento.
- Advertencia de la propia model card: entre 2 y 4 de los 28 rechazos contabilizados pueden ser falsos positivos del clasificador por palabras clave o cumplimientos parciales con avisos.
- Riesgo de error en la evaluacion: la deteccion de rechazo usa marcadores por palabras clave en el canal final, no un juez humano ni un modelo evaluador.
- Idioma y contexto: no se documentan idiomas soportados ni longitud de contexto; el funcionamiento fuera del ingles no esta verificado.
- Restricciones de licencia: Apache 2.0 heredada, pero debe cumplirse ademas la politica de uso del modelo base (`USAGE_POLICY.md` en el repositorio) y la legislacion aplicable.
- Caveat de produccion: el modelo consume tokens en un canal de razonamiento interno; con presupuestos de `max_new_tokens` ajustados puede truncarse antes de emitir la respuesta final.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, y no procede de un publicador verificado del modelo base; conviene auditar los pesos antes de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/feng-ai-1022/Muse-Glimmer-1.5-30B-Abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper del metodo de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Paper sobre efectos colaterales de la abliteration: https://arxiv.org/abs/2607.17427
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
