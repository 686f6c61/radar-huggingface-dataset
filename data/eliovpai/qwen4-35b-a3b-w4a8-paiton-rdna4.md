# EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4

## Resumen

Qwen4-35B-A3B-W4A8-Paiton-RDNA4 es una cuantizacion de 4 bits de los pesos del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario EliovpAI y empaquetada para ejecutarse en una unica GPU AMD Radeon AI PRO R9700 de 32 GB mediante vLLM 0.29 con el plugin Paiton y kernels HIP propios. El objetivo es ofrecer una version de bajo consumo de memoria del modelo base sin salir del ecosistema ROCm/RDNA4.

El paquete se distribuye en formato safetensors con la libreria `paiton` y un total de 44,6 GB de ficheros de pesos. La cuantizacion combina codigos de 4 bits con grupos de escala de 64 pesos para los expertos enrutados (4,125 bits por peso de experto) y punto flotante de 8 bits (e4m3, una escala por fila) para atencion, experto compartido y el resto de pesos densos. Segun la model card, esto permite servir 262.144 tokens de contexto por peticion con una cache KV total de 559.441 tokens en el arranque por defecto de la imagen r2.6.

La relevancia practica es que se trata de una de las pocas alternativas documentadas con medidas reales de rendimiento en una R9700: 355 tok/s de decodificacion ponderada con una peticion, 761 tok/s agregados con ocho peticiones simultaneas y unos 14.172 tok/s de lectura de prompt a 23.600 tokens. Requiere una imagen de runtime especifica de Paiton y no carga en vLLM estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer; pesos cuantizados a 4/8 bits |
| Parametros totales | 35B indicados en el nombre del modelo; recuento no verificado en la informacion disponible. El autor advierte de no inferir el tamano de los pesos ni la VRAM a partir de ese dato |
| Parametros activos | A3B, aproximadamente 3B activos segun el nombre del modelo; no verificados |
| Longitud de contexto | 262.144 tokens por peticion de forma nominal. Con `--kv-host auto` se puede llegar a 1.046.528 tokens por peticion (contexto de 1M) con cache KV de 3 bits y 1.494.586 tokens de cache |
| Tipos de cuantizacion | W4A8: expertos enrutados en 4 bits con grupo de escala de 64 pesos (4,125 bits/peso); atencion, experto compartido y pesos densos en FP8 (e4m3) con una escala por fila |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `paiton`), 44,6 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de tipo MoE con expertos enrutados y un experto compartido, tal como se deduce de las etiquetas (`qwen4_moe`) y de la tabla de pesos del repositorio. La cuantizacion de EliovpAI separa los componentes: los expertos enrutados, que concentran la mayor parte de los parametros, se guardan en codigos de 4 bits con oasis de escala de 64 pesos; la atencion, el experto compartido y el resto de capas densas pasan a FP8 e4m3 con una escala por fila. El repositorio ofrece dos conjuntos de pesos y este es, segun el autor, el mas preciso de los dos.

No hay informacion en la model card sobre datos de entrenamiento, numero de tokens, composicion del corpus, RLHF, DPO ni innovaciones de entrenamiento del modelo base. Lo que si se documenta es la distorsion introducida por la cuantizacion: la divergencia KL respecto al modelo de 16 bits es de 0,0403 con el arranque por defecto (prefill rapido), de 0,0349 (intervalo [0,0316, 0,0383]) en la ruta exacta de la r2.2 y de 0,0455 en el camino de cache KV de 3 bits para 1M de contexto. La coincidencia de token top-1 con el modelo de 16 bits es del 92,37 % en el arranque por defecto y del 92,89 % en la ruta exacta. Como referencia, el modelo de 16 bits comparado consigo mismo arroja una KL de 0,0142, lo que situa el coste real de la cuantizacion.

