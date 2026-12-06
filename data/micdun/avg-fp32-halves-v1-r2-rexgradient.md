# micdun/avg-fp32-halves-v1-r2-rexgradient

## Resumen

avg-fp32-halves-v1-r2-rexgradient es un modelo de generacion de texto e imagen a texto derivado de Qwen/Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. Se trata de un experimento de investigacion de dos rondas que combina mediante promediado de pesos (weight averaging) tres finetunes densos de la primera ronda sobre el modelo base Qwen2.5-VL-3B-Instruct, cada uno entrenado sobre un corpus distinto de radiografias de torax (RexGradient, PadChest y CheXpert).

El modelo resultante corresponde a la segunda ronda: parte del promedio uniforme tensor a tensor de los tres modelos de la ronda 1 y entrena unicamente los pesos de las capas FFN (MLP) del decodificador y de los bloques de vision sobre la mitad de la ronda 2 del corpus RexGradient (8 bits), con 69.955 filas disjuntas de la mitad usada en la ronda 1. El modelo final es el promedio uniforme de los tres modelos de la ronda 2.

Es relevante como ejemplo metodologico de merging por promediado de pesos aplicado a un modelo vision-lenguaje compacto (3.754.622.976 parametros, ~7,5 GB en safetensors) orientado a la generacion de informes de radiografias de torax. Se distribuye como modelo de investigacion y el autor advierte explicitamente que no es apto para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL: vision encoder + decoder causal con atencion completa) |
| Parametros totales | 3.754.622.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-VL-3B-Instruct; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16; el entrenamiento uso master weights en float32 con autocast bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 7,5 GB |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Pipeline | image-text-to-text |
| Libreria | transformers (Qwen2_5_VLForConditionalGeneration) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct: un encoder de vision con patch merger que proyecta las representaciones visuales al espacio del decodificador, y un decoder causal de tipo transformer denso. En esta segunda ronda solo se entrenaron los pesos FFN (MLP) de las capas del decodificador y de los bloques de vision; la atencion, las normalizaciones, los embeddings, la capa de salida y el patch merger permanecen congelados e identicos al promedio de la ronda 1.

El entrenamiento consistio en 1 epoca con AdamW, learning rate 2e-5, 10% de warmup, semilla 42, gradient checkpointing y batch efectivo de 192 (2 por GPU x 24 pasos de acumulacion x 4 GPUs). Los pesos entrenables se mantuvieron en float32 como master weights con autocast bf16 en forward/backward, y se convirtieron a bf16 para el guardado. Se usaron 365 pasos de optimizador con perdida de entropia cruzada lineal fusionada de Liger, alcanzando una training loss de aproximadamente 0,72 al final de la ejecucion. El modelo final es el promedio uniforme de los tres modelos de la ronda 2 (RexGradient, PadChest y CheXpert).

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text), en particular generacion de informes de radiografias de torax.
- Comprension de imagenes medicas y descripcion textual de hallazgos, heredada del encoder de vision de Qwen2.5-VL.
- Generacion de texto autoregresiva multi-turno en formato conversacional (tag conversational).
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- Capacidades generales de Qwen2.5-VL-3B-Instruct (razonamiento, codigo, matematicas, tool calling) potencialmente presentes pero no verificadas ni documentadas en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de informes de radiografia de torax en investigacion: el modelo recibe una imagen de rayos X y produce un informe textual; es su proposito declarado y el escenario sobre el que se entreno.
- Experimentacion con merging de pesos: sirve como referencia para estudiar el promediado uniforme de finetunes sobre dominios medicos distintos (RexGradient, PadChest, CheXpert) y su efecto en la generacion de informes.
- Evaluacion de tecnicas de entrenamiento selectivo: al entrenar solo las FFN, permite analizar el impacto de congelar atencion, normas y embeddings en tareas vision-lenguaje.
- Prototipado de pipelines de vision-lenguaje medico: puede integrarse en flujos de investigacion que procesen lotes de imagenes y generen descripciones para revision humana.
- Docencia y divulgacion: util para explicar en un blog o curso como se construye un modelo merged a partir de finetunes de dominio.
- Pruebas de despliegue con transformers y TGI: al cargar con Qwen2_5_VLForConditionalGeneration, sirve para validar infraestructura de inferencia image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16 GB para comodidad.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 3090, 4060 Ti 16 GB) en bf16; en cuantizacion de 8 o 4 bits cabria en GPUs de 8-12 GB, aunque no se documentan pesos cuantizados.
- Opciones de despliegue: transformers (clase Qwen2_5_VLForConditionalGeneration), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp u Ollama no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| avg-fp32-halves-v1-r2-rexgradient | 3,75 B | no disponible | no disponible | Hugging Face (repo publico) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3,75 B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) |
| micdun/avg-fp32-halves-v1-r2-padchest | ~3,75 B | no disponible | no disponible | Hugging Face (modelo hermano) |
| micdun/avg-fp32-halves-v1-r2-chexpert | ~3,75 B | no disponible | no disponible | Hugging Face (modelo hermano) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no es apto para uso clinico.
- Riesgo de alucinacion en informes medicos: al ser un modelo generativo de informes de radiografia, puede producir hallazgos inexistentes o omitir hallazgos reales.
- Sesgos de los corpus de entrenamiento (RexGradient, PadChest, CheXpert): pueden reflejar sesgos demograficos, de equipamiento o de anotacion de los datasets originales.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene contactar con el autor antes de cualquier uso en produccion.
- Idiomas soportados no documentados: la capacidad multilingue no esta verificada.
- Longitud de contexto no confirmada en la informacion: no se debe asumir la del modelo base sin verificacion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a los modelos hermanos.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni evidencia de uso externo.
- Entrenamiento limitado a las FFN: la atencion y otras componentes congeladas pueden limitar la adaptacion a dominios distintos del medico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/avg-fp32-halves-v1-r2-rexgradient
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Ronda 1 RexGradient: https://huggingface.co/micdun/fp32-halves-v1-r1-rexgradient
- Ronda 1 PadChest: https://huggingface.co/micdun/fp32-halves-v1-r1-padchest
- Ronda 1 CheXpert: https://huggingface.co/micdun/fp32-halves-v1-r1-chexpert
- Ronda 2 PadChest: https://huggingface.co/micdun/avg-fp32-halves-v1-r2-padchest
- Ronda 2 CheXpert: https://huggingface.co/micdun/avg-fp32-halves-v1-r2-chexpert
