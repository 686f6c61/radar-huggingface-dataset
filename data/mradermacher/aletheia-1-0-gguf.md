# mradermacher/Aletheia-1.0-GGUF

## Resumen

Aletheia-1.0-GGUF es la distribucion en formato GGUF del modelo Openwist/Aletheia-1.0, un modelo conversacional de tipo asistente afinado mediante LoRA sobre una base y posteriormente fusionado (merged). La cuantizacion la realiza mradermacher, un publicador habitual de versiones GGUF de modelos abiertos, y esta pensada para su uso con llama.cpp y derivados como Ollama o LM Studio.

El modelo cuenta con 1.170.340.608 parametros (aproximadamente 1,17 mil millones), lo que lo situa en la gama de modelos pequenos aptos para inferencia en hardware de consumo. El repositorio GGUF ocupa 10,6 GB en total, aunque cada cuantizacion individual ocupa entre 0,6 GB (Q2_K) y 2,4 GB (f16), lo que permite desplegarlo en GPUs con poca VRAM o incluso en CPU.

La relevancia de esta ficha radica en que el modelo original esta etiquetado con la licencia lfm1.0 (Liquid Foundation Model) y esta orientado a conversacion en ingles. Se trata de una distribucion derivada: el autor de la cuantizacion no aporta informacion adicional sobre arquitectura, entrenamiento o evaluacion, por lo que muchos datos tecnicos deben considerarse no disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer conversacional, segun tags) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (otra, con enlace a LICENSE) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los tags indican que se trata de un modelo de tipo transformer para uso conversacional, afinado mediante LoRA (tag `lora`) y posteriormente fusionado (tag `merged`) sobre el modelo Openwist/Aletheia-1.0. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion estatica realizado por mradermacher, que genera 12 variantes GGUF con distintos niveles de compresion. El autor indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de publicar la model card, y que las cuantizaciones IQ suelen ser preferibles frente a cuantizaciones no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a tareas de asistente.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Capacidad de razonamiento y respuesta a instrucciones, segun la naturaleza del modelo afinado como asistente.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en un equipo personal mediante llama.cpp u Ollama y gestionar conversaciones multi-turno en ingles, con un peso de cuantizacion Q4_K_M de 0,8 GB que cabe en cualquier GPU moderna.
- Prototipado rapido de chatbots: gracias a su tamano reducido y a la disponibilidad de cuantizaciones ligeras, permite iterar sobre prompts y flujos conversacionales sin necesidad de infraestructura dedicada.
- Inferencia en CPU o dispositivos de borde: las variantes Q2_K y Q3_K permiten ejecutar el modelo en entornos sin GPU, util para demos o pruebas de concepto.
- Filtrado y clasificacion de texto: al ser un modelo de 1,17 mil millones de parametros, puede emplearse en tareas de etiquetado o resumen de documentos cortos en ingles con baja latencia.
- Educacion e investigacion: sirve como caso de estudio de un modelo pequeno afinado con LoRA y fusionado, util para experimentar con tecnicas de cuantizacion y despliegue.
- Integracion en pipelines de generacion aumentada (RAG): puede combinarse con un recuperador para responder preguntas sobre documentacion en ingles, siempre que la ventana de contexto del modelo lo permita (dato no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB (Q2_K) hasta 2,4 GB (f16), mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) para las cuantizaciones Q4 a Q8; A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Aletheia-1.0-GGUF | 1,17 B | no disponible | lfm1.0 | GGUF |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo pequeno afinado sobre una base no identificada, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: elevado en modelos de este tamano, especialmente en tareas de conocimiento factual o razonamiento complejo.
- Limitaciones de contexto o idioma: el modelo esta orientado al ingles; la longitud de contexto no esta documentada, lo que supone un riesgo para aplicaciones que requieran ventanas largas.
- Restricciones de licencia: la licencia lfm1.0 (Liquid Foundation Model) puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE del modelo base antes de desplegarlo en produccion.
- Caveat de produccion: al tratarse de una cuantizacion derivada, la calidad puede degradarse respecto al modelo original, especialmente en las variantes Q2_K y Q3_K; se recomienda validar con datos propios antes de usar en entornos reales.
- Falta de documentacion: no se dispone de informacion sobre arquitectura, datos de entrenamiento ni evaluacion, lo que dificulta estimar su rendimiento real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aletheia-1.0-GGUF
- Modelo base: https://huggingface.co/Openwist/Aletheia-1.0
- Pagina de descargas del autor: https://hf.tst.eu/model#Aletheia-1.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
