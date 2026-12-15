# mwalol/realtime1-mini-thinker-W4A16

## Resumen

Realtime1-Mini-Thinker-W4A16 es una cuantizacion INT4 W4A16, sin datos de calibracion, del modelo fishaudio/realtime1-mini-thinker, publicada por el usuario mwalol. El modelo original es un modelo de razonamiento de 35B parametros totales con arquitectura MoE (35B-A3B) desarrollado por Fish Audio, disenado para recibir audio de entrada y emitir texto, y que constituye el motor de razonamiento del agente de voz full-duplex Realtime1-Mini de Fish Audio. Esta version cuantizada reduce el peso a 22,89 GB en cinco shards para poder servirse en una unica RTX 4090 de 24 GB, o en dos RTX 4090 con paralelismo tensorial y decodificacion especulativa MTP.

La relevancia de esta ficha radica en que permite desplegar un modelo de razonamiento de audio de gran tamano en hardware de consumo, algo que el checkpoint BF16 original no permite. La cuantizacion afecta a los expertos enrutados del MoE y a las proyecciones de atencion completa, manteniendo en BF16 el experto compartido, las capas de atencion lineal Gated DeltaNet, el codificador de audio y los embeddings, con un error relativo medio frente al modelo BF16 de entre 0,104 y 0,119 segun el componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido con capas de atencion lineal Gated DeltaNet y capas de atencion completa; incluye un borrador MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 7.277.357.568 parametros en pesos completos segun metadatos del Hub; el modelo base se describe como 35B-A3B |
| Parametros activos | No disponible de forma explicita; el nombre del modelo base indica A3B (aproximadamente 3B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de despliegue usan max-model-len 16384 |
| Tipos de cuantizacion | INT4 W4A16 con GPTQ nibble-packed, grupo 128, simetrico sin qzeros; esquema drama3-int4; compatible con kernels Marlin |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | fish-audio-community-license-1.1 (licencia comunitaria de Fish Audio) |
| Formato de pesos | safetensors (5 shards, 22,89 GB, 64.263 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas, cada una con 256 expertos enrutados y un experto compartido con SwiGLU y compuerta. Combina capas de atencion lineal Gated DeltaNet con 10 capas de atencion completa (capas 3, 7, ..., 39). Incluye un cabezal de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa en vLLM. El modelo tambien incorpora un codificador de audio que permite la entrada directa de audio sin transcripcion previa.

La cuantizacion W4A16 de esta ficha se realizo mediante una conversion de estilo GPTQ adaptada del metodo drama-3-int4, sin datos de calibracion ni entrenamiento, en aproximadamente 7 minutos sobre una GPU. Se cuantizaron a INT4 los expertos enrutados (30.720 tensores), las proyecciones q/k/v/o de las 10 capas de atencion completa (40 tensores) y el borrador MTP (768 tensores de expertos y 4 de atencion). Se mantuvieron en BF16 las capas Gated DeltaNet (270 tensores), el experto compartido (160 tensores), el codificador de audio (525 tensores), los embeddings, normas, routers y lm_head (143 tensores). El error relativo medio frente al BF16 original es de 0,1040 en expertos, 0,1193 en lineales de atencion, 0,1077 en expertos MTP y 0,1183 en atencion MTP. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Razonamiento de audio a texto: recibe audio directamente y emite texto, con transcripcion literal verificada.
- Generacion de texto y razonamiento en general, con modo de pensamiento (etiquetas think) segun el nombre del modelo.
- Soporte de tool calling y function calling, con parser qwen3_coder y opcion enable-auto-tool-choice.
- Capacidades de agente de voz full-duplex dentro de la pila Realtime1-Mini de Fish Audio.
- Razonamiento de audio (audio-reasoning) y procesamiento de audio en tiempo real.
- Multilingue: ingles y chino.
- Decodificacion especulativa mediante el borrador MTP integrado.
- Compatible con vLLM y vllm-omni para despliegue.

## Casos de uso

- Atencion al cliente automatizada por voz: el modelo escucha audio del cliente directamente y genera respuestas de texto con razonamiento, integrado en la pila full-duplex de Fish Audio para conversaciones multi-turno en tiempo real.
- Agentes de voz en tiempo real: con TTFT de 0,23 s en una RTX 4090 y 0,12 s en configuracion de dos GPU, es adecuado para agentes conversacionales de baja latencia que requieren razonamiento intermedio.
- Transcripcion y analisis de llamadas: el modelo transcribe audio de forma literal y puede razonar sobre el contenido, util para resumenes y extraccion de informacion en centros de llamadas.
- Integracion con herramientas via tool calling: en pipelines de atencion al cliente o automatizacion de tareas, el modelo puede invocar funciones externas (consultas a bases de datos, gestion de citas) gracias al soporte de function calling con parser qwen3_coder.
- Despliegue en hardware de consumo: la cuantizacion W4A16 permite servir el modelo en una unica RTX 4090 de 24 GB con 16,8 tok/s de decodificacion, lo que facilita prototipos y despliegues en entornos con presupuesto limitado.
- Razonamiento sobre audio en chino e ingles: aplicaciones de asistencia bilingue donde el modelo procesa audio en cualquiera de los dos idiomas sin pipeline de transcripcion separado.
- Evaluacion de agentes de voz con decodificacion especulativa: en dos RTX 4090 con TP=2 y MTP, el modelo ofrece 307.200 tokens de KV cache (18,75 veces la ventana de 16K), adecuado para sesiones largas de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporciona datos de rendimiento de despliegue verificados:

| Metrica | 1x RTX 4090 (MTP off) | 2x RTX 4090 (TP=2 + MTP) |
|---|---|---|
| TTFT | 0,23 s | 0,12 s |
| Decodificacion | ~16,8 tok/s | ~13,8 tok/s |
| VRAM en regimen estable | 24.038 / 24.084 MiB | 19.342 MiB por GPU |
| KV cache | 875.732.992 bytes configurados | 307.200 tokens (18,75x @ 16K) |
| Pesos por GPU | No disponible | 11,41 GiB |
| Aceptacion de spec-decode | No aplica | 5/9 tokens borrador en prompts de prueba |

## Requisitos de hardware

- VRAM estimada para inferencia: 22,89 GB de pesos en 5 shards; en una RTX 4090 de 24 GB el consumo estable verificado es de 24.038 / 24.084 MiB con KV cache de 875.732.992 bytes.
- GPU recomendadas: RTX 4090 de 24 GB para configuracion de una GPU; 2x RTX 4090 para TP=2 con MTP (11,41 GiB de pesos por GPU y 6 GiB de KV cache por GPU).
- Cabe en GPU de consumo: si, en RTX 4090 de 24 GB; no se indica compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: vLLM 0.35 + vllm-omni, con kernels Marlin en Ada; configuracion de una GPU con --enforce-eager, --max-model-len 16384, --max-num-seqs 2, --gpu-memory-utilization 1.0 y --kv-cache-memory 875732992; configuracion de dos GPU con tensor_parallel_size 2, devices "0,1", kv_cache_memory_bytes 6442450944 y speculative_config method mtp con num_speculative_tokens 3.
- Latencia y throughput: TTFT 0,23 s y ~16,8 tok/s en una RTX 4090; TTFT 0,12 s y ~13,8 tok/s en dos RTX 4090 con TP=2 y MTP (la ventaja de esta configuracion es el margen de KV cache, no la velocidad de decodificacion).
- Advertencia de despliegue: en tarjetas de 24 GB, el dimensionado de KV cache derivado del presupuesto puede medir 0 bloques disponibles; es necesario fijar un pool explicito. En configuracion multi-GPU, lanzar con CUDA_DEVICE_ORDER=PCI_BUS_ID y CUDA_VISIBLE_DEVICES para evitar la seleccion incorrecta de tarjetas por enumeracion FASTEST_FIRST.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mwalol/realtime1-mini-thinker-W4A16 | 7.277.357.568 en pesos (base 35B-A3B) | No disponible (ejemplos a 16K) | fish-audio-community-license-1.1 | Hugging Face, safetensors INT4 |
| fishaudio/realtime1-mini-thinker (BF16) | 35B-A3B | No disponible | fish-audio-community-license-1.1 | Hugging Face, safetensors BF16 |
| Qwen/Qwen3-Omni-30B-A3B-Captioner | 30B-A3B | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.5-35B-A3B | 35B-A3B | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos base y relacionados citados en la informacion proporcionada; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se proporcionan datos especificos; como modelo de razonamiento y generacion de texto, existe riesgo inherente de alucinacion, especialmente en tool calling y transcripcion.
- Limitaciones de contexto o idioma: solo se soportan ingles y chino; la longitud de contexto no se documenta de forma explicita, aunque los ejemplos de despliegue usan 16K.
- Restricciones de licencia: fish-audio-community-license-1.1 es una licencia comunitaria con condiciones especificas; es necesario revisar el archivo LICENSE antes de uso comercial.
- La cuantizacion introduce error relativo medio de hasta 0,1193 en lineales de atencion; el experto compartido no se cuantizo porque un experto compartido en INT4 destruye el modelo (amplificacion de error gate x producto, K=512 = 4 grupos es el peor condicionado).
- Requiere vLLM 0.35 + vllm-omni; no es compatible con llama.cpp, Ollama ni TGI segun la informacion disponible.
- El borrador MTP debe estar cuantizado para que la decodificacion especulativa funcione, ya que hereda quantization_config y construye atencion y expertos como kernels int4 Marlin.
- En tarjetas de 24 GB puede ser necesario fijar un pool de KV cache explicito porque el dimensionado automatico puede medir 0 bloques.
- La model card indica que el resto de la descripcion corresponde al modelo BF16 original; las capacidades y el entrenamiento del modelo base no se detallan en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente de un usuario individual, no del equipo de Fish Audio.

## Enlaces

- Hugging Face: https://huggingface.co/mwalol/realtime1-mini-thinker-W4A16
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Fish Audio: https://fish.audio
- Live Agents: https://fish.audio/agents
- Companion Turn Detector (ATD): https://huggingface.co/fishaudio/realtime1-mini-atd
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE
- Metodo de cuantizacion drama-3-int4: https://huggingface.co/mwalol/drama-3-int4-2910-update
- Modelo base Qwen3-Omni-30B-A3B-Captioner: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Captioner
- Modelo base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