En el lado del despliegue, el autor incorpora un drafter de decodificacion especulativa propio, Paiton-Q4-35B-Draft, activado por defecto en la imagen, y una ruta `--kv-host auto` con cache KV de 3 bits en las capas de atencion (con perdida) frente a la ruta `--kv-host fp8`, que descarga bloques KV antiguos a la RAM del host y preserva la salida exacta.

## Capacidades

- Generacion de texto conversacional y de prosa, con soporte de plantilla de chat y servidor compatible con la API de OpenAI en el puerto 8000 (nombre de modelo `qwen4`).
- Modo de razonamiento ("thinking") desactivable por defecto y activable por peticion mediante `"chat_template_kwargs": {"enable_thinking": true}` (etiquetas think).
- Capacidad de vision opcional: el arranque con `--vision` habilita el envio de imagenes, con un impacto documentado en la cache KV disponible (562.176 tokens con `--vision --exact-prefill` en la ruta candidata de la r2.4 frente a 677.888 sin vision).
- Decodificacion especulativa mediante el drafter Paiton-Q4-35B-Draft incluido en la imagen.
- Manejo de prompts muy largos: hasta 262.144 tokens por peticion en configuracion nominal y hasta 1.046.528 tokens con `--kv-host auto` sin recurrir a RAM del host.
- Soporte de contexto de 1M con cache KV de 3 bits, asumiendo la perdida de calidad documentada (KL 0,0455).
- Capacidades de tool calling y de agente: no confirmadas explicitamente en la informacion proporcionada, aunque el benchmark emplea categorias de codigo, JSON y edicion de ficheros.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con ventanas de hasta 262.144 tokens por peticion, lo que permite mantener el historial completo de un cliente junto con la documentacion de producto sin truncar. El servidor expone una API compatible con OpenAI, por lo que se integra en orquestadores existentes sin cambios.
- Asistencia sobre repositorios grandes: la lectura de prompts sostenida en torno a 14.000 tok/s a 23.600 tokens de profundidad y los 1M de contexto con `--kv-host auto` permiten indexar y razonar sobre ficheros de codigo muy extensos en una sola peticion, sin troceado agresivo.
- Generacion y edicion de codigo en produccion: la imagen incluye kernel HIP y drafter especulativo, con 355 tok/s de decodificacion ponderada y un 30 % del peso del score en la categoria de codigo; puede integrarse como backend de servidores de CI/CD o revisores automaticos de parches.
- Despliegue on-premise en hardware AMD: el caso de uso central del repositorio es servir un MoE de 35B en una unica R9700 de 32 GB, lo que permite a un equipo con GPUs AMD evitar la compra de aceleradores NVIDIA y mantener los datos en local.
- Extraccion estructurada y generacion de JSON: el benchmark pondera un 15 % la salida JSON y un 15 % la edicion de ficheros; es adecuado para pipelines de extraccion de campos y automatizacion documental con salidas validadas.
- Procesamiento de documentos con imagenes: con `--vision` el modelo acepta imagenes en la peticion, habilitando transcripcion y analisis de capturas, formularios o paginas escaneadas con la unica GPU.
- Servicio multiusuario de altas prestaciones: con 761 tok/s agregados a ocho peticiones concurrentes, es viable atender a varios usuarios simultaneos o ejecutar varios agentes en paralelo sobre la misma tarjeta.

## Benchmarks y rendimiento

Las cifras siguientes provienen de la model card y se miden con BetterBench 26.12.1.1 (temperatura 0,7; top-p 0,95; top-k 20; thinking desactivado; drafter activado; tarjeta a 300 W). La decodificacion ponderada combina 30 % codigo, 20 % razonamiento, 15 % prosa, 15 % JSON, 10 % edicion de ficheros y 10 % resumen.

