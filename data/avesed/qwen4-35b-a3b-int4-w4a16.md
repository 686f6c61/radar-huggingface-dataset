# Avesed/Qwen4-35B-A3B-INT4-W4A16

## Resumen

Qwen4-35B-A3B-INT4-W4A16 es una cuantizacion INT4 weight-only (W4A16) del modelo Qwen/Qwen4-35B-A3B, un Mixture-of-Experts multimodal desarrollado por el equipo Qwen (Alibaba). La cuantizacion la publica el usuario Avesed bajo licencia Apache 2.0 y reduce el peso de los expertos enrutados a 4 bits manteniendo activaciones en 16 bits, lo que permite desplegar un modelo de 56.800 millones de parametros totales en hardware de consumo profesional como dos RTX 3090.

El modelo base combina 30 capas de atencion Gated DeltaNet con 10 capas QSA, hyper-connections, 256 expertos enrutados (top-8 mas un experto compartido, con unos 3.000 millones de parametros activos), una tabla de embeddings n-gram de aproximadamente 20.000 millones de parametros, una cabeza MTP para decodificacion especulativa y una torre de vision. El resultado es un modelo image-text-to-text con contexto de 64k tokens en la configuracion de referencia.

La relevancia de esta ficha radica en que demuestra que un MoE multimodal de gran tamano puede servirse con perdida de calidad casi nula (0,5 puntos porcentuales en GPQA-Diamond) en GPUs Ampere de 24 GB, usando vLLM con soporte Qwen4. El repositorio ocupa 51,8 GB, de los cuales 20,5 GB corresponden a la tabla n-gram FP8 sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido (30 capas Gated DeltaNet + 10 capas QSA), hyper-connections, torre de vision, cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~3B (top-8 de 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 65.536 tokens (configuracion de referencia en vLLM) |
| Tipos de cuantizacion | INT4 W4A16 (AWQ, grupo 32, observador MSE) solo en FFN de expertos enrutados; resto en BF16/FP8 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, `compressed-tensors` (pack-quantized) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 256 expertos enrutados y seleccion top-8, mas un experto compartido siempre activo, lo que da unos 3.000 millones de parametros activos por token sobre 56.800 millones totales. La pila de capas alterna 30 capas de atencion Gated DeltaNet (un mecanismo de estado recurrente lineal) con 10 capas de atencion QSA con indexer, e incorpora hyper-connections para la mezcla de estados. Una tabla de embeddings n-gram de unos 20.000 millones de parametros (en FP8 en esta version) actua como memoria de recuperacion, y una cabeza MTP (multi-token prediction) permite decodificacion especulativa. Incluye ademas una torre de vision, lo que lo convierte en un modelo image-text-to-text.

La cuantizacion de Avesed aplica AWQ con INT4 simetrico, grupo 32 y observador MSE exclusivamente a los FFN de los expertos enrutados. Se mantienen sin cuantizar la atencion QSA y su indexer, Gated DeltaNet, el experto compartido, el router, las hyper-connections, la cabeza MTP, la torre de vision, los embeddings y `lm_head`. La tabla n-gram se conserva en el FP8 oficial. La calibracion uso 400 muestras de chat (182k tokens) con mezcla de codigo, chat en ingles, chino y matematicas. Las escalas de los expertos enrutados se pliegan exactamente en los pesos de mezcla de las hyper-connections. El 8 de diciembre de 2026 se actualizo la cabeza MTP con los pesos oficiales de Qwen del 7 de diciembre (commit e45bb95), copiados en bf16 sin cuantizar.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking controlable (etiquetas think).
- Entrada de imagen y texto (pipeline image-text-to-text) mediante torre de vision sin cuantizar.
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa via cabeza MTP, con aceptacion media de 2,0-2,55 tokens.
- Compatible con el parser de razonamiento `qwen4` de vLLM para separar el contenido de pensamiento.
- Soporte de tool calling y function calling a traves de la API OpenAI de vLLM (heredado del modelo base).

## Casos de uso

- Razonamiento cientifico asistido: con 86,1 % en GPQA-Diamond, el modelo sirve para responder preguntas de nivel doctorado en fisica, quimica y biologia usando el modo thinking con presupuesto de 64k tokens, adecuado para revision de hipotesis y analisis de literatura tecnica.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer datos de figuras, tablas escaneadas y graficos en informes, combinando la torre de vision con el contexto largo de 65k tokens para procesar documentos completos.
- Generacion de codigo en pipelines: con 98,0 % en GSM8K y 83,0 % en MMLU-Pro, es apto para tareas de sintesis de codigo y resolucion de problemas algoritmicos; se integra en CI/CD mediante la API OpenAI de vLLM con el parser `qwen4`.
- Asistencia en chino e ingles: el modelo esta entrenado en ambos idiomas, por lo que sirve para traduccion tecnica, atencion al cliente bilingue y generacion de documentacion en esos dos idiomas.
- Despliegue en laboratorio con hardware limitado: con 12 GiB de pesos por GPU en dos RTX 3090, permite experimentar con un MoE de 56.800 millones de parametros en un equipo de sobremesa, util para investigacion academica y prototipado.
- Servicio de inferencia de alto rendimiento: con ~180 tok/s en decodificacion single-stream y MTP K=2, es adecuado para backends de chat interactivo con latencia baja en configuraciones de dos GPUs.
- Evaluacion de tecnicas de cuantizacion: la publicacion de variantes INT8-W8A8, INT4-W4A16 y INT4 con tabla n-gram NVFP4 permite comparar el impacto de cada esquema en calidad (KL 0,114 nats/token) y en RAM de host.

## Benchmarks y rendimiento

Evaluacion en 2x RTX 3090, tensor parallel 2, vLLM sobre API OpenAI, thinking activado, muestreo (temperatura 1,0, top-p 0,95, top-k 20).

| Benchmark | BF16 | Este modelo (INT4) |
|---|---:|---:|
| GPQA-Diamond (198 preguntas x 4 ordenes, presupuesto 64k) | 86,6 % | 86,1 % |
| GSM8K (200) | no disponible | 98,0 % |
| MMLU-Pro (500) | no disponible | 83,0 % |
| KL a BF16 (nats/token, acuerdo top-1) | referencia | 0,114 (90,6 %) |

La comparacion de GPQA es pareada por pregunta y orden de respuesta: -0,5 pp con intervalo de confianza del 95 % de -2,9 a +1,9, sin diferencia medible. El KL se calcula sobre vocabulario completo en 280 muestras de chat retenidas (138k tokens); la version INT8 obtiene 0,062 y los expertos INT4 anaden unos 0,05. No se evaluo la entrada de imagen.

## Requisitos de hardware

- VRAM: 12,0 GiB de pesos por GPU en dos RTX 3090 (24 GB cada una). El repositorio completo ocupa 51,8 GB en disco, con 20,5 GB de tabla n-gram FP8.
- GPU recomendadas: 2x RTX 3090 (configuracion medida), A100 40/80 GB, H100. En consumer, dos RTX 4090 de 24 GB deberian ser suficientes por capacidad de VRAM, aunque no se han publicado mediciones.
- RAM de host: ~35 GB con la tabla n-gram FP8 (vLLM la mantiene en RAM por defecto); ~24 GB con la variante NVFP4.
- Despliegue: vLLM con soporte Qwen4 (main posterior a v0.35.0rc1 o imagen `vllm/vllm-openai:qwen4`), con `--tensor-parallel-size 2 --trust-remote-code --reasoning-parser qwen4 --max-model-len 65536`. La decodificacion especulativa se activa con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`.
- Latencia y throughput: ~125 tok/s sin MTP y ~180 tok/s con MTP K=2 (aceptacion media ~2,0) en 2x RTX 3090, single-stream. Con los pesos MTP actualizados se midio 247 tok/s y aceptacion 2,55 en una carga distinta.
- Capacidad KV: ~430k tokens en la configuracion de dos RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Avesed/Qwen4-35B-A3B-INT4-W4A16 | 56,8B totales, ~3B activos | 65.536 | Apache 2.0 | Cuantizacion INT4 W4A16, GPQA 86,1 %, 12 GiB/GPU en 2x3090 |
| Avesed/Qwen4-35B-A3B-INT8-W8A8 | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | Variante INT8, KL 0,062 (menor degradacion), mayor huella de VRAM |
| Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4 | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | Mismos pesos de expertos, tabla n-gram NVFP4, ~11 GB menos de RAM de host |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | Modelo base sin cuantizar; GPQA 86,6 %, requiere mucha mas VRAM |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay cobertura declarada de castellano ni de otros idiomas.
- El modelo puede alucinar en tareas de razonamiento abierto, especialmente con presupuestos de thinking cortos; los benchmarks se midieron con 64k tokens de presupuesto.
- La evaluacion de imagen no se realizo; el rendimiento multimodal no esta verificado, aunque la torre de vision se mantiene sin cuantizar.
- La cuantizacion introduce una degradacion medible (KL 0,114 nats/token frente a BF16), pequena pero no nula; para tareas sensibles a la fidelidad conviene valorar la variante INT8.
- Requiere vLLM con soporte Qwen4 (posterior a v0.35.0rc1); versiones anteriores no cargaran el formato `compressed-tensors` ni el parser `qwen4`.
- El consumo de RAM de host es elevado (~35 GB con la tabla FP8) y puede ser un cuello de botella en servidores con poca memoria.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos MTP actualizados por Qwen.
- El modelo tiene 214 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria amplia de su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante INT8-W8A8: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT8-W8A8
- Variante INT4 con tabla n-gram NVFP4: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- PR de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
- Repositorio vllm-ampere-optimized: https://github.com/avesed/vllm-ampere-optimized
- Imagen de contenedor: `vllm/vllm-openai:qwen4`
