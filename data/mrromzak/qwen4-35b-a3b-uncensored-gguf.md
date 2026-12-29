# MrRomzak/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

MrRomzak/Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF de Qwen4-35B-A3B Uncensored, una variante "abliterated" (sin las capas de rechazo habituales) del modelo Qwen4-35B-A3B de Qwen. El repositorio lo publica el usuario MrRomzak, y segun la model card la cuantizacion original corresponde a AtomicChat, que distribuye la familia completa de formatos (GGUF, MLX, Basalt y otros). La nomenclatura del modelo indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, aunque estos datos proceden exclusivamente del nombre del modelo y no de una ficha tecnica verificada.

El pipeline declarado es image-text-to-text, por lo que el modelo base presume capacidades de vision, y la libreria es llama.cpp en formato GGUF, pensado para inferencia local en CPU y GPU. El repositorio ocupa 517,5 GB, un tamano coherente con un conjunto amplio de cuantizaciones de un MoE de este porte, pero el propio autor advierte de que el recuento de parametros no esta verificado y no debe inferirse de el ni el tamano de los pesos ni la VRAM necesaria.

Su relevancia es acotada y practica: se trata de una alternativa sin filtros de contenido para desarrolladores que necesitan ejecutar un modelo Qwen4 de gran porte en hardware local mediante llama.cpp. En el momento de la consulta el repositorio registra 0 descargas y 0 me gusta, fue creado y actualizado el 2026-12-29 y no incluye resultados de benchmarks ni lista de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura A3B sugiere MoE, sin confirmar en la ficha) |
| Parametros totales | no disponible (no verificado; el nombre indica 35B) |
| Parametros activos | no disponible (no verificado; el nombre indica 3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; el repositorio alberga multiples cuantizaciones (tamano total de 517,5 GB), sin lista publicada en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); el repo tambien incluye etiqueta safetensors, con seccion referida a safetensors sin detallar |

## Arquitectura y entrenamiento

No se dispone de informacion verificada sobre la arquitectura interna del modelo base Qwen/Qwen4-35B-A3B en la informacion proporcionada. La convencion de nombres "35B-A3B" indica 35.000 millones de parametros totales con 3.000 millones activos, patron tipico de una mezcla de expertos dispersa, pero no hay datos en la ficha sobre numero de expertos, capacidad de atencion, contexto nativo ni estrategia de decodificacion.

Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus, fases de RLHF o DPO). Lo unico destacable desde el punto de vista tecnico es el proceso aplicado sobre el modelo base: una abliteracion para eliminar los comportamientos de rechazo, combinada con cuantizacion GGUF con imatrix, es decir, matrices de importancia calculadas para minimizar la perdida de calidad al cuantizar. La model card enlaza ademas variantes Unlooped (orientada a reducir respuestas cortadas por el limite de generacion), GSQ-RCO, Basalt (para GPU RTX 50) y MLX (Apple silicon), lo que sugiere un proceso de generacion de cuantizaciones automatizado por parte de AtomicChat.

## Capacidades

- Generacion de texto en conversacion multi-turno, segun el pipeline declarado de chat.
- Procesamiento de imagen junto con texto: el pipeline es image-text-to-text.
- Capacidad de desactivacion del filtrado de rechazo mediante abliteracion, orientada a respuestas sin negativas por politica de contenido.
- Compatibilidad con llama.cpp y, por extension, con el ecosistema de inferencia local en GGUF.
- Razonamiento y generacion de codigo o matematicas: no disponible, sin documentar.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito o etiquetas think: no disponible en la model card.

## Casos de uso

