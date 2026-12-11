# changliu8541/Qwen4-35B-A3B-Uncensored-mlx

## Resumen

Qwen4-35B-A3B-Uncensored-mlx es una version cuantizada a 4 bits en formato MLX del modelo AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, que a su vez es un ajuste fino (fine-tune) sin censura de Qwen/Qwen4-35B-A3B. El autor de esta conversion es el usuario de Hugging Face changliu8541, que se ha limitado a transformar los pesos bf16 originales a cuantizacion afin de 4 bits (grupo de 64, 4,505 bits por peso de media) sin modificar los pesos mas alla de la cuantizacion. El resultado es un checkpoint de aproximadamente 29 GB pensado para ejecutarse en Apple Silicon mediante la libreria MLX.

El modelo pertenece a la familia Qwen4 y emplea una arquitectura MoE (mixture of experts) con el identificador interno `qwen4_moe`, con 55.518.000.128 parametros totales segun el recuento real de safetensors (el nombre comercial indica 35B-A3B, es decir, aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token, aunque el recuento del fichero de pesos es superior). Es un modelo exclusivamente de texto en esta conversion: la torre de vision del modelo original no esta soportada por el cargador de MLX.

Su relevancia es practica: permite ejecutar un modelo de tipo MoE de gran tamano en un Mac de gama alta (probado en un M3 Max de 128 GB con unos 67 tokens/s de generacion y 31 GB de memoria pico), algo que seria inviable con los pesos en bf16. La limitacion principal es de madurez del ecosistema: la version publicada de mlx-lm (0.32.2 y anteriores) no soporta aun la arquitectura `qwen4_moe`, por lo que es necesario instalar una rama concreta del pull request abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (identificador `qwen4_moe`, familia Qwen4) |
| Parametros totales | 55.518.000.128 (segun safetensors) |
| Parametros activos | aproximadamente 3B (denominacion A3B del nombre comercial; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin, group size 64 (4,505 bits por peso de media) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 31,3 GB, checkpoint de aproximadamente 29 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con el identificador de arquitectura `qwen4_moe` que MLX debe reconocer explicitamente. El modelo base Qwen/Qwen4-35B-A3B se distribuye con pesos en bf16 y safetensors; sobre el se aplico un fine-tune sin censura por parte de AtomicChat, y finalmente changliu8541 realizo la conversion a MLX con cuantizacion de 4 bits mediante `mlx_lm.convert` (MLX 0.32.5 y mlx-lm en el commit `7b35ab5` de la rama `qwen4-moe`). No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica destacable de esta ficha no esta en el modelo sino en el proceso de conversion: la cuantizacion afin de 4 bits con grupo de 64 reduce el peso a unos 29 GB manteniendo un ratio de 4,505 bits por peso, lo que hace viable la inferencia en memoria unificada de Apple Silicon. El modelo incluye un tokenizer custom en Python (`tokenization_qwen4.py`, copiado sin cambios del upstream) que exige `trust_remote_code=True` y que no funciona con la plantilla de chat automatica de mlx-lm, por lo que hay que escribir el formato de chat manualmente en el prompt y usar `--ignore-chat-template`. El modelo razona dentro de etiquetas think antes de dar la respuesta.

## Capacidades

- Generacion de texto y razonamiento: el modelo produce cadenas de razonamiento internas (etiquetas think) antes de la respuesta final, segun la model card.
- Razonamiento multi-paso: el formato de prompt documentado incluye la apertura de un bloque de razonamiento, lo que sugiere soporte de cadenas de pensamiento.
- Codigo y matematicas: no confirmado explicitamente en la informacion disponible, aunque es esperable en la familia Qwen4; no se aportan datos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: no disponible; la model card no declara idiomas.
- Vision: no soportada en esta conversion MLX (la torre de vision no la carga el loader de MLX).
- Audio: no disponible.
- Sin censura: el fine-tune upstream esta etiquetado como "uncensored", lo que implica ausencia de rechazos alineados, con los riesgos asociados.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un MoE de gran tamano en un Mac Studio o MacBook Pro con memoria unificada suficiente (probado en M3 Max de 128 GB a unos 67 tokens/s), usando MLX como runtime nativo y evitando GPUs dedicadas.
- Prototipado de razonamiento con cadenas de pensamiento: el modelo genera bloques de razonamiento internos, util para experimentar con tecnicas de prompting que separan el razonamiento de la respuesta final en entornos de investigacion locales.
- Generacion de texto creativo sin restricciones de alineacion: el fine-tune sin censura permite explorar generacion de ficcion, dialogos o contenido que los modelos alineados rechazan; requiere revision humana obligatoria antes de cualquier publicacion.
- Evaluacion comparativa de cuantizaciones: al ser una conversion 4-bit de un modelo mayor, sirve para medir la perdida de calidad frente al bf16 original en tareas concretas de razonamiento o generacion.
- Desarrollo de herramientas sobre mlx-lm: el modelo depende de una rama no fusionada del pull request de mlx-lm, por lo que es un caso de prueba realista para validar soporte de nuevas arquitecturas MoE en el ecosistema MLX.
- Experimentacion en investigacion de alineacion: comparar el comportamiento del modelo sin censura frente a su base alineada permite estudiar sesgos, rechazos y derivas de contenido en entornos controlados.
- Despliegue en pipelines de generacion de texto por lotes: con 29 GB de pesos y una velocidad de decodificacion de decenas de tokens por segundo, es adecuado para tareas offline de resumen o reescritura en maquinas Apple de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es de inferencia: aproximadamente 67 tokens/s de generacion y 31 GB de memoria pico en un Apple M3 Max de 128 GB.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 29 GB de pesos en 4 bits; la model card reporta 31 GB de memoria pico durante la generacion en un M3 Max de 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (probado en M3 Max de 128 GB). No hay datos de ejecucion en A100, H100 o RTX 4090 para este checkpoint MLX.
- Cabe en GPU consumer: no hay datos; en el ecosistema MLX el requisito es memoria unificada de al menos unos 32 GB libres, lo que apunta a configuraciones de 64 GB o superiores para trabajar con margen.
- Opciones de despliegue: MLX con mlx-lm (rama del PR #2140 en el commit `7b35ab57159442082a64f0a8282ea61b4940cd17`), con `tiktoken` y `xgrammar` instalados y `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversion.
- Latencia y throughput: aproximadamente 67 tokens/s de generacion en M3 Max de 128 GB; sin datos de latencia de prefill ni de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-mlx (esta ficha) | 55.518.000.128 totales (A3B activos) | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face, requiere rama de mlx-lm |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (upstream) | mismos pesos que el modelo base | no disponible | GGUF (cuantizaciones no detalladas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base original) | 35B-A3B (denominacion comercial) | no disponible | bf16 safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de contexto declarado para ninguno de los tres, por lo que la comparacion se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo sin censura: el fine-tune upstream elimina los rechazos alineados, por lo que puede generar contenido ofensivo, ilegal o danino; es imprescindible filtrar y revisar en cualquier uso con usuarios finales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; como todo modelo generativo, puede inventar hechos, citas o codigo incorrecto.
- Soporte de ecosistema incompleto: la version publicada de mlx-lm no soporta `qwen4_moe`; hay que instalar una rama concreta de un pull request abierto, lo que implica riesgo de cambios incompatibles y falta de soporte oficial.
- Tokenizer custom: requiere `trust_remote_code=True` y no funciona con la plantilla de chat automatica de mlx-lm; hay que escribir el formato de chat a mano.
- Solo texto en esta conversion: la torre de vision del modelo original no esta soportada por el loader de MLX.
- Contexto e idiomas no declarados: la model card no especifica longitud de contexto ni idiomas soportados, lo que dificulta planificar despliegues multilingues o con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura sigue sujeto a la legislacion aplicable y a las politicas de la plataforma de destino.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente de la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changliu8541/Qwen4-35B-A3B-Uncensored-mlx
- Modelo base (GGUF sin censura): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Pull request de soporte Qwen4 MoE en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada para la conversion: https://github.com/jundot/mlx-lm (commit `7b35ab57159442082a64f0a8282ea61b4940cd17`)
