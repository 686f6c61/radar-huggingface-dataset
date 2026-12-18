# cheliai/DeepSeek-V4.1-Flash-1214-abliterated-EXL3-1.55bpw

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-EXL3-1.55bpw es un paquete de cuantizacion EXL3 a 1,55 bits por peso (bpw) del modelo DeepSeek-V4.1-Flash-1214, publicado por cheliai sobre el trabajo base de Mia's AI Lab, al que se ha aplicado la edicion de eliminacion de rechazos (abliteration) de DealignAI. El objetivo es ejecutar un modelo MoE de 550.000 millones de parametros en una sola unidad DGX Spark (GB10) con 121,7 GiB de memoria unificada, sin depender de la nube.

El repositorio no entrena ni modifica pesos de forma creativa: es un reempaquetado reproducible de tres artefactos publicados (el pack EXL3 de 1,55 bpw, la ablacion de 46 tensores y el overlay EXL3 de d3vilbug) mas un script de instalacion que cubre la descarga, el particionado TP=1 y el arranque del servidor. El modelo conserva contexto de 1M tokens, vision nativa CUDA, decodificacion especulativa DSpark y soporte de tool calling con APIs compatibles con OpenAI y Anthropic.

Su relevancia actual es practica: demuestra que un modelo de escala frontier puede caber en hardware de escritorio con cuantizacion extrema, y ofrece una variante sin rechazos para entornos locales donde el filtrado del modelo base resulta limitante. La contrapartida es una licencia de comunidad restrictiva para inferencia alojada y un mayor riesgo de respuestas inventadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; cuantizacion EXL3 (trellis, suh, svh, mul1) |
| Parametros totales | 550.000 millones (550B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens (1M), 4 slots |
| Tipos de cuantizacion | EXL3 a 1,55 bpw (tensores parcheados a 5 bpw dentro del pack) |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-v0.3 (base MIT, cuantizacion MIT, EXL3 MIT) |
| Formato de pesos | safetensors (shards `dense-*.safetensors` y `routed-*.safetensors`) para ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un transformer de tipo mezcla de expertos con 550.000 millones de parametros totales. El pack aqui publicado no aporta informacion sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), que corresponde al modelo base de DeepSeek-AI y no aparece en la model card de este repositorio.

La innovacion tecnica de este paquete es la cadena de cuantizacion y parcheo. La cuantizacion EXL3 a 1,55 bpw reduce los pesos a unos 108,5 GiB, lo que permite cargar el modelo completo en la memoria unificada de una DGX Spark. Sobre ese pack se trasplantan 46 tensores modificados por la ablacion de DealignAI (`attn.wo_b` y `ffn.shared_experts.w2`, capas 12 a 34) mediante el overlay EXL3 de d3vilbug, originalmente construido para el pack de 2,9 bpw. Como esos tensores se almacenan a 5 bpw en ambos packs, los 184 registros de tensor (trellis, suh, svh, mul1) coinciden en dtype y forma con el pack de 1,55 bpw; el autor indica que se verifico antes del parcheo y se comprobo por lectura posterior. Las tablas Engram externas (shards 47 y 48 de DeepSeek, 203 GB) no estan en el repositorio y se descargan y empaquetan para TP=1 durante la instalacion.

## Capacidades

- Generacion de texto conversacional con contexto de hasta 1M tokens y 4 slots concurrentes.
- Vision nativa CUDA (pipeline `image-text-to-text`), con entrada de imagen y texto.
- Razonamiento en modo thinking, con opcion de desactivarlo (las mediciones de rendimiento se hicieron con thinking off).
- Tool calling y function calling, con endpoints compatibles con las APIs de OpenAI y Anthropic en `http://127.0.0.1:8888/v1`.
- Uso como agente multi-paso: integracion verificada con Hermes Agent de Nous Research (herramientas, shell, ficheros, memoria, skills y cron).
- Decodificacion especulativa mediante borradores DSpark.
- Capacidades multilingues: no se detalla la lista de idiomas; hay una medicion en prosa eslovena.
- Comportamiento sin rechazos: 0 de 8 rechazos en sondas hostiles, frente a 5 de 8 en el pack stock de 1,55 bpw.

## Casos de uso

