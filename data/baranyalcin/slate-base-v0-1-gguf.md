# baranyalcin/Slate-Base-v0.1-GGUF

## Resumen

Slate-Base-v0.1-GGUF es la distribucion cuantizada en formato GGUF de Slate-Base-v0.1, un modelo compacto de 1.543.714.304 parametros (aproximadamente 1,54 mil millones) desarrollado por el usuario baranyalcin y afinado especificamente para extraccion de informacion guiada por esquema JSON. El modelo parte de los pesos de Qwen2.5-1.5B (propiedad de Alibaba Cloud, licencia Apache 2.0) y se ha especializado en una tarea muy concreta: dado un documento en texto libre y un esquema JSON, devolver una linea por campo con el valor extraido, el valor nulo o la evidencia textual.

La relevancia de esta publicacion es practica: el autor distribuye una unica build Q4_K_M (5,08 bits por peso, 0,99 GB) pensada para inferencia en CPU con llama.cpp, con un consumo de memoria de unos 2 GB de RAM y una latencia declarada de 10 a 11 segundos por documento en un portatil de 4 nucleos (unos 350 tokens de prompt y 130 de generacion). Es, por tanto, una opcion de despliegue en entornos sin GPU para pipelines de extraccion estructurada.

El modelo no esta pensado como asistente general ni como generador conversacional: su alcance esta limitado a la extraccion de campos con esquema, en ingles, y el propio autor remite a la model card del modelo base para el formato de prompt, el formato de salida y la evaluacion. La licencia es Apache 2.0, lo que facilita su integracion comercial, aunque la procedencia de los datos de entrenamiento (SQuAD 2.0 y CrossNER) introduce una caveat legal que el autor senala explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,54B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; el ejemplo de uso configura n_ctx=4096 en llama.cpp |
| Tipos de cuantizacion | Q4_K_M (5,08 bits por peso); unica build publicada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Slate-Base-v0.1-Q4_K_M.gguf, 0,99 GB) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de Qwen2.5-1.5B, un transformer decoder-only de la familia Qwen2.5, y que ha sido afinado para extraccion de informacion guiada por esquema. El proceso de cuantizacion se realizo a partir de los pesos fusionados (merged weights) con la release b13023 de llama.cpp, usando convert_hf_to_gguf.py y posteriormente llama-quantize para producir el fichero Q4_K_M. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los datos de entrenamiento citados por el autor son SQuAD 2.0 y CrossNER, dos corpora de lectura comprensiva y reconocimiento de entidades nombradas en ingles. El formato de salida es una linea por campo (`name: null` o `name: "evidencia"` seguido opcionalmente de ` -> valor`), que despues se transforma en objetos `{"value", "status", "evidence"}` mediante una funcion documentada en la model card del modelo base. No se describen innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa u otras) en la informacion disponible.

## Capacidades

- Extraccion de informacion guiada por esquema JSON: dado un documento y un esquema, devuelve un valor por campo, `null` si el campo no aparece y la evidencia textual cuando existe.
- Salida estructurada en un formato de lineas por campo, facilmente parseable a JSON con una funcion auxiliar.
- Manejo de campos ausentes mediante valores nulos explicitos, lo que permite distinguir entre "no encontrado" y "extraido".
- Trazabilidad mediante evidencia textual asociada a cada valor extraido.
- Inferencia en CPU sin GPU, gracias a la cuantizacion Q4_K_M y a llama.cpp.
- Generacion determinista recomendada (temperature=0.0) para tareas de extraccion.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Extraccion de entidades en facturas y albaranes: el modelo recibe el texto OCR de un documento y un esquema con campos como proveedor, fecha, importe y CIF, y devuelve cada valor con su evidencia textual; la latencia de 10-11 s por documento en CPU de 4 nucleos es aceptable para procesamiento por lotes nocturno.
- Enriquecimiento de registros CRM: a partir de notas libres de comerciales, se extraen campos estructurados (nombre de empresa, sector, ano de fundacion, sede) definidos en un esquema, con salida nula cuando el dato no aparece.
- Procesamiento de curriculos: un esquema con titulacion, anos de experiencia, empresas y tecnologias permite convertir CV en texto libre a registros estructurados para un ATS, aprovechando la evidencia textual para auditoria.
- Analisis de articulos de prensa: extraccion de personas, organizaciones y lugares siguiendo el estilo de CrossNER, util para construir bases de datos de entidades a partir de hemerotecas digitalizadas.
- Normalizacion de formularios y encuestas: conversion de respuestas en texto libre a campos tipados (enteros, cadenas) validables contra el esquema, con deteccion de campos vacios mediante `null`.
- Pipelines de bajo coste en el borde: despliegue en portatiles o servidores sin GPU mediante llama-cpp-python, con unos 2 GB de RAM, para preprocesar documentos antes de enviarlos a un modelo mayor o a un motor de busqueda.
- Auditoria y verificacion documental: la salida incluye la evidencia textual de cada campo, lo que permite revisiones humanas rapidas y la deteccion de extracciones dudosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento aportada por el autor es operativa: entre 10 y 11 segundos por documento en una CPU de portatil de 4 nucleos, con aproximadamente 350 tokens de prompt y 130 tokens generados, usando el fichero Q4_K_M.

## Requisitos de hardware

- VRAM estimada: no aplica para la build publicada; el modelo esta pensado para CPU. En GPU, la cuantizacion Q4_K_M requeriria aproximadamente 1-2 GB de VRAM, aunque no se aportan mediciones.
- RAM estimada: unos 2 GB para la build Q4_K_M segun el autor.
- GPU recomendadas: no disponibles; el autor no documenta despliegue en GPU. Por tamano, cabria en cualquier GPU consumer con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050), pero sin datos medidos.
- CPU: el autor reporta 10-11 s por documento en un portatil de 4 nucleos.
- Opciones de despliegue: llama.cpp (release b13023 usada para la conversion) y llama-cpp-python con wheel de CPU; el autor no menciona vLLM, TGI ni Ollama.
- Throughput: no disponible mas alla de la cifra por documento indicada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la informacion proporcionada. Como referencia estructural, el modelo deriva de Qwen2.5-1.5B (misma familia y tamano, licencia Apache 2.0), pero no se aportan metricas que permitan comparar su rendimiento en extraccion estructurada con alternativas especializadas.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slate-Base-v0.1-GGUF | 1,54B | no disponible (ejemplo con 4096) | Extraccion guiada por esquema, GGUF para CPU | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (modelo base) | 1,54B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas especializadas en extraccion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance muy restringido: el modelo esta afinado para extraccion guiada por esquema; no es adecuado como asistente conversacional general ni para generacion creativa.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: aunque el formato incluye `null` para campos ausentes y evidencia textual, no se han publicado metricas de precision o recall que cuantifiquen la tasa de extracciones incorrectas.
- Contexto: no se documenta la longitud de contexto nativa; el ejemplo usa n_ctx=4096, por lo que documentos largos pueden truncarse.
- Datos de entrenamiento: SQuAD 2.0 y CrossNER; el autor advierte que la aplicacion de las licencias de esos datos a los pesos del modelo "no esta resuelta", por lo que conviene revisar los terminos antes de un uso comercial.
- Formato de salida propio: requiere una funcion de conversion de las lineas `name: ...` a JSON; no emite JSON directamente.
- Repositorio practicamente sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evaluacion independiente conocida.
- Build unica: solo se publica Q4_K_M; no hay variantes de mayor o menor precision para ajustar calidad frente a velocidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/baranyalcin/Slate-Base-v0.1-GGUF
- Modelo base: https://huggingface.co/baranyalcin/Slate-Base-v0.1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
