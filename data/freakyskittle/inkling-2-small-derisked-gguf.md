# freakyskittle/Inkling-2-Small-Derisked-GGUF

## Resumen

Inkling-2-Small-Derisked GGUF es la colección de cuantizaciones en formato GGUF del checkpoint Blackfrost-Research/Inkling-2-Small-Derisked, un modelo de mezcla de expertos (MoE) de 593.722.979.328 parámetros derivado de thinkingmachines/Inkling-2-Small. El trabajo de cuantización lo publica el usuario freakyskittle y está pensado para su uso con llama.cpp, incluyendo soporte de texto e imagen. El modelo base conserva la arquitectura MoE de 48 capas y 384 expertos con enrutamiento top-8, y incorpora una torre de visión, por lo que la pipeline declarada es image-text-to-text.

La relevancia de esta ficha radica en que el checkpoint original almacena los expertos de las capas 0-39 en NVFP4 y los de las capas 40-47 en MXFP8, con el resto en BF16. Eso permite generar cuantizaciones que copian bit a bit los expertos NVFP4 y, por tanto, no degradan la parte mayoritaria del modelo aunque se comprima el resto de pesos. El resultado son ficheros que van desde 216 GB (Q2_K) hasta 484 GB (NVFP4-BF16 sin pérdida), lo que sitúa al modelo fuera del alcance de GPUs de consumo y lo orienta a despliegues con gran cantidad de RAM de sistema y GPUs profesionales.

El modelo se publica bajo licencia Apache-2.0 según la model card, si bien los pesos Derisked quedan sujetos a los términos del modelo upstream Inkling-2-Small, que deben revisarse antes de redistribuir. La fecha de creación del repositorio es el 27 de noviembre de 2026 y la última actualización el 3 de diciembre de 2026, con 1.687 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 384 expertos, top-8), con torre de visión |
| Parametros totales | 593.722.979.328 (593,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantizacion | NVFP4-BF16 (sin pérdida), Q8_0-NVFP4, Q6_K-NVFP4, Q5_K_M-NVFP4, UD-Q4_K_XL, IQ4_XS-NVFP4, Q3_K_M, Q2_K; mmproj en BF16/F16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos Derisked sujetos a términos del upstream Inkling-2-Small) |
| Formato de pesos | GGUF (shards divididos), más mmproj para visión |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 48 capas, 384 expertos por capa y enrutamiento top-8, según la model card del cuantizador. La particularidad del checkpoint fuente es su mezcla de precisiones: los expertos de las capas 0-39 están almacenados en NVFP4, los de las capas 40-47 en MXFP8 y el resto de pesos en BF16. Esta estructura condiciona todo el proceso de cuantización, porque comprimir por debajo de 4 bits los expertos NVFP4 obliga a recuantizarlos y, por tanto, a introducir pérdida real; por encima de 4 bits no se gana calidad porque la fuente ya es de 4 bits.

