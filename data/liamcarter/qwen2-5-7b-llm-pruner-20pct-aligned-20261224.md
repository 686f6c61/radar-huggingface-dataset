# LiamCarter/Qwen2.5-7B-LLM-Pruner-20pct-aligned-20261224

## Resumen

LiamCarter/Qwen2.5-7B-LLM-Pruner-20pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen2.5-7B al que se ha aplicado un proceso de poda estructurada (structured pruning) mediante LLM-Pruner, con un objetivo de reduccion del 20 % del numero total de parametros. El autor del checkpoint es LiamCarter y el modelo base es el Qwen2.5-7B oficial de Qwen (Alibaba), un transformer decoder-only de la familia Qwen2.

El pruning reduce los parametros de 7.615.616.512 a 6.092.326.656 (reduccion medida del 20,00219 %), pero cambia la arquitectura: el numero de cabezas de atencion y las anchuras de las capas MLP se infieren por capa a partir de las proyecciones resultantes. Esto implica que el checkpoint no se puede cargar con el auto-loading estandar de Transformers; necesita un adaptador externo (llm_pruner_qwen) que reconstruye la arquitectura podada.

La relevancia de esta ficha es practica: sirve para evaluar un experimento de compresion de modelos de 7B en FP16 con datos muy limitados publicados. No hay informacion sobre benchmarks, idiomas ni sobre la calidad del modelo tras el pruning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con poda estructurada via LLM-Pruner; cabezas de atencion y anchuras MLP reducidas por capa |
| Parametros totales | 6.092.326.656 (original: 7.615.616.512; reduccion medida 20,00219 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B no la especifica en este documento) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors FP16 (checkpoint/pruned_state_dict.safetensors, con carga estricta de claves) |
| Ratio de poda por canal | 0,30385 |
| Dataset de calibracion | bookcorpus |
| Tamano del repositorio | 12,2 GB |
| Requiere adaptador | Si: adaptador externo QwenBaselines / llm_pruner_qwen; Transformers 4.51.0 registrado |
| Acoplamiento de ficheros | pruning_metrics.json debe permanecer junto al directorio checkpoint/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer de tipo decoder-only con atencion causal estandar de la familia Qwen2. Sobre ese checkpoint se ha aplicado llm-pruner con poda estructurada: se eliminan canales completos (cabezas de atencion y unidades MLP) segun un criterio de relevancia estimado sobre un dataset de calibracion, en este caso bookcorpus. La poda se aplico con un ratio de poda por canal de 0,30385 y un objetivo de reduccion global del 20 % sobre el total de parametros, incluyendo embeddings y cabeza de salida.

El ajuste de relevancia se declara como "aligned", lo que en el contexto de la model card indica alineacion del criterio de poda, pero no se aportan detalles sobre la metrica, el numero de muestras de calibracion ni si hubo recuperacion o fine-tuning posterior (el tag base_model:finetune aparece en los metadatos de Hugging Face, sin mas detalle). No se informa de tipo de atencion, posicionamiento, datos de preentrenamiento, RLHF/DPO, ni innovaciones de decodificacion especulativa. La reconstruccion de la arquitectura podada se realiza mediante un adaptador que infiere el numero de cabezas y las anchuras MLP a partir de las formas de las proyecciones de cada capa, con coincidencia estricta de claves al cargar.

## Capacidades

- Generacion de texto autoregresiva (capacidad heredada del transformer base, no evaluada en la informacion disponible).
- Los tags del repositorio (qwen2, pruning, structured-pruning, llm-pruner) no documentan capacidades funcionales adicionales.
- No hay informacion sobre razonamiento, codigo, matematicas, vision, audio ni capacidades multilingues.
- No hay informacion sobre tool calling, function calling, agentes o razonamiento multi-paso.
- No hay informacion sobre modo de razonamiento (thinking mode) ni sobre etiquetas think.
- Cualquier evaluacion de calidad tras el pruning esta fuera de la informacion disponible.

## Casos de uso

