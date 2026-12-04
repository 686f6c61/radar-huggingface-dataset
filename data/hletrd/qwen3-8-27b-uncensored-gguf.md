# hletrd/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd. Se trata de un finetune que elimina la direccion de rechazo (refusal direction) de los pesos originales mediante una tecnica de abliteration, de modo que el modelo responde a muchas peticiones que el modelo base declina. El resultado se ha convertido a GGUF y cuantizado en cinco niveles para su uso con llama.cpp.

El modelo conserva la naturaleza multimodal del original (pipeline image-text-to-text), incluyendo proyectores de vision en formato F16 y Q8_0, y mantiene un modo de razonamiento opcional que puede desactivarse mediante el parametro enable_thinking. Con 27.320.697.856 parametros totales, se posiciona en la gama de modelos densos de ~27B, un tamano que permite despliegue en GPUs de consumo alta con cuantizaciones Q4_K_M o IQ4_XS.

Su relevancia practica radica en la combinacion de tres factores: licencia Apache 2.0, soporte de entrada de imagenes y texto, y una ventana de contexto que el autor documenta hasta 256K en configuraciones de alta memoria. La publicacion incluye una matriz de importancia (imatrix) y tablas de divergencia KL frente a los pesos BF16, lo que facilita evaluar la perdida de calidad por cuantizacion antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B); no se detalla en la informacion disponible |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 256K segun el autor (32K en GPU de 24 GB, 128K en 48 GB, 256K en 80 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M; proyectores de vision en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); imatrix incluida |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27.320.697.856 parametros con capacidad multimodal (image-text-to-text). Sobre esos pesos, el autor aplica una modificacion de direccion de rechazo (abliteration) que elimina la direccion asociada a las respuestas de negativa, reduciendo la tasa de rechazos. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovacion tecnica documentada es el proceso de cuantizacion: se genero una matriz de importancia (Qwen3.8-27B-Uncensored.imatrix, 27,30 MB) empleada para los niveles cuantizados, y se publican metricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 del propio modelo modificado. El modelo conserva el modo de razonamiento del original, activable o desactivable mediante la opcion enable_thinking del chat template. Se requiere llama.cpp en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con llama.cpp (flag --jinja).
- Razonamiento opcional: el modo thinking puede desactivarse para obtener respuestas directas sin la pasada de razonamiento.
- Entrada de imagenes: soporte image-text-to-text mediante los proyectores mmproj en F16 o Q8_0.
- Reduccion de rechazos: responde a un conjunto mas amplio de peticiones que el modelo base, segun declara el autor.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos de idioma.
- Compatibilidad con endpoints (tag endpoints_compatible) para servir el modelo mediante API.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Asistente conversacional autoalojado: desplegado con llama-server y la plantilla jinja, gestiona dialogos multi-turno con contexto configurable de 32K a 256K segun el hardware, sin dependencia de APIs externas.
- Analisis de documentos e imagenes: gracias al pipeline image-text-to-text y a los proyectores mmproj, permite extraer descripcion o responder preguntas sobre capturas, diagramas o fotografias en un flujo local.
- Generacion de contenido sin filtros editoriales: en entornos de escritura creativa o investigacion sobre comportamiento de modelos, la eliminacion de la direccion de rechazo permite explorar respuestas que el modelo base bloquearia.
- Investigacion sobre alineacion y seguridad: util como contrapunto experimental para estudiar como varian las respuestas al eliminar la direccion de rechazo, comparando con el modelo base Qwen3.8-27B.
- Procesamiento por lotes en estaciones de trabajo: con Q4_K_M (16,6 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB y permite ejecutar tareas de generacion a gran escala en local.
- Despliegue en hardware Apple Silicon: las versiones Q8_0 caben en Mac Studio con memoria unificada de 128 GB o superior, habilitando inferencia con contexto de 256K sin GPU dedicada.
- Traduccion y asistencia en ingles y coreano: el modelo declara soporte para ambos idiomas, adecuado para tareas bilingues en esos pares linguisticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente publica metricas de fidelidad de cuantizacion frente a los pesos BF16 del modelo modificado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,001064 | 98,593% | 0,000521 | 99,091% | 0,001092 | 98,725% |
| Q6_K | 22,431 GB | 0,002484 | 97,652% | 0,001347 | 98,737% | 0,003059 | 97,931% |
| Q4_K_M | 16,564 GB | 0,011575 | 95,127% | 0,010301 | 97,379% | 0,019801 | 94,529% |
| IQ4_XS | 15,309 GB | 0,019903 | 93,534% | 0,014817 | 96,595% | 0,031508 | 93,441% |
| Q3_K_M | 13,501 GB | 0,055710 | 89,775% | 0,031113 | 94,672% | 0,088113 | 89,088% |

## Requisitos de hardware

- VRAM estimada: 13,5 GB (Q3_K_M), 15,3 GB (IQ4_XS), 16,6 GB (Q4_K_M), 22,4 GB (Q6_K) y 29,0 GB (Q8_0); anadir 0,6-0,9 GB para el proyector de vision.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y contexto de 32K; RTX 5090 (32 GB) con Q6_K y 32K.
- GPU profesional: RTX 6000 Ada o dos GPUs de 24 GB (48 GB) con Q8_0 y 128K; H100 (80 GB), H200, B200 o B300 con Q8_0 y 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 GB o 512 GB) con Q8_0 y 256K.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior; el tag endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-GGUF (este) | 27,3B | hasta 256K | texto + imagen | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | texto + imagen | Apache 2.0 | safetensors en HF |
| Alternativas de ~27B sin abliteration | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa de rendimiento frente a otras alternativas no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es la eliminacion de la direccion de rechazo y la conversion a GGUF con cinco niveles de cuantizacion.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo puede incrementar la probabilidad de generar contenido danino, sesgado o inapropiado; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad en la informacion disponible.
- Idiomas soportados limitados a ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- La ventana de contexto maxima de 256K depende del hardware; en GPUs de 24 GB se reduce a 32K.
- Aunque la licencia es Apache 2.0, el autor indica que los pesos fueron modificados y que debe consultarse el archivo NOTICE; conviene revisar las obligaciones de atribucion antes de uso comercial.
- La cuantizacion Q3_K_M muestra una perdida notable de fidelidad (KL de 0,0557 en WikiText-2, top-1 del 89,775%), por lo que no se recomienda para tareas sensibles a la precision.
- Requiere una version concreta o posterior de llama.cpp; versiones anteriores pueden no cargar correctamente el modelo o los proyectores de vision.
- El modelo tiene 0 likes y unas 2249 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/LICENSE
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
