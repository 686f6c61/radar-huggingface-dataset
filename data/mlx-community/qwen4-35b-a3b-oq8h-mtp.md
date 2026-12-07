# mlx-community/Qwen4-35B-A3B-oQ8h-mtp

## Resumen

Qwen4-35B-A3B-oQ8h-mtp es una cuantizacion de precision mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El checkpoint lo publica el equipo de mlx-community, orientado a la ejecucion eficiente en hardware Apple Silicon mediante el runtime oMLX. El modelo base activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones, lo que permite un equilibrio entre capacidad y coste de inferencia.

La particularidad de esta version es el uso del formato oQh (oMLX), que almacena las capas lineales del decodificador como codigos uniformes rotados con Hadamard y calibrados contra la matriz de Gram de entrada. Esto exige el runtime oMLX v0.8.5 o superior: ni mlx-lm ni mlx-vlm estandar pueden cargarlo. Ademas incorpora una cabeza de prediccion mult token (MTP) que habilita decodificacion especulativa, y una tabla de embeddings n-gram de 20.000 millones de parametros.

El checkpoint ocupa 61,1 GB en disco (56,86 GiB) con un promedio efectivo de 8,595 bits por peso contando la tabla n-gram, o 8,366 bits/peso excluyendola. Esta pensado para equipos Apple con memoria unificada amplia (el benchmark de velocidad se realizo en un M3 Max con 128 GB), y su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con vision encoder, cabeza MTP y embeddings n-gram |
| Parametros totales | 33.167.571.603 (pesos reales en safetensors); 56.823B logicos incluyendo tabla n-gram |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh rotado 8-bit grupo 128, afin 8-bit grupo 64 y 128, n-gram afin 8-bit grupo 32, BF16 para 0,470B de pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato oQh propietario de oMLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades de vision y lenguaje (pipeline image-text-to-text). La variante aqui descrita anade una cabeza de prediccion mult token (MTP) de 0,859B de parametros logicos que permite decodificacion especulativa: con MTP activado la salida codiciosa es identica a la obtenida sin el, pero el rendimiento mejora. Tambien incluye un encoder de vision de 0,447B y una tabla de embeddings n-gram de 20,480B que representa el 36% de los pesos logicos del checkpoint.

El proceso de cuantizacion lo realiza la herramienta oQ de oMLX v0.8.5 con calibracion heredada de oQe: matriz de importancia calculada sobre 1024 muestras de 512 tokens. Las capas lineales del decodificador se almacenan como codigos uniformes rotados con Hadamard, cuantizados contra la matriz de Gram de su entrada (formato oQh). El repositorio incluye un tokenizer plano (tokenizer.json y plantilla Jinja) que reproduce los mismos ids y prompts de chat que la implementacion de referencia, sin necesidad de Trust Remote Code. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Generacion de codigo, con resultado de 92,1 en HumanEval en la evaluacion del autor.
- Razonamiento matematico, con 96,4 en GSM8K.
- Modo thinking activable y desactivable, con soporte de razonamiento pasado en el historial de chat.
- Soporte de herramientas (tools) en la plantilla de chat Jinja, equivalente a la implementacion de referencia.
- Decodificacion especulativa mediante cabeza MTP (hasta x1,27 de aceleracion medida).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo alcanza 92,1 en HumanEval y puede integrarse en editores o pipelines de CI/CD ejecutandose en un Mac Studio o MacBook Pro con memoria unificada suficiente, sin depender de la nube.
- Razonamiento matematico asistido: con 96,4 en GSM8K resulta adecuado para tutoria o resolucion de problemas paso a paso, activando el modo thinking para descomponer enunciados complejos.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre capturas, diagramas o formularios escaneados combinados con instrucciones textuales.
- Agentes con tool calling: la plantilla de chat soporta definicion de herramientas, lo que permite construir agentes que consulten APIs o ejecuten funciones en flujos multi-paso.
- Generacion de texto asistida con contexto largo: util para resumir o redactar a partir de conversaciones extensas, aunque la longitud de contexto no esta documentada en esta ficha.
- Prototipado e investigacion en entornos Apple: la licencia Apache 2.0 y el formato MLX permiten experimentar con cuantizacion de precision mixta y decodificacion especulativa en hardware de consumo de gama alta.
- Despliegue de un asistente conversacional privado: al ejecutarse localmente con oMLX, los datos no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados del autor en oMLX v0.8.5, decodificacion codiciosa, thinking desactivado, sobre la misma muestra sembrada (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164 preguntas):

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval | Misma respuesta que oQ8h |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-mtp (este modelo) | 69,2 | 90,7 | 96,4 | 92,1 | referencia |
| Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 | 91,7% |
| Qwen4-35B-A3B-oQ4h | 72,0 | 94,0 | 95,6 | 90,9 | 89,6% |
| Qwen4-35B-A3B-oQ3e-mtp | 74,2 | 92,3 | 94,4 | 90,2 | 87,5% |

