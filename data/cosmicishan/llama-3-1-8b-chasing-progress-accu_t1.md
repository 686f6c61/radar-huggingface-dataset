# cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t1

## Resumen

Llama-3.1-8B-Chasing-Progress-accu_t1 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.1-8B, publicado por el usuario cosmicishan en Hugging Face. El modelo está especializado en tareas de planificación formal mediante PDDL (Planning Domain Definition Language), según indican las etiquetas del repositorio, y se distribuye bajo la licencia llama3.1 con acceso restringido (gated). El repositorio tiene un tamaño de 16,1 GB y ha registrado 2 descargas y 0 likes en el momento de la consulta.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.1 8B, con aproximadamente 8 mil millones de parámetros, aunque los metadatos de safetensors del repositorio declaran un valor anómalo de 266.240 parámetros totales que no se corresponde con el modelo base. Esta discrepancia sugiere un fallo en la indexación de los pesos o un formato de serialización atípico, por lo que debe tratarse con cautela.

La relevancia de este modelo radica en su orientación a la generación de planes PDDL, una tarea de razonamiento estructurado poco frecuente en los fine-tunes convencionales. El identificador del repositorio hace referencia al paper arXiv:2412.10675, lo que vincula el ajuste a una línea de investigación sobre planificación con modelos de lenguaje. No obstante, la información pública disponible es muy escasa y no se documentan detalles de entrenamiento, datos ni resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8B (modelo base); 266.240 declarados en safetensors (dato inconsistente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama 3.1 8B: 128.000 tokens, no confirmada en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.1-8B |
| Tamano del repositorio | 16,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en Llama 3.1 8B, un transformer decoder-only con atención por ventanas deslizantes y atención global en capas alternas, orientado a generación de texto autoregresiva. El ajuste fino se ha realizado sobre esta arquitectura, pero la model card pública no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT supervisado. Las etiquetas del repositorio mencionan PDDL y planificación, lo que sugiere que el corpus de ajuste contiene problemas de planificación formal y sus soluciones en formato PDDL, pero no se aporta documentación al respecto.

No se ha publicado información sobre innovaciones técnicas específicas del ajuste, como decodificación especulativa, atención lineal o modos de razonamiento extendido. El identificador del modelo incluye el sufijo "accu_t1", que podría referirse a una variante de precisión o a un checkpoint intermedio, pero no se explica en la información disponible.

## Capacidades

- Generación de texto en inglés y otros idiomas, heredada del modelo base Llama 3.1 8B.
- Generación de planes en formato PDDL, según las etiquetas del repositorio (pddl, planning).
- Razonamiento multi-paso orientado a tareas de planificación.
- Conversación multi-turno (etiqueta conversational).
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento extendido (thinking): no confirmado.

## Casos de uso

- Generación de planes PDDL para dominios de planificación clásica: el modelo puede producir archivos de problema y plan a partir de una descripción en lenguaje natural, útil en investigación sobre planificación automática y en la integración con planificadores como Fast Downward.
- Asistencia en la definición de dominios PDDL: dado un conjunto de predicados y acciones, el modelo puede ayudar a redactar el dominio formal, reduciendo el esfuerzo manual en proyectos de IA simbólica.
- Educacion en planificacion automatica: el modelo puede explicar y generar ejemplos de dominios y problemas PDDL para cursos de inteligencia artificial, aunque requiere validación humana por el riesgo de alucinación.
- Prototipado de agentes que combinan razonamiento en lenguaje natural con planificación formal: el modelo puede actuar como generador de borradores de planes que luego se validan con un planificador determinista.
- Investigacion en neuro-simbolico: el ajuste permite experimentar con la conexión entre modelos de lenguaje y solucionadores simbólicos, comparando la calidad de los planes generados frente a los obtenidos por planificadores clásicos.
- Generacion de benchmarks sinteticos de PDDL: el modelo puede producir variaciones de problemas de planificación para aumentar datasets de evaluación, siempre con revisión posterior.
- Integracion en pipelines de Hugging Face: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio de generación de planes en una arquitectura de microservicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 16 GB para los pesos del modelo base de 8B, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones para el modelo base, no confirmadas para este fine-tune).
- GPU recomendadas: A100 40 GB, H100 80 GB para despliegue en FP16 con contexto largo; RTX 4090 24 GB para FP16 con contexto moderado; RTX 3090 24 GB o RTX 4070 Ti 16 GB para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más de VRAM usando cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (si se generan pesos GGUF, no disponibles en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Especializacion |
|---|---|---|---|---|---|
| Llama-3.1-8B-Chasing-Progress-accu_t1 | 8B (base) | no disponible | llama3.1 | gated | PDDL / planificacion |
| meta-llama/Llama-3.1-8B | 8B | 128.000 tokens | llama3.1 | gated | proposito general |
| Mistral-7B-Instruct | 7B | 32.000 tokens | Apache 2.0 | abierto | proposito general |
| Qwen2.5-7B-Instruct | 7B | 128.000 tokens | Apache 2.0 | abierto | proposito general |

La comparativa se limita al modelo base y a alternativas de tamaño similar, ya que no se dispone de datos de rendimiento del fine-tune. La principal diferencia frente a las alternativas es su especialización declarada en PDDL, aunque no se han publicado evaluaciones que la respalden.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al heredar el modelo base Llama 3.1 8B, es probable que arrastre sesgos similares, pero no se ha verificado.
- Riesgo de alucinación elevado en la generación de PDDL: los planes pueden ser sintácticamente válidos pero semánticamente incorrectos o no ejecutables, por lo que requieren validación con un planificador.
- No se dispone de información sobre el contexto efectivo tras el ajuste fino; el contexto de 128.000 tokens del modelo base puede no haberse preservado.
- Idiomas soportados no documentados; el ajuste podría haber degradado el multilingüismo del modelo base.
- Licencia llama3.1: el uso comercial está sujeto a las condiciones de Meta, que incluyen restricciones para empresas con más de 700 millones de usuarios mensuales y obligaciones de atribución.
- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.
- El dato de parámetros totales en safetensors (266.240) es inconsistente con el modelo base de 8B; podría indicar un problema de serialización o una indexación parcial, lo que debe verificarse antes de usar el modelo en producción.
- No hay información sobre el proceso de entrenamiento ni sobre la calidad de los datos de ajuste, lo que impide evaluar su robustez.
- El repositorio tiene un número muy bajo de descargas (2) y ningún like, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-Chasing-Progress-accu_t1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Paper referenciado en las etiquetas: https://arxiv.org/abs/2412.10675
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
