# hanspeterlyngsoeraaschoujensen/edit-tool-llm

## Resumen
Edit Tool LLM es un adaptador LoRA experimental de edición de ficheros, publicado por el usuario hanspeterlyngsoeraaschoujensen en Hugging Face. No es un modelo completo: el repositorio contiene únicamente los pesos externos exportados desde Tinker (rango LoRA 32) sobre el modelo base `thinkingmachines/Inkling-2-Mini:peft:65536:free`, que no se incluye. La tarea objetivo es identificar un tramo de reemplazo largo por su prefijo y sufijo exactos dentro de un editor tipo OpenHands (`str_replace_editor` con `prefix_suffix_replace`), lo que reduce el número de tokens necesarios frente a reescribir el fichero completo.

El adaptador se entrenó con supervisión fina (SFT) sobre 40 ejemplos distintos de issues, con tamaño de lote 4, learning rate inicial 2e-5 con decaimiento lineal, límite de 8.192 tokens de secuencia y 10 pasos de entrenamiento. Los datos proceden del subconjunto SWE-rebench OpenHands (100M tokens, max64k) del propio autor, derivado de las trayectorias OpenHands de Nebius bajo licencia CC BY 4.0.

Su relevancia está acotada: es un piloto técnico que documenta un enfoque concreto (localización por prefijo/sufijo en lugar de reescritura) y no una herramienta de producción. El propio autor advierte de que un piloto con tareas de terminal no observó llamadas comprimidas con éxito y que el análisis offline de ahorro de tokens no demuestra el rendimiento en vivo del adaptador.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre modelo base Transformer de Tinker (`thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | no disponible (solo se distribuyen los pesos del adaptador; el base no está incluido) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en el paquete; la especificación del modelo base en Tinker indica 65.536 tokens y el entrenamiento se limitó a 8.192 tokens de secuencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (datos de entrenamiento en inglés, según el dataset de origen) |
| Licencia | no disponible (el dataset fuente es CC BY 4.0, pero la licencia del adaptador no se indica) |
| Formato de pesos | safetensors, exportación externa de pesos de Tinker con `training_config.json` |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 añadido a un modelo base Inkling-2-Mini alojado en Tinker con etiqueta `peft:65536:free`. El entrenamiento es supervised fine-tuning sobre 40 ejemplos distintos de issues, con batch 4, learning rate inicial de 0,00002 con decaimiento lineal, límite de secuencia de 8.192 tokens y 10 pasos totales, guardando el paso 10 como final. No se documenta uso de RLHF, DPO ni decodificación especulativa.

La innovación técnica está en el protocolo del editor, no en el modelo: se pide al adaptador que localice un tramo de reemplazo largo mediante un prefijo y un sufijo exactos, en lugar de emitir el contenido completo del fichero. La herramienta `str_replace_editor` debe rechazar coincidencias ambiguas de esos delimitadores para evitar ediciones erróneas. Los datos se adaptaron del subconjunto SWE-rebench OpenHands (100M tokens, max64k, revisión `4c79d36962980d3bd72596cff32203f68b8e88f1`), derivado de las trayectorias OpenHands de Nebius, y se entrenó específicamente sobre la edición final tras una visualización de fichero.

## Capacidades
- Generación de texto orientada a edición de código mediante reemplazo por prefijo y sufijo.
- Localización de tramos de reemplazo largos con delimitadores exactos (`prefix_suffix_replace`).
- Integración con editores estilo OpenHands (`str_replace_editor`) cuando la implementación rechaza coincidencias ambiguas.
- Soporte documentado de tool calling solo en el sentido de usar el editor como herramienta de edición; no se documenta function calling general.
- No se documentan modo de pensamiento, razonamiento multi-paso autónomo, visión, audio ni capacidades multilingües.
- Capacidades de razonamiento y matemáticas no evaluadas ni documentadas en este repositorio.

## Casos de uso
- Edición quirúrgica de ficheros grandes en agentes de código: el adaptador emite prefijo y sufijo en lugar del contenido completo, lo que reduce la salida frente a reescribir el fichero entero en un flujo tipo OpenHands.
- Piloto de reducción de tokens en tareas SWE: uso experimental para medir el coste de salida de ediciones en repositorios, siempre que la herramienta de edición valide que los delimitadores son únicos.
- Investigación académica sobre ediciones comprimidas: sirve como referencia reproducible (paso 10, rango 32, 40 ejemplos) para comparar esquemas de edición por delimitadores frente a reescritura completa.
- Integración en pipelines de agentes con restricción de contexto: el límite de 8.192 tokens en entrenamiento sugiere uso en ventanas moderadas, no en repositorios completos volcados al prompt.
- Reanudación de entrenamiento como experimento: los pesos permiten iniciar un nuevo optimizador en Tinker para iterar sobre el enfoque, aunque no se conservan los momentos de Adam.
- Análisis offline de ahorro de tokens: reconvertir trayectorias OpenHands al formato prefijo/sufijo para estimar reducción de salida, con la advertencia de que no mide rendimiento en vivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo menciona un piloto con tareas de terminal en el que no se observaron llamadas comprimidas con éxito, además de un análisis separado de trayectorias Pi con ahorro de tokens en modo offline que no valida el comportamiento en vivo del adaptador.

## Requisitos de hardware
- VRAM para inferencia: no disponible en el repositorio; el adaptador ocupa 1,5 GB de repo con safetensors, y el consumo real depende del modelo base Inkling-2-Mini, cuyo tamaño no se detalla en la información proporcionada.
- GPU recomendadas: no disponibles; el uso de Tinker como servicio externo evita especificar hardware local de entrenamiento o inferencia.
- Ejecución en GPU de consumo: no se puede confirmar sin conocerse el tamaño del modelo base y sin existir exportación a GGUF u otros formatos cuantizados.
- Despliegue: el flujo documentado es Tinker (`tinker==0.43.0` + `huggingface_hub`), subiendo los pesos externos a un proyecto Tinker y cargando el checkpoint desde `weights.tinker_path`. vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Tamaño | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Edit Tool LLM | Adaptador LoRA sobre Inkling-2-Mini | Solo adaptador (1,5 GB de repo) | 65.536 en base; 8.192 en entrenamiento | no disponible | Sin benchmarks; piloto con 0 llamadas comprimidas exitosas | Solo vía Tinker |
| Modelos de edición de código tipo OpenHands | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos SWE-agent generalistas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada alternativas comparables con datos verificables.

## Limitaciones y advertencias
- Checkpoint experimental: el autor indica que un piloto con tareas de terminal no observó llamadas comprimidas con éxito.
- El análisis de ahorro de tokens es offline y no establece el rendimiento en vivo del adaptador.
- No incluye el modelo base ni el estado del optimizador; cargar los pesos exige acceso a un modelo base Inkling compatible en Tinker.
- Reanudar el entrenamiento desde estos ficheros reinicia el optimizador; los momentos de Adam no se distribuyen.
- El entrenamiento es muy pequeño: 40 ejemplos distintos y 10 pasos, lo que limita la generalización.
- No se documenta licencia del adaptador, lo que impide confirmar el uso comercial; solo el dataset fuente es CC BY 4.0.
- No se documentan cuantizaciones, idiomas soportados ni benchmarks.
- Riesgo de ambigüedad en los delimitadores: si la implementación del editor no rechaza coincidencias múltiples, la edición puede aplicarse en el tramo incorrecto.
- Riesgo de alucinación de prefijos y sufijos en ficheros fuera de la distribución de entrenamiento.
- No debe presentarse como sustitución de un modelo de código generalista: su ámbito es una tarea concreta de edición.

## Enlaces
- Hugging Face: https://huggingface.co/hanspeterlyngsoeraaschoujensen/edit-tool-llm
- Dataset de entrenamiento: https://huggingface.co/datasets/hanspeterlyngsoeraaschoujensen/swerebench-openhands-100m-max64k
- Dataset origen: https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- Guía de checkpoints de Tinker: https://tinker-docs.thinkingmachines.ai/tinker/howto/checkpoints/#upload-weights
