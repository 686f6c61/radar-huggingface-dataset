# divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx

## Resumen

`divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx` es una cuantizacion en 8 bits, en formato MLX, del modelo `huihui-ai/Llama-3.3-70B-Instruct-abliterated`, que a su vez deriva de Llama 3.3 70B Instruct de Meta con las capas de rechazo eliminadas mediante la tecnica de abliteracion. El modelo esta pensado para ejecucion local en hardware Apple Silicon (MacBook, Mac Studio), gracias al framework MLX y a la libreria `mlx-lm`.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 70.000 millones de parametros en un equipo de escritorio con memoria unificada, algo inviable con pesos en bf16 completos; por otro, la abliteracion modifica el comportamiento de seguridad del modelo original, lo que tiene implicaciones importantes para su uso en produccion. El repo ocupa 75,0 GB y acumula 3.938 descargas y 5 likes en el momento de la consulta.

No se dispone de informacion detallada sobre el proceso de cuantizacion, los datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.3, familia Llama 3) |
| Parametros totales | 70B (segun la denominacion del modelo; no verificado en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 8 bits del checkpoint `huihui-ai/Llama-3.3-70B-Instruct-abliterated`, que a su vez parte de Llama 3.3 70B Instruct de Meta. La arquitectura subyacente es un transformer denso de la familia Llama 3, con 70.000 millones de parametros. La cuantizacion se ha realizado con el formato MLX, orientado a inferencia en Apple Silicon mediante memoria unificada.

La modificacion principal respecto al modelo original es la abliteracion: una tecnica que identifica y neutraliza las direcciones del espacio de activaciones asociadas al rechazo, de modo que el modelo deja de negarse a responder ante determinadas peticiones. No se proporciona informacion sobre el metodo exacto de abliteracion empleado, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documenta el proceso de cuantizacion (calibracion, grupo de cuantizacion, etc.).

## Capacidades

- Generacion de texto y conversacion multi-turno en ocho idiomas (ingles, frances, italiano, portugues, hindi, espanol, tailandes y aleman).
- Razonamiento y resolucion de tareas de conocimiento general, heredadas del modelo Llama 3.3 Instruct.
- Generacion de codigo y matematicas, segun las capacidades del modelo base.
- Comportamiento sin rechazo (abliterated): el modelo no aplica las capas de negativa tipicas del Instruct original ante peticiones que este rechazaria.
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni capacidades de vision o audio en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX y `mlx-lm`.

## Casos de uso

- Inferencia local en MacBook o Mac Studio: el formato MLX y la cuantizacion a 8 bits permiten cargar un modelo de 70B en memoria unificada de equipos Apple Silicon de gama alta, sin depender de GPU dedicadas ni de la nube.
- Investigacion sobre seguridad de LLM: la version abliterated es util para estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo, comparando respuestas frente al Llama 3.3 Instruct original.
- Generacion de texto creativo sin filtros: para tareas de escritura donde las negativas del modelo Instruct resultan limitantes, siempre que el uso cumpla la politica de uso aceptable de Llama 3.3.
- Prototipado offline y privacidad de datos: al ejecutarse en local, el modelo permite procesar documentos sensibles sin enviarlos a servicios externos.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad de una cuantizacion 8-bit MLX frente a pesos bf16 en tareas de generacion y razonamiento.
- Asistentes conversacionales multilingues en local: soporta conversacion en espanol, frances, italiano, portugues, aleman, hindi y tailandes, adecuado para demos o herramientas internas en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 75,0 GB, por lo que se necesita al menos esa cantidad de memoria disponible para cargar los pesos en 8 bits; se recomienda margen adicional para el contexto KV.
- Hardware objetivo: Apple Silicon con memoria unificada de 96 GB o superior (Mac Studio, MacBook Pro de gama alta); en equipos de 64 GB no cabe el modelo completo.
- No esta pensado para GPU NVIDIA ni CUDA: el formato es MLX, especifico de Apple Silicon.
- Despliegue: mediante `mlx-lm` (libreria MLX); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 70B | no disponible | 8-bit MLX | llama3.3 | Hugging Face (MLX) |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B | no disponible | pesos completos (bf16/fp16, no confirmado) | llama3.3 | Hugging Face |
| Llama 3.3 70B Instruct (Meta) | 70B | no disponible | pesos completos | llama3.3 | Hugging Face / llama.com |

La diferencia principal frente al modelo base de huihui-ai es el formato y la cuantizacion: esta version esta optimizada para MLX en Apple Silicon, mientras que el checkpoint original requiere mas memoria. Frente al Llama 3.3 Instruct oficial, la version abliterated elimina las capas de rechazo, con las implicaciones de seguridad que ello conlleva.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo del modelo: puede generar contenido danino, ilegal o inseguro que el modelo original bloquearia. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de 70B sin datos de evaluacion publicados en esta ficha; no hay benchmarks que permitan cuantificarlo.
- La cuantizacion a 8 bits puede introducir perdida de calidad respecto a los pesos originales; no se documenta su magnitud.
- Licencia Llama 3.3 Community License: uso comercial permitido con condiciones (atribucion "Built with Llama", inclusion de "Llama" al inicio del nombre de modelos derivados, cumplimiento de la politica de uso aceptable y solicitud de licencia a Meta si se superan 700 millones de usuarios mensuales activos).
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversion.
- No se documenta soporte de tool calling ni modo thinking, lo que puede limitar su uso en pipelines de agentes.
- El contexto maximo no esta especificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Llama-3.3-70B-Instruct-abliterated-8bit-mlx
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Documentacion de Llama 3.3 (Meta): https://www.llama.com/docs/overview
- Politica de uso aceptable de Llama 3.3: https://www.llama.com/llama3_3/use-policy
- Descarga de Llama (Meta): https://www.llama.com/llama-downloads
