# Jalileus/qwen35-0.8b-toolcall-lora

## Resumen

Jalileus/qwen35-0.8b-toolcall-lora es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario Jalileus, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base Qwen/Qwen3.5-0.8B. No se trata de un modelo completo, sino de un conjunto de pesos de adaptador que deben cargarse junto al modelo base para su uso. El nombre sugiere un ajuste orientado a tool calling (llamada a funciones o herramientas), aunque la model card no lo confirma de forma explicita.

El adaptador se distribuye en formato safetensors con la libreria PEFT (version 0.22.0) y un tamano de repositorio de aproximadamente 0,1 GB, coherente con la naturaleza compacta de un LoRA sobre un modelo de 0,8 mil millones de parametros. El modelo base pertenece a la familia Qwen3.5, desarrollada por Alibaba, aunque los detalles concretos de arquitectura y contexto del modelo base no se detallan en la informacion disponible.

La relevancia de esta ficha es limitada por la escasez de documentacion: la model card es una plantilla sin rellenar (con multiples marcadores "[More Information Needed]"), no hay descargas ni likes, y no se han publicado resultados de evaluacion. Aun asi, resulta un ejemplo representativo de adaptadores ligeros para tareas especificas de agentes sobre modelos pequenos, un patron cada vez mas comun en despliegues con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Qwen/Qwen3.5-0.8B); rango y modulos objetivo no disponibles |
| Parametros totales | No disponible para el adaptador; modelo base de 0,8 mil millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantizacion del base no se especifica) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria TRL y PEFT 0.22.0 sobre el modelo base Qwen/Qwen3.5-0.8B. La tecnica LoRA congela los pesos del modelo base e inserta matrices de baja dimension en determinadas capas, lo que reduce drasticamente el numero de parametros entrenables y el coste de almacenamiento (0,1 GB en este caso frente al peso completo del modelo base). El nombre del repositorio indica un ajuste orientado a tool calling, aunque no se especifican el conjunto de datos, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO.

La model card no aporta informacion sobre hiperparametros (rango del LoRA, alpha, modulos objetivo, tasa de aprendizaje, precision de entrenamiento), regimen de entrenamiento ni infraestructura utilizada. Tampoco se detalla si el adaptador modifica las capas de atencion, las capas MLP o ambas. Toda esta informacion figura como "no disponible" en la documentacion publicada.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y la pipeline `text-generation`.
- Ajuste especifico orientado a tool calling / function calling, inferido del nombre del repositorio (no confirmado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el proposito declarado en el nombre apunta a este uso.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Razonamiento, codigo y matematicas: no documentados para este adaptador; dependen del modelo base.

## Casos de uso

- Prototipado de agentes con llamada a herramientas: el adaptador puede cargarse sobre Qwen3.5-0.8B para experimentar con flujos de function calling en entornos de bajo coste, dado el reducido tamano del modelo base y del adaptador.
- Integracion en pipelines de CI/CD para pruebas de herramientas: al ser un LoRA ligero (0,1 GB), permite iterar rapidamente sobre versiones del adaptador sin reinstalar el modelo base completo.
- Despliegue en entornos con recursos limitados: un modelo de 0,8B con un adaptador de 0,1 GB puede ejecutarse en GPUs consumer o incluso en CPU, lo que facilita pruebas locales de agentes.
- Experimentacion academica con SFT y PEFT: sirve como ejemplo reproducible de fine-tuning con TRL y PEFT para investigadores que estudien adaptadores de bajo rango.
- Evaluacion comparativa de adaptadores: util para medir el impacto de un ajuste especifico de tool calling frente al modelo base sin ajustar en tareas de invocacion de funciones.
- Base para futuros fine-tunings: el adaptador puede combinarse o servir de punto de partida para otros ajustes sobre el mismo modelo base en tareas de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo base de 0,8B en precision FP16 se estiman aproximadamente 1,6 GB solo de pesos, a los que se suman el adaptador (0,1 GB) y el overhead de activaciones y cache KV.
- GPU recomendadas: no disponibles en la documentacion; por tamano, el modelo base es compatible con GPUs consumer de gama media y alta (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y con GPUs de datacenter (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPUs con 4 GB o mas de VRAM, aunque no se confirma oficialmente.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el base); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Jalileus/qwen35-0.8b-toolcall-lora | Adaptador sobre base de 0,8B | No disponible | No disponible | Safetensors (LoRA) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Otros adaptadores LoRA de tool calling sobre modelos pequenos | Variable | Variable | Variable | Safetensors (LoRA) | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card es una plantilla sin completar: no hay informacion sobre sesgos, riesgos, datos de entrenamiento ni evaluacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos (0,8B), especialmente en tareas de razonamiento complejo o tool calling con esquemas estrictos.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base; es imprescindible verificar la licencia de Qwen/Qwen3.5-0.8B por separado.
- Idiomas soportados no documentados; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no especificada; depende del modelo base y de la configuracion de carga.
- Sin descargas ni likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- El adaptador debe cargarse junto al modelo base exacto (Qwen/Qwen3.5-0.8B); incompatibilidades de version de PEFT o Transformers pueden impedir la carga.
- No se han publicado resultados de evaluacion, por lo que no se puede verificar la eficacia del ajuste en tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Jalileus/qwen35-0.8b-toolcall-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact#compute