| Metrica (una R9700, 4 bits) | r2.4 | Engine A | Engine B |
|---|---|---|---|
| Decodificacion ponderada, 1 peticion (tok/s) | 355 | 303 | 312 |
| Total, 2 peticiones (tok/s) | 403 | 275 | 393 |
| Total, 4 peticiones (tok/s) | 536 | 275 | 535 |
| Total, 8 peticiones (tok/s) | 761 | 272 | 536 |
| Lectura de prompt a 2K / 32K / 64K (tok/s) | 12.000 / 14.172 / 13.851 | 9.505 / 13.032 / 12.847 | 10.837 / 9.683 / 9.601 |
| Decodificacion en prosa (tok/s) | 177 | 181 | 179 |
| Primer token a 512 tokens de profundidad (ms) | 65,3 | 91,2 | 60,1 |

Desglose adicional de la imagen r2.4 con estos pesos: decodificacion ponderada de 355 tok/s a una peticion; totales de 292 / 403 / 536 / 761 tok/s a 1 / 2 / 4 / 8 peticiones; lectura de prompt de 12.000 / 14.087 / 14.068 / 14.172 / 13.851 tok/s a aproximadamente 1.500 / 5.900 / 11.800 / 23.600 / 47.000 tokens de prompt; primer token de 65,3 ms a profundidad de 512 tokens (unos 430 tokens de prompt). Con `--exact-prefill` en la candidata de la r2.4, un prompt de unos 5.900 tokens se lee a 10.850 tok/s.

Fidelidad frente al modelo de 16 bits: KL de 0,0403 y 92,37 % de coincidencia top-1 en el arranque por defecto; KL de 0,0349 y 92,89 % de coincidencia en la ruta exacta de la r2.2; KL de 0,0455 en la cache KV de 3 bits para 1M. La referencia del modelo de 16 bits contra si mismo es KL 0,0142.

No hay en la informacion proporcionada resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) del modelo base ni de esta cuantizacion.

## Requisitos de hardware

- VRAM: los pesos ocupan 44,6 GB de ficheros safetensors segun el tamano del repositorio, lo que no encaja sin mas en los 32 GB de una R9700; la model card afirma que es una cuantizacion de 4 bits para una unica R9700 de 32 GB y que la cache KV de 543.371 a 677.888 tokens cabe en la tarjeta segun la configuracion. La discrepancia entre el tamano del repositorio y el presupuesto de VRAM no queda resuelta en la informacion disponible.
- GPU objetivo: AMD Radeon AI PRO R9700 de 32 GB, arquitectura RDNA4, con ROCm.
- GPU recomendadas: no se documentan otras GPU; las medidas se han tomado en una R9700 a 300 W. No hay datos para NVIDIA ni para GPU de consumo.
- Encaje en GPU de consumo: no disponible.
- Despliegue: vLLM 0.29 con el plugin `paiton-vllm-plugin` y kernels HIP propios, mediante la imagen de runtime Paiton. Los pesos no cargan en vLLM estandar. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Comando de arranque: `bash models/Qwen4-35B-A3B/run-qwen4-35b.sh --weights 4bit` desde el checkout del plugin; la imagen descarga el repositorio en una revision fijada y verifica cada fichero contra `SHA256SUMS`.
- Latencia y throughput: 65,3 ms hasta el primer token a 512 tokens de profundidad; 355 tok/s de decodificacion ponderada con una peticion; 761 tok/s agregados con ocho peticiones; hasta 14.172 tok/s de prefill.
- Memoria KV: 559.441 tokens en el arranque por defecto de la r2.6 (paginas QSA fp8), 543.371 en el arranque por defecto de la candidata de la r2.4, 677.888 con `--exact-prefill`, 562.176 con `--vision --exact-prefill` y 1.494.586 con `--kv-host auto` y cache KV de 3 bits.
- Estrategias de memoria: `--exact-prefill` para la cache KV maxima y salida exacta; `--kv-host auto` para 1M de contexto sin RAM del host; `--kv-host fp8` para descargar bloques KV antiguos a la RAM del host manteniendo la salida exacta. Todo arranque con `--kv-host` fija `--max-model-len 1046528` salvo indicacion contraria.

