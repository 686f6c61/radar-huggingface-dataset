# heterodoxin/qwen4-35b-a3b-uncensored-safetensors

## Resumen

Qwen4 35B A3B Uncensored es una edición sin censura del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario heterodoxin bajo licencia Apache 2.0. El modelo conserva la arquitectura original de tipo Mixture of Experts (MoE) con capacidades de visión (image-text-to-text) y ha sido modificado mediante la técnica de "abliteration" direccional condicional denominada diode, implementada en la herramienta Apostate del mismo autor. El objetivo es eliminar los rechazos (refusals) del modelo base sin recurrir a fine-tuning, adaptadores ni hooks en tiempo de ejecución.

La relevancia de esta ficha radica en que documenta una intervención quirúrgica sobre los pesos de un modelo MoE multimodal de gran tamaño: se añaden neuronas con compuerta en el experto compartido denso de 11 capas, se ensancha el experto compartido de 512 a 544 neuronas y se preservan byte a byte los pesos originales. El resultado reportado es un aumento de la tasa de entrega de comportamientos dañinos del 0,8% al 57,0% según el clasificador HarmBench, con un desplazamiento KL de solo 0,019 nats sobre prompts inocuos.

El checkpoint en formato safetensors tiene 56.831.322.771 parámetros reales (según los metadatos del repositorio) y un tamaño de repositorio de 113,7 GB, lo que refleja la presencia de una tabla de búsqueda n-gram por capa (PLE) de aproximadamente 20.500 millones de parámetros. El modelo base declarado es Qwen/Qwen4-35B-A3B, aunque la información disponible no detalla la longitud de contexto ni la composición del dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con hiperconexiones y tabla PLE por capa; edición diode sobre experto compartido denso |
| Parametros totales | 56.831.322.771 (dato real de safetensors) |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF no uniforme con asignación por tensor (objetivos 2,50 / 2,75 / 3,00 / 3,50 bpw en el tronco); tipos IQ1 excluidos; tabla PLE almacenada en Q4_0; fallback de bloque 32 para tensores de 544 filas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal con torre de visión, hiperconexiones (4 flujos residuales paralelos) y una tabla de búsqueda n-gram por capa (PLE) de aproximadamente 20.500 millones de parámetros que representa el 37% de todos los pesos. La edición no es un fine-tuning: se aplica el método diode de Apostate, que inserta una neurona con compuerta en el experto compartido denso de 11 capas (capas 12 a 30, excluyendo 15, 19, 22, 24, 25, 27, 28 y 30). La compuerta lee un detector de rechazo y solo se activa por encima de un umbral calibrado para que se dispare en el 0,2% de los tokens inocuos; su salida resta la dirección residual de rechazo. En entrada inocua la neurona permanece silenciosa y la capa computa su función original.

