# curv-institute/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por curv institute (curv-institute) bajo licencia Apache-2.0. El paquete esta orientado a la ejecucion de un asistente de codificacion en hardware local, con especial atencion a equipos con memoria unificada como AMD Strix Halo (128 GB) y NVIDIA GB10. La cuantizacion principal, denominada CURV-Q4_K_G2, ocupa 36,18 GB en disco repartidos en dos ficheros: uno de 24,66 GB con los pesos y otro de 11,52 GB que actua como tabla de consulta leida desde disco por llama.cpp.

El modelo base es un transformer con arquitectura MoE (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos por token), aunque la model card no detalla la composicion exacta de expertos ni la longitud de contexto nativa. Los metadatos del Hub reportan 56.376.690.560 parametros totales en los pesos, una cifra que no coincide con la denominacion comercial "35B" y que conviene tratar con cautela. El pipeline declarado es image-text-to-text, e incluye un componente de vision opcional (mmproj-BF16.gguf, 0,90 GB).

La relevancia de esta publicacion reside en su enfoque practico: ofrece una receta probada de despliegue con llama.cpp, un modo de decodificacion especulativa basada en la cabeza de prediccion multi-token integrada (MTP) y una evaluacion comparativa frente a la cuantizacion UD-Q4_K_XL de Unsloth sobre tareas de agente de codificacion. No se trata de un modelo nuevo, sino de una distribucion optimizada del modelo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE, segun el sufijo A3B) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominacion comercial 35B |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B); no confirmado en la model card |
| Longitud de contexto | no disponible (los ejemplos de despliegue usan 8.192 y 32.768 tokens) |
| Tipos de cuantizacion | CURV-Q4_K_G2, CURV-Q4_K_G, CURV-Q5_K (GGUF); componente de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen) |
| Formato de pesos | GGUF (dos partes para Q4_K_G2; mmproj-BF16.gguf para vision) |

## Arquitectura y entrenamiento

La model card no describe el proceso de entrenamiento del modelo base ni los datos utilizados; esa informacion corresponde a la ficha de Qwen/Qwen4-35B-A3B. Lo que si documenta esta publicacion es el proceso de conversion y cuantizacion: los pesos originales de Qwen se convierten a GGUF mediante llama.cpp y se cuantizan con el esquema propietario CURV, que en la variante G2 separa los pesos (24,66 GB) de una tabla de consulta de 11,52 GB leida desde disco bajo demanda. Esta separacion permite reducir la presion sobre la VRAM a costa de latencia de acceso a disco.

