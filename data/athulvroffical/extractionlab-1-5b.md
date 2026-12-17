# athulvroffical/ExtractionLab-1.5B

## Resumen

ExtractionLab-1.5B es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario athulvroffical como parte del proyecto ExtractionLAB. No es un modelo completo e independiente: requiere cargar el modelo base Qwen2.5-1.5B-Instruct y aplicar el adaptador PEFT para funcionar. Su proposito es la extraccion estructurada de informacion, es decir, convertir texto no estructurado en salidas JSON que cumplan un esquema predefinido.

El modelo aborda un problema concreto: los modelos generativos pequenos tienden a producir JSON invalido o envuelto en bloques Markdown, lo que rompe los pipelines de extraccion. El adaptador se entrena especificamente para mejorar la validez de JSON y de esquema respecto al modelo base en la misma configuracion de cuantizacion NF4. La model card incluye una evaluacion comparativa entre base NF4, base FP16 y adaptador NF4, ademas de benchmarks de servicio con SGLang sobre una RTX 4050 de 6 GB.

Es relevante porque demuestra un flujo de trabajo reproducible de ajuste fino ligero (QLoRA sobre una Tesla T4 de Kaggle) para una tarea de extraccion estructurada, con licencia Apache 2.0 y despliegue viable en GPU de consumo. El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que su adopcion es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) con adaptador LoRA/PEFT |
| Parametros totales | 1.5B en el modelo base (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32K tokens, pero la model card no lo especifica) |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 QLoRA; inferencia evaluada en NF4 y FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (libreria peft); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El metodo de ajuste es QLoRA con cuantizacion 4-bit NF4, lo que permite entrenar en una GPU NVIDIA Tesla T4 de Kaggle. La model card menciona hiperparametros (pasos, micro-batch, acumulacion de gradiente, learning rate) y un checkpoint concreto, pero los valores numericos no aparecen en la informacion proporcionada.

El dataset de entrenamiento esta deduplicado e incluye divisiones de train y validacion con control de solapamiento, aunque los tamanos y la composicion no estan disponibles. El entrenamiento se orienta a extraccion estructurada con esquemas JSON. La model card reporta una perdida del entrenador y una evaluacion emparejada de calidad (con huella de configuracion) que compara base NF4, base FP16 historico y adaptador NF4 en metricas de validez JSON, validez de esquema, exact match, F1 de entidades hoja y precision de nulos; los valores numericos de esa tabla no estan disponibles en la informacion proporcionada. Se senala que la baja validez JSON estricta del base NF4 se asocia a respuestas JSON envueltas en bloques Markdown que no se reparan silenciosamente, y que el exact match sigue siendo modesto.

## Capacidades

