# Kuantum-ai1/TinyCode2-150M-Python-Base

## Resumen

TinyCode2-150M-Python-Base es un modelo de lenguaje especializado en generación de código Python, desarrollado por Kuantum-ai1. Se trata de un ajuste fino (fine-tuning) del modelo base upiter/TinyCodeLM-150M, una arquitectura tipo OLMo de 151,9 millones de parámetros. El modelo se ha entrenado durante una época sobre 50 millones de tokens, combinando pares de instrucción de código con archivos Python reales, lo que le permite generar funciones y fragmentos de código a partir de instrucciones en lenguaje natural.

La relevancia de este modelo radica en su tamaño reducido, que lo hace viable para ejecución en hardware modesto, incluso en CPU, y en su enfoque específico en Python. No obstante, al tratarse de un modelo de 150M de parámetros, sus capacidades son limitadas: los benchmarks publicados muestran tasas de acierto bajas en tareas de generación de código (MBPP pass@1 del 6,4 % con plantilla de instrucción), lo que lo sitúa como una herramienta experimental o educativa más que como un asistente de producción.

El modelo se distribuye bajo licencia Apache 2.0, está disponible en formato safetensors y es compatible con la librería transformers y con endpoints de Hugging Face. Su ventana de contexto no está especificada en la información disponible, aunque por el tamaño del modelo base es probable que sea reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo OLMo (derivado de upiter/TinyCodeLM-150M) |
| Parametros totales | 151.879.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estándar como bitsandbytes o GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 151,9 millones de parámetros, derivado del modelo base upiter/TinyCodeLM-150M, que a su vez sigue la arquitectura OLMo. El ajuste fino se realizó durante una época sobre un total de 50 millones de tokens, divididos en dos componentes: 20 millones de tokens de pares de instrucción procedentes de nvidia/OpenCodeInstruct (licencia CC BY 4.0), con cálculo de pérdida únicamente sobre la respuesta, y 30 millones de tokens de archivos Python extraídos de Avelina/python-edu (derivado de SmolLM-Corpus python-edu, licencia ODC-BY). Se eliminaron 44 muestras que solapaban con los conjuntos de evaluación HumanEval, MBPP y MBPP+.

No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El formato de prompt empleado es una plantilla simple con las secciones `### Instruction:` y `### Response:`, seguida de un bloque de código Python.

## Capacidades

- Generación de código Python a partir de instrucciones en lenguaje natural, con formato de respuesta en bloques de código.
- Generación de texto conversacional limitada, orientada a tareas de programación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).
- No se documentan capacidades especiales como modo thinking, visión o audio.
- El modelo está optimizado para completar funciones y fragmentos de código, no para razonamiento general.

## Casos de uso

- Asistencia educativa en Python: el modelo puede generar ejemplos de funciones sencillas a partir de descripciones, útil en entornos de aprendizaje donde se requiere un modelo ligero que explique o complete código básico.
- Autocompletado de código en editores ligeros: dado su tamaño de 150M de parámetros, puede integrarse en plugins de autocompletado para sugerir fragmentos de Python en tiempo real sin necesidad de GPU dedicada.
- Generación de tests unitarios sencillos: a partir de una función dada, el modelo puede proponer casos de prueba básicos, aunque la revisión manual es imprescindible.
- Prototipado rápido de scripts: para tareas de scripting de baja complejidad, el modelo puede generar esqueletos de código que el desarrollador complete y corrija.
- Experimentación en investigación sobre modelos pequeños: sirve como base para estudiar técnicas de fine-tuning, cuantización o evaluación en modelos de menos de 200M de parámetros.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de gama baja, puede ejecutarse en dispositivos edge o en contenedores sin acelerador para tareas de generación de código no críticas.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes):

| Modelo | Parametros | MBPP pass@1 | MBPP pass@3 | MBPP+ base | MBPP+ plus |
|---|---|---|---|---|---|
| upiter/TinyCodeLM-150M (base) | 152M | 1,2 | 1,08 | 1,59 | 1,32 |
| Kuantum-ai1/TinyCode2-150M-Python-Base (prompt directo) | 152M | 3,8 | 3,48 | 6,35 | 5,03 |
| Kuantum-ai1/TinyCode2-150M-Python-Base (plantilla de instrucción) | 152M | 6,4 | 8,66 | 9,26 | 6,88 |

No se han publicado resultados de otros benchmarks como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (tamaño del repo), alrededor de 0,3 GB en fp16 y menos de 0,2 GB en cuantización de 8 bits. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 2060, RTX 4090, A100, H100). También es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en Raspberry Pi o dispositivos similares.
- Opciones de despliegue: transformers (nativo), llama.cpp (previa conversión a GGUF), Ollama (previa conversión), vLLM (compatible con arquitecturas transformer estándar, aunque el tamaño reducido hace que no sea necesario), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay datos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuantum-ai1/TinyCode2-150M-Python-Base | 152M | no disponible | 6,4 (plantilla) | Apache 2.0 | Hugging Face |
| upiter/TinyCodeLM-150M (base) | 152M | no disponible | 1,2 | no disponible | Hugging Face |
| Modelos de código de mayor tamaño (p. ej., CodeLlama-7B, StarCoder2-3B) | 3B-7B | 4k-16k | muy superior (no comparable por tamaño) | licencias variables | Hugging Face |

No se dispone de datos de benchmarks de alternativas del mismo tamaño en la información proporcionada. La comparación con modelos de mayor tamaño no es directa por la diferencia de parámetros.

## Limitaciones y advertencias

- Modelo muy pequeño (150M de parámetros): comete errores frecuentes y genera código incorrecto o incompleto. Es imprescindible revisar y probar cualquier código generado antes de ejecutarlo.
- Riesgo elevado de alucinación: puede inventar funciones, APIs o sintaxis inexistente.
- Capacidades limitadas al inglés y a Python; no se garantiza un rendimiento aceptable en otros idiomas o lenguajes de programación.
- Longitud de contexto no documentada; probablemente reducida, lo que limita la generación de código que requiera contexto extenso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets subyacentes pueden tener condiciones adicionales (por ejemplo, las licencias de los archivos fuente de The Stack v2). Se recomienda revisar las licencias de los datos de entrenamiento antes de un uso comercial.
- No apto para producción sin supervisión humana: los benchmarks muestran tasas de acierto muy bajas (MBPP pass@1 del 6,4 %), lo que lo desaconseja para tareas críticas.
- No se documentan sesgos específicos, pero al entrenarse con datos de código de fuentes diversas puede reflejar sesgos presentes en ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kuantum-ai1/TinyCode2-150M-Python-Base
- Modelo base: https://huggingface.co/upiter/TinyCodeLM-150M
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset Avelina/python-edu: https://huggingface.co/datasets/Avelina/python-edu
- SmolLM-Corpus (origen de python-edu): no disponible como enlace directo en la información proporcionada
- The Stack v2 (licencias de archivos fuente): no disponible como enlace directo en la información proporcionada
