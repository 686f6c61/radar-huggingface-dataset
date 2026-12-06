# micdun/avg-fp32-halves-v1-r2-padchest

## Resumen

avg-fp32-halves-v1-r2-padchest es un modelo de generacion de informes radiologicos de torax construido sobre Qwen/Qwen2.5-VL-3B-Instruct mediante un experimento de fusion de pesos en dos rondas. El autor, micdun, parte de la media uniforme tensor a tensor de tres finetunes densos de la primera ronda (rexgradient, padchest y chexpert) y entrena en una segunda ronda unicamente los pesos de las capas FFN (MLP) del decodificador y de los bloques de vision sobre la mitad round-2 de PadChest en ingles (50.651 filas, disjunta de la mitad round-1). El modelo final es la media uniforme de los tres modelos r2.

Se trata de un modelo de investigacion con 3.754.622.976 parametros (3,75 mil millones), pipeline image-text-to-text y carga directa con `transformers` mediante la clase `Qwen2_5_VLForConditionalGeneration`. Su relevancia es acotada: es un artefacto experimental de un estudio sobre weight averaging y fine-tuning selectivo de FFN, no un modelo listo para produccion. El autor lo declara explicitamente como modelo de investigacion para generacion de informes de radiografia de torax y no apto para uso clinico.

La ficha se elabora con la informacion disponible en la model card y en los metadatos de Hugging Face; varios campos tecnicos (licencia, idiomas, cuantizaciones, benchmarks) no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL): vision encoder + decodificador con atencion, FFN y patch merger |
| Parametros totales | 3.754.622.976 (3,75 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16; el entrenamiento uso master weights en fp32) |
| Idiomas soportados | no disponible (el entrenamiento de la ronda 2 uso informes en ingles de PadChest) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Tamano del repositorio | 7,5 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-3B-Instruct: un encoder de vision con patch merger que proyecta las representaciones visuales al espacio del decodificador, y un decodificador transformer denso con capas de atencion, FFN (MLP) y normalizaciones. Sobre esa base, el experimento aplica una fusion por media uniforme de pesos: primero promedia tensor a tensor tres finetunes de la ronda 1 (rexgradient, padchest y chexpert), y despues entrena solo los pesos FFN del decodificador y de los bloques de vision de esa media sobre la mitad round-2 de PadChest en ingles. La atencion, las normalizaciones, los embeddings, la capa de salida y el patch merger quedan congelados e identicos a la media de la ronda 1. El modelo final es la media uniforme de los tres modelos r2.

El entrenamiento de la ronda 2 consistio en 1 epoca con AdamW, learning rate 2e-5, 10% de warmup, semilla 42, gradient checkpointing y batch efectivo de 192 (2 por GPU x 24 pasos de acumulacion x 4 GPUs), lo que dio 264 pasos de optimizador y una perdida de entrenamiento de aproximadamente 0,94 al final. Los pesos entrenables se mantuvieron en float32 como master weights con autocast bf16 en forward/backward, y se convirtieron a bf16 para el guardado. La funcion de perdida fue la cross-entropy lineal fusionada de Liger. El conjunto de entrenamiento fueron 50.651 filas de informes en ingles de PadChest, disjuntas de la mitad round-1.

## Capacidades