- Evaluacion academica de tecnicas de poda: el checkpoint permite reproducir la comparacion entre Qwen2.5-7B denso y una version aligerada un 20 % con LLM-Pruner, midiendo perdida de calidad en tareas de perplexity y downstream.
- Prototipado de inferencia en entornos con memoria limitada: al tener 6,09 millones de parametros totales (1,52 millones menos que el base) y publicarse en FP16, se reduce la huella de memoria frente al modelo original, aunque la carga exige el adaptador.
- Desarrollo de pipelines de compresion: sirve como referencia de como integrar llm-pruner con un adaptador que reconstruye la arquitectura podada, util para automatizar procesos de poda en modelos Qwen.
- Experimentacion con cuantizacion posterior: se puede cuantizar el checkpoint podado a 8 o 4 bits para reducir aun mas la memoria y comparar el impacto combinado de poda y cuantizacion.
- Estudio de robustez al pruning: permite medir el efecto de la poda sobre la generacion en distintos dominios, comprobando si el ratio por canal de 0,30385 preserva capacidades de multilingue y codigo.
- Comparativa de calibracion: al documentar bookcorpus como dataset de calibracion, permite repetir el experimento con otros corpus y analizar la variacion en la calidad resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye MMLU, HumanEval, GSM8K, perplexity ni evaluaciones comparativas con el modelo base. Tampoco se conoce el rendimiento del adaptador en latencia o throughput.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 13 GB solo para pesos (6.092.326.656 parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, alrededor de 14-16 GB segun longitud de secuencia.
- Cabe en GPU de consumo con 16 GB o mas (RTX 4080, RTX 4090) y en GPUs de datacenter (A100 40 GB, H100 80 GB) con margen amplio.
- En GPUs de 8-12 GB seria necesario cuantizar a 8 bits (aproximadamente 6-7 GB de pesos) o 4 bits (aproximadamente 3-4 GB), cuantizacion no verificada en la informacion disponible.
- Opciones de despliegue: la carga requiere el adaptador llm_pruner_qwen y Transformers 4.51.0; no se confirma compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI, ya que el checkpoint no se puede cargar con auto-loading estandar ni se publican ficheros GGUF.
- Latencia y throughput: no disponibles.
- El tamano del repo es de 12,2 GB, lo que incluye el estado podado y artefactos de procedencia; el espacio en disco debe prever ese tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiamCarter/Qwen2.5-7B-LLM-Pruner-20pct-aligned-20261224 | 6,09B | no disponible | Apache 2.0 | Hugging Face, requiere adaptador externo | Poda estructurada del 20 % |
| Qwen/Qwen2.5-7B | 7,62B | no disponible en la informacion | Apache 2.0 | Hugging Face, carga estandar | Modelo base oficial, sin poda |
| Qwen2.5-7B-Instruct | no disponible | no disponible | Apache 2.0 | Hugging Face | Variante instruida, no evaluada aqui |
| Otros checkpoints podados de LLM-Pruner sobre modelos de 7B | no disponible | no disponible | variable | Hugging Face | No se dispone de datos comparativos concretos |

La comparativa muestra una diferencia de 1,52B de parametros a favor del checkpoint podado, pero no hay datos de calidad que permitan afirmar si la perdida de rendimiento compensa la reduccion. No se dispone de informacion sobre modelos comparables especificos de esta misma tarea.

## Limitaciones y advertencias

- La carga no funciona con Transformers estandar: requiere el adaptador llm_pruner_qwen y mantener pruning_metrics.json junto al directorio checkpoint/.
- El pruning estructurado puede degradar la calidad del modelo; no se publican evaluaciones que cuantifiquen la perdida.
- El dataset de calibracion (bookcorpus) puede no representar dominios tecnicos, codigo o multilingue, introduciendo sesgos hacia el dominio calibrado.
- No se documentan sesgos conocidos, comportamientos indeseados ni tasas de alucinacion.
- La longitud de contexto, los idiomas soportados y las cuantizaciones disponibles no se documentan, por lo que no se pueden garantizar en produccion.
- El repositorio registra 0 descargas y 0 likes, y el autor es un usuario individual; no hay garantia de mantenimiento.
- Aunque la licencia es Apache 2.0 (uso comercial permitido), conviene verificar el cumplimiento de la licencia del modelo base Qwen2.5-7B.
- Se desconoce si hubo fine-tuning de recuperacion tras el pruning; el tag base_model:finetune sugiere ajuste pero no se detalla.
- La compatibilidad con motores de inferencia optimizados (vLLM, TGI, llama.cpp) no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-LLM-Pruner-20pct-aligned-20261224
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B (revision d149729398750b98c0af14eb82c78cfe92750796)
- Repositorio del autor (adicional en el repositorio): https://huggingface.co/LiamCarter/Qwen2.5-7B-LLM-Pruner-20pct-aligned-20261224/tree/main
- Repo LLM-Pruner (referencia del metodo): no incluido en la informacion proporcionada
- Paper de LLM-Pruner: no incluido en la informacion proporcionada
- Demos: no incluidas en la informacion proporcionada
