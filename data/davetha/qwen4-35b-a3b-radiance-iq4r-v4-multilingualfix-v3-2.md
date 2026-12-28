# davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2

## Resumen

`davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2` es un contenedor de cuantizacion de Qwen4-35B-A3B, el modelo MoE de Qwen de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario davetha el 25 de diciembre de 2026 sobre la libreria de inferencia Radiance y se distribuye con licencia Apache 2.0 (heredada del modelo base).

El paquete combina cuatro decisiones: cuantizacion IQR-V4 de 4 bits calibrada con GPTQ para los expertos, fusion de un LoRA Multilingual-Fix v3.2 (rango 37, solo `lm_head`, fuerza 1.0) antes de cuantizar para reducir los deslizamientos al ingles en idiomas con escritura latina, uso del cabezal MTP nativo de Qwen como drafter de decodificacion especulativa en lugar de DFlash2, y configuracion orientada a GPUs AMD ROCm (RDNA3 y RDNA4, CDNA2).

Es relevante porque documenta una receta reproducible de cuantizacion + correccion multilingue para el modelo base, con metricas de divergencia KL frente a bf16 y soporte de contexto de 200K en una sola tarjeta con KV en int8. El repo ocupa 43,1 GB y acumula 6 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); inferencia con decodificacion especulativa mediante cabezal MTP nativo |
| Parametros totales | 35B (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | 200K en la configuracion `-tp1.radiance.yaml` (KV en int8); no disponible el valor nativo del modelo base |
| Tipos de cuantizacion | IQR-V4 4 bits (expertos, calibrado con GPTQ); KV cache en int8 en la config de servicio |
| Idiomas soportados | No disponibles de forma enumerada; el paquete incluye la correccion multilingue del LoRA Multilingual-Fix v3.2 (enfocada a evitar deslizamientos al ingles en idiomas de escritura latina y con detector de turco) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` de Radiance (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 35B totales y 3B activos. Esta ficha cubre una cuantizacion derivada: no se ha reentrenado el modelo, se ha convertido con `rad-convert` de Radiance 2.13.0 (probado en Radiance 2.9.0 con 2x R9700 y tensor parallelism 2). La cuantizacion aplica IQR-V4 de 4 bits a los expertos, calibrada con GPTQ.

Antes de cuantizar se fusiona el LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (rango 37, unicamente sobre `lm_head`, fuerza 1.0). Segun la model card del LoRA citada en la README, v3.0 anadio correccion de deslizamientos al ingles en idiomas de escritura latina y un detector de turco, bajando los deslizamientos en aleman del 30,2% al 11,9% de las respuestas; la version v2.0 (rango 29) los habia empeorado del 23,8% al 30,2%. El v3.2 sustituye a esa v2.0.

La decodificacion especulativa usa el cabezal MTP nativo del modelo en lugar de DFlash2, porque hay usuarios que reportan un fallo de DFlash2 en RDNA3 con Radiance 2.9.0. Los pesos son identicos a los de la variante DFlash2 publicada por el mismo autor; solo cambia el drafter.

## Capacidades

- Generacion de texto, codigo, respuesta a preguntas tecnicas y prosa tecnica (la evaluacion de KL usa documentos de codigo, Q&A de codigo, tool calling y prosa tecnica de ~24K tokens).
- Aritmetica y escritura de codigo funcional verificadas en la prueba de humo del autor en Radiance 2.9.0.
- Razonamiento multi-paso y tool calling: la evaluacion de calidad incluye posiciones de tool calling, aunque no se reporta un benchmark especifico de tool calling.
- Multilingueidad mejorada por el LoRA fusionado, orientada a reducir el deslizamiento al ingles en idiomas de escritura latina y con deteccion especifica de turco.
- Decodificacion especulativa nativa mediante MTP, que acelera la generacion en modo single-stream.
- Compatible con tensor parallelism (tp 2) y con offload de expertos a RAM del host.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo en local con GPU AMD: en un entorno con ROCm y Radiance 2.9.0 o superior, el contenedor `.rad` se sirve con la config `-tp1.radiance.yaml` y 200K de contexto; es adecuado por el buen rendimiento en prompts de codigo (371,3 tok/s en prueba de humo) y porque el modelo base es un MoE de 3B activos.
- Servicio multilingue en idiomas latinos (aleman, frances, italiano, portugues, turco): la correccion del LoRA v3.2 reduce los respuestas que derivan al ingles, segun la documentacion del LoRA citada, lo que lo hace mas fiable para atencion al cliente o contenido editorial en estos idiomas que la version sin LoRA.
- Despliegue en hardware de gama consumer AMD (RDNA3/RDNA4): al usar el drafter MTP nativo y no DFlash2 se evita el fallo reportado en RDNA3 con Radiance 2.9.0, y permite servir el modelo con offload de expertos si no hay VRAM suficiente.
- Evaluacion y comparacion de cuantizaciones: la documentacion aporta KL media, p99 y coincidencia top-1 frente a bf16, util como referencia para decidir si una cuantizacion 4 bits es aceptable en un pipeline dado.
- Integracion con flujos que requieren documentos largos: la configuracion con KV int8 soporta hasta 200K tokens, adecuada para resumir o consultar documentacion tecnica de decenas de miles de tokens.
- Prototipado de agentes con razonamiento multi-paso: el modelo soporta tool calling (incluido en la evaluacion) y su tasa de generacion de codigo permite iterar en bucles de agente sin salir del equipo local.
- Despliegue en CDNA2: el autor promueve la comunidad Launch80, centrada en GPUs consumer y CDNA2, por lo que el contenedor es una opcion en ese contexto.

## Benchmarks y rendimiento

Se han publicado resultados de divergencia KL frente a bf16 con el evaluador integrado de Radiance (top-512 + cola), 48 documentos retenidos y 106.780 posiciones puntuadas:

| Build | KL media | p99 | Coincidencia top-1 |
|---|---:|---:|---:|
| Este build (con LoRA) frente a bf16 stock | 0,0446 | 0,377 | 91,6% |
| IQ4R-V4 stock sin LoRA (referencia) | 0,0327 | 0,323 | 93,5% |

La KL mayor respecto al IQ4R-V4 stock se explica, segun el autor, por el cambio deliberado de la distribucion de salida que introduce el LoRA. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El dato de 371,3 tok/s en un prompt de codigo corto, single-stream, con MTP y tp 2, es una prueba de humo del autor, no un benchmark.

## Requisitos de hardware

- VRAM: el repo pesa 43,1 GB; en una GPU de 24 GB el autor recomienda reducir `max-model-len` o permitir que Radiance coloque parte de los expertos en RAM del host.
- GPUs objetivo: AMD ROCm; validado en 2x Radeon R9700 con tensor parallelism 2. Las referencias a RDNA3, RDNA4 y CDNA2 vienen de las etiquetas y la comunidad del modelo.
- GPU consumer: no cabe completo en 24 GB sin offload de expertos; con esa configuracion si es desplegable. No hay dato de si cabe en 16 GB o menos.
- Despliegue: contenedor Docker `stilldeadcode/radiance:2.9.0` con el archivo `.radiance.yaml` incluido, dispositivos `/dev/kfd` y `/dev/dri`, `--shm-size 64m`, `--ulimit memlock=-1:-1`. No hay soporte documentado de llama.cpp, Ollama, vLLM o TGI para el formato `.rad`.
- Latencia y throughput: 371,3 tok/s en un prompt de codigo corto, single-stream, MTP y tp 2 (prueba de humo). No hay latencias p50/p95 ni throughput multiusuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (IQ4R-V4 + LoRA MLFix v3.2 + MTP) | 35B totales / 3B activos | 200K (config tp1) | KL 0,0446 / p99 0,377 / top-1 91,6% | Apache 2.0 | Hugging Face, formato Radiance `.rad` |
| Variante DFlash2 del mismo autor (MultilingualFix v3.2) | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face, formato Radiance |
| IQ4R-V4 stock sin LoRA | 35B / 3B | no disponible | KL 0,0327 / p99 0,323 / top-1 93,5% | Apache 2.0 | Hugging Face, formato Radiance |
| Qwen/Qwen4-35B-A3B (base bf16) | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Aviso de licencia: el modelo base y el repo son Apache 2.0, pero el LoRA fusionado viene de otro autor y conviene verificar su licencia antes de uso comercial.
- El formato `.rad` solo se carga con Radiance 2.9.0 o superior; no hay conversiones a GGUF, safetensors ni soporte declarado en vLLM, llama.cpp u Ollama.
- La cuantizacion 4 bits introduce divergencia KL de 0,0446 frente a bf16, superior a la de IQ4R-V4 stock; p99 de 0,377 indica colas de error no despreciables.
- El LoRA altera la distribucion de salida respecto al Qwen4 stock; cualquier hallazgo de evaluacion previo del modelo base puede no trasladarse.
- Riesgo de alucinacion: no hay evaluaciones de factualidad, ni deteccion de alucinaciones en la informacion disponible.
- El soporte multilingue documentado es especifico (idiomas latinos y turco); no hay lista completa de idiomas soportados ni evidencia de comportamiento en otros alfabetos.
- En GPUs de 24 GB o menos es necesario offload de expertos a RAM, con impacto en latencia no cuantificado.
- El dato de 371,3 tok/s es una prueba de humo del autor con 2x R9700, no extrapolable a otras configuraciones ni a cargas multiusuario.
- El autor menciona un fallo de DFlash2 en RDNA3 con Radiance 2.9.0; si se usa la variante DFlash2 en esa configuracion hay riesgo de error.
- Repo con 6 descargas y 0 likes: no hay validacion comunitaria independiente del build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-MultilingualFix-v3.2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante DFlash2 del mismo autor: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2-MultilingualFix-v3.2
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorio de Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