- Inferencia local sin conexion en estaciones de trabajo con GPU: el modelo se distribuye en GGUF y la model card promociona su ejecucion local guiada con llama.cpp y la aplicacion Atomic Chat, por lo que sirve para desplegar un asistente de texto y vision en equipos propios sin depender de una API externa.
- Analisis de imagenes en entornos con requisitos de privacidad: al declararse pipeline image-text-to-text, puede usarse para describir, clasificar o extraer informacion de capturas, documentos escaneados o fotografias sin enviar los datos a terceros.
- Asistentes y chatbots sin restricciones de contenido: el proceso de abliteracion elimina los rechazos por politica, lo que resulta util en prototipos de ficcion, escritura creativa o simulacion de escenarios donde un modelo alineado de forma estricta bloquea solicitudes legitimas.
- Evaluacion y comparacion de alineacion de seguridad: un investigador puede contrastar las respuestas de la variante sin censura frente al Qwen4-35B-A3B original para medir el efecto de la abliteracion sobre el comportamiento y la calidad del texto.
- Servidor de inferencia con llama.cpp en CPU o GPU: el formato GGUF permite integrar el modelo en servicios internos mediante llama-server, con una unica distribucion de pesos para distintos niveles de cuantizacion.
- Desarrollo de prototipos multiplataforma: la familia de cuantizaciones incluye variantes para NVIDIA RTX 50 (Basalt), Apple silicon (MLX) y el motor Strata, lo que facilita mantener el mismo modelo en distintos equipos de un equipo de desarrollo.
- Estimacion de costes de hardware: al ofrecer varias cuantizaciones en un mismo repositorio y sumar un total de 517,5 GB, el repositorio sirve para seleccionar el peso mas adecuado segun la memoria disponible antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El aviso de la ficha indica que el recuento de parametros no esta verificado y que no debe inferirse el tamano de pesos ni la VRAM a partir de el; sin el tamano real de los parametros y de cada archivo GGUF no es posible dar cifras en GB.
- GPU recomendadas: no disponible. La model card menciona soporte especifico para NVIDIA RTX 50 mediante la cuantizacion Basalt.
- Compatibilidad con GPU de consumo: no confirmada por falta de datos de tamano de pesos.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); la model card enlaza Atomic Chat para ejecucion local, la cuantizacion MLX para Apple silicon, una variante para el motor Strata y una opcion de inferencia mediante API externa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MrRomzak/Qwen4-35B-A3B-Uncensored-GGUF | no disponible (nombre indica 35B) | no disponible (nombre indica 3B) | no disponible | Apache 2.0 | GGUF, llama.cpp |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | no disponible |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | no disponible | no disponible | no disponible | no disponible en la informacion | GGUF, llama.cpp |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | no disponible | no disponible | no disponible | no disponible en la informacion | MLX, Apple silicon |

No hay datos de rendimiento publicados para ninguno de estos modelos en la informacion disponible.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de contenido: el modelo puede producir material danino, ilegal o sensible sin la proteccion habitual, y no debe exponerse a usuarios sin supervision ni integrarse en flujos con riesgo reputacional o legal sin filtros adicionales.
- La ficha advierte de que el recuento de parametros no esta verificado; cualquier planificacion de hardware basada en el nombre 35B-A3B debe validarse descargando y midiendo los archivos reales.
- Riesgo de degradacion de calidad por la cuantizacion: aunque se usa imatrix, no se publican evaluaciones que comparen el rendimiento de las distintas cuantizaciones frente al modelo base.
- Sin idiomas declarados: no hay informacion sobre calidad de generacion en castellano.
- Licencia Apache 2.0 para el repositorio, pero al derivar de Qwen/Qwen4-35B-A3B conviene revisar la licencia del modelo base antes de un uso comercial, ya que la informacion disponible no la concreta.
- No hay datos de contexto maximo, tool calling, agentes ni benchmarks; estos apartados deben considerarse no soportados por documentacion.
- Repositorio recien creado (0 descargas, 0 me gusta) y con un tamano de 517,5 GB, lo que penaliza la descarga en entornos de ancho de banda limitado.
- La model card contiene enlaces de afiliado y promocionales hacia productos de AtomicChat y proveedores de API; parte del contenido es publicitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrRomzak/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Codigo fuente de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Variante MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt para RTX 50: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
