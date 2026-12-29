# litert-community/Ternary-Bonsai-2-2B

## Resumen

Ternary-Bonsai-2-2B es un modelo multimodal de 2.000 millones de parametros desarrollado por Prism ML y empaquetado por litert-community para el runtime LiteRT-LM de Google. Se trata de una version cuantizada a ternario (int2) a partir de `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`, pensada para ejecucion en dispositivo (on-device) en telefonos Android (Galaxy S26, Pixel 11 Pro XL) y en Mac. El modelo base declara como arquitectura derivada de Qwen 3.5 segun los tags del repositorio, y acepta imagen y texto como entrada y produccion de texto como salida (pipeline `image-text-to-text`).

Su relevancia actual reside en que combina cuantizacion ternaria extrema (pesos de 2 bits) con capacidades de vision y una ventana de contexto de 2.048 tokens, todo en un paquete de 1,68 GB (int2, solo GPU) o 2,15 GB (int4, GPU y CPU), lo que permite inferencia local en movil sin conexion a la nube. El repositorio se publico el 19 de diciembre de 2026 y se actualizo el 28 de diciembre de 2026, con licencia Apache 2.0.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni resultados de benchmarks estandar, por lo que esos apartados quedan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el tag `qwen3.5` sugiere derivacion de la familia Qwen 3.5; sin confirmar en la model card) |
| Parametros totales | 2B (2.000 millones, segun el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | 2.048 tokens (limite declarado en ambos ficheros; no se probaron contextos mayores) |
| Tipos de cuantizacion | Ternario (int2) y int4; el repo contiene `Ternary-Bonsai-2-2B_int2_gpu.litertlm` y `Ternary-Bonsai-2-2B_int4.litertlm` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en MLX 2-bit |
| Tareas | `image-text-to-text` (imagen + texto -> texto) |
| Libreria | `litert-lm` |
| Tamano de los ficheros | int2: 1.679.376.384 bytes (1,68 GB); int4: 2.149.400.576 bytes (2,15 GB) |
| Tamano total del repo | 3,8 GB |
| Modelo base | `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit` (relacion: cuantizado) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna, los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF, DPO o similares) ni innovaciones tecnicas del modelo base. Los tags del repositorio incluyen `qwen3.5`, lo que sugiere que la arquitectura deriva de la familia Qwen 3.5, pero este extremo no se confirma en el texto de la card y debe tratarse como indicio y no como dato verificado.

Lo que si documenta la card son detalles de cuantizacion y despliegue. El fichero int2 corresponde a pesos ternarios (2 bits), y el fichero int4 a una cuantizacion de 4 bits. En las comparativas internas se menciona un build de referencia "int4 con una escala por 32 pesos" en Galaxy S26 y "float32 activations" en Mac, lo que indica el esquema de granularidad de escalas usado en la verificacion. La Ficha no aporta informacion sobre decodificacion especulativa, atencion lineal u otras tecnicas.

## Capacidades

- Generacion de texto a partir de texto y de imagen + texto (pipeline `image-text-to-text`).
- Descripcion de imagenes: en las pruebas del autor se describieron dos fotos y las descripciones coincidieron con la referencia en los objetos principales.
- Conversacion multiturno: en las pruebas se ejecuto un chat de tres turnos que conservo los hechos del primer turno en Mac e int2.
- Modo thinking (etiquetas think) opcional mediante `enable_thinking=true` en la plantilla de chat; desactivado por defecto y no probado en estos ficheros. El autor advierte que el razonamiento puede superar los 3.000 tokens, por encima del contexto de 2.048.
- Ejecucion en dispositivo: GPU de Galaxy S26, GPU de Pixel 11 Pro XL (via Google AI Edge Gallery 1.0.25) y GPU de Mac; el fichero int4 tambien funciona en CPU.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingue especifico.

## Casos de uso