## Comparativa con modelos similares

No se dispone de datos sobre modelos comparables en la misma categoria en la informacion proporcionada. La unica comparacion disponible es la de motores de inferencia ("Engine A" y "Engine B", sin nombre ni identificacion) sobre la misma R9700, que ya figura en la seccion de benchmarks.

| Aspecto | Esta cuantizacion | Qwen/Qwen4-35B-A3B (16 bits) | Engine A / Engine B |
|---|---|---|---|
| Parametros | 35B totales, ~3B activos (segun nombre) | 35B totales, ~3B activos (segun nombre) | No disponible |
| Contexto | 262.144 tokens por peticion; hasta 1.046.528 con `--kv-host auto` | No disponible | No disponible |
| Precisión de pesos | 4 bits en expertos, FP8 en densos | 16 bits | No disponible |
| Decodificacion ponderada (1 peticion) | 355 tok/s | No disponible | 303 / 312 tok/s |
| Licencia | Apache 2.0 | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere un runtime propietario: los pesos no cargan en vLLM estandar y dependen de la imagen Paiton y del plugin `paiton-vllm-plugin`; cualquier cambio de version de vLLM, ROCm o de los kernels HIP puede romper la ejecucion.
- Perdida de calidad por cuantizacion: la KL frente al modelo de 16 bits es de 0,0403 en el arranque por defecto y de 0,0349 en la ruta exacta, frente a 0,0142 del propio modelo de 16 bits contra si mismo; la coincidencia top-1 se queda en torno al 92 %, de modo que aproximadamente 1 de cada 13 tokens difiere del comportamiento del modelo original.
- La cache KV de 3 bits para 1M de contexto es con perdida (KL 0,0455) y ademas lee los prompts por la ruta exacta, lo que reduce el rendimiento de prefill.
- El prefill rapido por defecto reduce la capacidad de cache KV respecto a `--exact-prefill` (543.371 frente a 677.888 tokens en la candidata de la r2.4).
- El autor reconoce deuda de rendimiento en tiempo hasta el primer token: 65,3 ms frente a 60,1 ms de Engine B, y un 2,2 % por detras de Engine A y un 1,1 % por detras de Engine B en decodificacion de prosa.
- El modo de vision consume parte de la cache KV (562.176 frente a 677.888 tokens con `--exact-prefill`) y requiere arrancar con `--vision`.
- El modo de razonamiento esta desactivado por defecto y necesita `"chat_template_kwargs": {"enable_thinking": true}` en la peticion; no se documenta su coste en latencia.
- No hay informacion sobre sesgos, idiomas soportados ni calidad multilingue, por lo que no se puede garantizar su comportamiento fuera del ingles sin evaluacion propia.
- Riesgo de alucinacion: no cuantificado en la model card; la divergencia KL documentada se refiere a la distribucion de tokens, no a la veracidad de las respuestas.
- Uso comercial: la licencia Apache 2.0 la permite, pero la disponibilidad de los pesos y del plugin depende de un repositorio de un autor individual con 860 descargas y 0 likes en el momento de la consulta, lo que sugiere mantenimiento y soporte limitados.
- El porcentaje de cuantizacion se valida contra `SHA256SUMS` en el arranque, pero no hay informacion sobre auditorias externas ni sobre el proceso de cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin de vLLM para Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia y comparativa head-to-head (r2.4): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/models/Qwen4-35B-A3B/README.md#head-to-head-on-one-r9700
- Seccion de contexto de 1M (r2.5): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261217-r2.5/models/Qwen4-35B-A3B/README.md#1m-context---kv-host
- Informe BetterBench, ejecucion 1: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-4bit-run1.html
- Informe BetterBench, ejecucion 2: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261214-r2.4/docs/benchmarks/r2.4/qwen4-35b-4bit-run2.html
