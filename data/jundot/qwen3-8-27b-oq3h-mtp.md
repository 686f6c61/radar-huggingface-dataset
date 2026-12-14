# Jundot/Qwen3.8-27B-oQ3h-mtp

## Resumen

Qwen3.8-27B-oQ3h-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen3.8-27B, un modelo denso de vision-lenguaje de 27 mil millones de parametros construido sobre la arquitectura Qwen3.5. Lo desarrolla el usuario Jundot mediante su herramienta oQ (oMLX), que aplica cuantizacion de precision mixta en el formato oQh. El checkpoint incluye el backbone de lenguaje, el codificador de vision y la cabeza de prediccion multi-token (MTP), y esta pensado para ejecutarse en Apple Silicon a traves de la libreria MLX.

El modelo resuelve el problema de desplegar un VLM de 27B en hardware con memoria limitada manteniendo una calidad cercana al original. Frente al formato oQe previo, oQh aplica una transformada de Hadamard a los pesos antes de cuantizarlos, lo que reduce el numero de escalas necesarias y permite asignar mas bits a las tensiones mas sensibles sin aumentar el tamano del fichero. El resultado es un checkpoint de 13,372 GiB con una media efectiva de 4,135 bits por peso.

La relevancia actual reside en que combina contexto nativo de 262.144 tokens, comprension de imagen y video, y una cabeza MTP para decodificacion especulativa, todo en un paquete que cabe en equipos de consumo con memoria unificada. Es una opcion practica para investigadores que quieran evaluar Qwen3.5 en local sin renunciar a capacidades multimodales ni a ventanas de contexto largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet y Gated Attention (Qwen3.5), con codificador de vision y cabeza MTP |
| Parametros totales | 27,781 millones (26,896B backbone de lenguaje, 0,461B vision, 0,425B MTP) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oQh mixta: 3, 4, 5, 6 y 8 bits con escala por fila; affine 4 y 6 bits con grupo 64; BF16 en una fraccion minima (1,857%) |
| Idiomas soportados | No disponible (la model card no detalla el conjunto; el modelo base Qwen3.5 es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (oQh), requiere oMLX 0.8.0 o superior |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que alterna capas Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) con capas de Gated Attention clasicas. Esta combinacion busca reducir el coste computacional y de memoria en contextos largos manteniendo la calidad de atencion completa en las capas donde mas importa. El checkpoint incorpora ademas un codificador de vision para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) que habilita decodificacion especulativa.

La cuantizacion oQh parte del presupuesto de oQ3 y redistribuye los bytes ahorrados en escalas de grupo hacia codigos mas anchos en las tensiones mas estrechas y sensibles. Antes de cuantizar, rota los pesos con una transformada de Hadamard, lo que reduce la necesidad de escalas y mejora la fidelidad a bajos bits. La distribucion resultante asigna 3 bits al 31,441% de los pesos logicos, 4 bits al 48,444%, 5 bits al 7,726% y deja en BF16 solo el 1,857%. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventanas de hasta 262.144 tokens.
- Comprension de imagen y video (pipeline image-text-to-text).
- Generacion de codigo, con prompts de referencia en Python usados en la evaluacion de cuantizacion.
- Capacidades multilingues heredadas del modelo base (la model card no detalla la lista de idiomas).
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentos largos con imagenes: el contexto de 262.144 tokens permite procesar informes, contratos o articulos con figuras intercaladas en una sola pasada, sin fragmentar el contenido.
- Asistente de investigacion multimodal en local: un investigador puede consultar papers con graficos y tablas desde un Mac con memoria unificada, manteniendo los datos en el equipo.
- Generacion y revision de codigo: el modelo puede integrarse en un flujo de trabajo de desarrollo para autocompletar, explicar o refactorizar codigo Python, aprovechando la evaluacion de calidad en codigo que reporta el autor.
- Transcripcion y descripcion de video: al soportar entrada de video, sirve para generar resumenes, subtitulos o descripciones de escenas en pipelines de catalogacion de contenido.
- Traduccion y procesamiento multilingue: la evaluacion con FLORES+ y Aya en 7 idiomas sugiere uso en traduccion automatica y tareas de comprension multilingue.
- Prototipado de agentes con contexto largo: la ventana extendida y la cabeza MTP permiten experimentar con bucles de razonamiento y decodificacion especulativa en entornos de desarrollo con MLX.
- Despliegue en estaciones de trabajo Apple Silicon: equipos con 32 GB o mas de memoria unificada pueden ejecutar el checkpoint completo sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar como MMLU, HumanEval o GSM8K. Si incluye una comparacion de divergencia KL respecto al modelo en BF16 entre los formatos oQe y oQh, que mide la fidelidad de la cuantizacion (menor es mejor):

