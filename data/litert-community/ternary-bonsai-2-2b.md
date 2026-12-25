# litert-community/Ternary-Bonsai-2-2B

## Resumen

Ternary-Bonsai-2-2B es la version para LiteRT-LM del modelo Bonsai 2 de Prism ML, un modelo multimodal de imagen-texto a texto de 2.000 millones de parametros cuantizado en formato ternario (int2 e int4). Litert-community, la comunidad de Google AI Edge, publica dos archivos `.litertlm` listos para ejecutar en dispositivos: una variante int2 de 1,68 GB (solo GPU) y una variante int4 de 2,15 GB (GPU y CPU). El modelo base es `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit` y la arquitectura deriva de la familia Qwen3.5, segun las etiquetas del repositorio.

El modelo resuelve el problema de ejecutar un modelo multimodal de 2B en telefonos Android y equipos de escritorio con recursos limitados, manteniendo la capacidad de entender imagenes junto con texto. La cuantizacion ternaria reduce el peso de los pesos a 2 bits por parametro en la variante int2, lo que permite que el archivo completo ocupe menos de 2 GB y se ejecute en la GPU de un Galaxy S26, un Pixel 11 Pro XL via Google AI Edge Gallery o un Mac con chip M4 Max.

Es relevante ahora porque muestra la viabilidad de modelos multimodales ternarios en produccion movil: la variante int2 reproduce las respuestas de una referencia en 8 de 8 preguntas y ambas imagenes en el Mac M4 Max, y 11 de 11 salidas identicas en la GPU del Galaxy S26. La licencia Apache 2.0 facilita su uso comercial e integracion en aplicaciones on-device.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada de Qwen3.5, segun tags), no se detalla en la model card |
| Parametros totales | 2B (2.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (limite escrito en ambos archivos) |
| Tipos de cuantizacion | Ternaria int2 (solo GPU) e int4 (GPU y CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM): `Ternary-Bonsai-2-2B_int2_gpu.litertlm` (1.679.376.384 bytes) y `Ternary-Bonsai-2-2B_int4.litertlm` (2.149.400.576 bytes) |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna ni el proceso de entrenamiento. Las etiquetas indican que el modelo deriva de Qwen3.5 y que es un modelo multimodal de tipo `image-text-to-text`, con torre de vision que acepta imagenes junto con texto y genera respuestas en texto. El modelo base es `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`, es decir, una version cuantizada en formato MLX de 2 bits que Litert-community ha convertido a LiteRT-LM.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. La cuantizacion ternaria (pesos en {-1, 0, 1} escalados) es la innovacion principal: en la variante int2 el archivo pesa 1,68 GB, y en la referencia usada en Galaxy S26 se empleo una build int4 con una escala por cada 32 pesos. En el Mac la referencia fue una build con activaciones en float32. No se documenta decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y comprension de imagenes (entrada imagen + texto, salida en texto).
- Descripcion de imagenes y respuesta a preguntas sobre el contenido visual; en las pruebas del autor se describieron dos fotos y se respondieron ocho preguntas cortas.
- Conversacion multi-turno: en las pruebas se ejecuto un chat de tres turnos que mantuvo los hechos del primer turno en el Mac M4 Max.
- Modo de razonamiento ("thinking") opcional: la plantilla de chat lo activa solo si `enable_thinking` es true; viene desactivado por defecto. El autor advierte que el modo thinking puede consumir mas de 3.000 tokens, por encima del contexto de 2.048 tokens de estos archivos.
- Ejecucion on-device en Android (Galaxy S26, Pixel 11 Pro XL con Google AI Edge Gallery) y en macOS (M4 Max) mediante LiteRT-LM.
- Soporte de backend GPU y, en la variante int4, tambien CPU.
- No se documentan capacidades de tool calling, function calling, agentes ni audio.

## Casos de uso

- Asistente visual en aplicaciones Android: el modelo recibe una foto y una pregunta en texto y responde en el dispositivo; la variante int2 ocupa 1,68 GB y corre en la GPU de un Galaxy S26 o un Pixel 11 Pro XL, sin enviar imagenes a la nube.
- Descripcion automatica de imagenes para accesibilidad: generar descripciones en una frase de objetos principales de una foto, como en la prueba de la model card ("describe the main objects in one sentence").
- Clasificacion y etiquetado visual en el borde: procesar fotos en lotes en un Mac M4 Max o en un telefono para generar etiquetas o respuestas cortas, aprovechando que las 8 respuestas de la variante int2 coincidieron con la referencia.
- Chat multimodal de tres turnos en movil: conversaciones breves con contexto visual donde el usuario hace preguntas de seguimiento sobre una imagen, dentro del limite de 2.048 tokens.
- Prototipado de funciones de vision en escritorio con CPU: la variante int4 responde correctamente en CPU x86-64 Linux con `litert-lm` 0.20.1 y con una build nightly (8 de 8 respuestas coincidentes con la referencia).
- Evaluacion de cuantizacion ternaria para investigacion: comparar las salidas de int2 e int4 frente a una referencia float32 o int4 con escala por cada 32 pesos, usando los scripts de LiteRT-LM.
- Integracion en Google AI Edge Gallery: desplegar el archivo int2 en la aplicacion de Google AI Edge para probar el modelo en un dispositivo Tensor G6 (Pixel 11 Pro XL).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comparaciones de fidelidad frente a builds de referencia:

| Entorno | Runtime | int2 | int4 |
|---|---|---|---|
| Galaxy S26 (SM-S942Q), GPU | LiteRT-LM v0.20.2 CLI | 11 de 11 salidas identicas a la referencia | 10 de 11 identicas; una descripcion difiere en la ultima palabra |
| Galaxy S26 (SM-S942Q), CPU | LiteRT-LM v0.20.2 CLI | sin respuesta ("Failed to allocate tensors") | 10 de 11 identicas a la referencia GPU |
| Pixel 11 Pro XL (Tensor G6), GPU | Google AI Edge Gallery 1.0.25 | respuestas no comparadas | sin resultado publicado |
| Mac M4 Max, GPU | litert-lm 0.20.1, API Python | 8 de 8 respuestas iguales; imagenes con los mismos objetos | igual que int2 |
| x86-64 Linux, CPU | litert-lm 0.20.1 CLI | falla al iniciar el motor ("An error occurred", codigo de salida 0) | responde bien, codigo de salida 0 |
| x86-64 Linux, CPU | litert-lm 0.21.0 CLI | falla en el primer mensaje (codigo de salida 0) | responde bien; 1.174 lineas ERROR en stderr |
| x86-64 Linux, CPU | build nightly de LiteRT-LM | no ejecutado | 8 de 8 respuestas coinciden con la referencia |

## Requisitos de hardware

- Tamano en disco: 1,68 GB (int2) y 2,15 GB (int4); el repositorio completo ocupa 3,8 GB.
- Memoria para inferencia: no se publica cifra de VRAM/RAM; por el tamano de los archivos, la variante int2 requiere algo mas de 1,7 GB de memoria de GPU y la int4 algo mas de 2,15 GB, aunque no se detalla el overhead del runtime.
- GPUs/dispositivos recomendados: GPU de Galaxy S26 (SM-S942Q), GPU Tensor G6 de Pixel 11 Pro XL, GPU de Mac M4 Max. No se mencionan GPU de escritorio como RTX 4090, A100 o H100.
- CPU: la variante int4 funciona en CPU de Galaxy S26 y en CPU x86-64 Linux (con avisos en litert-lm 0.21.0); la int2 no funciona en CPU.
- Opciones de despliegue: LiteRT-LM (`litert-lm` desde PyPI, versiones 0.20.1, 0.21.0 y nightly), API Python `litert_lm` con backend GPU, programa de linea de comandos Android `litert_lm_advanced_main` (LiteRT-LM v0.20.2), y Google AI Edge Gallery 1.0.25 en Android. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan datos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. Se comparan a continuacion las dos variantes publicadas del propio modelo:

| Variante | Parametros | Tamano | Contexto | Cuantizacion | Licencia | Backends |
|---|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B int2 | 2B | 1,68 GB | 2.048 | Ternaria int2 | Apache 2.0 | Solo GPU |
| Ternary-Bonsai-2-2B int4 | 2B | 2,15 GB | 2.048 | int4 (escala cada 32 pesos en la referencia) | Apache 2.0 | GPU y CPU |
| Modelo base `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit` | 2B | no disponible | no disponible | 2 bits (MLX) | no disponible | MLX |

## Limitaciones y advertencias

- La variante int2 no funciona en CPU: fallo en tres pruebas ("Failed to allocate tensors"), y en CPU x86-64 el comando imprime "An error occurred" en stdout pero termina con codigo de salida 0, lo que puede enmascarar errores en scripts.
- Con litert-lm 0.21.0 en CPU x86-64, la variante int4 imprime 1.174 lineas ERROR en stderr (mayoritariamente "allow_blockwise was not true"); la respuesta es correcta y el codigo de salida 0.
- El contexto esta limitado a 2.048 tokens y no se probaron contextos mas largos.
- El modo thinking viene desactivado por defecto y no se probo activado; el autor advierte que puede consumir mas de 3.000 tokens, excediendo el contexto disponible.
- Las pruebas del autor no compararon las salidas de Android con el modelo fuente original, sino con una build de referencia int4 con una escala por cada 32 pesos.
- No se dispone de informacion sobre sesgos, datos de entrenamiento, idiomas soportados ni tasas de alucinacion.
- No se documenta soporte de tool calling ni uso en agentes; el pipeline es unicamente imagen-texto a texto.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan terminos adicionales del modelo base `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Ternary-Bonsai-2-2B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Hilo con resultados en Pixel 11 Pro XL (autor xThr45hx): https://huggingface.co/xThr45hx
- Google AI Edge Gallery: no disponible enlace concreto
- LiteRT-LM (PyPI `litert-lm`): no disponible enlace concreto
- Paper, demo y blog: no disponibles en la informacion proporcionada
