# Eason-nuo/Memory-PFN

## Resumen

Memory-PFN es un conjunto de checkpoints preentrenados que acompanan al trabajo "Memory-PFN: Learning to Read Neural Memory In Context for Large Language Models", desarrollado por el autor Eason-nuo (con codigo alojado en la organizacion HKUST-KnowComp). No es un modelo de lenguaje completo, sino un componente de lectura de memoria neuronal: pequenos modulos "reader" entrenados como Prior-Data Fitted Networks (PFN) que aprenden a interpretar y explotar un almacen de memoria neural en contexto para modelos como GPT-2 Large y Mistral-7B.

El problema que aborda es la gestion de memoria de largo plazo en LLMs sin reentrenar el modelo base. En lugar de ampliar la ventana de contexto o hacer fine-tuning, Memory-PFN introduce un lector entrenado que, dado un datastore de memoria y una consulta, extrae la informacion relevante. Los readers son muy pequenos (entre 29,9M y 53,7M de parametros entrenables) frente al modelo base que acompanan, lo que reduce el coste de adaptacion.

La relevancia actual radica en que propone un enfoque de "aprendizaje en contexto" para memoria, con variantes agnosticas al vocabulario (Memory-PFN-Universe) que funcionan sobre varios LLM (Mistral-7B, Llama-2-7B, Yi-1.5-6B) mediante rotacion ortogonal. El repositorio ocupa 2,3 GB e incluye pesos en formato PyTorch (`.pt`), no safetensors ni GGUF. La informacion publica disponible es limitada: no hay datos de benchmarks, idiomas ni pipeline declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prior-Data Fitted Network (PFN) como modulo "reader" de memoria neuronal sobre un LLM base; incluye compuerta AdaptiveGate |
| Parametros totales | Variable por checkpoint: 29,9M (reader para gpt2-large), 53,7M (reader para Mistral-7B), 47,4M (Memory-PFN-Universe). El modelo base no se incluye |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (los modelos base asociados son multilingues en distinto grado, pero no se declara para Memory-PFN) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), con `manifest.json` de hashes y configuraciones |

## Arquitectura y entrenamiento

Memory-PFN se compone de modulos reader entrenados como Prior-Data Fitted Networks: redes que aprenden a resolver una tarea (en este caso, leer un datastore de memoria) a partir de ejemplos en contexto, sin actualizar los pesos del LLM base. Cada checkpoint se asocia a un modelo base concreto: `memory-pfn-gpt2-large.pt` (reader de 29,9M entrenado sobre WikiText-103 con GPT-2 Large), `memory-pfn-mistral-7b.pt` (reader de 53,7M para Mistral-7B-v0.3) y las variantes `memory-pfn-universe-1llm.pt` y `memory-pfn-universe-3llm.pt` (47,4M, agnosticas al vocabulario).

Una innovacion destacable es el uso de una compuerta `AdaptiveGate` que combina la informacion de memoria con la representacion del modelo base. El checkpoint de GPT-2 Large incorpora una compuerta de 7 caracteristicas, mientras que el de Mistral-7B tiene una version calibrada de dos capas con activacion SiLU. Las variantes Universe aplican rotacion ortogonal para desacoplar el lector del vocabulario del modelo, permitiendo entrenarlo conjuntamente sobre Mistral-7B, Llama-2-7B y Yi-1.5-6B. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Lectura de memoria neuronal en contexto: dado un datastore de memoria y una consulta, el reader extrae y condiciona la informacion relevante para el LLM base.
- Aprendizaje en contexto sin reentrenar el modelo base: los pesos del LLM permanecen congelados; solo se entrena el reader.
- Compatibilidad con multiples modelos base: GPT-2 Large, Mistral-7B-v0.3, y en las variantes Universe, Llama-2-7B y Yi-1.5-6B.
- Agnosticismo al vocabulario mediante rotacion ortogonal en Memory-PFN-Universe.
- Calibracion de la mezcla memoria-contexto mediante AdaptiveGate.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Aumento de memoria de largo plazo en asistentes sobre Mistral-7B: se desplegaria `memory-pfn-mistral-7b.pt` junto con un datastore de hechos o historial, permitiendo al modelo recuperar informacion persistente sin ampliar la ventana de contexto.
- Experimentacion academica en PFN e in-context learning: el reader de GPT-2 Large entrenado sobre WikiText-103 sirve como banco de pruebas reproducible para estudiar como un PFN lee memoria neuronal.
- Investigacion en adaptacion agnostica al vocabulario: `memory-pfn-universe-3llm.pt` permite evaluar un mismo lector sobre Mistral-7B, Llama-2-7B y Yi-1.5-6B, util para estudiar transferencia entre arquitecturas.
- Prototipado de sistemas de memoria para LLM en entornos de investigacion: al ser modulos pequenos (29,9M-53,7M parametros), el coste de almacenamiento y carga es bajo frente al modelo base.
- Estudio de mecanismos de compuerta: la AdaptiveGate calibrada permite analizar como se pondera la informacion de memoria frente a la del contexto nativo.
- Reproduccion de resultados del paper: los checkpoints oficiales con hashes en `manifest.json` permiten replicar las evaluaciones descritas en las secciones 5.1 a 5.4 del trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los readers son pequenos (29,9M-53,7M parametros, del orden de 0,1-0,2 GB en fp32), pero requieren cargar el LLM base asociado (GPT-2 Large ~1,5 GB, Mistral-7B ~14 GB en fp16) y el datastore de memoria.
- GPU recomendadas: no disponible en la informacion. Por el tamano del modelo base Mistral-7B, una GPU con al menos 16-24 GB de VRAM resulta razonable, pero no se confirma en la documentacion.
- Cabe en GPU consumer: probablemente si para GPT-2 Large; para Mistral-7B depende de la VRAM y del datastore, sin datos confirmados.
- Opciones de despliegue: la model card solo referencia el repositorio de GitHub para instalacion y scripts de evaluacion; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Memory-PFN no es un LLM generativo comparable directamente con modelos de su misma categoria; es un componente de memoria para LLMs. No se dispone de datos de benchmarks ni de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: requiere un LLM base (GPT-2 Large, Mistral-7B-v0.3, Llama-2-7B o Yi-1.5-6B) y un datastore de memoria preparado para funcionar.
- Cada checkpoint esta ligado a un modelo base concreto; usar un reader con otro modelo no esta garantizado salvo en las variantes Universe.
- Ausencia de datos de benchmarks, idiomas y contexto: no se puede evaluar su rendimiento real ni su calidad multilingue a partir de la informacion disponible.
- Riesgo de alucinacion: no documentado, pero al condicionar la generacion de un LLM subyacente hereda los riesgos de este.
- Sesgos: no documentados; dependen en gran medida del modelo base y del datastore de memoria empleado.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las licencias de los modelos base asociados (Mistral-7B, Llama-2-7B, Yi-1.5-6B), que pueden tener restricciones propias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema limitado y poca validacion externa.
- Formato de pesos `.pt` cargado con `weights_only=False`: requiere confiar en el origen del checkpoint por motivos de seguridad al deserializar.

## Enlaces

- Hugging Face: https://huggingface.co/Eason-nuo/Memory-PFN
- Codigo (GitHub): https://github.com/HKUST-KnowComp/Memory-PFN
