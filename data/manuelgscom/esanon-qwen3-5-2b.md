# manuelgscom/esanon-qwen3.5-2b

## Resumen

`esanon-qwen3.5-2b` es un modelo de deteccion de datos personales (PII) en textos en castellano, desarrollado por el usuario de Hugging Face `manuelgscom` como parte de la coleccion esanon. Se construye como un fine-tuning con LoRA sobre `Qwen/Qwen3.5-2B`, un modelo de lenguaje de 2.000 millones de parametros de la familia Qwen3.5, y se distribuye en formato PEFT y tambien en GGUF para su uso con llama.cpp.

El modelo resuelve un problema concreto de cumplimiento normativo: localizar y anonimizar datos personales (nombres, DNI, NIE, CIF, IBAN, telefonos, direcciones, correos, tarjetas, IP, contrasenas, etc., hasta 18 tipos) antes de almacenar un texto, compartirlo o enviarlo a un servicio en la nube, en linea con los requisitos del RGPD. A diferencia de un detector NER clasico, devuelve los fragmentos exactos en JSON con posiciones, lo que permite sustituirlos por marcadores como `[PERSONA]` o `[DNI]`.

Es relevante porque, segun los datos declarados por el autor, alcanza un F1 estricto de 0,997, 0,996 y 0,928 en las tres partes del banco de pruebas `esanon-bench`, superando a detectores dedicados como GLiNER2-PII (0,746 en la parte B) y a un Qwen3.5-9B sin ajuste fino con prompt largo (0,898 en la parte B), con un tamano de 1,3 GB y unos 329 ms por texto en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | 2B (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M (disponible en el repo); otras cuantizaciones no disponibles |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |
| Tamano del repositorio | 1,4 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de 2.000 millones de parametros, y se ajusta mediante LoRA (Low-Rank Adaptation) para una unica tarea: la deteccion de datos personales en texto en castellano. El adaptador se publica en formato PEFT y se ofrece tambien una version cuantizada en GGUF Q4_K_M de 1,3 GB para ejecucion con llama.cpp.

El entrenamiento se realizo sobre datos propios del autor (no se detalla el numero de tokens ni la composicion exacta del dataset en la informacion disponible). El modelo se usa en modo conversacional con un mensaje de sistema fijo que instruye a devolver en JSON los datos personales encontrados, copiados exactamente como aparecen, con una lista cerrada de 18 tipos: CIF, CODIGO_POSTAL, CONTRASENA, DIRECCION, DNI, EMAIL, FECHA_NACIMIENTO, IBAN, ID_NACIONAL, IP, MATRICULA, NIE, NSS, PASAPORTE, PERSONA, TARJETA, TELEFONO y USUARIO. En inferencia se recomienda `temperature` 0, razonamiento desactivado (etiquetas think desactivadas mediante `--reasoning-budget 0` en el servidor y `enable_thinking: false` en la peticion), hasta 2.048 tokens de respuesta y un esquema JSON como formato de respuesta. El script de referencia `esanon.py` utiliza solo la biblioteca estandar de Python y expone las funciones `detect` y `redact`.

## Capacidades

- Deteccion de datos personales (PII) en textos en castellano de Espana y America, con 18 tipos de entidad.
- Devuelve posiciones exactas (inicio y fin) y el texto literal de cada fragmento detectado, en formato JSON.
- Anonimizacion mediante sustitucion por marcadores (`[PERSONA]`, `[DNI]`, `[IBAN]`, etc.) a traves de la funcion `redact`.
- Salida estructurada garantizada mediante esquema JSON en la peticion.
- Modo conversacional con mensaje de sistema fijo para la tarea.
- Soporte de despliegue en llama.cpp (servidor compatible con la API `/v1/chat/completions`).
- Capacidades multilingues limitadas a es y en segun los metadatos; el entrenamiento y la evaluacion se centran en castellano.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso; el modo de razonamiento se desactiva explicitamente en el uso recomendado.

## Casos de uso

- Anonimizacion previa a almacenamiento: antes de guardar tickets de soporte, correos o formularios en una base de datos, se pasa el texto por el modelo y se sustituyen los datos personales por marcadores, reduciendo la exposicion de datos conforme al RGPD.
- Filtro previo al envio a LLM en la nube: en pipelines que reenvian texto de usuarios a APIs externas, el modelo actua como paso de redaccion para que no salgan DNI, IBAN o direcciones del perimetro de la organizacion.
- Cumplimiento y auditoria de documentos: procesado por lotes de contratos, nominas o historiales para localizar y catalogar los datos personales presentes, generando un inventario de exposiciones.
- Atencion al cliente automatizada: redaccion de conversaciones multi-turno antes de registrarlas o analizarlas con otros modelos, con la ventaja de que el modelo base de 2B cabe en una GPU consumer y responde en unos 329 ms por texto en GPU.
- Procesamiento de documentos medicos y administrativos: deteccion de nombres, identificadores y contactos en textos clinicos o administrativos; el autor reporta F1 de 0,928 en la parte C del banco de pruebas basada en MEDDOCAN.
- Integracion en pipelines de CI/CD o ETL: el script `esanon.py` solo usa la biblioteca estandar de Python y el servidor llama.cpp expone una API compatible con OpenAI, lo que facilita integrarlo como microservicio en flujos de preprocesado de datos.
- Demo y validacion local: despliegue con `llama-server -hf manuelgscom/esanon-qwen3.5-2b:Q4_K_M -ngl 99 -c 8192 --reasoning-budget 0` para pruebas en maquina local sin GPU dedicada de gran tamano.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Deteccion de datos personales | esanon-bench, parte A (sintetica) | F1 estricto, textos en castellano, 18 tipos | 0,9973 |
| Deteccion de datos personales | esanon-bench, parte B (escrita por otro LLM) | F1 estricto, textos en castellano, 18 tipos | 0,9961 |
| Deteccion de datos personales | esanon-bench, parte C (MEDDOCAN) | F1 estricto, textos en castellano, 18 tipos | 0,9281 |

Datos adicionales declarados en la model card:

| Metrica | Valor |
|---|---|
| Falsas alarmas | ninguna en 307 textos sin datos personales |
| Tiempo por texto | 329 ms en GPU |
| Tamano | 2B parametros, 1,3 GB |

Comparaciones declaradas por el autor en la parte B del examen: GLiNER2-PII obtiene 0,746 y un Qwen3.5-9B sin ajuste fino con prompt largo obtiene 0,898, frente al 0,996 de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el GGUF Q4_K_M ocupa 1,3 GB, por lo que la huella de pesos en GPU ronda esa cifra mas la cache KV.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta 329 ms por texto en GPU sin detallar el hardware.
- Cabe en GPU consumer: si, con el GGUF Q4_K_M de 1,3 GB es viable en tarjetas consumer con al menos unos pocos GB de VRAM libres; no se dan modelos concretos.
- Opciones de despliegue: llama.cpp (build `b1b770d` o posterior) mediante `llama-server` con `-ngl 99 -c 8192 --reasoning-budget 0`; el adaptador PEFT puede cargarse con la libreria `peft` de Hugging Face. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: 329 ms por texto en GPU segun el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 parte B (esanon-bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esanon-qwen3.5-2b | 2B (base) + LoRA | no disponible | 0,996 | Apache 2.0 | Hugging Face (PEFT y GGUF) |
| GLiNER2-PII | no disponible | no disponible | 0,746 | no disponible | detector dedicado existente |
| Qwen3.5-9B sin ajuste fino (prompt largo) | 9B | no disponible | 0,898 | no disponible | modelo generalista |

Los datos de la comparativa proceden de la model card del autor y no han sido verificados de forma independiente.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- El modelo esta afinado especificamente para castellano de Espana y America; los metadatos declaran es y en, pero el rendimiento en otros idiomas no esta documentado.
- El uso recomendado requiere desactivar el razonamiento y fijar `temperature` 0; desviarse de esa configuracion puede degradar la precision de la extraccion.
- El sistema de tipos de entidad es cerrado (18 tipos); datos personales fuera de esa lista no seran detectados.
- No hay informacion sobre sesgos, tasa de alucinacion en produccion ni comportamiento con textos muy largos mas alla del contexto configurado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B debe cumplir su propia licencia, no detallada en la informacion disponible.
- No se documentan limitaciones de contexto ni latencia en CPU; las cifras de 329 ms corresponden a GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion esanon-bench: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Coleccion esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Script de referencia: https://huggingface.co/manuelgscom/esanon-qwen3.5-2b/resolve/main/esanon.py
- Demo en video: https://huggingface.co/manuelgscom/esanon-qwen3.5-2b/resolve/main/assets/demo.mp4
- Grafica de precision frente a velocidad: https://huggingface.co/manuelgscom/esanon-qwen3.5-2b/resolve/main/assets/accuracy-vs-speed.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