Velocidad de decodificacion en oMLX v0.8.5 sobre Apple M3 Max de 128 GB, codiciosa, thinking desactivado, media de tres prompts (relato, codigo y matematicas, unos 600 tokens cada uno):

| Modelo | MTP off | MTP on | Aceleracion |
|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-mtp (este modelo) | 73,0 tok/s | 92,4 tok/s | x1,27 |
| Qwen4-35B-A3B-oQ3e-mtp | 101,8 tok/s | 122,9 tok/s | x1,21 |
| Qwen4-35B-A3B-oQ4h-mtp | 80,8 tok/s | 104,2 tok/s | x1,29 |
| Qwen4-35B-A3B-oQ6e-mtp | 86,1 tok/s | 109,0 tok/s | x1,27 |

## Requisitos de hardware

- Almacenamiento: 61,1 GB para el checkpoint completo; se recomienda margen adicional para el runtime y la cache.
- Memoria unificada: el benchmark se ejecuto en un Apple M3 Max con 128 GB; con 8,595 bits/peso efectivos, se necesita un equipo Apple con memoria unificada holgada (orientativamente 64 GB o mas, aunque no se especifica el minimo oficial).
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada suficiente; no es compatible con CUDA ni con GPU NVIDIA por el formato oQh.
- Cabe en GPU de consumo: si, en Mac de gama alta con memoria unificada amplia; no en tarjetas graficas discretas convencionales.
- Despliegue: exclusivamente mediante oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estandar no pueden cargar el formato. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 73,0 tok/s con MTP desactivado y 92,4 tok/s con MTP activado en M3 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-mtp (este) | 35B (3B activos) | no disponible | 69,2 | 92,1 | Apache 2.0 | MLX/oMLX |
| Qwen4-35B-A3B-oQ6e-mtp | 35B (3B activos) | no disponible | 72,2 | 89,6 | Apache 2.0 | MLX/oMLX |
| Qwen4-35B-A3B-oQ4h | 35B (3B activos) | no disponible | 72,0 | 90,9 | Apache 2.0 | MLX/oMLX |
| Qwen4-35B-A3B-oQ3e-mtp | 35B (3B activos) | no disponible | 74,2 | 90,2 | Apache 2.0 | MLX/oMLX |

Las alternativas comparadas son otras cuantizaciones del mismo modelo base, por lo que las diferencias reflejan el equilibrio entre tamano, velocidad y fidelidad de la cuantizacion, no diferencias de arquitectura. No se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: solo carga en oMLX v0.8.5 o superior; el resto de runtimes MLX y los ecosistemas CUDA no son compatibles.
- Dependencia de hardware Apple: no puede ejecutarse en GPU NVIDIA, lo que limita su uso a entornos Apple Silicon.
- Rendimiento inferior en algunos benchmarks frente a cuantizaciones mas agresivas: obtiene 69,2 en MMLU frente a 72,2-74,2 de las variantes oQ6e, oQ4h y oQ3e, aunque la diferencia puede estar dentro del ruido de muestreo segun el autor.
- La tabla n-gram supone el 36% de los pesos logicos y 21,46 GiB de almacenamiento, lo que infla el tamano del repositorio frente al modelo de lenguaje puro.
- Longitud de contexto e idiomas soportados no documentados: riesgo a la hora de planificar aplicaciones con ventanas largas o requisitos multilingues.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX: https://github.com/jundot/omlx
- Herramienta de cuantizacion oQ: https://github.com/jundot/omlx
- Cuantizacion oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Cuantizacion oQ4h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
- Cuantizacion oQ3e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
