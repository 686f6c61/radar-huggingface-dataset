# dlhocker/aerial_classification

## Resumen

`dlhocker/aerial_classification` es un ajuste fino (fine-tuning) supervisado del modelo `google/gemma-4-E2B-it`, publicado por el usuario dlhocker en Hugging Face. A pesar del nombre, que sugiere una tarea de clasificación de imagenes aereas, la model card no documenta ninguna tarea de vision ni clasificacion: se trata de un modelo de generacion de texto entrenado con SFT (supervised fine-tuning) mediante la libreria TRL. El repositorio ocupa 11,3 GB y los pesos estan en formato safetensors.

El modelo hereda la arquitectura y el conocimiento del modelo base de Google, del que no se proporcionan especificaciones tecnicas en la informacion disponible (parametros, contexto, idiomas). No se han publicado datos sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni los hiperparametros del ajuste.

La relevancia de esta ficha es limitada: se trata de un modelo sin descargas ni likes, sin benchmarks publicados y sin documentacion tecnica sustancial. Resulta util unicamente como ejemplo de pipeline de SFT con TRL o para quien necesite evaluar el resultado de un ajuste concreto sobre Gemma 4 E2B, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base google/gemma-4-E2B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF documentadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se sabe que es un ajuste fino de `google/gemma-4-E2B-it` realizado con TRL 1.14.1, Transformers 5.12.1, PyTorch 2.11.0, Datasets 5.0.1 y Tokenizers 0.22.2. El metodo de entrenamiento declarado es SFT (supervised fine-tuning), sin que se documenten RLHF, DPO ni otras etapas posteriores.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, la longitud de las secuencias ni los hiperparametros (learning rate, batch size, epochs). Tampoco se indica si se congelaron capas o si se entreno el modelo completo. La unica innovacion tecnica reseñable es el uso del stack TRL/Transformers de ultima generacion, pero no hay detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto conversacional: el ejemplo de la model card usa el pipeline `text-generation` con formato de chat (`role`/`content`), lo que indica soporte de plantillas de chat heredadas del modelo base.
- Razonamiento y respuesta a preguntas abiertas: el ejemplo de uso plantea una pregunta hipotetica, lo que sugiere capacidad de generar respuestas argumentadas, aunque no hay evaluacion que lo respalde.
- Herencia de capacidades del modelo base: al ser un fine-tuning de `google/gemma-4-E2B-it`, se presume que conserva las capacidades del modelo original, pero no se documenta ninguna.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible; el nombre "aerial_classification" sugiere vision, pero la model card no lo confirma ni lo documenta.

## Casos de uso

- Evaluacion de pipelines de SFT con TRL: el modelo sirve como referencia para reproducir un ajuste fino con TRL 1.14.1 y Transformers 5.12.1, comparando el resultado con el modelo base.
- Pruebas de generacion de texto conversacional: se puede cargar con `pipeline("text-generation", ...)` y `device_map="auto"` para validar el formato de chat heredado de Gemma.
- Experimentacion academica sobre fine-tuning de modelos pequeños: util para estudiar como cambia el comportamiento de un modelo base tras un SFT sin datos documentados.
- Prototipado rapido de asistentes conversacionales: el ejemplo de la model card (pregunta hipotetica sobre viajes en el tiempo) muestra un uso de chat abierto, adecuado para demos internas.
- Base para nuevos ajustes: al estar en safetensors y ser compatible con Transformers, puede servir como punto de partida para otros fine-tunings, aunque sin garantias de calidad.
- Analisis de reproducibilidad: util para investigadores que estudien la trazabilidad de modelos publicados sin documentacion, comparando el repo con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo pesa 11,3 GB en safetensors, lo que sugiere que en precision completa (fp16/bf16) requiere del orden de 11-12 GB de VRAM solo para los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible; por tamano del repo, una GPU con 16-24 GB (RTX 4090, A10G, L4) seria el minimo razonable en fp16, y A100/H100 para mayor throughput.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) en fp16; en GPUs de 8-12 GB requeriria cuantizacion, que no esta documentada.
- Opciones de despliegue: Transformers (confirmado por la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados ni se han publicado pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dlhocker/aerial_classification | no disponible | no disponible | sin benchmarks | no disponible | Hugging Face, 0 descargas |
| google/gemma-4-E2B-it (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se especifican parametros, contexto, dataset ni hiperparametros, lo que impide evaluar su calidad.
- Nombre engañoso: "aerial_classification" sugiere una tarea de clasificacion de imagenes aereas, pero la model card solo documenta generacion de texto; no hay evidencia de capacidades de vision.
- Riesgo de alucinacion: al ser un SFT sin datos de evaluacion publicados, no hay garantia de fidelidad factual; el ejemplo de la model card es una pregunta hipotetica sin respuesta verificable.
- Sesgos conocidos: no documentados; se heredarian los del modelo base, que tampoco se detallan.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la model card indica "licence: license" sin especificar; no se puede confirmar el uso comercial. Ademas, al derivar de Gemma, podrian aplicar los terminos de la licencia de Gemma, no verificados aqui.
- Caveat para produccion: sin benchmarks, sin descargas y sin mantenimiento documentado, no es recomendable para entornos productivos.
- Fecha de creacion futura (2026-12-01) en los metadatos: conviene verificar la autenticidad y el estado del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/dlhocker/aerial_classification
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio TRL: https://github.com/huggingface/trl
- Paper de TRL (citado en la model card): von Werra et al., "TRL: Transformers Reinforcement Learning", 2020, licencia Apache-2.0.
