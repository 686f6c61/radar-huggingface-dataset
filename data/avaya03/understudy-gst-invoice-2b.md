# Avaya03/understudy-gst-invoice-2b

## Resumen

`understudy-gst-invoice-2b` es un modelo de 2.000 millones de parámetros derivado de Qwen/Qwen3.5-2B, ajustado con LoRA por el autor Avaya03 dentro del proyecto Swapdown, un kit de código abierto cuyo objetivo es sustituir un modelo grande por uno pequeño especializado en una tarea acotada. Su única función es convertir el texto de una factura GST india (bienes y servicios) en un JSON estructurado de 11 campos, con soporte para el llamador mediante un prompt fijo de sistema y una instrucción de usuario concreta.

El modelo es relevante porque demuestra una estrategia de destilación dirigida a producción: en lugar de desplegar un modelo de 9B o un modelo propietario cerrado para una tarea de extracción de datos, se destila ese comportamiento en un modelo de 2B con LoRA de rango 16 y se acompaña de validación por reglas. En la evaluación publicada por el autor sobre 150 facturas sintéticas de tres maquetaciones no vistas en entrenamiento, alcanza un 99,3 % de facturas completamente correctas (todos los campos coinciden), partiendo de un 60,0 % del modelo base sin entrenar. Toda la evaluación se ha hecho con datos sintéticos, no con facturas reales.

La arquitectura, los parámetros activos y la longitud de contexto del modelo base no se detallan en la información disponible; sí se conoce el tamaño del repositorio (2,1 GB), la licencia Apache 2.0, los formatos de pesos (GGUF cuantizado Q8_0 y adaptador LoRA) y que el entrenamiento se realizó con Unsloth sobre una GPU L40S.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo (heredado de Qwen/Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | No disponible; el identificador indica 2B (recuento sin verificar) |
| Parametros activos | No disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); el adaptador LoRA se distribuye sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q8_0) y adaptador LoRA |
| Recuento de parametros | Sin verificar |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA de rango 16 durante 2 épocas con una tasa de aprendizaje de 2e-4, usando Unsloth en una única GPU NVIDIA L40S. El proceso completo, incluyendo el etiquetado y la validación, llevó unos 25 minutos. Tras el ajuste, se fusionaron los pesos y se exportaron como GGUF en cuantización Q8_0, además de publicarse el adaptador LoRA en el directorio `lora/`.

Los datos de entrenamiento consisten en 1.673 ejemplos sintéticos. Las respuestas de entrenamiento las generó el modelo maestro Qwen3.5-9B (licencia Apache 2.0) y solo se conservaron aquellas que superaron las reglas de validación automáticas del proyecto Swapdown (comprobación del carácter de control del GSTIN, aritmética de impuestos y coherencia con los valores impresos). No se usó ninguna salida de Gemini ni de otros modelos propietarios. La model card no documenta uso de RLHF, DPO ni procesos de alineación adicionales.

## Capacidades

- Extracción estructurada de datos: transforma texto de facturas GST indias en un objeto JSON con 11 campos predefinidos.
- Generación de texto condicionada a un prompt fijo (`system_prompt.txt` más el mensaje de usuario con el cuerpo de la factura).
- Operación en modo sin razonamiento: la model card indica que el modo de pensamiento debe estar desactivado; con Ollama se pide `"reasoning_effort": "none"`.
- Temperatura recomendada de 0 para salida determinista.
- El modelo no realiza llamadas a herramientas, no soporta visión, audio ni entrada multimodal, y no tiene capacidades de agente o razonamiento multi-paso documentadas.
- Capacidad multilingüe limitada al inglés (el texto de la factura está en inglés).

## Casos de uso

- Contabilidad automatizada de pymes: recibir el texto OCR de facturas GST indias y obtener un JSON con los campos fiscales para volcarlo directamente en un ERP o en una hoja de cálculo, aprovechando su salida determinista a temperatura 0.
- Pipeline de cuentas a pagar con validación por reglas: procesar lotes de facturas en un servicio que ejecute primero este modelo de 2B y derive a un modelo mayor únicamente las facturas que no pasen las comprobaciones de GSTIN y aritmética de impuestos.
- Integración en un backend TypeScript o Go mediante el formato GGUF y Ollama, con la API compatible con OpenAI, para equipos que quieran mantener la inferencia en infraestructura propia sin depender de una API propietaria.
- Aplicación de escritorio o borde para autónomos: modelo de 2B que cabe en una GPU de consumo y permite extraer datos de facturas sin salida a la nube, con el límite de que solo trabaja sobre texto ya extraído del PDF o la imagen.
- Generación de conjuntos de datos de entrenamiento: usar las salidas JSON validadas como etiquetas para entrenar modelos de OCR o post-procesado de documentos fiscales en proyectos internos.
- Auditoría de extracción documental: comparar la salida del modelo pequeño con la de un modelo mayor para medir el impacto de la especialización antes de sustituir el servicio en producción.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre 150 facturas sintéticas con tres maquetaciones que no aparecen en entrenamiento. "Completamente correcto" significa que los 11 campos coinciden con la respuesta de referencia; la segunda columna mide el primer examen, antes de que una de las maquetaciones se añadiera a entrenamiento.

