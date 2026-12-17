# manuelgscom/esanon-qwen3.5-4b

## Resumen

`esanon-qwen3.5-4b` es un modelo de deteccion y anonimizacion de datos personales en textos en castellano, desarrollado por el usuario `manuelgscom`. Consiste en un ajuste fino con LoRA sobre `Qwen/Qwen3.5-4B` para una unica tarea: localizar y clasificar hasta 18 tipos de datos personales (nombres, DNI, NIE, CIF, IBAN, telefonos, direcciones, correos, tarjetas, IP, matricula, contrasenas, etc.) y devolver sus posiciones exactas en el texto original.

El modelo resuelve un problema concreto de cumplimiento normativo: la necesidad de eliminar o enmascarar informacion personal antes de almacenar, compartir o enviar textos a servicios de IA en la nube, en el marco del RGPD. Su relevancia radica en que combina una precision muy alta (F1 estricto de 0,999 en datos sinteticos, 0,998 en textos generados por otro LLM y 0,940 en el corpus clinico real MEDDOCAN) con un tamano de 4B parametros (2,8 GB en GGUF) que permite ejecutarlo en hardware modesto mediante llama.cpp.

Forma parte de la coleccion `esanon`, compuesta por siete modelos entrenados sobre los mismos datos y evaluados con el mismo banco de pruebas `esanon-bench`, todos con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base); el adaptador LoRA se distribuye por separado en el repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | GGUF, con cuantizacion Q4_K_M disponible (2,8 GB) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en `Qwen/Qwen3.5-4B`, un transformer decoder-only, y se ha afinado mediante LoRA (PEFT) para una tarea concreta de token classification: deteccion de datos personales en texto en castellano. El ajuste se realizo sobre un conjunto de datos propio no detallado en la informacion disponible, con un prompt de sistema fijo que enumera los 18 tipos de entidad a detectar y pide una respuesta en JSON con los fragmentos copiados literalmente del texto de entrada.

La inferencia se plantea en modo de razonamiento desactivado (`--reasoning-budget 0` en llama.cpp y `enable_thinking: false` en la peticion), con temperatura 0, hasta 2048 tokens de respuesta y un esquema JSON como restriccion de salida. El script de referencia `esanon.py` solo usa la biblioteca estandar de Python y envia una peticion de chat por texto a `/v1/chat/completions`. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Deteccion de datos personales en textos en castellano de Espana y America, con devolucion de posiciones (inicio y fin) y tipo de entidad.
- Clasificacion en 18 categorias: CIF, CODIGO_POSTAL, CONTRASENA, DIRECCION, DNI, EMAIL, FECHA_NACIMIENTO, IBAN, ID_NACIONAL, IP, MATRICULA, NIE, NSS, PASAPORTE, PERSONA, TARJETA, TELEFONO y USUARIO.
- Anonimizacion o redaccion del texto sustituyendo cada entidad por una etiqueta entre corchetes (`[PERSONA]`, `[DNI]`, `[IBAN]`, etc.).
- Salida estructurada en JSON con esquema forzado, lo que facilita el consumo programatico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; de hecho, el modelo se usa con el razonamiento desactivado.
- Capacidades multilingues: espanol como idioma principal; el ingles figura en los metadatos, pero no se detallan resultados en ingles.
- Capacidad especial: modo de razonamiento (etiquetas think) heredado del modelo base, desactivado en el flujo recomendado.

## Casos de uso

- Anonimizacion previa al envio a LLM en la nube: el modelo detecta y sustituye los datos personales de un texto antes de pasarlo a un servicio externo, reduciendo la exposicion de informacion sensible conforme al RGPD.
- Enmascarado de registros en bases de datos y logs: procesar lotes de textos (tickets, correos, formularios) para reemplazar DNI, IBAN, telefonos y direcciones antes de almacenarlos o exportarlos.
- Cumplimiento normativo en atencion al cliente: redactar conversaciones multi-turno antes de archivarlas o de usarlas para entrenar otros modelos, manteniendo la estructura textual.
- Preprocesado de documentacion clinica: la parte C del banco de pruebas usa MEDDOCAN (corpus clinico real), por lo que el modelo es aplicable a la desidentificacion de informes medicos, aunque con un F1 inferior (0,940).
- Pseudonimizacion en entornos de desarrollo: generar copias de conjuntos de datos con datos personales reemplazados por etiquetas antes de compartirlos con equipos o terceros.
- Filtrado de datos para pipelines de analitica: detectar y eliminar identificadores antes de alimentar sistemas de BI o busqueda interna.
- Integracion en servidores locales con llama.cpp: desplegar el GGUF Q4_K_M en un servidor interno que expone `/v1/chat/completions` y consumirlo desde scripts sin dependencias externas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Personal data detection | esanon-bench, parte A (sintetica), test | Strict F1, textos en espanol, 18 tipos | 0,9989 |
| Personal data detection | esanon-bench, parte B (escrita por otro LLM), test | Strict F1, textos en espanol, 18 tipos | 0,9976 |
| Personal data detection | esanon-bench, parte C (MEDDOCAN) | Strict F1, textos en espanol, 18 tipos | 0,9396 |

Segun la model card, el modelo no produce falsas alarmas en 307 textos sin datos personales, tarda 656 ms por texto en GPU y ocupa 2,8 GB en GGUF Q4_K_M. En la parte B, el mejor detector dedicado medido (GLiNER2-PII) obtiene 0,746 y un Qwen3.5-9B sin ajuste fino con prompt largo obtiene 0,898.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,8 GB para el GGUF Q4_K_M; el adaptador PEFT sobre el modelo base en precision completa requiere bastante mas (el repo ocupa 2,9 GB solo con el adaptador y archivos asociados, y el modelo base de 4B en bf16 ronda los 8 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M y `-ngl 99` para descargar todas las capas en GPU.
- Opciones de despliegue: llama.cpp (`llama-server`, build `b1b770d` o posterior) con el GGUF; el adaptador PEFT puede cargarse con la libreria `peft` de Hugging Face.
- Latencia y throughput: 656 ms por texto en GPU segun la model card; no se detallan throughput ni latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 parte B (esanon-bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esanon-qwen3.5-4b | 4B | no disponible | 0,998 | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| GLiNER2-PII | no disponible | no disponible | 0,746 | no disponible | detector dedicado medido en el mismo examen |
| Qwen3.5-9B (sin ajuste, prompt largo) | 9B | no disponible | 0,898 | no disponible | modelo generalista |
| Otros modelos de la coleccion esanon | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (coleccion esanon) |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: el modelo devuelve fragmentos copiados literalmente del texto, pero en textos con formatos atipicos o entidades ambiguas podria omitir o clasificar mal alguna entidad; el F1 cae a 0,940 en el corpus clinico real MEDDOCAN.
- Limitaciones de contexto o idioma: el entrenamiento y la evaluacion se centran en castellano de Espana y America; el rendimiento en ingles no esta documentado. La longitud de contexto no se especifica (el ejemplo usa 8192).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `Qwen/Qwen3.5-4B` por si impone condiciones adicionales.
- Caveats para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados; el modelo requiere el prompt de sistema exacto con el que se entreno y el razonamiento desactivado para reproducir el comportamiento esperado; el script de referencia solo usa la biblioteca estandar de Python, pero depende de un servidor llama.cpp en ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-qwen3.5-4b
- Dataset de evaluacion: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Coleccion esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Demo en video: https://huggingface.co/manuelgscom/esanon-qwen3.5-4b/resolve/main/assets/demo.mp4
- Script de referencia: https://huggingface.co/manuelgscom/esanon-qwen3.5-4b/blob/main/esanon.py
