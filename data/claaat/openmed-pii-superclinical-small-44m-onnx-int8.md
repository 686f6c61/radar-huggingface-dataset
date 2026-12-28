# claaat/OpenMed-PII-SuperClinical-Small-44M-onnx-int8

## Resumen

OpenMed-PII-SuperClinical-Small-44M-onnx-int8 es una versión cuantizada a int8 y exportada a ONNX del modelo OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1, un modelo de etiquetado de tokens basado en DeBERTa-v2 especializado en detección de información personal identificable (PII) en textos clínicos y de dominio general en inglés. Lo publica el usuario claaat y está pensado para ejecutarse íntegramente en CPU mediante ONNX Runtime o transformers.js, sin necesidad de GPU ni de PyTorch en tiempo de inferencia.

El modelo cubre 54 tipos de datos personales (nombres, direcciones, teléfonos, correos, identificadores de dispositivo, etc.) y está entrenado sobre el conjunto nvidia/Nemotron-PII. Su relevancia principal es práctica: reduce el peso del artefacto de 566 MB (checkpoint original en PyTorch) a unos 200 MB, manteniendo un rendimiento prácticamente idéntico (94,6 % de etiquetado correcto y 96,9 % de entidades ocultables) y ofreciendo una velocidad entre 1,9 y 2,6 veces superior al original en CPU.

Con 44 millones de parámetros y una ventana de 512 tokens, el modelo se orienta a la desidentificación de documentos antes de almacenarlos o compartirlos, ejecutándose de forma local para que los textos no salgan del equipo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder, token-classification) |
| Parámetros totales | 44 M (según el nombre del modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (límite de entrenamiento y evaluación) |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_quantized.onnx) + tokenizer.json |
| Tarea | token-classification (NER / detección de PII) |
| Librería | transformers.js (también compatible con onnxruntime) |
| Tamaño del repositorio | 0,2 GB |
| Modelo base | OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1 |
| Dataset de entrenamiento | nvidia/Nemotron-PII |

## Arquitectura y entrenamiento

El modelo es una cuantización int8 de un encoder DeBERTa-v2 de 44 millones de parámetros, convertido a ONNX para inferencia en CPU. La tarea es etiquetado de secuencias token a token (BIO o similar) con 54 etiquetas de entidad correspondientes a tipos de PII. El autor indica que el modelo base fue entrenado sobre nvidia/Nemotron-PII, aunque no se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de ajuste fino con RLHF o DPO.

La innovación técnica destacable está en el proceso de cuantización: el autor señala que una primera versión int8 perdía demasiado rendimiento en dos tipos de entidad y no se publicó, mientras que esta segunda versión iguala al checkpoint original en precisión (94,6 % de etiquetado correcto, 96,9 % de entidades ocultables) con un tercio del tamaño. El pipeline incluye tokenizador estándar (tokenizer.json) y no requiere código remoto, solo onnxruntime, tokenizers, huggingface_hub y numpy en Python, o @huggingface/transformers en JavaScript.

## Capacidades

- Detección de 54 tipos de información personal identificable en inglés: nombres, apellidos, direcciones, teléfonos, correos electrónicos, identificadores de dispositivo, país, estado, ocupación, etc.
- Etiquetado a nivel de token con offsets que permiten ocultar o enmascarar palabras concretas (sustitución por etiquetas como [first_name] o [email]).
- Inferencia local en CPU sin GPU y sin PyTorch en tiempo de ejecución.
- Ejecución en Python vía onnxruntime y en JavaScript/Node/navegador vía transformers.js con dtype "q8".
- Salida compatible con aggregation_strategy "simple" en transformers.js para agrupar entidades.
- No se han documentado capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Desidentificación de notas clínicas antes de archivarlas o compartirlas: el modelo detecta nombres, teléfonos y direcciones en textos de hasta 512 tokens y permite sustituirlos por etiquetas, de modo que el documento resultante puede almacenarse sin exponer datos personales.
- Anonimización previa a entrenamiento de modelos: en pipelines de curación de datasets, se ejecuta el modelo sobre cada documento para enmascarar PII antes de incorporarlo a un corpus de entrenamiento o a un conjunto de evaluación.
- Cumplimiento normativo en aplicaciones web: integrado vía transformers.js en el navegador, el modelo analiza formularios o textos introducidos por el usuario y advierte de la presencia de datos personales antes de enviarlos, sin que el texto salga del dispositivo.
- Enmascarado en sistemas de soporte al cliente: antes de registrar conversaciones o tickets en un sistema de trazabilidad, el modelo oculta nombres, correos y teléfonos, reduciendo el riesgo de fuga de datos en los registros.
- Preprocesado de correos y documentos para análisis: en una canalización de extracción de información en CPU, el modelo filtra las entidades personales para que los pasos posteriores trabajen con texto desidentificado.
- Auditoría de conjuntos de datos: se ejecuta sobre lotes de textos para cuantificar cuántas entidades personales contienen y qué tipos predominan, como paso previo a una revisión humana.
- Prototipado en entornos sin GPU: al pesar 200 MB y ejecutarse en CPU con onnxruntime, sirve para validar flujos de desidentificación en portátiles, contenedores ligeros o entornos de desarrollo con recursos limitados.

