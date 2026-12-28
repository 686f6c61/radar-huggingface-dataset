# japan-opendata/ja-guard-allinone-v1

## Resumen

`ja-guard-allinone-v1` es un modelo de clasificacion de texto en japones que consolida cuatro tareas de moderacion y analisis (deteccion de prompt injection, toxicidad multietiqueta, phishing/fraude y analisis de sentimiento) en un unico encoder compartido. Lo desarrolla la organizacion `japan-opendata` y parte del checkpoint base `sbintuitions/modernbert-ja-130m`, un ModernBERT de 130 millones de parametros adaptado al japones.

Su relevancia radica en el enfoque de despliegue: en lugar de mantener cuatro clasificadores independientes en PyTorch, expone tres artefactos ONNX autocontenidos (FP32, precision mixta selectiva e INT8 completo con SmoothQuant) que se ejecutan con ONNX Runtime puro, sin dependencia de PyTorch. La variante recomendada para CPU ocupa 128,43 MiB y mantiene una fidelidad practicamente identica a la de cuatro especialistas separados en la evaluacion oficial.

El entrenamiento combina destilacion de conocimiento multi-tarea sobre logits con 40.000 ejemplos no solapados, seguido de calibracion con temperaturas y umbrales congelados por tarea. La licencia Apache 2.0 y el bajo coste de inferencia lo situan como candidato directo para filtros de seguridad en aplicaciones japonesas con presupuesto de CPU limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, 19 capas) via `sbintuitions/modernbert-ja-130m` |
| Parametros totales | 130 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncamiento configurado a 512; ventana deslizante 512 con stride 256 para prompt injection) |
| Tipos de cuantizacion | FP32, precision mixta selectiva INT8/FP32 (SMP) e INT8 completo con SmoothQuant (SQ-INT8) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX autocontenido (sin ficheros `.data` externos), mas `tokenizer.json` y `calibration_config.json` |
| Tamano del repositorio | 0,8 GB |
| Artefactos ONNX | `allinone_fp32.onnx` (508,57 MiB), `allinone_selective_mp.onnx` (171,88 MiB), `allinone_sq_int8.onnx` (128,43 MiB) |
| Pipeline | `text-classification` |
| Tareas incluidas | Prompt injection (2 clases), toxicidad (7 etiquetas multietiqueta), phishing/fraude (5 clases) y sentimiento (3 clases) |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT de 19 capas entrenado para japones. Sobre ese backbone se aplica un esquema multi-tarea con cabezas de clasificacion por tarea que comparten el encoder: prompt injection (clasificacion binaria), toxicidad (7 etiquetas independientes con activacion sigmoide), phishing/fraude (5 clases con puntuacion de riesgo agregada) y sentimiento (3 clases). El preentrenamiento de la cabecera multi-tarea usa destilacion de conocimiento sobre logits de modo multi-tarea con 40.000 ejemplos no solapados.

La compresion se apoya en SmoothQuant con activacion GeGLU, descrito por el autor como "0-overhead full-layer INT8": el delta en nodos `Mul` es cero, lo que permite reducir el grafo a un unico fichero ONNX de 128,43 MiB sin perdida medible de fidelidad frente a los especialistas. Ademas de la cuantizacion se publican parametros de calibracion congelados en `calibration_config.json` antes de la evaluacion one-shot: temperaturas y umbrales por tarea (por ejemplo, temperatura 2,340355 y umbral 0,37 para injection; temperaturas y umbrales especificos por etiqueta para toxicidad; temperatura 0,590926 y umbral de riesgo 0,5 para phishing; temperatura 2,594854 para sentimiento).

## Capacidades

