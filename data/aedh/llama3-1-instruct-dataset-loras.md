# aedh/llama3.1-instruct-dataset-loras

## Resumen

Este repositorio no contiene un modelo fundacional, sino un conjunto de ocho adaptadores LoRA entrenados a partir de `unsloth/Meta-Llama-3.1-8B-Instruct`, uno por cada condicion de dataset, junto con mediciones a nivel de neurona del efecto de dichos adaptadores sobre las proyecciones MLP del modelo base. Lo publica el usuario `aedh` y forma parte del proyecto Neuron Community Mapping, orientado a estudiar como la adaptacion condicionada por datos modifica circuitos internos concretos del transformer.

Cada adaptador se entreno durante solo 20 pasos como adaptacion exploratoria, por lo que su proposito es experimental y de analisis, no de despliegue en produccion. El interes tecnico reside en los ficheros `lora_neuron_changes.csv` y `lora_neuron_changes_directional.csv`, que registran magnitudes L2 por neurona y similitudes coseno direccionales entre adaptadores en las proyecciones `gate_proj`, `up_proj` y `down_proj` de los 32 bloques del modelo base (458.752 posiciones de neurona MLP locales).

El repo ocupa 4,3 GB y contiene pesos en formato `safetensors` (adaptadores PEFT) mas ficheros de tokenizer y metadatos por dataset. La relevancia actual es metodologica: ofrece un protocolo reproducible para mapear comunidades de neuronas inducidas por datos, aplicable a estudios de interpretabilidad y a la seleccion de adaptadores especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptadores LoRA (PEFT) |
| Parametros totales | 8.000 millones en el modelo base; parametros de los adaptadores no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (adaptadores en safetensors; el base admite cuantizacion, no especificada aqui) |
| Idiomas soportados | No disponibles |
| Licencia | Sujeta a Llama 3.1 Community License y a los terminos de los datasets de origen; no se indica licencia propia del repo |
| Formato de pesos | safetensors (adaptadores PEFT) |
| Directorios de adaptadores | 8, uno por condicion de dataset |
| Pasos de entrenamiento | 20 por adaptador |
| Posiciones de neurona MLP analizadas | 458.752 (32 bloques, gate/up/down) |

## Arquitectura y entrenamiento

