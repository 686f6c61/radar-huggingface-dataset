# Luigi/Qwen3.5-0.8B-dinercall-ner-v2

## Resumen

Qwen3.5-0.8B-dinercall-ner-v2 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Luigi, especializado en una tarea muy concreta de extraccion de entidades nombradas (NER) sobre mensajes de voz de reservas de restaurante en el ecosistema PESI/baho. El modelo extrae exactamente tres entidades: el numero de comensales en su forma literal (por ejemplo, "兩大一小", "十三位" o "5位"), la fecha de reserva y un numero de movil taiwanes estricto de 10 digitos con formato 09XXXXXXXX (o cadena vacia si no aparece). El pipeline objetivo es el prompt sin modificar de PESI/baho junto con StructuredOutputParser.

El modelo se distribuye en varias variantes: un checkpoint BF16 fusionado en safetensors con la arquitectura multimodal completa (tensores de lenguaje y de vision), un checkpoint Q4_0 obtenido mediante QAT con STE (straight-through estimator) y empaquetado en el mismo esquema de 488 tensores, y ejecutables autocontenidos de un solo fichero en formato pulsarfile (estilo llamafile) para aarch64 (Jetson Nano) y x86_64 AVX2, con el GGUF Q4_0 embebido en el propio binario y un servidor HTTP compatible con OpenAI escrito en C99.

Su relevancia radica en que demuestra un caso de despliegue extremo en el borde: un modelo de 0,8B con cuantizacion Q4_0 QAT que cabe en 408-509 MiB de RAM y ejecuta la tarea completa en una Jetson Nano Gen1 de 4 GB (sm_53) sin Python en tiempo de ejecucion, con una tasa de fallo de parseo del 0,0 % y un joint3 de 0,9671 en BF16 y 0,9651 en Q4_0 QAT sobre el conjunto test_v2 cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con torre de vision (`model.visual.*`) y modelo de lenguaje (`model.language_model.*`); 488 tensores en el checkpoint fusionado |
| Parametros totales | 0,8B (segun el nombre del modelo base Qwen/Qwen3.5-0.8B); el recuento de parametros del repo no esta verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens por defecto en el ejecutable pulsarfile (`--ctx 2048`); no se especifica la longitud maxima nativa del modelo base |
| Tipos de cuantizacion | BF16 (checkpoint fusionado), Q4_0 via QAT con STE, GGUF Q4_0 |
| Idiomas soportados | zh (incluye zh-TW), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y Q4_0 QAT), GGUF (Q4_0, embebido en pulsarfile) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de 0,8B de parametros con torre de vision y modelo de lenguaje. El ajuste fino se realizo sobre el dataset Luigi/dinercall-ner-surface para la tarea de NER de mensajes de voz de reserva de restaurante del proyecto PESI/baho. El checkpoint raiz corresponde a la fase 2a, epoca 3, en BF16 fusionado, con los 488 tensores completos (lenguaje y vision) mas todos los ficheros de configuracion, tokenizador, plantilla de chat y preprocesador.

La variante Q4_0 se obtuvo mediante QAT (quantization-aware training) con STE en una epoca, y se reempaqueto al mismo esquema de 488 tensores: 320 tensores del modelo de lenguaje provienen del QAT (284 bit-identicos y 36 tensores pequenos de `A_log`/`norm` reescalados a BF16). El tokenizador es ByteLevel BPE de Qwen3.5, con paridad verificada de 1.550/1.550 IDs exactos frente a `pure_tokenizer.py` (1.520 enunciados de test_v2, 30 prompts completos de Baho y casos limite). El motor de inferencia `fwd35_cpu` (NEON/AVX2) y `fwd35q` (CUDA, solo bajo peticion explicita con `--backend cuda`) muestran paridad greedy de 10/10 frente a la referencia.

## Capacidades