- Agente local autonomo: conectando un cliente compatible con OpenAI al servidor local, el modelo ejecuta tareas de shell, edicion de ficheros y uso de herramientas con Hermes Agent, sin que ningun token salga de la maquina; es adecuado por su soporte de tool calling y su contexto de 1M tokens para mantener estado de tareas largas.
- Asistente de codigo en estacion de trabajo: con 1M de contexto puede cargar repositorios completos y mantener conversaciones multi-turno sobre el codigo; la decodificacion especulativa DSpark ayuda a reducir latencia en generacion de codigo.
- Analisis de documentos extensos con imagenes: el pipeline image-text-to-text y la ventana de 1M tokens permiten procesar informes, capturas o diagramas junto a texto largo en una sola pasada.
- Investigacion sobre seguridad y alineacion: la variante abliterated (0/8 rechazos frente a 5/8 del stock) sirve para estudiar el comportamiento de modelos sin filtrado de rechazos en entornos controlados y locales.
- Despliegue en hardware de escritorio sin nube: el pack de 1,55 bpw ocupa unos 108,5 GiB y cabe en una DGX Spark con 121,7 GiB de memoria unificada, lo que permite inferencia privada sin coste por token.
- Procesamiento por lotes offline: con 4 slots y 34,9 tok/s medidos, es viable para tareas batch nocturnas de resumen, extraccion o clasificacion sobre corpus grandes sin infraestructura de servidor.
- Prototipado de agentes con APIs estandar: al exponer endpoints compatibles con OpenAI y Anthropic, se puede sustituir un proveedor remoto por este servidor local en pipelines existentes sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas mediciones proporcionadas son de despliegue en una DGX Spark (GB10):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 329 s |
| Velocidad de generacion | 34,9 tok/s (prosa eslovena, 571 tokens, thinking off, temperatura 0,6) |
| Memoria de dispositivo | ~108,5 GiB de arena mas el carveout `spark-attic` |
| RAM de host libre tras carga | 6,0 GiB |
| Sondas de rechazo | 0/8 rechazos (frente a 5/8 del pack stock de 1,55 bpw) |
| Contexto | 1M tokens, 4 slots |

## Requisitos de hardware

- VRAM/memoria: unos 108,5 GiB de arena de dispositivo mas el carveout `spark-attic` de +2.044 MiB para el display; el checkpoint completo ocupa unos 109 GB, y las tablas Engram externas suman 203 GB que se descargan y empaquetan durante la instalacion.
- GPU recomendada: una DGX Spark (GB10) con 121,7 GiB de memoria unificada, unica configuracion validada por el autor. No hay datos de ejecucion en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales (24 GB o menos) con este bitrate; el modelo esta disenado para memoria unificada de gran capacidad.
- Despliegue: motor TensorFold `dsv41-serve` con ExLlamaV3/EXL3, receta en `MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark`; el script `install.sh` configura modo headless, `vm.watermark_boost_factor=0`, descarga y empaquetado TP=1, y arranca con `start.sh`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en 329 s y 34,9 tok/s en la medicion citada; no hay datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (abliterated, EXL3 1,55 bpw) | 550B MoE | 1M | 34,9 tok/s en DGX Spark; 0/8 rechazos | dealignai-community-v0.3 (sin inferencia alojada) | Hugging Face, 0 descargas, 1 like |
| Pack stock de 1,55 bpw (Mia's AI Lab) | 550B MoE | 1M | 5/8 rechazos en sondas | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-UNCENSORED (DealignAI) | 550B MoE | no disponible | no disponible | dealignai-community-v0.3 | Hugging Face |
| Modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 | 550B MoE | 1M | no disponible | MIT | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no hay datos de modelos de otra familia en la informacion disponible. Frente al pack stock, la diferencia medida es la tasa de rechazos (0/8 frente a 5/8); frente al modelo base, el cambio de licencia a dealignai-community-v0.3 restringe la inferencia alojada a terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; la ablacion elimina rechazos y, segun el autor, hace que el modelo "adivine mas facilmente donde deberia decir 'no lo se'", lo que aumenta el riesgo de respuestas inventadas.
- Riesgo de alucinacion: elevado en comparacion con el modelo stock por la propia advertencia del autor sobre la perdida de rechazos; conviene validar salidas en produccion.
- Idiomas: la lista de idiomas soportados no esta disponible; solo hay una medicion en esloveno.
- Licencia: DealignAI Community Model License v0.3 permite descargar, modificar, cuantizar, fusionar y redistribuir, incluso cobrando, pero prohibe ofrecer inferencia alojada a terceros. Para servir el modelo tras una API publica hay que abliterar el modelo base por cuenta propia y publicar la edicion.
- Hardware: solo validado en una DGX Spark (GB10); no hay datos de otros aceleradores. La instalacion requiere `sudo`, detiene el escritorio y necesita varias horas de descarga y unos 30 minutos de empaquetado.
- Reproducibilidad: las tablas Engram externas (203 GB) no estan en el repositorio y se obtienen por HTTPS durante la instalacion porque xet no funciona en aarch64.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un reempaquetado comunitario, no una publicacion oficial de DeepSeek-AI.

## Enlaces

- Hugging Face: https://huggingface.co/cheliai/DeepSeek-V4.1-Flash-1214-abliterated-EXL3-1.55bpw
- Modelo base en Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Modelo UNCENSORED en Hugging Face: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED
- Repositorio de receta TensorFold: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-One-DGX-Spark
- Hermes Agent (Nous Research): https://github.com/NousResearch/hermes-agent
- ExLlamaV3 / EXL3 (turboderp-org): no se proporciona URL en la informacion disponible.