El modelo base es `unsloth/Meta-Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parametros con 32 bloques y proyecciones MLP de tipo SwiGLU (`gate_proj`, `up_proj`, `down_proj`). Sobre el se entrenan ocho adaptadores LoRA de bajo rango, uno por dataset, mediante el notebook `llama3_1_instruct_streaming_lora.ipynb`, con 20 pasos de entrenamiento por condicion. Los datasets empleados son: `Modotte/CodeX-7M-Non-Thinking`, `Modotte/MathX-5M`, `Post-training-Data-Flywheel/AutoIF-instruct-61k-with-funcs`, `a-m-team/AM-Thinking-v1-Distilled`, `agentlans/text-to-json`, `allenai/WildChat-4.8M`, `lmsys/lmsys-chat-1m` y `open-thoughts/AgentTrove`.

La innovacion tecnica no esta en el entrenamiento (deliberadamente minimo) sino en el analisis posterior. El notebook `extract_lora_neuron_changes.ipynb` reconstruye las actualizaciones LoRA efectivas y escaladas y mide magnitudes L2 por neurona en las filas de `gate_proj`/`up_proj` y columnas de `down_proj`, con ocho comprobaciones estructurales y de validacion de datos superadas. El notebook `expand_lora_directional_similarity.ipynb` calcula la similitud coseno entre los vectores de actualizacion de la misma posicion de neurona para los 28 pares de adaptadores, por separado en cada proyeccion. El mapeo de relevancia de tarea y el descubrimiento de comunidades de neuronas a profundidad completa se documentan en el repositorio de GitHub del proyecto, no en este repo.

## Capacidades

- Adaptacion condicionada por dataset: cada adaptador especializa el modelo base hacia un dominio concreto (codigo, matematicas, instrucciones con funciones, razonamiento destilado, text-to-JSON, chat abierto, agentes).
- Analisis de interpretabilidad: magnitudes por neurona y similitudes direccionales entre adaptadores en las tres proyecciones MLP.
- Reproducibilidad: notebooks y `dataset_metadata.json` por adaptador con dataset de origen, split, pasos y metadatos de ejecucion.
- Generacion de texto, razonamiento, codigo y matematicas: heredadas del modelo base, no evaluadas en este repo.
- Tool calling / function calling: potencialmente soportado por el base y por el adaptador de `AutoIF-instruct-61k-with-funcs`, sin resultados publicados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: uno de los datasets es `AM-Thinking-v1-Distilled`, pero no se documenta un modo thinking operativo.

## Casos de uso

- Estudio de interpretabilidad mecanistica: usar `lora_neuron_changes.csv` para localizar neuronas MLP cuya actualizacion efectiva es mayor bajo una condicion de datos y comparar su distribucion entre bloques.
- Analisis de especializacion por dominio: comparar `lora_neuron_changes_directional.csv` entre los adaptadores de codigo (`CodeX-7M`) y matematicas (`MathX-5M`) para medir si sus direcciones de actualizacion convergen en las mismas neuronas.
- Investigacion de comunidades de neuronas: alimentar las magnitudes y similitudes al pipeline de Neuron Community Mapping para agrupar neuronas funcionalmente relacionadas.
- Seleccion de adaptadores para fine-tuning: usar los resultados como linea base antes de entrenar adaptadores con mas pasos, verificando que el protocolo de 20 pasos produce senales medibles.
- Docencia y replicacion metodologica: los notebooks permiten reproducir el flujo completo (entrenamiento streaming, extraccion de actualizaciones, similitud direccional) en un entorno con una GPU.
- Validacion de pipelines PEFT: los ocho directorios con tokenizer y metadatos sirven para probar carga, fusion y evaluacion de adaptadores en frameworks como PEFT o vLLM.
- Analisis de datos de instruccion: comparar adaptadores entrenados con datasets de chat (`WildChat-4.8M`, `lmsys-chat-1m`) frente a datasets de agentes (`AgentTrove`) para estudiar diferencias de huella neuronal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores; el modelo base de 8.000 millones requiere aproximadamente 16 GB en FP16/BF16, unos 8-10 GB en cuantizacion de 8 bits y unos 5-6 GB en 4 bits (estimaciones estandar para Llama 3.1 8B, no publicadas en el repo).
- GPU recomendadas: no especificadas; el entrenamiento de 20 pasos con LoRA sobre un 8B es viable en GPU consumer de gama alta (RTX 4090, 24 GB) con cuantizacion o en A100/H100 para mayor margen.
- Cabe en GPU consumer: si, con cuantizacion, en tarjetas de 12-24 GB; no confirmado por el autor.
- Opciones de despliegue: carga de adaptadores via PEFT sobre el base; despliegue del base con vLLM, llama.cpp, Ollama o TGI, aplicando el adaptador cuando el framework lo soporte. No documentado en el repo.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repo completo ocupa 4,3 GB.

## Comparativa con modelos similares

| Aspecto | Este repo (LoRA sobre Llama 3.1 8B Instruct) | Llama 3.1 8B Instruct (base) | Adaptadores LoRA especializados tipicos |
|---|---|---|---|
| Parametros | 8.000 M base + adaptadores LoRA | 8.000 M | 8.000 M base + adaptadores |
| Contexto | No disponible (heredado del base) | 128.000 tokens (segun especificaciones del base) | Variable |
| Proposito | Analisis de neuronas MLP por dataset | Generacion general e instrucciones | Especializacion de dominio |
| Entrenamiento | 20 pasos por adaptador, 8 datasets | Preentrenamiento + instruccion + RLHF | Cientos a miles de pasos |
| Licencia | Llama 3.1 Community License + terminos de datasets | Llama 3.1 Community License | Variable |
| Disponibilidad | Hugging Face, 4,3 GB | Hugging Face y amplia distribucion | Variable |

No se dispone de modelos comparables con el mismo objetivo de analisis neuronal en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento exploratorio de solo 20 pasos: los adaptadores no estan pensados para uso en produccion ni para tareas de dominio reales.
- No se han publicado evaluaciones de calidad, benchmarks ni metricas de rendimiento.
- Licencia no explicitada en el repo: el uso queda sujeto a la Llama 3.1 Community License y a los terminos de cada dataset de origen, que pueden restringir el uso comercial.
- Riesgo de alucinacion: inherente al modelo base; no evaluado en este repo.
- Idiomas soportados no documentados.
- Las similitudes direccionales comparan direcciones de actualizacion, no son puntuaciones de similitud neurona-neurona; interpretarlas como tales seria incorrecto.
- El mapeo de relevancia de tarea y el descubrimiento de comunidades a profundidad completa no estan incluidos como ficheros en este repo.
- El repositorio mezcla pesos de adaptadores con datos de analisis en CSV; hay que separar ambos usos al integrarlo en pipelines.
- Fecha de creacion y actualizacion del repo (diciembre de 2026) y ausencia de descargas indican un proyecto muy reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aedh/llama3.1-instruct-dataset-loras
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct
- Proyecto Neuron Community Mapping (GitHub): enlace no disponible en la informacion proporcionada
- Datasets de origen: `Modotte/CodeX-7M-Non-Thinking`, `Modotte/MathX-5M`, `Post-training-Data-Flywheel/AutoIF-instruct-61k-with-funcs`, `a-m-team/AM-Thinking-v1-Distilled`, `agentlans/text-to-json`, `allenai/WildChat-4.8M`, `lmsys/lmsys-chat-1m`, `open-thoughts/AgentTrove` (todos en Hugging Face)
