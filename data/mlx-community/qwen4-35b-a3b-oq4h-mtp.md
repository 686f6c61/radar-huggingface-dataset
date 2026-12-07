# mlx-community/Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-mtp es una cuantizacion de precision mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos, desarrollado originalmente por el equipo Qwen de Alibaba. Esta version la publica el colectivo mlx-community y esta pensada para ejecutarse en hardware Apple Silicon mediante el runtime oMLX.

El checkpoint incorpora el modelo de lenguaje, un codificador de vision, una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y una tabla de embeddings de n-gramas de 20B parametros logicos. El resultado es un artefacto de 35,2 GB en disco (32,77 GiB) con un promedio efectivo de 4,953 bits por peso, que combina capas en 4 y 5 bits rotados tipo oQh con algunas capas en 6 y 8 bits y un pequeno remanente en BF16.

La relevancia de esta ficha radica en que ilustra una tendencia practica: la cuantizacion mixta de precision por capa con rotaciones Hadamard para preservar calidad en modelos MoE grandes. Segun los datos del autor, el checkpoint mantiene puntuaciones de MMLU de 72,0 y HumanEval de 90,9, y la cabeza MTP acelera la decodificacion un 29 por ciento (de 80,8 a 104,2 tokens por segundo en un M3 Max).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con codificador de vision y cabeza MTP; formato de pesos MLX (oQh) |
| Parametros totales | 29.384.309.395 (segun safetensors del repo); 56,823B logicos incluyendo la tabla de n-gramas de 20,48B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh rotado 4-bit grupo 128, oQh rotado 5-bit grupo 128, afin 4-bit grupo 64, afin 6-bit grupo 64, afin 8-bit grupos 64 y 128, BF16, n-gramas afin 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con codigos rotados oQh que requieren oMLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades de vision y lenguaje, disenado para activar solo 3B parametros por token pese a contar con 35B totales. Esta version anade una cabeza de prediccion multi-token (MTP) de 0,859B parametros logicos que habilita decodificacion especulativa: el modelo propone varios tokens futuros que luego se verifican, manteniendo la salida greedy identica a la del modelo sin MTP.

La cuantizacion oQh, desarrollada por el autor de oMLX (jundot), aplica rotaciones Hadamard a las lineales del decodificador y las cuantiza contra su matriz de Gram de entrada, usando una matriz de importancia calibrada con 1024 muestras de 512 tokens. La distribucion de bits es heterogenea: el 43 por ciento de los pesos logicos va en 4 bits rotados y el 13,7 por ciento en 5 bits rotados, mientras que las capas mas sensibles se mantienen en 6 y 8 bits. La tabla de n-gramas de 20,48B se almacena en 4 bits afin con grupo 32. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas: GSM8K de 95,6 en la evaluacion del autor.
- Generacion de codigo: HumanEval de 90,9.
- Comprension de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision de 0,447B parametros.
- Modo de razonamiento explicito mediante etiquetas think, segun la plantilla de chat incluida.
- Soporte de tool calling y function calling a traves de la plantilla Jinja de chat.
- Decodificacion especulativa con la cabeza MTP, activable en oMLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo alcanza 90,9 en HumanEval y puede integrarse en editores o terminales mediante oMLX, aprovechando la decodificacion especulativa para reducir latencia en sesiones interactivas.
- Analisis de capturas y diagramas tecnicos: al ser image-text-to-text, permite extraer texto, describir diagramas de arquitectura o interpretar errores en pantalla desde una imagen y continuar la conversacion.
- Atencion al cliente automatizada: la ventana de contexto no esta documentada, pero el modelo soporta conversaciones multi-turno con plantilla de chat y tool calling para consultar sistemas internos.
- Generacion de codigo en pipelines de CI/CD: el soporte de function calling permite invocar herramientas de build o testing y razonar sobre los resultados en varios pasos.
- Prototipado de agentes con razonamiento multi-paso: el modo think y el tool calling permiten construir bucles de planificacion y ejecucion con verificacion intermedia.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible de cuantizacion mixta oQh con rotaciones Hadamard para estudiar el impacto de la precision por capa en modelos MoE.
- Despliegue en estaciones de trabajo Apple Silicon: con 32,77 GiB en disco y 104,2 tokens por segundo en un M3 Max de 128 GB, es viable para uso individual o equipos pequenos sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion del autor en oMLX v0.8.5, decodificacion greedy, thinking off, con muestras sembradas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164).

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval |
|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h | 69,2 | 90,7 | 96,4 | 92,1 |
| Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 |
| Qwen4-35B-A3B-oQ4h-mtp (este modelo) | 72,0 | 94,0 | 95,6 | 90,9 |

Velocidad de decodificacion en oMLX v0.8.5 sobre Apple M3 Max de 128 GB, greedy, thinking off, media de tres prompts de unos 600 tokens:

| Modelo | MTP off | MTP on | Aceleracion |
|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (este modelo) | 80,8 tok/s | 104,2 tok/s | x1,29 |
| Qwen4-35B-A3B-oQ6e-mtp | 86,1 tok/s | 109,0 tok/s | x1,27 |

## Requisitos de hardware

- Almacenamiento: 35,2 GB de repo; 32,77 GiB de pesos efectivos.
- Memoria unificada estimada para inferencia: por encima de 32,77 GiB solo para pesos, mas overhead de runtime y cache KV; se recomienda un minimo de 64 GB y, para contexto largo, 128 GB.
- Hardware de referencia del autor: Apple M3 Max con 128 GB, donde alcanza 104,2 tokens por segundo con MTP activado.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) por el tamano del checkpoint; esta orientado a Apple Silicon.
- Despliegue: exclusivamente mediante oMLX v0.8.5 o superior. mlx-lm y mlx-vlm estandar no pueden cargar los codigos oQh rotados.
- No requiere trust_remote_code: incluye tokenizer.json y plantilla Jinja de chat compatibles con la implementacion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (este) | 35B MoE, 3B activos | no disponible | 72,0 | 90,9 | Apache 2.0 | oMLX |
| Qwen4-35B-A3B-oQ8h | 35B MoE, 3B activos | no disponible | 69,2 | 92,1 | Apache 2.0 | oMLX |
| Qwen4-35B-A3B-oQ6e-mtp | 35B MoE, 3B activos | no disponible | 72,2 | 89,6 | Apache 2.0 | oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 3B activos | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Dependencia estricta del runtime oMLX v0.8.5 o superior; no es cargable en mlx-lm ni mlx-vlm estandar.
- Orientado a Apple Silicon; no es portable a CUDA ni a otros backends sin reconversion.
- Los benchmarks proceden del propio autor de la cuantizacion, con muestras pequenas y sin comparacion externa independiente; deben tomarse como orientativos.
- La ventana de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de contexto largo con garantias.
- Los idiomas soportados no estan documentados; el comportamiento multilingue no puede evaluarse con los datos disponibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma especifica en esta cuantizacion.
- La cuantizacion a 4 y 5 bits puede degradar tareas sensibles a precision numerica; el autor reporta diferencias pequenas frente a oQ8h, pero dentro del ruido de muestreo.
- Licencia Apache 2.0 heredada del modelo base, permisiva para uso comercial; conviene verificar las condiciones del modelo Qwen original.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.
