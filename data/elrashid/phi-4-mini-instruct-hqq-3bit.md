# elrashid/Phi-4-mini-instruct-HQQ-3bit

## Resumen

Phi-4-mini-instruct-HQQ-3bit es una versión cuantizada a 3 bits del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario elrashid. La cuantización se ha realizado con la herramienta HQQ (Half-Quadratic Quantization) versión 0.2.8.post1, con un tamaño de grupo de 64 y aritmética en bfloat16. El resultado es un conjunto de pesos guardados en un repositorio de 2,7 GB que reproduce el modelo base con precisión reducida, pensado para reducir los requisitos de memoria en inferencia.

El modelo subyacente, Phi-4-mini-instruct, es un transformer denso de Microsoft orientado a instrucciones, razonamiento, matemáticas y código, con una ventana de contexto de 128.000 tokens. Esta variante cuantizada hereda la licencia MIT del modelo original y mantiene las etiquetas de chat de la familia Phi-3, lo que facilita su integración en pipelines existentes que ya usan ese formato.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Phi-4 en hardware con menos VRAM que el modelo completo en bfloat16, a costa de una pérdida de precisión que no está cuantificada en la información disponible. No se han publicado resultados de benchmarks ni evaluaciones de calidad para esta cuantización concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4-mini) |
| Parametros totales | 3.800 millones (aproximado, segun el modelo base Phi-4-mini-instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (segun el modelo base) |
| Tipos de cuantizacion | HQQ a 3 bits, tamano de grupo 64, aritmetica en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con codigo personalizado (custom_code) para HQQ |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-mini-instruct es un transformer denso de aproximadamente 3.800 millones de parametros, entrenado por Microsoft con un enfoque en datos de alta calidad para razonamiento, matematicas y codigo, e incluye ajuste por instrucciones. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Esta variante no reentrena el modelo: aplica cuantizacion HQQ en memoria en cada carga y guarda una copia de los pesos cuantizados. Segun la model card, los mismos pesos pueden regenerarse a partir del modelo fuente con la misma herramienta y configuracion (hqq 0.2.8.post1, group size 64, torch 2.13.0, transformers 5.20.2). HQQ es un metodo de cuantizacion post-entrenamiento que optimiza los pesos por grupos sin necesidad de calibracion con datos, lo que explica que no se requiera un dataset de calibracion.

## Capacidades

- Generacion de texto y seguimiento de instrucciones multi-turno, heredadas del modelo base Phi-4-mini-instruct.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y explicacion de codigo, segun las capacidades del modelo base.
- Soporte de etiquetas de chat de la familia Phi-3 (formato de prompt con roles system/user/assistant).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no confirmado para esta variante; depende del modelo base y de la perdida de precision por cuantizacion.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue en entornos con VRAM limitada: al ocupar 2,7 GB en disco, permite cargar un modelo de la familia Phi-4 en GPUs consumer de 6-8 GB, aunque la calidad puede degradarse respecto al modelo en bfloat16.
- Prototipado rapido de asistentes conversacionales: el formato de chat Phi-3 y la licencia MIT facilitan integrar el modelo en demos y pruebas de concepto sin coste de licencia.
- Generacion de codigo en local para desarrolladores: útil en estaciones de trabajo sin GPU de datacenter, siempre que se validen las salidas por la cuantizacion agresiva a 3 bits.
- Educacion e investigacion: permite estudiar el impacto de HQQ a 3 bits sobre un modelo instructivo conocido, comparando salidas con el modelo base.
- Procesamiento por lotes de texto en CPU o GPU de gama baja: el menor uso de memoria posibilita ejecutar inferencia en hardware modesto, con throughput limitado.
- Evaluacion de pipelines de cuantizacion: sirve como referencia reproducible para validar la herramienta hqq 0.2.8.post1 y sus ajustes (group size 64, bfloat16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de degradacion de calidad respecto al modelo base en bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB solo para pesos; con overhead de activaciones y cache KV para contexto largo, se recomienda al menos 6-8 GB.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para contextos largos y mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas para contextos cortos; para 128.000 tokens de contexto se necesita mas VRAM por la cache KV.
- Opciones de despliegue: requiere transformers con custom_code y la libreria hqq; no se confirma soporte en vLLM, llama.cpp u Ollama para este formato concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Phi-4-mini-instruct-HQQ-3bit | ~3.800 M | 128.000 | HQQ 3 bits | MIT | Hugging Face |
| microsoft/Phi-4-mini-instruct | ~3.800 M | 128.000 | bfloat16 | MIT | Hugging Face |
| Phi-3-mini-instruct | ~3.800 M | 4.096 (ampliable) | bfloat16, GGUF | MIT | Hugging Face |

La comparativa se limita a variantes de la misma familia porque la informacion proporcionada no incluye datos de rendimiento que permitan comparar con otros modelos de tamano similar.

## Limitaciones y advertencias

- La cuantizacion a 3 bits con HQQ puede degradar la calidad de las respuestas respecto al modelo base; no hay evaluacion publicada que cuantifique esa perdida.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion.
- Idiomas soportados no documentados en esta variante; no se garantiza un comportamiento multilingue equivalente al modelo original.
- Requiere codigo personalizado (custom_code) y la libreria hqq para cargar los pesos; no es un formato estandar como GGUF.
- Licencia MIT heredada del modelo base, lo que permite uso comercial, pero el autor de la cuantizacion no ofrece garantias adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- El contexto de 128.000 tokens puede no ser practico en hardware consumer por el coste de memoria de la cache KV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/Phi-4-mini-instruct-HQQ-3bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Herramienta HQQ: https://github.com/mobiusml/hqq