- Clasificacion binaria de prompt injection sobre textos japoneses, con decodificacion por ventana deslizante (512 tokens de ventana, stride 256) para entradas largas.
- Deteccion multietiqueta de toxicidad con siete categorias: `insult`, `indirect_attack`, `exposure_intent`, `threat`, `discrimination`, `sexual_harassment` y `self_harm`.
- Clasificacion de phishing y fraude en cinco clases, con puntuacion de riesgo agregada calculada como suma de las probabilidades de `fraud`, `phishing` y `spam` y umbral de cuarentena.
- Analisis de sentimiento de tres clases (`negative`, `neutral`, `positive`).
- Salida simultanea de las cuatro tareas en una sola pasada de inferencia mediante un unico grafo ONNX.
- Ejecucion sin PyTorch, usando exclusivamente `onnxruntime`, `tokenizers` y `numpy`.
- Inferencia tanto en CPU (con `CPUExecutionProvider`, configuracion de 4 hilos) como en GPU (medido en RTX 3060).

## Casos de uso

- Filtrado de seguridad en chatbots japoneses: el modelo evalua cada turno en una sola pasada y devuelve la probabilidad de prompt injection y las etiquetas de toxicidad, lo que permite interrumpir peticiones adversarias antes de enviarlas al LLM principal.
- Moderacion de foros y comentarios en japones: la deteccion multietiqueta de toxicidad permite aplicar politicas diferenciadas (bloqueo, cola de revision, aviso) segun la etiqueta activada y su umbral, con un coste de CPU de decenas de milisegundos por peticion.
- Antiphishing en formularios o mensajes de usuario: la puntuacion agregada de `fraud + phishing + spam` frente al umbral 0,5 permite marcar en cuarentena mensajes sospechosos en pipelines de atencion al cliente.
- Analisis de sentimiento en encuestas y soporte: la salida de tres clases con probabilidades calibradas (ECE de 0,0036 en la variante SQ-INT8) sirve para monitorizar satisfaccion y detectar focos de insatisfaccion en volumen.
- Middleware de guardrails en produccion con contenedores de 512 MB: la variante SQ-INT8 cabe en ese limite de memoria con `b=1` y ofrece unos 51,4 documentos por segundo en CPU (`max_len=256`), adecuado para servicios con CPU dedicada.
- Procesado por lotes de historicos japoneses: con GPU (717,5 documentos por segundo en una RTX 3060, `bf16`/`b64` y 349,4 MiB de VRAM) se pueden reclasificar grandes volumenes de registros antiguos para auditoria o etiquetado previo.
- Generacion de senales para sistemas de agentes: la deteccion de phishing y de toxicidad puede exponerse como herramienta (tool) de un orquestador de agentes para validar entradas externas antes de la ejecucion.

## Benchmarks y rendimiento

Evaluacion oficial one-shot sobre 15.490 registros sellados (temperaturas y umbrales congelados previamente en `dev_cal`, `feedback_tuning_count = 0`):

| Tarea (split oficial sellado) | Metrica | 4 especialistas (SMP) | `allinone_sq_int8` (128,43 MiB) | `allinone_smp` (171,88 MiB) | Paridad vs especialista |
|---|---|---:|---:|---:|---|
| Prompt injection (n=2.500) | F1 binario / FPR benigno | 0,9906 / 0,94% | 0,9895 / 1,06% | 0,9895 / 1,00% | Delta F1 -0,11 pt, McNemar p = 0,7539 (no significativo); acuerdo SMP 99,92% |
| Toxicidad (n=5.000, 7 etiquetas) | Macro-F1 / FPR benigno | 0,9788 / 0,044% | 0,9771 / 0,044% | 0,9758 / 0,000% | Delta Macro-F1 -0,17 pt (IC 95% incluye 0); acuerdo SMP 99,82% |
| Phishing (n=2.990, 5 clases) | Bin-F1 / Recall holdout / FPR | 1,0000 / 1,0000 / 0,00% | 1,0000 / 1,0000 / 0,00% | 1,0000 / 1,0000 / 0,00% | Acuerdo exacto 100,00% |
| Sentimiento (n=5.000, 3 clases) | Accuracy 3 clases / cambios positivo-negativo / ECE15 | 0,9942 / 2 / 0,0053 | 0,9924 / 1 / 0,0036 | 0,9930 / 1 / 0,0042 | McNemar p = 0,1360 (no significativo); cambios positivo-negativo reducidos de 2 a 1 |