- Generacion de texto condicionada a instrucciones, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Extraccion estructurada de informacion: conversion de texto libre en JSON conforme a un esquema.
- Mejora de validez JSON y de esquema respecto al modelo base en configuracion NF4, segun la evaluacion de la model card.
- Extraccion de entidades hoja y manejo de valores nulos (metricas Leaf-Entity F1 y Null Accuracy reportadas en la evaluacion).
- Capacidad multilingue: no disponible (la model card no documenta idiomas; el modelo base Qwen2.5 tiene soporte multilingue, pero no se confirma para el adaptador).
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Extraccion de campos de facturas y recibos: el adaptador convierte texto OCR en JSON con campos como importe, fecha, emisor y conceptos, cumpliendo un esquema fijo; su entrenamiento especifico en validez de esquema reduce la necesidad de reparaciones posteriores.
- Procesamiento de curriculums y solicitudes: extraer nombre, experiencia, formacion y habilidades a un JSON estructurado para ingestarlas en una base de datos o ATS, aprovechando la precision en entidades hoja.
- Normalizacion de tickets de soporte: transformar descripciones libres de incidencias en objetos JSON con categoria, prioridad y entidades afectadas, con manejo explicito de campos nulos cuando el dato no aparece.
- Pipelines de extraccion por lotes en GPU de consumo: al requerir solo 1.5B parametros y caber en una RTX 4050 de 6 GB en FP16 (segun los benchmarks de SGLang de la model card), es adecuado para procesar volumenes moderados en local.
- Servicio con SGLang y cache de prefijo: la model card incluye benchmarks de concurrencia en servidor y de RadixAttention Prefix Cache, por lo que el adaptador puede desplegarse en un endpoint de extraccion con prompts de esquema repetidos y aprovechar la cache.
- Prototipado academico de QLoRA: el repositorio ExtractionLAB y la configuracion documentada sirven como referencia reproducible para ajustar adaptadores de extraccion estructurada sobre modelos pequenos en hardware limitado.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion emparejada (base NF4, base FP16 historico y adaptador NF4) con las metricas JSON Validity, Schema Validity, Exact Match, Leaf-Entity F1 y Null Accuracy, pero los valores numericos no estan disponibles en la informacion proporcionada. Tampoco se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Los benchmarks de servicio con SGLang en una RTX 4050 de 6 GB (FP16, Triton) reportan metricas de latencia secuencial (media, P50, P95), concurrencia en servidor y cache de prefijo RadixAttention (cold/warm con cache activada y desactivada), pero los valores concretos no aparecen en la informacion proporcionada. La salida de nvidia-smi incluida muestra el proceso sglang::scheduler ocupando 4416 MiB de 6141 MiB.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.5B en FP16 requiere aproximadamente 3-4 GB de pesos mas overhead; en la model card, SGLang en FP16 sobre una RTX 4050 de 6 GB ocupa 4416 MiB en ejecucion. En cuantizacion NF4 el consumo es menor, aunque no se reporta cifra concreta.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 con SGLang; el entrenamiento se realizo en una NVIDIA Tesla T4 (Kaggle).
- GPU de consumo: si, cabe en una RTX 4050 de 6 GB en FP16 segun los benchmarks de la model card; tambien deberia caber en RTX 3060, RTX 4060 y similares con 8 GB o mas.
- Opciones de despliegue: SGLang (documentado con benchmarks en la model card), vLLM, llama.cpp u Ollama tras fusionar el adaptador con el modelo base o mediante soporte de adaptadores LoRA.
- Latencia y throughput: la model card reporta mediciones secuenciales y de concurrencia con SGLang, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExtractionLab-1.5B | 1.5B (base) + adaptador LoRA | No disponible | Extraccion estructurada JSON | Apache 2.0 | Hugging Face (0 descargas, 1 like) |
| Qwen2.5-1.5B-Instruct (modelo base) | 1.5B | Hasta 32K tokens (segun Qwen) | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos de extraccion estructurada de 1-3B | No disponible | No disponible | Extraccion JSON | Variable | No disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada. La comparativa directa mas relevante es contra su propio modelo base: la model card afirma que el adaptador mejora la validez JSON y de esquema en configuracion NF4, aunque los valores numericos no estan disponibles.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen2.5-1.5B-Instruct y aplicar el adaptador PEFT; no puede usarse solo con el repositorio del adaptador.
- Exact match modesto segun la propia model card, lo que implica que la extraccion exacta de valores puede fallar con frecuencia.
- El modelo base en NF4 tiende a envolver el JSON en bloques Markdown; el adaptador reduce el problema, pero la model card advierte que no se reparan silenciosamente las salidas invalidas.
- Riesgo de alucinacion inherente a un modelo de 1.5B: puede inventar valores en campos ausentes del texto, aunque se reporta una metrica de Null Accuracy.
- Idiomas soportados no documentados; el rendimiento fuera del ingles o del espanol no esta verificado para el adaptador.
- Adopcion practicamente nula (0 descargas, 1 like) y creado en diciembre de 2026: no hay validacion independiente ni comunidad que reporte fallos.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5-1.5B-Instruct conviene verificar las condiciones del modelo base.
- Los benchmarks de servicio se limitan a una RTX 4050 de 6 GB con SGLang; el rendimiento en otros entornos no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/athulvroffical/ExtractionLab-1.5B
- Repositorio ExtractionLAB: https://github.com/Athullvr/ExtractionLAB
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