- Generacion de texto e informes a partir de imagenes: el pipeline image-text-to-text permite producir descripciones e informes radiologicos de torax en ingles a partir de radiografias.
- Comprension de imagen: conserva el encoder de vision de Qwen2.5-VL-3B-Instruct, aunque solo los bloques de vision fueron reentrenados en la ronda 2.
- Conversacion multi-turno: la etiqueta conversational y la herencia del modelo instruct base permiten diálogos con imagen y texto.
- Generacion de informes estructurados: el ajuste sobre PadChest orienta la salida hacia el formato de informes radiologicos en ingles.
- Tool calling / function calling: no documentado en la model card; no disponible.
- Agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingues: no documentadas; el ajuste de la ronda 2 fue solo en ingles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Investigacion en generacion de informes radiologicos: sirve como checkpoint de referencia para estudiar el efecto del weight averaging y del fine-tuning selectivo de FFN sobre la calidad de los informes generados a partir de radiografias de torax.
- Experimentos de fusion de modelos: permite reproducir y comparar la estrategia de media uniforme de tres finetunes frente a modelos individuales, usando el codigo estandar de `transformers`.
- Evaluacion de fine-tuning parcial: util para medir cuanto se gana entrenando solo FFN (con atencion y embeddings congelados) frente a un fine-tuning completo, dado que la model card documenta el regimen exacto.
- Baseline en pipelines de investigación clinica: puede integrarse como linea base en estudios de vision-lenguaje medico con datos de PadChest, siempre en entorno de investigacion y sin uso clinico.
- Analisis de olvido catastrofico: al congelar atencion y embeddings, es un caso de estudio de como se preservan capacidades del modelo base tras ajustar solo las MLP.
- Docencia y reproduccion de experimentos: el repositorio incluye los modelos relacionados de las rondas 1 y 2, lo que facilita reproducir el flujo completo de fusion y entrenamiento en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,75 mil millones de parametros, en bf16 se requieren aproximadamente 7,5 GB solo para los pesos, mas memoria para el encoder de vision, activaciones y cache KV; en la practica, entre 10 y 16 GB segun resolucion de imagen y longitud de contexto.
- Cuantizacion: no se publican cuantizaciones del modelo; al ser un checkpoint bf16 de `transformers`, requeriria conversion propia a GGUF o AWQ para reducir VRAM.
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia con lotes grandes; RTX 4090 (24 GB) para inferencia en bf16 con margen.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion a 8 bits o 4 bits, en GPUs de 12-16 GB como RTX 4080 o RTX 4070 Ti, siempre que se convierta el checkpoint.
- Opciones de despliegue: `transformers` con `Qwen2_5_VLForConditionalGeneration`; la etiqueta text-generation-inference y endpoints_compatible sugiere compatibilidad con TGI. No se documenta soporte nativo en vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| avg-fp32-halves-v1-r2-padchest | 3,75 mil millones | no disponible | no disponible | Hugging Face (0 descargas) | Fusion experimental de 3 finetunes sobre PadChest; no apto para uso clinico |
| Qwen/Qwen2.5-VL-3B-Instruct | 3,75 mil millones | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base publico) | Modelo instruct multimodal generalista del que deriva |
| micdun/avg-fp32-halves-v1-r2-rexgradient | no disponible | no disponible | no disponible | Hugging Face | Modelo r2 hermano del mismo experimento |
| micdun/avg-fp32-halves-v1-r2-chexpert | no disponible | no disponible | no disponible | Hugging Face | Modelo r2 hermano del mismo experimento |

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no es apto para uso clinico; no debe emplearse para diagnostico ni decision medica.
- Licencia no disponible: al no publicarse la licencia, no puede confirmarse el uso comercial; hereda ademas las condiciones del modelo base Qwen2.5-VL-3B-Instruct.
- Riesgo de alucinacion: como modelo generativo de informes, puede producir hallazgos inexistentes o incoherentes con la imagen; no hay evaluacion publicada que lo cuantifique.
- Sesgos de dominio y dataset: entrenado sobre PadChest en ingles, con posible sesgo hacia la poblacion, equipos y estilos de informe de ese corpus.
- Idiomas: el ajuste de la ronda 2 fue solo en ingles; el rendimiento en castellano no esta documentado.
- Contexto y cuantizaciones no documentados: no se publican la longitud de contexto efectiva ni conversiones cuantizadas, lo que complica planificar el despliegue.
- Trazabilidad limitada: 0 descargas y 0 likes en el momento de la consulta; sin benchmarks ni evaluacion clinica publicada.
- Entrenamiento parcial: al congelar atencion, embeddings y patch merger, las capacidades visuales y de lenguaje dependen fuertemente de la media de la ronda 1, con posible deriva respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/avg-fp32-halves-v1-r2-padchest
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Finetune r1 rexgradient: https://huggingface.co/micdun/fp32-halves-v1-r1-rexgradient
- Finetune r1 padchest: https://huggingface.co/micdun/fp32-halves-v1-r1-padchest
- Finetune r1 chexpert: https://huggingface.co/micdun/fp32-halves-v1-r1-chexpert
- Modelo r2 rexgradient: https://huggingface.co/micdun/avg-fp32-halves-v1-r2-rexgradient
- Modelo r2 chexpert: https://huggingface.co/micdun/avg-fp32-halves-v1-r2-chexpert