| Nivel | Tamano | KL FLORES+ (oQe -> oQh) | KL Aya (oQe -> oQh) | KL codigo (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 9,9 GiB | 0,19 -> 0,10 (-47%) | 0,21 -> 0,11 (-46%) | 0,13 -> 0,078 (-41%) |
| oQ3 | 12,2 GiB | 0,066 -> 0,040 (-39%) | 0,082 -> 0,040 (-51%) | 0,052 -> 0,037 (-28%) |
| oQ4 | 15,2 GiB | 0,016 -> 0,012 (-26%) | 0,018 -> 0,013 (-27%) | 0,013 -> 0,012 (-13%) |

Estos datos corresponden solo al backbone de lenguaje, sin codificador de vision ni cabeza MTP. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El checkpoint completo ocupa 13,372 GiB en disco (14,358 GB), lo que orienta la VRAM o memoria unificada necesaria para cargarlo.
- Requiere oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no pueden cargarlo.
- Al ser un formato MLX, esta disenado para Apple Silicon con memoria unificada; se estima un minimo practico de 16 GB, con 32 GB o mas recomendable para contexto largo y vision.
- No es compatible de forma nativa con CUDA, vLLM, TGI ni llama.cpp; el ecosistema de despliegue es oMLX sobre macOS.
- GPU dedicadas como A100, H100 o RTX 4090 no son el objetivo de este checkpoint; no se dispone de datos de latencia o throughput.
- La cabeza MTP permite decodificacion especulativa, lo que puede mejorar el throughput en oMLX, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ3h-mtp (este) | 27,781B | 262.144 | Texto, imagen, video | Apache-2.0 | MLX (oQh), oMLX >= 0.8.0 |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 | Texto, imagen, video | Apache-2.0 | safetensors BF16, ecosistema amplio |
| Qwen3.8-27B en oQe (mismo autor) | 27B | 262.144 | Texto, imagen, video | Apache-2.0 | MLX estandar, cualquier motor MLX compatible |
| Qwen3.8-27B en oQ2 | 27B | 262.144 | Texto, imagen, video | Apache-2.0 | MLX (oQh), ~9,9 GiB de backbone |

La comparativa se limita a variantes del mismo modelo base porque la informacion disponible no incluye otros modelos de la misma categoria con datos verificables. No se dispone de comparaciones de rendimiento frente a alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Es un checkpoint legacy (oQh v1); el autor anuncia una actualizacion al formato oQh v2 (trellis), por lo que puede quedar obsoleto.
- Dependencia estricta de oMLX 0.8.0 o superior; no funciona en otros motores de inferencia ni en hardware no Apple.
- La cuantizacion a una media de 4,135 bits introduce degradacion respecto a BF16; la divergencia KL en oQ3 es de 0,040 en FLORES+ y Aya, y de 0,037 en codigo.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fiabilidad factual en esta ficha.
- La lista de idiomas soportados no esta documentada en la model card.
- El soporte de tool calling, agentes y modo thinking no esta confirmado; conviene validarlo antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.8-27B; revisar el fichero LICENSE del repositorio.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jundot/Qwen3.8-27B-oQ3h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
