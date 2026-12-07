# hletrd/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd. Se trata de un finetune del modelo base de Qwen en el que se ha eliminado la direccion de rechazo (refusal direction) directamente de los pesos, una tecnica conocida como abliteration, de modo que el modelo responde a muchas peticiones que el original declina. El resultado se ha convertido a GGUF y se ha cuantizado para su uso con llama.cpp.

El modelo conserva la arquitectura y el tamano del base: 27.320.697.856 parametros totales (unos 27,3 mil millones), con capacidad multimodal de tipo image-text-to-text, segun el pipeline declarado, y un proyector de vision distribuido aparte en formato mmproj. La model card menciona soporte de modo de razonamiento con etiquetas think y una ventana de contexto que, segun la tabla de hardware del autor, alcanza hasta 256K tokens en configuraciones de memoria alta.

Su relevancia practica radica en que ofrece una via de despliegue local de un modelo de 27B multimodal con cuantizaciones que caben en GPU de consumo (16,6 GB en Q4_K_M para una RTX 4090 o 3090), manteniendo una fidelidad alta respecto a los pesos BF16 originales segun las metricas de divergencia KL publicadas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (unos 27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens segun la tabla de hardware del autor; 32K en configuraciones de 24-32 GB de VRAM |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M; proyector de vision en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero imatrix para las cuantizaciones |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, del que no se detallan en la informacion disponible ni la composicion del dataset de entrenamiento, ni el numero de tokens, ni si hubo fases de RLHF o DPO. La intervencion de hletrd consiste en la eliminacion de la direccion de rechazo de los pesos (abliteration), seguida de la conversion a GGUF y la cuantizacion con llama.cpp, empleando una importance matrix (imatrix) para mejorar la fidelidad de los niveles bajos.

La model card menciona un modo de razonamiento que puede desactivarse mediante el parametro enable_thinking en la plantilla de chat, lo que sugiere que el modelo base incorpora una fase de razonamiento previa a la respuesta. El soporte de vision se implementa mediante un proyector multimodal separado (mmproj) que debe cargarse junto con el modelo principal.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con Jinja en llama.cpp.
- Modo de razonamiento activable o desactivable (etiquetas think); al desactivarlo responde directamente sin la pasada de razonamiento.
- Entrada de imagenes mediante el proyector mmproj (pipeline image-text-to-text).
- Reduccion de rechazos: responde a muchas peticiones que el modelo base declina.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos declarados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de consumo: con el fichero Q4_K_M (16,6 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB y permite 32K de contexto, adecuado para asistentes personales o prototipado sin depender de la nube.
- Procesamiento de documentos con imagenes: al cargar el mmproj F16 o Q8_0, el modelo puede recibir capturas, diagramas o paginas escaneadas y generar descripciones o extraer informacion en texto.
- Analisis de conversaciones largas: los ficheros Q8_0 en configuraciones de 48 GB o mas (RTX 6000 Ada, H100, Mac Studio con memoria unificada) permiten hasta 256K de contexto, util para resumir o consultar corpus extensos en una sola pasada.
- Investigacion sobre alineacion y seguridad: la eliminacion de la direccion de rechazo permite estudiar el comportamiento del modelo sin las capas de negativa del original, comparando respuestas frente al base en tareas controladas.
- Generacion de contenido creativo sin filtros: para guiones, ficcion o material editorial donde el modelo base rechazaria ciertas tematicas, este finetune responde directamente.
- Evaluacion de cuantizaciones: la publicacion incluye metricas de divergencia KL y top-1 frente a BF16 para cada nivel, lo que permite medir el impacto de la cuantizacion en tareas propias antes de elegir fichero.
- Servicio de inferencia ligero con llama-server: el binario incluido en llama.cpp permite exponer el modelo como endpoint compatible con la API de chat, integrable en aplicaciones internas.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye metricas de fidelidad de cuantizacion frente a los pesos BF16 del propio modelo:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,001064 | 98,593% | 0,000521 | 99,091% | 0,001092 | 98,725% |
| Q6_K | 22,431 GB | 0,002484 | 97,652% | 0,001347 | 98,737% | 0,003059 | 97,931% |
| Q4_K_M | 16,564 GB | 0,011575 | 95,127% | 0,010301 | 97,379% | 0,019801 | 94,529% |
| IQ4_XS | 15,309 GB | 0,019903 | 93,534% | 0,014817 | 96,595% | 0,031508 | 93,441% |
| Q3_K_M | 13,501 GB | 0,055710 | 89,775% | 0,031113 | 94,672% | 0,088113 | 89,088% |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,5 GB (Q3_K_M), 15,3 GB (IQ4_XS), 16,6 GB (Q4_K_M), 22,4 GB (Q6_K) y 29,0 GB (Q8_0), a los que se suman 0,6-0,9 GB del proyector de vision si se usa entrada de imagen.
- GPU de consumo: una RTX 4090 o RTX 3090 de 24 GB ejecuta Q4_K_M con 32K de contexto; una RTX 5090 de 32 GB permite Q6_K con 32K.
- GPU profesional: RTX 6000 Ada o dos GPU de 24 GB (48 GB) ejecutan Q8_0 con 128K de contexto; una H100 de 80 GB, una H200 de 141 GB, una B200 o una B300 permiten Q8_0 con 256K.
- Memoria unificada: Mac Studio M5 Max o Ultra y DGX Spark (128 GB o mas) ejecutan Q8_0 con 256K de contexto.
- Opciones de despliegue: llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior), con llama-cli y llama-server; requiere compilacion con GGML_CUDA=ON para GPU NVIDIA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-GGUF | 27,3B | hasta 256K (segun hardware) | Si (mmproj) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Si (pipeline image-text-to-text) | Apache 2.0 | Pesos originales en Hugging Face |
| Otras cuantizaciones GGUF del mismo base | 27,3B | segun fichero | Si | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal frente al base es la eliminacion de la direccion de rechazo y la conversion a GGUF.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo reduce las negativas del modelo, lo que implica un riesgo elevado de generar contenido danino, ofensivo o inapropiado; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de veracidad en la informacion disponible.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- El contexto maximo de 256K depende de la memoria disponible; en GPU de 24 GB queda en 32K.
- El uso comercial esta permitido por la licencia Apache 2.0, pero el autor modifico los pesos y publica un aviso (NOTICE); conviene revisar las obligaciones de atribucion.
- Requiere una version concreta o posterior de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8), lo que puede limitar la compatibilidad con otras herramientas de inferencia.
- No se han publicado benchmarks de capacidad, por lo que el rendimiento real en tareas concretas debe validarse antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks de cuantizacion: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