La innovacion tecnica destacable es el aprovechamiento de la cabeza de prediccion multi-token (MTP) integrada en el modelo para decodificacion especulativa. El runtime Gufo 0.41 propone varios tokens por paso y el modelo los verifica antes de devolverlos, lo que incrementa el throughput sin cambiar la distribucion de salida. Como alternativa, se ofrece un modelo borrador separado DFlash2 (Qwen4-35B-A3B-DFlash2-Q4_K_M.gguf) para el mismo fin. No se dispone de informacion sobre RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto configurable (8K por defecto en los ejemplos, ampliable segun memoria).
- Codificacion y tareas de agente de codificacion: la evaluacion del autor se centra en tareas de agente sobre repositorios y ficheros de codigo.
- Tool calling y function calling, con soporte del flag `--jinja` de llama.cpp para plantillas de chat.
- Entrada de imagen a texto mediante el componente de vision opcional mmproj-BF16.gguf.
- Decodificacion especulativa con cabeza MTP integrada o con modelo borrador DFlash2, con ganancias de velocidad medidas.
- Servidor compatible con la API de OpenAI (`/v1`), integrable en clientes de codificacion existentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codificacion local: el paquete esta disenado para servir un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1` y conectarlo a un cliente de codificacion; los 8.192 tokens de contexto por defecto cubren conversaciones de edicion de codigo de tamano medio.
- Revision de codigo en repositorios: la evaluacion del autor cubre 60 ficheros de 26 repositorios, lo que respalda su uso en tareas de analisis y propuesta de cambios sobre codigo existente.
- Automatizacion de agentes de codificacion multi-paso: el soporte de tool calling y de plantillas Jinja permite encadenar llamadas a herramientas dentro de un pipeline de CI/CD o de un entorno de desarrollo.
- Despliegue en estaciones de trabajo con memoria unificada: los 36,18 GB de la cuantizacion G2 caben en equipos de 128 GB como el Ryzen AI Max+ 395, lo que habilita un asistente privado sin dependencia de la nube.
- Prototipado con entrada de imagen: el componente mmproj permite pasar capturas de pantalla o diagramas al modelo para tareas de descripcion o extraccion de informacion, aunque las mediciones de calidad publicadas solo cubren texto.
- Servicio de inferencia de baja concurrencia: la configuracion recomendada (`-np 1`) sirve una sola conversacion, adecuada para uso individual o equipos pequenos con varias instancias.
- Experimentacion con decodificacion especulativa: sirve como banco de pruebas para comparar MTP integrado frente a modelo borrador DFlash2 en hardware AMD.

## Benchmarks y rendimiento

Los datos disponibles son comparaciones del autor frente a la cuantizacion UD-Q4_K_XL de Unsloth, no benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks academicos en la informacion disponible.

| Medicion | CURV-Q4_K_G2 | UD-Q4_K_XL |
|---|---:|---:|
| Tareas superadas de 30 (media de tres ejecuciones) | 27,7 | 27,0 |
| Velocidad tras prompt de 8K, cabeza MTP (tokens/s) | 99 | 92 |
| Velocidad tras prompt de 32K, cabeza MTP (tokens/s) | 104 | 92 |
| Descarga para uso de texto | 36,18 GB | 36,24 GB |

Datos adicionales del autor: en respuestas y llamadas a herramientas, las predicciones de siguiente token de G2 estuvieron aproximadamente un 8 % mas cerca del Qwen de precision completa segun divergencia KL; en codigo plano la diferencia es compatible con un empate. Con modelo borrador DFlash2 se midieron 94 tokens/s tras 8K y 91 tokens/s tras 32K en el mismo Ryzen AI Max+ 395 de 128 GB.

## Requisitos de hardware

- VRAM/memoria: la cuantizacion G2 requiere 36,18 GB en disco; el primer fichero (24,66 GB) contiene los pesos y el segundo (11,52 GB) se lee desde disco. Hay que anadir memoria para la conversacion y los buffers del runtime.
- En una RTX 3090 de 24 GB, la configuracion con descarga completa en GPU, contexto de 32K, cabeza borrador integrada y cache de contexto de 16 bits excedio la memoria disponible, segun el autor.
- Hardware probado por el autor: AMD Strix Halo (Ryzen AI Max+ 395, 128 GB) y NVIDIA GB10.
- GPU recomendadas: no disponibles de forma explicita; por capacidad de memoria, el modelo encaja en equipos con 48 GB o mas de VRAM o en sistemas de memoria unificada de 128 GB. Para GPUs de 24 GB conviene reducir `-ngl` y dejar capas en memoria del sistema.
- Opciones de despliegue: llama.cpp (compilacion con soporte de Qwen4 y la opcion `-lzm`) mediante `llama-server`; runtime Gufo 0.41 para decodificacion especulativa MTP o DFlash2. No se mencionan vLLM, TGI ni Ollama.
- Throughput medido: 99-104 tokens/s con MTP y 91-94 tokens/s con DFlash2 en Ryzen AI Max+ 395, para un solo flujo tras prompts de 8K y 32K.
- Vision: anadir `--mmproj mmproj-BF16.gguf` (0,90 GB adicionales).
- Muestreo recomendado por Qwen: temperatura 1,0, top-p 0,95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (CURV-Q4_K_G2) | 35B nominales (56,4B en metadatos) | no disponible | 27,7/30 tareas; 99-104 tok/s | Apache-2.0 | Hugging Face, 3.558 descargas |
| Qwen4-35B-A3B-GGUF (UD-Q4_K_XL, Unsloth) | mismo modelo base | no disponible | 27,0/30 tareas; 92 tok/s | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (precision completa) | mismo modelo base | no disponible | referencia de fidelidad (KL) | Apache-2.0 | Hugging Face |

No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, composicion del dataset ni evaluaciones de seguridad; esos riesgos deben consultarse en la ficha del modelo base de Qwen.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad para esta cuantizacion.
- La cuantizacion Q4 introduce desviaciones respecto al modelo de precision completa: el autor reporta un 8 % de mejora en KL frente a UD-Q4_K_XL, pero sigue siendo una aproximacion.
- La variante CURV-Q5_K se describe como "preview" y su rendimiento en tareas de codificacion independientes no esta verificado por el autor.
- La configuracion probada sirve una sola conversacion (`-np 1`) con 8.192 tokens de contexto; ampliar contexto o concurrencia exige mas memoria y puede provocar fallos de asignacion en GPUs de 24 GB.
- El uso de la tabla de consulta de 11,52 GB desde disco puede degradar la latencia en funcion del almacenamiento; no se publican mediciones al respecto.
- El pipeline declarado es image-text-to-text, pero las mediciones de calidad publicadas cubren solo texto; el rendimiento con imagenes no esta cuantificado.
- La discrepancia entre la denominacion "35B" y los 56,4B parametros de los metadatos del Hub debe verificarse antes de dimensionar el hardware.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los terminos del modelo base de Qwen por si imponen condiciones adicionales.
- El modelo requiere una compilacion de llama.cpp con soporte de Qwen4 y la opcion `-lzm`; las versiones estandar pueden no cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/curv-institute/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Gufo: https://github.com/gufo-org/gufo
- Modelo borrador DFlash2: https://huggingface.co/gufo-org/Qwen4-35B-A3B-DFlash2-GGUF
- Evaluacion actual: gates/RECORD-qwen4-v2.md (en el repositorio del modelo)
- Evaluacion previa: gates/RECORD-qwen4-v1.md (en el repositorio del modelo)
- Sumas de verificacion: SHA256SUMS (en el repositorio del modelo)
- curv institute: https://curv.institute