- Extraccion de entidades nombradas (NER) restringida a tres campos: `num_people` en forma literal, `reservation_date` y `phone_num` con formato estricto de movil taiwanes de 10 digitos (`09XXXXXXXX`, o cadena vacia).
- Generacion de texto conversacional y salida estructurada compatible con StructuredOutputParser.
- Soporte multilingue limitado a chino (incluido zh-TW) e ingles.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque el ajuste fino se centra en texto.
- Ejecucion como servidor HTTP/1.1 compatible con la API de OpenAI desde un unico binario, con prefijo de prompt precalentado (701 tokens) y cache de prefijo (30/30 aciertos en las pruebas).
- Modo CUDA opt-in en Jetson Nano aarch64 mediante `memfd_create` + `execveat`, lanzado solo con `--backend cuda` o `PULSAR_BACKEND=cuda`; el modo CPU no carga CUDA (`GR3D_FREQ 0%`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Atencion telefonica automatizada de reservas: el modelo convierte transcripciones de buzon de voz en campos estructurados (comensales, fecha, telefono) listos para insertar en el sistema de reservas, con una tasa de fallo de parseo del 0,0 % sobre el conjunto OOD de 30 filas.
- Despliegue en el borde en Jetson Nano Gen1 de 4 GB: el binario pulsarfile aarch64 ejecuta el modelo completo en CPU con 2 hilos y 509 MiB de VmHWM, sin Python ni dependencias en tiempo de ejecucion, lo que permite integrarlo en dispositivos con recursos muy limitados.
- Servidor local compatible con OpenAI en x86_64 AVX2: el binario estatico expone la API en el puerto 18083 con arranque en 0,056 s y latencia caliente p50 de 4,946 s, adecuado para entornos sin acceso a la nube.
- Validacion de datos de reservas: el modelo actua como extractor determinista de telefono y fecha para auditar o normalizar registros existentes, aplicando la regla estricta de 10 digitos.
- Integracion en pipelines PESI/baho: el modelo es un drop-in con la configuracion `configs/integration/baho_qwen35_q4_qat_pulsar.yaml` de la release `v2.0-pulsar-baho`, por lo que sustituye al modelo anterior sin cambiar el prompt ni el parser.
- Prototipado de NER de bajo coste: el checkpoint BF16 en safetensors sirve como referencia o profesor en transformers para comparar fidelidad frente a la variante Q4_0 QAT.
- Modo CUDA opt-in en Nano: cuando se necesita menor latencia, el mismo binario puede lanzar el motor CUDA con `--backend cuda` (extracciones en caliente de 7,0 s frente a 23,17 s en CPU).

## Benchmarks y rendimiento

| Host / modo | joint3 (int) | joint3_surface | parse_fail | p50 / p95 en caliente | boot ready_in | aciertos de prefijo | VmHWM |
|---|---:|---:|---:|---|---:|---|---:|
| Jetson Nano aarch64, CPU-only, 2 hilos, nucleos 2-3 | 30/30 = 1,0000 | 27/30 = 0,9000 | 0/30 | 23,17 s / 30,12 s | 0,190 s | 30/30 (21.030 tok) | 509 MiB |
| Jetson Nano aarch64, `--backend cuda` manual | 3/3 extracciones validas (frio 42,9 s, captura 39,8 s, caliente 7,0 s) | no disponible | 0 | no disponible | 0,206 s | no disponible | no disponible |
| x86_64 AVX2, CPU-only 2 hilos (binario estatico) | 30/30 = 1,0000 | 27/30 = 0,9000 | 0/30 | 4,946 s / 6,492 s | 0,056 s | 30/30 (21.030 tok) | 508 MiB |

Resultados del modelo sobre el conjunto test_v2 cerrado: joint3 de 0,9671 en BF16 y 0,9651 en Q4_0 QAT, OOD sellado 30/30 y fallo de parseo del 0,0 %. El modelo ocupa 408 MiB en Nano. La paridad del motor greedy es de 10/10 exactos frente a la referencia en `pulsar-gguf/qwen35_v2_qat_q4_0.gguf` (Nano CPU, referencia, CUDA y x86 AVX2).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 408 MiB en Nano con el GGUF Q4_0; VmHWM de 509 MiB en Nano y 508 MiB en x86_64 para el proceso completo del servidor pulsarfile. El checkpoint BF16 fusionado ocupa 1.746.942.632 bytes (aproximadamente 1,63 GiB) en disco.
- GPU recomendadas: Jetson Nano Gen1 de 4 GB (sm_53) como objetivo principal, con CUDA opcional; en x86_64 el binario AVX2 funciona solo en CPU. No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el sentido de que el binario aarch64 con motor CUDA dormido esta pensado para la Jetson Nano de 4 GB; no se proporcionan datos para GPUs de consumo x86.
- Opciones de despliegue: ejecutables pulsarfile autocontenidos (aarch64 y x86_64 AVX2) con servidor HTTP/1.1 compatible con OpenAI, checkpoint safetensors para transformers, GGUF Q4_0 para motores compatibles con llama.cpp, y plantillas systemd incluidas en la release `v2.0-pulsar-baho`.
- Latencia y throughput: p50/p95 en caliente de 23,17 s / 30,12 s en Nano CPU y 4,946 s / 6,492 s en x86_64 AVX2; arranque listo en 0,190 s (Nano) y 0,056 s (x86_64); CUDA en Nano con 7,0 s en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-dinercall-ner-v2 | 0,8B | 2048 por defecto en pulsarfile | joint3 0,9671 (BF16) / 0,9651 (Q4_0 QAT); OOD 30/30 | Apache 2.0 | Hugging Face, pulsarfile aarch64 y x86_64 |
| Luigi/gemma-3-270m-qat-dinercall-ner-v2 | 270M | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Luigi/gemma-3-270m-it-dinercall-ner | 270M | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible para la tarea NER de Baho | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Tarea muy restringida: el modelo esta ajustado para extraer exactamente tres entidades de mensajes de voz de reserva de restaurante; su uso fuera de ese dominio no esta validado.
- El numero de telefono debe ser un movil taiwanes de 10 digitos con prefijo 09; cualquier otro formato devuelve cadena vacia, lo que puede descartar telefonos validos de otros paises o formatos.
- Idiomas limitados a chino (incluido zh-TW) e ingles; no se garantiza comportamiento en castellano ni en otras lenguas.
- Contexto por defecto de 2048 tokens en el ejecutable pulsarfile; mensajes mas largos requieren ajustar `--ctx` y no se documenta el maximo nativo.
- Riesgo de alucinacion en la extraccion literal de `num_people` y `reservation_date`: el modelo puede producir formas que no aparecen en la transcripcion; el joint3_surface de 27/30 en OOD indica que la coincidencia literal exacta no es perfecta.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no se imponen restricciones adicionales conocidas.
- El checkpoint Q4_0 QAT no es bit-identico al BF16: 36 tensores pequenos (`A_log`/`norm`) se reescalaron a BF16, por lo que puede haber diferencias menores de fidelidad.
- El modo CUDA en Jetson Nano es opt-in manual y no se activa automaticamente; el modo CPU no carga CUDA.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- El modelo base Qwen/Qwen3.5-0.8B incluye torre de vision, pero el ajuste fino se centra en texto y no se documenta el rendimiento en tareas de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luigi/Qwen3.5-0.8B-dinercall-ner-v2
- Dataset: https://huggingface.co/datasets/Luigi/dinercall-ner-surface
- Modelo hermano Gemma-3-270M v2: https://huggingface.co/Luigi/gemma-3-270m-qat-dinercall-ner-v2
- Modelo v1: https://huggingface.co/Luigi/gemma-3-270m-it-dinercall-ner
- Motor PULSAR-ASM para Jetson Nano: https://github.com/vieenrose/PULSAR-ASM
- Release `v2.0-pulsar-baho` (configuracion de integracion y plantillas systemd): https://primesw.pesi.com.tw:6152/gitea/PESI/baho-ner-ft/releases/tag/v2.0-pulsar-baho
- Ejecutable aarch64: https://huggingface.co/Luigi/Qwen3.5-0.8B-dinercall-ner-v2/resolve/main/pulsarfile/pulsar-baho-qwen35-linux-aarch64-nano
- Ejecutable x86_64 AVX2: https://huggingface.co/Luigi/Qwen3.5-0.8B-dinercall-ner-v2/resolve/main/pulsarfile/pulsar-baho-qwen35-linux-x86_64-avx2