Las cuantizaciones marcadas como NVFP4 bit-exact copian los expertos de las capas 0-39 sin modificar y aplican el tipo base elegido al resto de pesos; los expertos de las capas 40-47 (MXFP8 en origen, BF16 en el fichero sin pérdida) siguen el tipo base de cada cuantización. Todas las variantes usan una importance matrix calculada sobre el fichero NVFP4-BF16 sin pérdida con texto de calibración de 10 x 2048 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona una cabeza draft MTP / DSpark que todavía no está incluida en esta publicación.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` y la plantilla de chat empleada en las pruebas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de visión y los ficheros mmproj en BF16, F16 o F32.
- Razonamiento y generación de código: la prueba de humo del cuantizador exige escribir un `primes.py` con una función `is_prime` que se ejecute y produzca los primos correctos por debajo de 50.
- Soporte de plantilla de chat vía `--jinja` en llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingües: no disponible.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible.

## Casos de uso

- Asistente conversacional de propósito general autoalojado: el modelo puede atender diálogos multi-turno con 16.384 tokens de contexto en el ejemplo de llama.cpp, lo que encaja en despliegues donde la conversación debe permanecer en infraestructura propia.
- Análisis de documentos con imágenes: al combinar texto y visión mediante `--mmproj`, puede describir capturas, diagramas o páginas escaneadas y responder preguntas sobre ellas en un mismo flujo.
- Generación de código en pipelines internos: la prueba de humo valida la escritura de scripts Python ejecutables, por lo que puede usarse para generar utilidades, tests o parches en entornos controlados con revisión humana.
- Investigación sobre cuantización extrema: al ser un MoE de casi 600 B con expertos NVFP4 nativos, sirve como banco de pruebas para estudiar la degradación de calidad entre Q2_K (216 GB) y NVFP4-BF16 sin pérdida (484 GB).
- Despliegue con offloading de expertos: la opción `-ot "exps=CPU"` permite mantener los expertos en RAM de sistema y el resto en GPU, útil en servidores con mucha memoria y GPUs de gama profesional.
- Evaluación comparativa de kernels NVFP4: en GPUs Blackwell los expertos NVFP4 se ejecutan de forma nativa; en otras arquitecturas caen a kernels de CPU, lo que permite medir el impacto del hardware en el rendimiento.
- Prototipado de asistentes multimodales con llama.cpp: al integrarse en `llama-server`, puede conectarse a interfaces compatibles con la API de OpenAI para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación documentada es una prueba de humo cualitativa: el cuantizador marca un fichero como "passed" cuando carga en `llama-server` y, con la plantilla de chat a temperatura 0, genera un `primes.py` con una función `is_prime` que parsea, se ejecuta e imprime correctamente los primos por debajo de 50.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros van de 216 GB (Q2_K) a 484 GB (NVFP4-BF16); el ejemplo de uso con UD-Q4_K_XL ocupa 342 GB, con los expertos en RAM de sistema y el resto en GPU.
- GPU recomendadas: GPUs Blackwell para ejecutar los expertos NVFP4 de forma nativa; en otras arquitecturas los expertos caen a kernels de CPU, por lo que la GPU pierde buena parte de su ventaja.
- GPU de consumo: no cabe en ninguna GPU de consumo actual; el modelo exige memoria agregada muy superior a la de una RTX 4090 (24 GB) incluso en la cuantización más agresiva.
- Opciones de despliegue: llama.cpp `master` con soporte de Inkling 2 (commits que incluyan los PR #32217 para texto y visión y #32657 para escalas NVFP4 por experto), mediante `llama-server`. No se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Carga de shards: se apunta llama.cpp al primer fragmento (`*-00001-of-*.gguf`) y carga el resto automáticamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-Derisked GGUF (esta ficha) | 593,7 B (MoE, 384 expertos, top-8) | no disponible | Apache-2.0 (sujeto a términos upstream) | GGUF + mmproj | Hugging Face, llama.cpp |
| Blackfrost-Research/Inkling-2-Small-Derisked | no disponible | no disponible | sujeta a términos upstream | safetensors (checkpoint fuente) | Hugging Face |
| thinkingmachines/Inkling-2-Small | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos upstream en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Solo deben usarse las cuantizaciones marcadas como "passed" en la tabla del autor; el resto no ha superado la prueba de humo y puede estar roto.
- Los ficheros mmproj no se han probado todavía con una imagen real según la model card, por lo que la ruta de visión no está validada de extremo a extremo.
- Las cuantizaciones por debajo de 4 bits (Q3_K_M y Q2_K) recuantizan los expertos NVFP4 y, por tanto, introducen pérdida de calidad respecto al checkpoint fuente.
- La cabeza draft MTP / DSpark no está incluida, de modo que no se puede aprovechar la decodificación especulativa asociada.
- El tamaño del repositorio (2.551,4 GB) y de cada fichero (216-484 GB) hace inviable su uso en hardware de consumo y complica la descarga y el almacenamiento.
- La licencia Apache-2.0 del modelo base convive con los términos del upstream Inkling-2-Small aplicables a los pesos Derisked; es necesario revisarlos antes de redistribuir o desplegar en producción.
- No hay información sobre sesgos, tasas de alucinación, cobertura idiomática ni evaluación de seguridad del modelo.
- El soporte depende de una versión concreta de llama.cpp `master`; versiones anteriores no cargarán el modelo correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/freakyskittle/Inkling-2-Small-Derisked-GGUF
- Modelo base (Derisked): https://huggingface.co/Blackfrost-Research/Inkling-2-Small-Derisked
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Small
- PR de llama.cpp con soporte de Inkling 2 (texto y visión): https://github.com/ggml-org/llama.cpp/pull/32217
- PR de llama.cpp con escalas NVFP4 por experto: https://github.com/ggml-org/llama.cpp/pull/32657
