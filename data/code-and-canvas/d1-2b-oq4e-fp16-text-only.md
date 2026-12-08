# code-and-canvas/d1-2B-oQ4e-fp16-text-only

## Resumen

d1-2B-oQ4e-fp16-text-only es una cuantizacion oQ4e en formato MLX del modelo de decision LiquidAI/d1-2B, publicada por el usuario code-and-canvas. No es un modelo conversacional: d1 lee un estado junto con preguntas con nombre en un unico forward pass y devuelve respuestas calibradas sin generar tokens de forma autorregresiva. Esta variante elimina deliberadamente la torre de vision y el proyector multimodal del modelo original, de modo que solo acepta entrada de texto.

La relevancia de esta publicacion es doble. Por un lado, reduce el peso del repositorio de 1,8 GB (oQ4e completo) y 3,8 GB (bf16 original) a 1,0 GB, lo que facilita el despliegue en equipos con memoria limitada. Por otro, sirve como evidencia empirica de que la eliminacion de la vision no degrada de forma medible las tareas de texto: la deriva frente a la version completa es de -0,06 puntos porcentuales con un intervalo de confianza que cruza cero.

El modelo conserva la licencia LFM Open License v1.0 del original y no esta afiliado ni respaldado por Liquid AI. Requiere una version de oMLX con el motor de decision d1 (probado con oMLX 0.8.6rc1, mlx-vlm 0.8.1 y MLX 0.32.5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer de Liquid AI) con cabeza de decision; sin generacion autorregresiva de tokens |
| Parametros totales | 1.857.907.456 (1,86 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits base con sobrescrituras por sensibilidad a 5, 6 y 8 bits), grupo de 64, affine, fp16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (uso comercial limitado por umbral de ingresos) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B pertenece a la familia LFM3 de Liquid AI y se presenta como un modelo de decision ("system one"): en lugar de generar texto token a token, procesa un estado y un conjunto de preguntas etiquetadas en un solo paso hacia adelante y emite respuestas calibradas. Esta variante cuantizada conserva unicamente la parte de lenguaje; la torre de vision y el proyector multimodal fueron eliminados, y el cargador de oMLX registra el aviso de que no hay pesos para esos modulos y los desactiva.

La cuantizacion se realizo con `omlx.oq.quantize_oq_streaming` en nivel 4 con imatrix mejorada, grupo de 64, esquema affine y salida fp16. La precision mixta se eligio por sensibilidad, de modo que algunos tensores quedan en 5, 6 y 8 bits. Se aplicaron dos correcciones tecnicas: restaurar en `config.json` las claves multimodales que mlx-vlm exige (sin almacenar pesos de vision) y renombrar las claves de cuantizacion por capa de `model.language_model.*` a `language_model.model.*` para que el cargador encuentre las sobrescrituras de precision. Ademas se incluye `calibration.json`, imprescindible porque contiene el escalado de temperatura y las tablas de probabilidad de d1, que oQ no copia por defecto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Clasificacion y decision sobre texto: responde preguntas de tipo si/no (`noul`), eleccion multiple (`choice`) y puntuacion (`score`).
- Respuestas calibradas con probabilidades, gracias al escalado de temperatura incluido en `calibration.json`.
- Procesamiento en un unico forward pass, sin decodificacion autoregresiva, lo que elimina la latencia asociada a la generacion de tokens.
- Entrada exclusivamente de texto: cualquier peticion con imagen falla con error (en oMLX 0.8.6rc1, `TypeError: 'NoneType' object is not callable`); no devuelve una respuesta aproximada.
- Sin parametros de muestreo: no existen opciones de temperatura, top-p ni similares en la inferencia.
- Servicio a traves del endpoint `/v1/systemone` de oMLX.
- Las preguntas de extraccion de texto, numeros o fechas fallan en oMLX 0.8.6rc1 incluso con la fuente bf16 y no fueron probadas.

## Casos de uso

- Clasificacion de noticias por categoria: con preguntas de tipo `choice` sobre el texto de un articulo, el modelo asigna la categoria con una precision medida del 90,2 % en AG News, adecuada para triaje editorial automatizado.
- Analisis de sentimiento binario: preguntas de si/no sobre resenas de productos o comentarios permiten obtener polaridad positiva o negativa con un 91,8 % de precision en SST-2, util para paneles de monitorizacion de opinion.
- Verificacion de afirmaciones contra un pasaje: preguntas de si/no sobre un texto de referencia (estilo BoolQ, 87,2 % de precision) sirven para validar respuestas en sistemas de atencion al cliente o documentacion tecnica.
- Puntuacion de intensidad de sentimiento: preguntas de tipo `score` en cinco niveles (58,0 % en SST-5) permiten priorizar incidencias o resenas por gravedad en colas de soporte.
- Moderacion de contenido con criterios definidos: formular preguntas de si/no sobre politicas concretas aprovecha la calibracion del modelo para fijar umbrales de decision auditables.
- Enrutamiento de tickets o consultas: clasificar la intencion de un mensaje de texto en un conjunto cerrado de categorias antes de derivarlo al equipo correspondiente, con un coste de memoria de 1,0 GB.
- Despliegue en portatiles Apple Silicon: al usar MLX y pesar 1,0 GB, el modelo cabe en equipos de consumo para prototipado y evaluacion local de pipelines de decision.

