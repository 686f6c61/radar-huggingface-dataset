# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4 es un checkpoint cuantizado de tipo multimodal imagen-texto derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario karwin7664. Aplica el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), una cuantizacion trellis que reduce los pesos originales a una tasa efectiva de 3,25 bits por peso (bpw). El resultado es un repositorio de 284,2 GB en formato `.fitq` con verificacion de integridad SHA-256.

El objetivo principal de esta ficha es ejecutar el modelo base en un presupuesto de hardware concreto: 4 GPU de 64 GiB cada una (256 GiB totales). Ese presupuesto corresponde a configuraciones como 4x A100 80GB, 4x H100 NVL o cuatro GPU de 64 GiB en un nodo multi-GPU. La cuantizacion tp4 se orienta a tensor parallelism en cuatro dispositivos.

Con 30 descargas y 0 likes en el momento de la consulta, este checkpoint no tiene traccion publica ni datos de validacion propios. La relevancia inmediata es que permite cargar un modelo de tipo Flash (multimodal, contexto de 128k) en configuraciones multi-GPU economicas frente a los FP8 originales. Requiere descargar del upstream dos shards de la tabla Engram (~203 GB) que no estan incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (hereda la del modelo base; se menciona una tabla Engram con capas `layers.1.engram.embed.weight` y `layers.14.engram.embed.weight`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se confirma si es MoE; el ecosistema CUDAXceed declara soporte MoE y denso, pero no especifica la arquitectura del modelo) |
| Longitud de contexto | 128k (objetivo de la cuantizacion con `--quality fast`) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 3,25 bpw efectivos; KV cache en bf16; el modelo base se publica en FP8 |
| Idiomas soportados | No disponible |
| Licencia | MIT (hereda la licencia del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`) para los pesos cuantizados; safetensors FP8 para las tablas Engram externas; KV cache en bf16 |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repositorio | 284,2 GB |
| Shards Engram en esquema `fitq` | 47 y 48 (no incluidos; descarga aparte de ~203 GB) |
| Presupuesto de VRAM objetivo | 4 x 64 GiB (256 GiB) |
| Verificacion de integridad | `fitq verify PASS`, SHA-256 `c66739c8ccd3251b019daf07...` (prefijo; fichero `SHA256SUMS.txt`) |
| Pipeline declarado | image-text-to-text |
| Libreria | fitq |
| Fecha de publicacion | 2026-12-17 10:52:50 UTC |
| Fecha de actualizacion | 2026-12-26T04:38:34Z |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento. Solo se deduce que es un modelo multimodal de entrada imagen y texto (pipeline image-text-to-text) y que dispone de mecanismos denominados Engram: tablas de lookup n-gram en las capas 1 y 14, excluidas de este repositorio por su tamano (~203 GB) y requeridas en inferencia. No se especifica si el cuerpo principal es transformer denso, MoE o hibrido; tampoco el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Lo que si documenta la ficha es el procedimiento de cuantizacion. FITQ 1.0 es una cuantizacion trellis generada por el autor: se aplica `--quality fast` a un objetivo de 128k de contexto y se obtiene una tasa de 3,25 bpw con integridad verificada. La calibracion y captura de activaciones se hicieron con las tablas Engram originales, lo que sugiere que la cuantizacion de los demas pesos es lossless respecto a esos datos. El formato se declara hardware-neutral: funcionaria en CUDA de Volta (`sm_70`) en adelante, Ampere (`sm_80`/`sm_86`), Ada (`sm_89`), Hopper y Blackwell, ademas de Metal en Apple. El soporte lo aporta la toolchain propia del autor (`CUDAXceed` y sus forks por arquitectura).

## Capacidades

- Generacion de texto y dictado conversacional segun el pipeline `image-text-to-text`.
- Procesamiento de imagenes junto a texto (entrada multimodal).
- Contexto extendido de hasta 128k tokens, segun el objetivo de la cuantizacion.
- No consta soporte de tool calling ni function calling en la informacion disponible.
- No consta soporte explicito de agentes ni de razonamiento multi-paso.
- No consta soporte de audio.
- No se confirma modo thinking ni etiquetas think.
- Multilingue: no disponible; el tag `languages` no esta presente.
- Capacidad de ejecucion en tensor parallelism sobre cuatro GPU (orientacion tp4).

## Casos de uso

- Despliegue multi-GPU en nodos de cuatro tarjetas: el checkpoint esta disenado para un presupuesto de 4 x 64 GiB, por lo que permite levantar el modelo base en un solo servidor con cuatro A100, H100 NVL o equivalentes, sin recalcular la cuantizacion.
- Evaluacion en memoria reducida: con 3,25 bpw y las tablas Engram solo en host, la inferencia puede repartirse en configuraciones donde el modelo original en FP8 no cabria en el mismo numero de GPU.
- Asistentes multimodales en produccion: el pipeline image-text-to-text permite construir flujos de preguntas y respuestas sobre imagenes a traves de la API de inferencia, siempre que se verifique la calidad tras cuantizar.
- Investigacion sobre cuantizacion trellis: sirve como referencia reproducible con hash SHA-256 y proceso `fitq verify`, util para comparar calidad frente a FP8.
- Integracion en entornos con kernel propio: los repositorios CUDAXceed, AmpereXceed, AdaXceed, BlackwellXceed, VoltaXceed y TuringXceed despliegan runners optimizados por arquitectura, utiles si se necesita compilacion a medida.
- Despliegue en Apple Silicon: el formato declara portabilidad a Metal, por lo que puede ejecutarse en equipos Mac con herramientas que implementen FITQ.
- Pruebas de inferencia con contexto largo: el objetivo de 128k permite probar tareas de comprension de documentos extensos siempre que la RAM/VRAM admita la KV cache bf16 asociada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 256 GiB en total para 4 GPU de 64 GiB, segun el presupuesto declarado. Debe anadirse la KV cache en bf16 correspondiente a la longitud de contexto utilizada.
- Repositorio en disco: 284,2 GB para el `.fitq` mas ~203 GB adicionales si se descargan los shards Engram del upstream.
- GPU recomendadas para el presupuesto de 4 x 64 GiB: A100 80GB, H100 NVL, H200 o configuraciones multi-GPU equivalentes.
- Compatibilidad de arquitecturas: CUDA de Volta (`sm_70`) en adelante, incluidas Ampere, Ada, Hopper y Blackwell; tambien Metal.
- Consumer GPU: el modelo no cabe en una RTX 4090 (24 GB) ni en una RTX 5090, por el tamano de 284 GB y el presupuesto de 4 x 64 GiB. Un equipo de consumidor solo podria ejecutarlo con un fork como TuringXceed en configuraciones muy fuera de rango.
- Opciones de despliegue: la unica toolchain documentada es la del autor (`CUDAXceed` y sus forks). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4 | No disponible | 128k | Sin benchmarks publicados | MIT | Repositorio HF, 30 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base FP8) | No disponible | No disponible | Sin datos en esta ficha | MIT | Upstream en HF; shards 47 y 48 (~203 GB) de Engram |

No consta una comparativa propia ni los datos de parametros y rendimiento de ambos modelos, por lo que no es posible establecer una tabla numerica con alternativas. Si se dispone de un checkpoint equivalente en FP8 del mismo modelo base, la diferencia principal es la tasa de bits ocupada (3,25 bpw frente a FP8) y el requisito de descargar tablas Engram por separado.

## Limitaciones y advertencias

- Calidad tras cuantizacion: no hay evaluacion comparativa con el modelo base; la model card solo declara integridad (`fitq verify PASS`) y un modo `--quality fast`, lo que sugiere que el checkpoint prioriza velocidad y portabilidad sobre la reconstruccion de calidad.
- Dependencia de ficheros externos: sin las tablas Engram (~203 GB, shards 47 y 48 del upstream), el modelo no funciona segun la propia ficha.
- Ecosistema cerrado: la inferencia depende de los repositorios CUDAXceed y forks del mismo autor; no se ha confirmado compatibilidad con frameworks estandar como vLLM o llama.cpp.
- Licencia: MIT heredada del upstream, lo que permite uso comercial en principio; no obstante, la ficha no confirma la licencia del modelo base fuera de la declaracion del derivado.
- Sesgos: no disponibles.
- Riesgo de alucinacion: no documentado ni en la ficha del derivado ni en los datos del upstream proporcionados.
- Idiomas: no disponibles.
- Poca traccion: 30 descargas, 0 likes y sin discusiones ni validaciones externas.
- Repositorio de 284,2 GB: coste de almacenamiento y ancho de banda alto, que crece con la descarga de las tablas Engram.
- No se describe el tipo de precision del KV cache fuera de `bf16`, por lo que la VRAM efectiva crece de forma lineal con el contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- fitq-Volta (cuantizador): https://github.com/wjsghk7664/fitq-Volta
- fitq-engram-assembler: https://github.com/wjsghk7664/fitq-engram-assembler
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob... (URL truncada en la ficha)