## Benchmarks y rendimiento

El autor publica evaluaciones propias sobre un conjunto de prueba de 20.000 textos en inglés con 162.087 entradas de datos personales (personas ficticias):

| Modelo | Tipo correcto | Ocultable | Tamaño |
|---|---|---|---|
| Este modelo (int8 ONNX) | 94,6 % | 96,9 % | 200 MB |
| Original (PyTorch) | 94,6 % | 96,9 % | 566 MB |

Comparación adicional sobre 500 textos con 4.012 entradas:

| Modelo | Tipo correcto | Ocultable | Tamaño |
|---|---|---|---|
| Este modelo | 94,8 % | 96,8 % | 200 MB |
| Int8 de YashaBor | 89,6 % | 92,0 % | 172 MB |
| Original (PyTorch) | 94,7 % | 96,8 % | 566 MB |

Rendimiento por tipo de entidad frente al original: identificador de dispositivo 97,2 % (original 97,9 %), país 79,2 % (original 79,8 %), ocupación 61,9 % (original 61,8 %), estado 78,2 % (original 78,4 %).

Velocidad: entre 1,9 y 2,6 veces más rápido que el original en PyTorch y entre 1,1 y 1,2 veces más rápido que el archivo ONNX completo, medido con un texto cada vez en 12 hilos de un AMD Threadripper PRO 9975WX.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime (CPUExecutionProvider).
- Tamaño en disco: 200 MB para el archivo int8, 0,2 GB para el repositorio completo.
- GPU recomendadas: no disponibles; el autor no documenta ejecución en GPU.
- Compatibilidad con GPU de consumo: no evaluada; el objetivo es CPU.
- Opciones de despliegue: ONNX Runtime en Python, transformers.js en JavaScript (dtype "q8"), sin código remoto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor mide 1,9 a 2,6 veces más rápido que el original en PyTorch y 1,1 a 1,2 veces más rápido que el ONNX sin cuantizar, procesando un texto cada vez en 12 hilos de un AMD Threadripper PRO 9975WX. No se publican cifras absolutas de latencia ni throughput.
- Hardware no probado: no se probaron CPUs ARM ni navegadores. En una CPU antigua emulada sin VNNI, la etiqueta coincidió en el 99,95 % de 39.765 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tipo correcto) | Licencia | Tamaño |
|---|---|---|---|---|---|
| Este modelo (int8 ONNX) | 44 M | 512 tokens | 94,6 % | Apache 2.0 | 200 MB |
| OpenMed-PII-SuperClinical-Small-44M-v1 (original, PyTorch) | 44 M | 512 tokens | 94,6 % | Apache 2.0 | 566 MB |
| OpenMed-PII-SuperClinical-Small-44M-v1-ONNX (YashaBor) | 44 M | 512 tokens | 89,6 % | Apache 2.0 | 172 MB |

No se dispone de comparativas con otros modelos de detección de PII en la información proporcionada.

## Limitaciones y advertencias

- No sustituye la revisión humana: el modelo falla al detectar parte de los datos personales; los textos importantes, como los médicos, deben revisarse manualmente.
- Solo inglés: no cubre otros idiomas.
- Longitud limitada: se entrenó y evaluó con textos de hasta 512 tokens (unos 300 palabras, menos si hay muchos números); los textos más largos deben dividirse.
- Tipos difíciles: ocupación (61,9 % detectada), estado (78,2 %) y país (79,2 %) tienen tasas de detección notablemente inferiores a la media.
- Datos de prueba sintéticos: las evaluaciones usan textos con personas ficticias; debe validarse en documentos propios antes de usarlo en producción.
- Hardware no verificado: no se probó en CPUs ARM ni en navegadores; en CPU antigua sin VNNI la coincidencia fue del 99,95 % de los tokens.
- Riesgo de falsos positivos: el modelo también marca palabras que no son datos personales; el archivo int8 de menor tamaño de YashaBor marcaba menos palabras por error pero detectaba menos entidades.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y no se ofrece ninguna garantía sobre la exactitud en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claaat/OpenMed-PII-SuperClinical-Small-44M-onnx-int8
- Modelo base: https://huggingface.co/OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1
- Versión ONNX de YashaBor: https://huggingface.co/YashaBor/OpenMed-PII-SuperClinical-Small-44M-v1-ONNX
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Otro modelo del autor: https://huggingface.co/claaat/mDeBERTa-v3-base-mnli-xnli