Rendimiento en ejecucion (ONNX Runtime 1.24.4, sin PyTorch):

| Escenario | Metrica | Valor |
|---|---|---|
| CPU 4 hilos, peticion unica | Latencia p50 / throughput / pico RSS | 16,46 ms / 57,8 req/s / 345,3 MB |
| CPU, lote `t8/b1` (max_len=256) | Mejor throughput CPU | 51,4 docs/s |
| CPU memoria de trabajo | Pico con `b=1` / `b=32` | 506,8 MB (cabe en contenedor de 512 MB) / 542,7 MB (recomendado 1 GB+) |
| GPU RTX 3060, `bf16/b64` | Mejor throughput GPU / VRAM | 717,5 docs/s / 349,4 MiB |

## Requisitos de hardware

- VRAM estimada: el modelo completo pesa 130 millones de parametros; la variante SQ-INT8 ocupa 128,43 MiB en disco y la ejecucion en GPU sobre RTX 3060 con `bf16` consume 349,4 MiB de VRAM.
- GPU recomendadas: la propia evaluacion del autor usa RTX 3060; no se publican medidas en A100, H100 u otras GPU, aunque el modelo cabe sobradamente en cualquier GPU con unos pocos cientos de megabytes libres.
- Cabe en GPU consumer: si, en el rango de inferencia de una RTX 3060 con 349,4 MiB de VRAM en `bf16`; tambien cabe practicamente en cualquier GPU moderna.
- Despliegue: `onnxruntime` puro (CPUExecutionProvider o proveedor GPU), sin necesidad de PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: p50 de 16,46 ms y 57,8 req/s en CPU a 4 hilos en peticion unica; 51,4 docs/s con lotes `t8/b1`; 717,5 docs/s en RTX 3060.
- Memoria: pico de 506,8 MB con `b=1` en CPU, suficiente para contenedores de 512 MB; con `b=32` sube a 542,7 MB y se recomienda 1 GB o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Formato / cuantizacion | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|---|
| `ja-guard-allinone-v1` (SQ-INT8) | 130 M | 512 (ventana deslizante 512/256) | 4 tareas en un unico encoder | ONNX autocontenido, INT8 SmoothQuant | Apache 2.0 | F1 0,9895 injection; Macro-F1 0,9771 toxicidad; accuracy 0,9924 sentimiento |
| 4 especialistas SMP del mismo autor | 130 M cada uno | 512 | Una tarea por modelo | ONNX precision mixta | Apache 2.0 | F1 0,9906 injection; Macro-F1 0,9788 toxicidad; accuracy 0,9942 sentimiento |
| `sbintuitions/modernbert-ja-130m` (base) | 130 M | No disponible en la informacion | Encoder base, sin cabeceras de moderacion | Safetensors/PyTorch | No disponible en la informacion | No disponible |
| Otros modelos de guardrail en japones | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en japones (`language: ja`); no se garantiza comportamiento en otros idiomas.
- El truncamiento esta configurado a 512 tokens; para prompt injection se mitiga con ventana deslizante de 512 y stride 256, pero el resto de tareas no documentan una estrategia equivalente para entradas mas largas.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se traduce en falsos positivos o falsos negativos; los FPR benignos publicados son de 1,06% en injection y 0,044% en toxicidad para SQ-INT8.
- Los umbrales y temperaturas estan congelados en `calibration_config.json`: usarlos sin respetar esos valores puede degradar la calibracion (ECE de 0,0036 en sentimiento para SQ-INT8).
- La seccion de limitaciones de la model card original aparece truncada en la informacion disponible (`## Limitations & O...`), por lo que no se puede detallar el resto de caveats declarados por el autor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de terceros documentada.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; no se indican restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/japan-opendata/ja-guard-allinone-v1
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
