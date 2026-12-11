# moreh/Qwen3-30B-A3B-TT-BLOCKFP8

## Resumen

Qwen3-30B-A3B-TT-BLOCKFP8 es una cuantizacion en FP8 por bloques del modelo Qwen3-30B-A3B, publicada por el usuario moreh en Hugging Face. Se trata, por tanto, de un artefacto derivado y no de un modelo entrenado desde cero: hereda la arquitectura, los pesos y las capacidades del Qwen3-30B-A3B original de Alibaba Qwen, pero reformatea los pesos a un esquema de precision reducida con granularidad de bloque ("TT-BLOCKFP8", presumiblemente tensor-wise o tile-wise block FP8) pensado para reducir el espacio en disco y acelerar la inferencia en hardware compatible con FP8.

El modelo base Qwen3-30B-A3B es un transformer de tipo mixture-of-experts (MoE) con 30 000 millones de parametros totales y aproximadamente 3 000 millones de parametros activos por token, disenado para ofrecer un equilibrio entre calidad de razonamiento y coste computacional de inferencia. Esta version cuantizada ocupa 65 GB en el repositorio, lo que resulta coherente con un formato FP8 de 8 bits por parametro mas metadatos de escalado por bloque.

La relevancia de esta ficha es acotada: el repositorio tiene un uso muy bajo (3 descargas, 0 likes), esta sujeto a acceso restringido (gated) y no incluye model card con detalles de calibracion, recetas de cuantizacion ni evaluaciones. Cualquier evaluacion de produccion deberia contrastarse contra el modelo base oficial antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen3-30B-A3B) |
| Parametros totales | 30 000 millones (heredados del modelo base) |
| Parametros activos | aproximadamente 3 000 millones (heredados del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | FP8 por bloques (TT-BLOCKFP8); no se detallan otras variantes |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible explicitamente; el tag `quantized` y el tamano de 65 GB sugieren pesos en formato de safetensors cuantizados |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo: aplica una cuantizacion post-entrenamiento (PTQ) sobre Qwen3-30B-A3B. La arquitectura subyacente es un transformer con capas de mezcla de expertos, en el que cada token activa un subconjunto reducido de expertos (alrededor de 3 000 millones de parametros activos sobre 30 000 millones totales). Esa dispersion permite un coste de computo por token mucho menor que el de un modelo denso del mismo tamano, a cambio de mayor complejidad de despliegue y de memoria.

El esquema TT-BLOCKFP8 implica cuantizar pesos a 8 bits con escalas compartidas por bloques, lo que reduce el error de cuantizacion respecto a un FP8 por tensor completo y suele preservar mejor la calidad en modelos MoE, donde las distribuciones de pesos por experto son heterogeneas. No se dispone de informacion sobre la receta de calibracion, el dataset de calibracion, el numero de tokens usados ni si se aplico cuantizacion tambien a las activaciones o solo a los pesos. Tampoco se documenta el proceso de alineamiento del modelo base (RLHF, DPO u otros), mas alla de lo que declare la model card oficial de Qwen3-30B-A3B.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3-30B-A3B.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think), segun las capacidades declaradas del modelo base.
- Generacion de codigo y resolucion de problemas matematicos, sujeto a la degradacion propia de la cuantizacion FP8.
- Soporte de tool calling y function calling, si el modelo base lo ofrece.
- Capacidades multilingues: no verificadas en este repositorio; dependen del modelo base.
- No se documentan capacidades de vision ni de audio en este artefacto.
- El grado real de conservacion de estas capacidades tras la cuantizacion no esta evaluado en la informacion disponible.

## Casos de uso

- Despliegue de inferencia en GPUs con soporte nativo de FP8 (por ejemplo, H100 o L40S): el formato de 8 bits reduce el footprint de pesos frente a BF16 y aprovecha las unidades tensor de FP8, lo que resulta adecuado para servir el modelo con mayor throughput por GPU.
- Servicio de chat y asistencia tecnica con contexto largo: al heredar la ventana de contexto del modelo base, puede gestionar conversaciones multi-turno, siempre que se valide la calidad tras la cuantizacion.
- Generacion de codigo en pipelines internos: el modelo puede integrarse en herramientas de autocompletado o revision de codigo, con la advertencia de que la cuantizacion puede afectar a la precision en tareas de sintaxis estricta.
- Razonamiento y analisis documental por lotes: util para clasificacion, extraccion y resumen de documentos a escala, donde el ahorro de memoria permite mayor concurrencia.
- Prototipado de agentes con tool calling: el modelo puede orquestar llamadas a APIs en flujos multi-paso, condicionado a la validacion de la fidelidad del formato de llamadas tras la cuantizacion.
- Evaluacion comparativa de tecnicas de cuantizacion: este repositorio sirve como artefacto de referencia para medir la perdida de calidad de FP8 por bloques frente a BF16 en un MoE de 30B.
- Experimentacion en entornos con memoria limitada: los 65 GB del repositorio permiten cargar el modelo en configuraciones multi-GPU mas ajustadas que la version BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, ni comparaciones con el modelo base en BF16.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan aproximadamente 30 GB, mas escalas por bloque y overhead del runtime; en la practica se recomienda reservar entre 32 y 40 GB solo para pesos.
- Memoria adicional para KV cache: depende de la longitud de contexto y del numero de secuencias concurrentes; con contexto largo puede requerir decenas de GB adicionales.
- GPU recomendadas: H100, H200, L40S o cualquier GPU con soporte de FP8 (arquitecturas Hopper y Ada Lovelace). En GPUs sin FP8 nativo (Ampere, por ejemplo) el rendimiento puede degradarse o requerir de-cuantizacion.
- Cabe en GPU de consumo: no de forma holgada en una unica RTX 4090 (24 GB); seria necesario repartir entre varias GPUs o recurrir a cuantizaciones de menor precision.
- Opciones de despliegue: vLLM, TensorRT-LLM o TGI, siempre que soporten FP8 por bloques para arquitecturas MoE; llama.cpp y Ollama no estan garantizados para este formato.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-30B-A3B (base, BF16) | 30B / ~3B | no disponible aqui | segun Qwen | publico en Hugging Face |
| Qwen3-30B-A3B-TT-BLOCKFP8 | 30B / ~3B | no disponible | other (gated) | acceso restringido |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 30B / ~3B | segun base | segun autor | variable |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto derivado sin model card: no hay documentacion de la receta de cuantizacion, calibracion ni validacion de calidad.
- Riesgo de degradacion de calidad respecto al modelo base en tareas sensibles a la precision numerica, como matematicas, codigo y formatos estructurados.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en produccion automatizada.
- Licencia "other": es imprescindible revisar los terminos exactos antes de cualquier uso comercial, ya que pueden imponer restricciones adicionales a las del modelo base.
- Sesgos y alucinaciones: no evaluados en este repositorio; se heredan los del modelo base y pueden amplificarse con la cuantizacion.
- Idiomas soportados no verificados en este artefacto.
- Traccion practica minima (3 descargas, 0 likes): no hay evidencia de uso en produccion ni de mantenimiento activo.
- El soporte de FP8 por bloques varia entre runtimes; conviene validar la compatibilidad antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moreh/Qwen3-30B-A3B-TT-BLOCKFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen
