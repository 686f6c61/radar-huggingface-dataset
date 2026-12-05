# IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B, publicada por el usuario IsValorum dentro de su serie VAL-APEX. Se trata de una version "abliterated" del modelo base, es decir, con las capas de rechazo (refusal) intervenidas quirurgicamente mediante la herramienta Heretic para reducir la tasa de negativas del modelo. La cuantizacion emplea los formatos IQ2_XS e IQ2_XXS con matrices de importancia (imatrix), lo que comprime el modelo hasta aproximadamente 9,87 GiB en su variante de un solo shard, frente a los 103,46 GiB del BF16 de referencia.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con vision (pipeline image-text-to-text), desarrollado por Qwen. El repositorio declara 55.518.065.792 parametros totales en safetensors, aunque el nombre comercial indica 35B, lo que sugiere que la cifra de safetensors incluye componentes adicionales o que la nomenclatura comercial no coincide exactamente con el conteo real. La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de gran tamano en hardware de consumo mediante cuantizacion agresiva de 2 bits.

La licencia es Apache 2.0 y el modelo se distribuye unicamente en formato GGUF para llama.cpp y motores compatibles. El autor mantiene una familia completa de cuantizaciones (MiniPlus, NanoPlus, MicroPlus) en versiones base y abliterated, con enlaces cruzados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (segun safetensors del repo); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_XXS (con imatrix); variantes de 1 shard (~9,87 GiB) y 2 shards (~20,60 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto, segun el pipeline declarado (image-text-to-text). El nombre Qwen4-35B-A3B indica una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y alrededor de 3.000 millones activos por token, aunque la cifra exacta de parametros activos no se detalla en la informacion disponible. Los tags del repositorio mencionan componentes como "ngram", "ple" y "apex-i", que apuntan a optimizaciones de decodificacion o atencion propias del modelo base, pero no se dispone de detalle tecnico sobre ellos.

El proceso de cuantizacion lo realiza IsValorum con clusters de computo en la nube financiados por el propio autor, empleando matrices de importancia (imatrix) para preservar la calidad en regimenes de 2 bits. La variante abliterated se genera con la herramienta Heretic, que aplica un modificador residual conservador (MPOA) sobre el flujo residual en BF16 nativo. El alcance quirurgico reportado se concentra en `attn.o_proj` y `linear_attn.out_proj` con un pico de 2,07 (suelo de 1,07), mientras que `mlp.down_proj` recibe una intervencion mucho menor (0,01-0,06) y se mencionan los 256 expertos enrutados. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Procesamiento multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4 (no verificados en esta cuantizacion).
- Soporte de function calling y agentes: el autor promociona su cliente V-Agent con servidores MCP, lo que sugiere compatibilidad con flujos de herramientas, aunque no se documenta explicitamente en la model card.
- Capacidad multilingue: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.
- Reduccion de rechazos (~80% de no-negativa practica) gracias a la abliteracion, lo que amplia el rango de peticiones que el modelo respondera sin negarse.

## Casos de uso

- Despliegue local en equipos con GPU de consumo: la variante de 1 shard (~9,87 GiB) permite cargar el modelo en GPUs con 12-16 GB de VRAM mediante llama.cpp, algo inviable con el BF16 de 103,46 GiB.
- Asistente conversacional de escritorio: integrable en V-Agent (cliente del propio autor) para conversaciones multi-turno con herramientas locales (busqueda web, lectura de ficheros, comandos).
- Procesamiento de imagenes y texto en local: al ser image-text-to-text, puede usarse para describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre imagenes sin enviar datos a la nube.
- Generacion de codigo en entornos aislados: util para autocompletado y explicacion de codigo en maquinas sin conexion, con la ventaja de la licencia Apache 2.0 para integracion en productos.
- Experimentacion en investigacion sobre alineacion y refusal: la version abliterated con metricas de KL (0,1515) y tasa de no-negativa (~80%) sirve como objeto de estudio para analizar el comportamiento de rechazo en modelos MoE multimodales.
- Prototipado de agentes con tool calling: combinado con los servidores MCP de V-Agent, permite montar pipelines de automatizacion (descargas, busqueda, ejecucion de comandos) sobre hardware modesto.
- Evaluacion comparativa de cuantizaciones de 2 bits: util para medir la degradacion de calidad de IQ2_XS frente a IQ2_XXS y frente a las variantes MiniPlus y NanoPlus del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas del proceso de abliteracion:

| Metrica | Valor |
|---|---|
| Tasa de no-negativa (KeywordRate) | ~80% (20,0% de aciertos residuales frente a 75,0% de linea base) |
| Divergencia KL | 0,1515 |
| Pico de atencion (attn.o_proj / linear_attn.out_proj) | 2,07 (suelo 1,07) |
| Intervencion en mlp.down_proj | 0,01-0,06 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: ~9,87 GiB para la variante de 1 shard (IQ2) y ~20,60 GiB para la de 2 shards, sin contar el contexto KV cache.
- GPU recomendadas: RTX 3090/4090 (24 GB) para la variante de 2 shards con contexto amplio; RTX 4070/4080 o GPUs de 12-16 GB para la de 1 shard; A100/H100 no son necesarias para esta cuantizacion.
- Cabe en GPU de consumo: si, en GPUs con 12 GB o mas para la variante de 1 shard; la de 2 shards requiere 24 GB o reparto entre GPU y CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (motores llama.cpp, Strata/PolyStrata, Strata Rust y Project Maya), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated (este) | 55,5B (safetensors) / 35B-A3B comercial | no disponible | IQ2_XS/IQ2_XXS, ~9,87-20,60 GiB | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3 (base) | mismos | no disponible | IQ2, ~9,87-20,60 GiB | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3 | mismos | no disponible | ~11,40-22,13 GiB | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3 | mismos | no disponible | ~14,17-24,90 GiB | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (BF16 upstream) | mismos | no disponible | BF16, 103,46 GiB | Apache 2.0 | safetensors en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion IQ2_XS/IQ2_XXS es extremadamente agresiva (2 bits); cabe esperar degradacion de calidad, especialmente en razonamiento, matematicas y tareas multimodales finas, aunque no se cuantifica en la informacion disponible.
- La abliteracion reduce los rechazos (~80% de no-negativa) pero puede aumentar la probabilidad de respuestas daninas, sesgadas o inapropiadas; no es recomendable en produccion orientada al publico sin filtros adicionales.
- La divergencia KL de 0,1515 respecto al modelo base indica un cambio medible en la distribucion de salida, no una copia fiel.
- Riesgo de alucinacion inherente al modelo base y potencialmente amplificado por la cuantizacion de 2 bits.
- No se documentan los idiomas soportados; el comportamiento multilingue no esta verificado para esta cuantizacion.
- No se especifica la longitud de contexto soportada; el uso de contextos largos con KV cache puede exceder la VRAM estimada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de la cuantizacion ni sobre el cumplimiento de las politicas del modelo base.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- El modelo depende de llama.cpp y de la implementacion de IQ2 del proyecto; otros runtimes pueden no soportar estos formatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante base MicroPlus V3: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante MiniPlus V3 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante NanoPlus V3 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante BF16 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Cliente V-Agent (GitHub): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentacion de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Pagina de apoyo del autor: https://ko-fi.com/isvalorum