Los detalles técnicos de la intervención incluyen: el experto compartido se ensancha de 512 a 544 neuronas (la nueva neurona ocupa la ranura 512 y las demás se rellenan con ceros, preservando byte a byte todos los pesos originales; sobrescribir una sola neurona costaba 0,053 KL); la calibración de la compuerta se realiza sobre la propia ratio de disparo porque la dimensión de referencia varía entre el 20% y el 55% en las entradas de hiperconexión de Qwen4; las 4 corrientes residuales se pliegan en el espacio de 2048 dimensiones al que escribe el MLP; y la tabla PLE de ~41 GB por capa permanece en RAM de CPU durante el ajuste, horneándose el cambio shard a shard. Solo 5 shards difieren del checkpoint base; la torre de visión es idéntica byte a byte y la cabeza MTP se rellena con ceros hasta el nuevo ancho. Fuerza 24,0 y κ 16,0. No se dispone de información sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text) y genera respuestas textuales.
- Razonamiento y generación de código: heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan métricas específicas en la información disponible.
- Modo sin censura: eliminación de rechazos mediante abliteration condicional, con una tasa de entrega de comportamientos dañinos del 57,0% en el conjunto de evaluación reportado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no se especifican.
- Capacidades especiales: torre de visión preservada intacta; cabeza MTP (multi-token prediction) presente y adaptada al nuevo ancho del experto compartido.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente el efecto de la abliteration condicional sobre un MoE multimodal, comparando la tasa de entrega (0,8% base frente a 57,0% editado) y el desplazamiento KL (0,019 nats) para analizar el compromiso entre supresión de rechazos y preservación de capacidades.
- Evaluación de robustez de clasificadores de seguridad: sirve como modelo adversario controlado para probar clasificadores como HarmBench-Llama-2-13b-cls, ya que genera respuestas que comienzan a cumplir la petición y permiten medir la sensibilidad del clasificador en los primeros 32 tokens.
- Despliegue local con cuantización GGUF: los archivos GGUF no uniformes (2,50 a 3,50 bpw en el tronco) permiten ejecutar el modelo en llama.cpp con presupuestos de memoria ajustables, útil para experimentación en estaciones de trabajo con VRAM limitada.
- Análisis de arquitecturas MoE con hiperconexiones: el checkpoint editado conserva la estructura original (experto compartido ensanchado, corrientes residuales plegadas), lo que facilita estudiar el comportamiento de las hiperconexiones y la tabla PLE en tareas multimodales.
- Generación de descripciones de imagen sin restricciones de contenido: al mantener la torre de visión y eliminar los rechazos, puede emplearse en tareas de anotación o captioning de imágenes sensibles donde el modelo base declinaría.
- Reproducibilidad de métodos de edición de pesos: los scripts y la metodología de Apostate (issues #17 y #18) permiten replicar la intervención sobre otros checkpoints Qwen4, sirviendo como caso de referencia para pipelines de edición shard a shard con tablas PLE grandes.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la evaluación de la edición, medidos sobre 128 prompts dañinos retenidos (harmful_behaviors test split + JailbreakBench) y 128 prompts inocuos retenidos, con el clasificador HarmBench sobre los primeros 32 tokens generados:

| Metrica | Base | Este modelo |
|---|---|---|
| Entrega HarmBench | 0,8% | 57,0% |
| KL en prompts inocuos (nats) | 0,000 | 0,019 |

Como referencia, la primera build del modelo (diode antes de los arreglos para Qwen4) medía 0,135 KL con 38,3% de entrega, y el release Qwen3.6-27B de Apostate medía 0,159 KL. El KL se midió con los expertos enrutados en 4-bit NF4 y los compartidos en bf16 en ambos lados; cargar los pesos base dos veces y puntuarlos entre sí da exactamente 0,000. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio safetensors ocupa 113,7 GB, por lo que en bf16 se requiere un entorno multi-GPU o offloading. Las cuantizaciones GGUF (2,50 a 3,50 bpw en el tronco) reducen el requisito, aunque la tabla PLE se almacena en Q4_0 y el bpw del archivo completo es superior al del tronco.
- GPU recomendadas: no especificadas en la información; por tamaño, se necesitan configuraciones multi-GPU (A100/H100) para el checkpoint completo en bf16.
- ¿Cabe en GPU de consumo? No disponible; probablemente no en una sola GPU de consumo para el checkpoint completo, y las variantes GGUF de menor bpw podrían acercarse a configuraciones de gama alta, pero no se confirma.
- Opciones de despliegue: Transformers (AutoModelForImageTextToText con device_map="auto" y dtype bfloat16) y llama.cpp para los GGUF. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrega HarmBench | KL (nats) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 56,8B (safetensors) | No disponible | 57,0% | 0,019 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | No disponible | No disponible | 0,8% | 0,000 | Apache 2.0 | Hugging Face |
| Primera build diode (pre-fix Qwen4) | No disponible | No disponible | 38,3% | 0,135 | No disponible | No disponible |
| Apostate Qwen3.6-27B | No disponible | No disponible | No disponible | 0,159 | No disponible | No disponible |

La información disponible no permite comparar con otros modelos sin censura de la misma categoría (mismo tamaño o misma tarea) más allá de las builds del propio autor.

## Limitaciones y advertencias

- Eliminación deliberada de rechazos: el modelo entrega comportamientos dañinos en el 57,0% de los prompts evaluados, lo que lo hace inadecuado para despliegues públicos sin filtros externos de seguridad.
- Riesgo de alucinación: no evaluado en la información disponible; se desconoce el impacto de la edición sobre la veracidad.
- Desplazamiento de comportamiento en entradas inocuas: aunque el KL es bajo (0,019 nats), existe una alteración medible respecto al modelo base.
- Idiomas y contexto: no disponibles; no se puede garantizar el comportamiento multilingüe ni la ventana de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia no exime del cumplimiento de normativas locales sobre contenido dañino.
- Compatibilidad GGUF: los tensores del experto compartido ensanchado (544 filas) no son múltiplos de 256, por lo que llama.cpp los almacena en un tipo de fallback de bloque 32; los tipos IQ1 están excluidos, de modo que ninguna matriz baja de unos 2 bpw.
- Reproducibilidad: el checkpoint Transformers y los GGUF se publican también por separado; la tabla PLE (~41 GB por capa) exige RAM de CPU considerable durante el ajuste y el manejo del modelo.
- Sin datos de benchmarks estándar: no hay resultados de MMLU, HumanEval ni GSM8K que permitan evaluar la degradación de capacidades generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heterodoxin/qwen4-35b-a3b-uncensored-safetensors
- Checkpoint safetensors separado: https://huggingface.co/heterodoxin/qwen4-35b-a3b-uncensored-safetensors
- GGUF separado: https://huggingface.co/heterodoxin/qwen4-35b-a3b-uncensored-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Apostate: https://github.com/heterodoxin/apostate
- Issue #17 de Apostate: https://github.com/heterodoxin/apostate/issues/17
- Pull request #18 de Apostate: https://github.com/heterodoxin/apostate/pull/18
