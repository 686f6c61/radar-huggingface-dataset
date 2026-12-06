# micdun/avg-fp32-halves-v1-r2-chexpert

## Resumen

avg-fp32-halves-v1-r2-chexpert es un modelo de vision-lenguaje derivado de Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. Se trata de un experimento de investigacion centrado en la generacion de informes de radiografias de torax, entrenado sobre el conjunto de datos CheXpert. No es un modelo de proposito general ni un lanzamiento oficial, sino una pieza dentro de una cadena de experimentos de fusion de pesos (weight averaging) que combina varios finetunes densos del modelo base.

El modelo pertenece a la segunda ronda de un experimento de dos rondas. Parte de la media uniforme, tensor a tensor, de tres finetunes de la primera ronda (rexgradient, padchest y chexpert) sobre Qwen2.5-VL-3B-Instruct, y en esta ronda se entrenan unicamente los pesos de las capas FFN (MLP) del decodificador y de los bloques de vision sobre la mitad de CheXpert reservada para la segunda ronda (90.829 filas, disjunta de la primera). El resultado final es la media uniforme de los tres modelos de segunda ronda.

La relevancia es acotada: se trata de un artefacto de investigacion para estudiar tecnicas de merging y ajuste selectivo de capas en modelos multimodales pequenos (3.750 millones de parametros). El autor advierte explicitamente que es un modelo de investigacion y no debe usarse con fines clinicos. No se han publicado resultados de benchmarks ni una model card extensa mas alla de los detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen2.5-VL) |
| Parametros totales | 3.754.622.976 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct: un transformer denso con un codificador de vision y un decodificador de lenguaje, con un modulo de fusion de parches (patch merger) que conecta ambas modalidades. El pipeline declarado es image-text-to-text y se carga con la clase estandar `Qwen2_5_VLForConditionalGeneration` de la libreria transformers.

El entrenamiento de esta segunda ronda congela atencion, normalizaciones, embeddings, la capa de salida y el patch merger, y ajusta solo los pesos FFN (MLP) del decodificador y de los bloques de vision. Se uso 1 epoca con AdamW, learning rate 2e-5, 10 por ciento de warmup, semilla 42, gradient checkpointing y batch efectivo de 192 (2 por GPU x 24 pasos de acumulacion x 4 GPUs). Los pesos entrenables se mantuvieron en float32 como pesos maestros con autocast bf16 en el paso forward/backward, y se convirtieron a bf16 para el modelo guardado. La funcion de perdida fue la cross-entropy lineal fusionada de Liger. Se completaron 474 pasos de optimizador y la perdida de entrenamiento termino en torno a 1,18.

## Capacidades

- Generacion de texto e imagenes: el modelo acepta entrada de imagen y texto y genera texto, orientado a la descripcion de imagenes medicas.
- Generacion de informes de radiografia de torax: capacidad objetivo del ajuste, entrenada sobre CheXpert.
- Razonamiento multimodal basico heredado de Qwen2.5-VL-3B-Instruct.
- Soporte de conversacion multi-turno segun la etiqueta conversational del repositorio.
- Integracion con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en fusion de modelos: sirve como punto de partida para estudiar tecnicas de weight averaging y ajuste selectivo de capas FFN en modelos multimodales pequenos.
- Prototipado de generacion de informes de torax: permite experimentar con pipelines de descripcion automatica de radiografias en entornos de laboratorio, siempre fuera de produccion clinica.
- Evaluacion de ajuste selectivo: util para comparar el efecto de entrenar solo las MLP frente a un finetune completo sobre el mismo conjunto de datos.
- Reproduccion de experimentos: los hiperparametros y la composicion del dataset estan documentados, lo que facilita replicar el entrenamiento.
- Base para experimentos de destilacion o cuantizacion: al ser un modelo de 3.750 millones de parametros, se puede usar como punto de partida para probar tecnicas de compresion.
- Docencia y divulgacion: ejemplo practico de merging de modelos y de ajuste de modelos vision-lenguaje sobre datos medicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano (3.750 millones de parametros) se situa en el rango de modelos de 3 a 4 mil millones de parametros.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers (clase `Qwen2_5_VLForConditionalGeneration`), text-generation-inference y endpoints compatibles segun las etiquetas del repositorio. Otras opciones como vLLM, llama.cpp u Ollama no estan confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| avg-fp32-halves-v1-r2-chexpert | 3.754.622.976 | no disponible | no disponible | Hugging Face |
| Qwen/Qwen2.5-VL-3B-Instruct | aproximadamente 3.750 millones | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| micdun/avg-fp32-halves-v1-r2-rexgradient | no disponible | no disponible | no disponible | Hugging Face |
| micdun/avg-fp32-halves-v1-r2-padchest | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no es apto para uso clinico.
- Riesgo de alucinacion: al ser un modelo generativo de lenguaje, puede producir descripciones o hallazgos inexistentes en la imagen.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Entrenamiento parcial: solo se ajustaron los pesos FFN, lo que puede limitar la adaptacion a dominios distintos de CheXpert.
- Datos de entrenamiento especificos: el ajuste se realizo exclusivamente sobre CheXpert, lo que reduce la generalizacion a otras modalidades o patologias.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/avg-fp32-halves-v1-r2-chexpert
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Modelo relacionado r2 rexgradient: https://huggingface.co/micdun/avg-fp32-halves-v1-r2-rexgradient
- Modelo relacionado r2 padchest: https://huggingface.co/micdun/avg-fp32-halves-v1-r2-padchest
- Modelo relacionado r1 rexgradient: https://huggingface.co/micdun/fp32-halves-v1-r1-rexgradient
- Modelo relacionado r1 padchest: https://huggingface.co/micdun/fp32-halves-v1-r1-padchest
- Modelo relacionado r1 chexpert: https://huggingface.co/micdun/fp32-halves-v1-r1-chexpert