| Modelo | Completamente correcto | Correcto en el primer examen |
|---|---:|---:|
| Este modelo (v3, Qwen3.5-2B con LoRA) | 99,3 % | 98,7 % |
| Gemini 3.1 Flash-Lite | 99,3 % | 99,3 % |
| Qwen3.5-9B (maestro) | 93,3 % | 81,3 % |
| Qwen3.5-2B (base, sin entrenar) | 60,0 % | 46,0 % |

Advertencias del autor sobre estos números: es la tercera versión y la segunda falló sus pruebas, por lo que las maquetaciones de entrenamiento y una regla de comprobación se modificaron después de examinar esos errores, de modo que el resultado no es completamente ciego. Un mismo generador produjo tanto las facturas de entrenamiento como las de prueba; las maquetaciones son distintas, pero los productos, nombres y estilos numéricos salen de las mismas listas. Una de las tres maquetaciones del primer examen se incorporó posteriormente al entrenamiento, aunque no las facturas concretas del test.

No se han publicado benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: para el GGUF Q8_0 de un modelo de 2B se estiman del orden de 2-3 GB en inferencia (más el contexto); el dato no está verificado en la información disponible.
- GPU recomendadas: el ajuste se hizo en una NVIDIA L40S. Para inferencia es suficiente una GPU de consumo contemporánea tipo RTX 3060 o superior; una RTX 4090 ofrece margen amplio.
- Tren de consumo: el modelo cabe en GPUs de consumo con 6-8 GB de VRAM en cuantizaciones de 8 bits.
- Despliegue: proporciona un `Modelfile` para Ollama (`ollama create swapdown-student-v3 -f Modelfile`), además de soporte en llama.cpp por el formato GGUF y en vLLM o TGI si se sirve la versión en safetensors. La tarjeta indica compatible con endpoints.
- Latencia y throughput: no disponibles; el coste de entrenamiento documentado es de unos 25 minutos en una L40S, incluyendo etiquetado y pruebas.
- Modo de ejecución recomendado: `"reasoning_effort": "none"` y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Completamente correcto (150 facturas sintéticas) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| understudy-gst-invoice-2b | 2B (sin verificar) | No disponible | 99,3 % | Apache 2.0 | Hugging Face, GGUF y LoRA |
| Qwen3.5-2B (base) | 2B (sin verificar) | No disponible | 60,0 % | Apache 2.0 (según la información disponible) | Hugging Face |
| Qwen3.5-9B (maestro) | 9B (sin verificar) | No disponible | 93,3 % | Apache 2.0 (según la información disponible) | Hugging Face |
| Gemini 3.1 Flash-Lite | No disponible | No disponible | 99,3 % | Propietaria | API de Google |

La ventaja del modelo frente a Qwen3.5-2B base es de 39,3 puntos porcentuales en exactitud completa con la misma familia y tamaño base; frente al maestro Qwen3.5-9B se sitúa 6 puntos por encima en una tarea estrecha, aunque con el matiz de que las facturas son sintéticas y el conjunto de prueba no es completamente ciego.

## Limitaciones y advertencias

- Solo texto: no lee PDFs, escaneos ni fotografías; necesita que el texto de la factura se entregue ya extraído.
- Dominio y ámbito reducidos: solo facturas GST indias y únicamente las 12 maquetaciones vistas en entrenamiento; fuera de esos formatos el número de errores crece.
- Fallo conocido en facturas con descuento mayorista: cuando la factura muestra precio de lista, descuento y precio neto, el modelo elige la columna de precio equivocada. En 80 facturas sintéticas de este tipo se equivocó en 66. Conviene verificar que cantidad × precio unitario coincida con la base imponible.
- Todos los datos de entrenamiento y prueba son sintéticos; no hay pruebas documentadas con facturas reales.
- Resultado no ciego: la versión 3 se ajustó tras revisar los fallos de la versión 2, y una de las maquetaciones del examen inicial se añadió a entrenamiento después.
- Riesgo de alucinación en campos ausentes o mal ubicados si no se aplican reglas de validación; el autor recomienda explícitamente revisar cada respuesta (carácter de control del GSTIN, aritmética de impuestos y coherencia con los valores impresos) y escalar a un modelo mayor las que fallen.
- Uso sin esas comprobaciones bajo responsabilidad del usuario según la model card.
- No es asesoramiento contable ni fiscal.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- El idioma del prompt y del documento es el inglés; no hay capacidad multilingüe documentada.
- El recuento de parámetros marcado como sin verificar no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avaya03/understudy-gst-invoice-2b
- Repositorio Swapdown: https://github.com/Avaya02/swapdown
- Ollama: https://ollama.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