- Descripcion de imagenes en movil sin nube: la entrada imagen + texto y el paquete de 1,68 GB en int2 permiten clasificar y describir fotos en el GPU de un telefono Android (Galaxy S26 o Pixel 11 Pro XL) sin enviar la imagen a un servidor, util para privacidad de datos de usuario.
- Escaneo de folletos y extracion de eventos: la app de ejemplo "Flyer to Calendar" usa el fichero int2 en el GPU del Galaxy S26 mediante la API Kotlin de LiteRT-LM para convertir imagen de folleto en entrada de calendario.
- Asistente local de tres turnos con contexto corto: el chat de tres turnos conservo los hechos del primer turno, adecuado para dialogos breves de peticion-respuesta con menos de 2.048 tokens.
- Uso en entornos sin conectividad: el fichero int4 corre en CPU, lo que permite desplegar en equipos x86-64 Linux sin GPU para tareas de vision + texto con respuestas greedy y verificabilidad.
- Prototipado rapido de aplicaciones LiteRT-LM: la API Python (`lm.Engine`, `lm.Backend.GPU()`, `max_num_tokens=2048`) y la CLI `litert-lm run` permiten arrancar inferencias en Mac y Linux en pocos minutos.
- Evaluacion de cuantizacion ternaria int2 frente a int4: el repo incluye los dos ficheros del mismo modelo fuente, lo que permite medir degradacion de calidad a igualdad de tarea (por ejemplo, describir imagenes y comparar con la referencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card no incluye MMLU, HumanEval, GSM8K ni metricas equivalentes; solo ofrece tablas de coincidencia cualitativa entre los ficheros cuantizados y una referencia del mismo modelo fuente en distintas plataformas.

## Requisitos de hardware

- VRAM/almacenamiento: 1,68 GB para el fichero int2 (solo GPU) y 2,15 GB para el int4 (GPU y CPU); el repo completo ocupa 3,8 GB.
- GPU validadas: GPU de Galaxy S26 (SM-S942Q) con LiteRT-LM v0.20.2 CLI; GPU de Pixel 11 Pro XL (Tensor G6) con Google AI Edge Gallery 1.0.25; GPU de Mac M4 Max con litert-lm 0.20.1 y litert-lm-api 0.21.0.
- Consumidor: cabe en un telefono movil de gama alta (Galaxy S26, Pixel 11 Pro XL) y en un Mac M4 Max; no se documenta compatibilidad con RTX, A100 ni H100.
- CPU: el fichero int4 funciona en CPU (x86-64 Linux con litert-lm 0.20.1 y 0.21.0, exit code 0, respuesta correcta); con litert-lm 0.21.0 el int4 emite 1.174 lineas ERROR en stderr (`allow_blockwise was not true.`), aunque la respuesta es correcta. El fichero int2 falla en CPU ("Failed to allocate tensors") en las tres ejecuciones reportadas.
- Despliegue: `litert-lm` desde PyPI (CLI y API Python), app Kotlin de Android, Google AI Edge Gallery. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles. La unica indicacion de coste es la ventana de 2.048 tokens y el aviso de que el modo thinking puede rebasar 3.000 tokens, incompatible con este contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Vision | Disponibilidad |
|---|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B (litert-community) | 2B | 2.048 | int2 / int4 | Apache 2.0 | Si | LiteRT-LM, Android, Mac |
| prism-ml/Ternary-Bonsai-2-2B-mlx-2bit | 2B | No disponible | 2 bits (MLX) | No disponible en la informacion provided | No disponible | MLX (modelo base) |
| Otras variantes de la familia Bonsai 2 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos de vision on-device de 2B (Qwen 3.5/3 VL) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas; la unica relacion documentada es el modelo base `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`.

## Limitaciones y advertencias

- La ventana de contexto es de 2.048 tokens, tanto para texto como para imagen; contextos mayores no se probaron. En la practica limita conversaciones largas y descripciones extensas.
- El modo thinking (etiquetas think) desactivado por defecto; si se activa, el razonamiento puede superar los 3.000 tokens y exceder el contexto. No se probo con thinking activado.
- El fichero int2 es solo para GPU: en CPU falla en todas las pruebas reportadas ("Failed to allocate tensors"). En x86-64 CPU con int2, la CLI imprime "An error occurred" en stdout y termina con exit code 0, por lo que scripts que solo comprueban el codigo de salida detectan exito falso.
- Con litert-lm 0.21.0, el fichero int4 emite 1.174 lineas ERROR en stderr (`allow_blockwise was not true.`) aunque la respuesta es correcta; conviene fijar litert-lm 0.20.1 si se necesita stderr limpio.
- En Galaxy S26 y Mac, la comparacion no se hizo contra el modelo fuente, sino contra builds de referencia del mismo modelo fuente (int4 con una escala cada 32 pesos en movil; float32 activations en Mac); no hay evaluacion cuantitativa contra benchmarks publicos.
- En Galaxy S26, GPU, el int4 difiere de la referencia en la ultima palabra de una descripcion de imagen (10 de 11 salidas identicas); en CPU, una descripcion difiere en dos palabras.
- La cuantizacion ternaria int2 puede degradar calidad frente a int4/float; solo se valida cualitativamente con prompt cortos y dos fotos.
- No se documenta con que idiomas se evaluo; la card esta en ingles.
- Licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero no se especifican condiciones adicionales del modelo base.
- No se documenta soporte de tool calling, agentes ni function calling: no adecuado para pipelines que dependan de estas capacidades.
- Riesgo de alucinacion no medido: no hay evaluaciones de fidelidad, sesgo ni toxicidad en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Ternary-Bonsai-2-2B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- App de ejemplo "Flyer to Calendar" (Galaxy S26, API Kotlin): https://github.com/john-rocky/LiteRT-Models/releases/tag/flyer-to-calendar-0.1
- Codigo de la app `Reader.kt`: https://github.com/john-rocky/LiteRT-Models/blob/flyer-to-calendar-0.1/flyer-to-calendar/app/src/main/java/io/github/johnrocky/flyertocalendar/Reader.kt