## Benchmarks y rendimiento

Prueba de deriva sobre 1.600 items de texto (AG News, SST-2, BoolQ y SST-5, 400 cada uno), una pregunta por peticion, comparada contra el modelo base bf16 en el mismo motor oMLX/MLX:

| Variante | Precision macro % | Log-loss | Concordancia top-1 vs base % | JS vs base (bits) |
|---|---:|---:|---:|---:|
| base bf16 (MLX) | 82,25 | 0,4706 | n/a | n/a |
| oQ4e text-only (este repo) | 81,81 | 0,4751 | 97,3 | 0,0019 |
| oQ4e completo (con vision) | 81,88 | 0,4763 | 98,3 | 0,0013 |
| GGUF Q4_K_M oficial | 82,69 | 0,4695 | 98,1 | 0,0011 |

Precision por tarea (%, base entre parentesis): AG News 90,2 (89,8); SST-2 91,8 (93,2); BoolQ 87,2 (88,8); SST-5 58,0 (57,2).

Comparaciones pareadas con IC bootstrap del 95 % y McNemar exacto:

| Comparacion | Diferencia (pp) | IC 95 % | p |
|---|---:|---|---:|
| vs oQ4e completo | -0,06 | [-0,94, +0,81] | 1,0 |
| vs base bf16 | -0,44 | [-1,25, +0,31] | 0,35 |
| vs Q4_K_M oficial | -0,88 | [-1,75, 0,00] | 0,059 |

La eliminacion de la vision no produce coste medible en texto. Frente al GGUF Q4_K_M oficial, esta variante es, si acaso, ligeramente inferior, con una diferencia en el limite de la significacion. No se midieron tiempos de inferencia.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,0 GB para los pesos en oQ4e, mas el espacio de trabajo del runtime MLX.
- GPUs compatibles: el formato es MLX, por lo que esta pensado para Apple Silicon (series M1, M2, M3, M4). No es cargable directamente en CUDA sin conversion.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y memoria unificada suficiente; no esta pensado para GPUs NVIDIA de consumo en este formato.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior con el motor d1, mlx-vlm 0.8.1 y MLX 0.32.5. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles; el autor no realizo mediciones de tiempo. Al no generar tokens, la latencia por peticion corresponde a un unico forward pass.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision macro (test) | Licencia | Formato |
|---|---|---|---|---|---|
| d1-2B-oQ4e text-only (este repo) | 1,86 mil millones | no disponible | 81,81 % | LFM v1.0 | MLX safetensors, 1,0 GB |
| d1-2B-oQ4e completo | 1,86 mil millones (con vision) | no disponible | 81,88 % | LFM v1.0 | MLX safetensors, 1,8 GB |
| d1-2B bf16 (base) | 1,86 mil millones | no disponible | 82,25 % | LFM v1.0 | safetensors, 3,8 GB |
| d1-2B GGUF Q4_K_M oficial | 1,86 mil millones | no disponible | 82,69 % | LFM v1.0 | GGUF |

Las cuatro variantes comparten el mismo modelo base y difieren en cuantizacion y formato. La eleccion depende del ecosistema de despliegue: MLX para Apple Silicon y GGUF para llama.cpp u otros runners compatibles.

## Limitaciones y advertencias

- No es un sustituto directo de d1-2B-oQ4e-fp16: no admite imagenes y una peticion con imagen falla con error en lugar de degradarse a texto.
- Las preguntas de extraccion de texto, numeros o fechas no funcionan en oMLX 0.8.6rc1 (tampoco con la fuente bf16) y no fueron evaluadas.
- Solo se probaron preguntas de clasificacion de tipo `noul`, `choice` y `score`, una por peticion.
- La evaluacion se limita a 1.600 items de cuatro tareas de clasificacion con etiquetas publicas; la precision en tareas propias puede diferir.
- BoolQ (pasajes largos) es la tarea donde mas afecta la cuantizacion a 4 bits; el autor recomienda la variante oQ8e para trabajo con pasajes largos.
- La licencia LFM Open License v1.0 limita el uso comercial a entidades por debajo de un umbral de ingresos definido en el propio texto de la licencia.
- Requiere `calibration.json` para el escalado de temperatura y las tablas de probabilidad; sin el, las respuestas no estarian calibradas.
- El repositorio es un derivado modificado no afiliado a Liquid AI; los cambios respecto al original estan documentados segun la seccion 4b de la licencia.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/code-and-canvas/d1-2B-oQ4e-fp16-text-only
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Variante completa con vision: https://huggingface.co/code-and-canvas/d1-2B-oQ4e-fp16
- oMLX: https://github.com/jundot/omlx
- Licencia (incluida en el repositorio): LICENSE
