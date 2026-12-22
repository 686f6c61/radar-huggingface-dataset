# goutham-11-16/bygo-2b-gguf

## Resumen

byGo 2B es un empaquetado cuantizado en un unico fichero GGUF del modelo multimodal Tencent WePocketModel 1.0 (2B), redistribuido por el usuario goutham-11-16 bajo licencia Apache-2.0. No es un modelo entrenado desde cero, sino una derivacion cuantizada del modelo base de Tencent, orientada a inferencia nativa offline en Android ARM64 mediante el motor propio byGo Engine. El repositorio ocupa 2,1 GB e incluye un unico fichero principal de 1,56 GiB con 656 tensores.

La propuesta tecnica es reducir el tamano del paquete de 1,87 GiB en dos ficheros a 1,56 GiB en uno solo, aplicando cuantizacion Q4_K_M a la columna vertebral de lenguaje y cuantizacion selectiva Q8_0 a las 98 matrices lineales 2D mas pesadas del codificador visual. El modelo cubre tareas de image-text-to-text, VQA, OCR, generacion de embeddings y clasificacion de decisiones, con especial enfasis en despliegue en dispositivos moviles con al menos 6 GB de RAM.

Su relevancia actual radica en que demuestra una via practica para llevar un modelo multimodal de 2.232.948.032 parametros a un telefono Android de gama media (probado en un Snapdragon 7 Gen 3) con latencias de primer token de 1,33 s en chat y 8,9 s en VQA de alta resolucion, manteniendo compatibilidad con llama-server en Linux x86_64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje + torre visual con bloques `model.visual.blocks.*` y `model.visual.merger.*`); detalles internos no disponibles |
| Parametros totales | 2.232.948.032 |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 4096 tokens (valor usado en la invocacion de ejemplo con `llama-server -c 4096`); longitud maxima nativa no disponible |
| Tipos de cuantizacion | Q4_K_M para el backbone de lenguaje (320 tensores); Q8_0 para 98 matrices lineales 2D de vision; Q8_0/BF16/F32 para torre multimodal, MGVB, cabezas de embedding y decision |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico `bygo-2b-q4km-q8v.gguf` de 1,56 GiB con 656 tensores; fichero auxiliar `multimodal-Q8_0.gguf` de 377 MiB) |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente el empaquetado y la cuantizacion, no el entrenamiento original. El modelo base es Tencent WePocketModel 1.0 (2B), del que se redistribuyen derivados cuantizados. La arquitectura es multimodal: un backbone de lenguaje cuantizado en Q4_K_M (320 tensores) convive en el mismo fichero GGUF con una torre visual cuantizada en Q8_0 (336 tensores repartidos entre Q8_0, BF16 y F32), ademas de cabezas MGVB, de embedding y de decision. Las 98 matrices lineales 2D pesadas de `model.visual.blocks.*` y `model.visual.merger.*` se cuantizan a Q8_0, mientras que normas, sesgos, `pos_embed`, slots de tarea y cabezas se mantienen en BF16/F32.

La innovacion principal del empaquetado es el layout de fichero unico con tensores hermanos no solapados y la marca `bygo.single_file = true`, que permite a byGo Engine mapear en memoria (`mmap`) el backbone de lenguaje al instante y cargar de forma perezosa el codificador visual Q8_0 solo cuando se necesita. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en modo chat (etiqueta `conversational`).
- Respuesta visual a preguntas (VQA) sobre imagenes, con resolucion de entrada probada de 512x512 y tarea `MGVB_LARGE_VQA`.
- OCR y lectura de texto en imagenes: en la prueba de verificacion el modelo transcribe correctamente la cadena "MGVB512" presente en la imagen.
- Generacion de embeddings de texto con dimension 1024 (prueba `MGVB_LARGE_EMBED`, norma 1.000000).
- Clasificacion de decisiones multimodales (tarea `MULTIMODAL_DECISION`), con salidas de probabilidad como `square_circle=0.999938` y `triangle_star=0.000062`.
- Busqueda semantica sobre embeddings: la prueba `wepm_search_test` reporta Recall@1 = 1.00 y Precision@1 = 1.00.
- Inferencia offline en Android ARM64 mediante byGo Engine, con carga perezosa de la parte visual.
- Compatibilidad con servidor OpenAI-compatible via `llama-server` para clientes tipo OpenCode (solo texto).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistente visual offline en Android: byGo Engine carga el fichero unico con `mmap` del backbone de lenguaje y carga el codificador visual bajo demanda, de modo que un telefono con 6 GB de RAM puede responder preguntas sobre fotos sin conexion. Probado en OnePlus Nord CE 4 con latencias de 1,33 s de primer token y 4,67 s totales para 24 tokens en chat.
- Digitalizacion de documentos en movil (OCR): el modelo lee texto en imagenes y responde preguntas sobre el contenido; la prueba `MGVB_LARGE_VQA` confirma la transcripcion exacta de una cadena alfanumerica en la imagen.
- Busqueda semantica local de imagenes o textos: los embeddings de 1024 dimensiones con Recall@1 = 1.00 permiten indexar y recuperar elementos en el dispositivo con consultas en caliente de 0,67 a 1,08 s.
- Clasificacion binaria o de categorias visuales: la cabeza de decision con salidas de probabilidad (por ejemplo 0,999938 frente a 0,000062) sirve para tareas de filtrado o enrutado automatico de imagenes en pipelines locales.
- Servidor de chat de solo texto en Linux x86_64: `llama-server` con `--cache-type-k q8_0 --cache-type-v q8_0 --flash-attn on` ofrece 47,4 tok/s de prompt y 12,8 tok/s de decodificacion, adecuado para prototipos y clientes OpenAI-compatibles.
- Prototipado de agentes visuales en entornos con memoria limitada: el pico de RSS en Linux baja de 3.482 MB a 3.047 MB respecto al empaquetado original, lo que facilita ejecutar el modelo junto a otros procesos en maquinas modestas.
- Evaluacion comparativa de cuantizaciones: el repositorio permite medir el impacto de Q8_0 selectivo en la torre visual frente a BF16, con la latencia de `IMAGE_VQA` (512x512) pasando de 4,64 s / 8,44 s a 4,60 s / 8,21 s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas reportadas son de verificacion interna y latencia:

| Metrica | Entorno | Resultado |
|---|---|---|
| `MGVB_LARGE_VQA` | Linux x86_64, Q8_0 KV cache, n_batch=512 | ttft 8,898 s; total 10,143 s |
| `MGVB_LARGE_EMBED` | Linux x86_64 | dim 1024; norm 1,000000 |
| `MULTIMODAL_DECISION` | Linux x86_64 | square_circle 0,999938; triangle_star 0,000062 |
| Chat (24 tokens) | Android CPH2613, Snapdragon 7 Gen 3, threads=3 | ttft 1,33 s; total 4,67 s |
| Chat (26 tokens) | Android CPH2613, Snapdragon 7 Gen 3, threads=3 | ttft 3,03 s; total 6,83 s |
| `wepm_search_test` | Android CPH2613 | Recall@1 1,00; Precision@1 1,00; consulta en caliente 0,67-1,08 s |
| Prompt / decodificacion | Linux x86_64, `llama-server` | 47,4 tok/s prompt; 12,8 tok/s decode |
| `IMAGE_VQA` (512x512) | Linux, Q8_0 vision | 4,60 s / 8,21 s (frente a 4,64 s / 8,44 s en BF16) |
| Pico de RSS | Linux | 3.047 MB (frente a 3.482 MB en BF16) |

## Requisitos de hardware

- VRAM/RAM estimada: minimo 6 GB de RAM en Android; el autor indica que los dispositivos de 4 GB no estan soportados. Pico de RSS medido en Linux: 3.047 MB.
- GPU recomendadas: no se especifican GPU de escritorio; el objetivo principal es ARM64 movil (probado en Snapdragon 7 Gen 3, SM7550, Android 16, arm64-v8a, threads=3).
- Cabe en GPU de consumo: no hay datos de ejecucion en GPU consumer; la informacion disponible solo cubre CPU ARM64 en Android y CPU x86_64 en Linux.
- Opciones de despliegue: byGo Engine (Android/Linux, multimodal completo); `llama-server` de llama.cpp con `--flash-attn on --cache-type-k q8_0 --cache-type-v q8_0 --repeat-penalty 1.08` para chat de solo texto; Ollama estandar no es compatible con el fichero unificado (requiere el parche de tensores hermanos `partial`), por lo que para Ollama se recomienda importar el `language-Q4_K_M.gguf` original.
- Latencia y throughput: 47,4 tok/s de prompt y 12,8 tok/s de decodificacion en Linux x86_64 con llama-server; en Android, ttft de 1,33 s a 3,03 s y totales de 4,67 s a 6,83 s para 24-26 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byGo 2B (este) | 2.232.948.032 | 4096 (valor de ejemplo) | Si (VQA, OCR, embeddings, decision) | Apache-2.0 | GGUF unico, 1,56 GiB |
| tencent/WePocketModel1.0-2B-GGUF (upstream) | 2B (mismo backbone) | No disponible | Si | Apache-2.0 | GGUF en dos ficheros, 1,87 GiB |
| Alternativas de 2B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al modelo base de Tencent: byGo 2B reduce el paquete en 310 MiB, rebaja el pico de RSS en 435 MB y mantiene identicas las salidas de `TEXT_EMBED` y `DECISION`. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base es de Tencent y no se documenta analisis de sesgo.
- Riesgo de alulcinacion: no se reportan tasas; al ser un modelo de 2B cuantizado en Q4_K_M, la precision en tareas abiertas no esta garantizada fuera de las tareas de verificacion documentadas.
- Limitaciones de contexto e idioma: la longitud de contexto nativa no se especifica (el ejemplo usa 4096); los idiomas soportados no estan disponibles, por lo que no se puede asumir cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio es una redistribucion independiente y no un producto oficial de Tencent; debe conservarse el fichero NOTICE con la atribucion.
- Compatibilidad: Ollama estandar no carga el fichero unificado por falta del parche de tensores hermanos `partial`; en llama.cpp es necesario llamar a `ml.done_getting_tensors(true)` al cargar. En Android se requiere byGo Engine y al menos 6 GB de RAM; los dispositivos de 4 GB quedan fuera.
- Alcance de la verificacion: las metricas de calidad se limitan a pruebas internas (`wepm_session_test`, `wepm_search_test`) sin benchmarks publicos estandar, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- El fichero `multimodal-Q8_0.gguf` es un componente auxiliar de la torre visual; el uso principal documentado es el fichero unico `bygo-2b-q4km-q8v.gguf`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goutham-11-16/bygo-2b-gguf
- Modelo base: https://huggingface.co/tencent/WePocketModel1.0-2B-GGUF
- Motor byGo Android: https://github.com/goutham-11-16/bygo-android-model
- Revision del modelo base citada: dd02becf4693e72155bcf1a7274c3f08b3feedbe
