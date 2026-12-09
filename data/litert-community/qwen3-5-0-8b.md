# litert-community/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es un modelo de lenguaje de 0,8 mil millones de parametros desarrollado por Alibaba (familia Qwen) que emplea una arquitectura hibrida: bloques de atencion lineal GatedDeltaNet (gated delta rule) intercalados con un numero reducido de bloques de atencion completa con compuertas. Esta version concreta, publicada por la comunidad litert-community, es una conversion del checkpoint original al formato LiteRT-LM (`.litertlm`) de Google para inferencia en dispositivo (on-device), orientada a moviles y equipos de sobremesa con aceleracion GPU.

El modelo resuelve el problema de desplegar un LLM con calidad conversacional en hardware de borde sin depender de la nube. La clave esta en la atencion lineal: los bloques GatedDeltaNet mantienen un estado recurrente de tamano constante por capa en lugar de una cache KV que crece con el contexto, de modo que el consumo de memoria permanece practicamente plano respecto a la longitud de la secuencia. Solo las 6 capas de atencion completa conservan cache KV, con un presupuesto de 4096 tokens en este paquete.

Es relevante ahora porque, segun la model card, es la primera conversion de Qwen3.5 al formato LiteRT y el primer hibrido gated-delta-net servido por el runtime LiteRT-LM publicado; ademas, desde la actualizacion del 13 de agosto de 2026, el escaneo de la regla delta se ejecuta en GPU movil. El paquete incluye unicamente el decodificador de texto: la torre de vision y las cabezas MTP del checkpoint original se han eliminado, siguiendo el contrato de carga `Qwen3_5ForCausalLM` de solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 18 capas de atencion lineal GatedDeltaNet + 6 capas de atencion completa con compuertas |
| Parametros totales | 0,8 mil millones (modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens de presupuesto KV en las capas de atencion completa; las capas lineales usan estado recurrente de tamano constante |
| Tipos de cuantizacion | int8 dinamico (wi8/afp32), mixta 4/8 bits con Hadamard H=1024, int8 con composites GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); pesos externos en el fichero mixto 4/8 bits |

## Arquitectura y entrenamiento

La arquitectura combina bloques GatedDeltaNet, que implementan atencion lineal mediante la regla delta con compuertas, con un pequeno numero de capas de atencion completa tambien con compuertas. En este modelo de 0,8B la distribucion es de 18 capas lineales y 6 de atencion completa. Cada capa lineal transporta un estado convolucional y recurrente de tamano fijo por capa, lo que evita el crecimiento de la cache KV con la longitud del contexto; solo las 6 capas de atencion completa mantienen KV, limitada a 4096 tokens en este empaquetado. El checkpoint original es multimodal, pero este paquete descarta la torre de vision y las cabezas MTP, conservando solo el decodificador de texto.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta conversion es la reexpresion del kernel de chunk de la regla delta en una forma de rango maximo 4 y sin relleno (pad-free) que el delegado GPU ejecuta correctamente, lo que permite delegar el grafo completo a la GPU. La ejecucion en GPU requiere activaciones en fp32, que el bundle declara explicitamente. Tambien se corrigio una forma de operacion que el delegado GPU calculaba mal (reportado como LiteRT#9272) evitandola en el kernel.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla oficial `qwen3_5` de pensamiento y tool calling.
- Razonamiento con modo de pensamiento (etiquetas think) segun la plantilla oficial incluida.
- Tool calling / function calling mediante la plantilla oficial de Qwen3.5.
- Ejecucion en dispositivo con inferencia local en CPU y GPU a traves de LiteRT-LM.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: el checkpoint base es multimodal, pero este paquete es solo texto; existe un fichero separado `Qwen3.5-0.8B-VL_int8.litertlm` que incluye texto e imagen para CPU y GPU en LiteRT-LM 0.19.x.
- Memoria casi constante respecto al contexto gracias a las capas de atencion lineal.

## Casos de uso

- Asistente conversacional embebido en aplicaciones Android: integrado mediante `com.google.ai.edge.litert:litert`, el modelo gestiona dialogos multi-turno en el propio dispositivo sin enviar datos a la nube, con una latencia de primer token de 400 ms medida en Galaxy S26.
- Autocompletado y redaccion en editores de texto moviles: el modelo cabe en menos de 500 MB en su variante mixta 4/8 bits, lo que permite incluirlo como recurso de la aplicacion y generar sugerencias localmente con 35-45 tok/s de decodificacion.
- Agentes locales con tool calling: la plantilla oficial de Qwen3.5 incluye soporte de llamadas a funciones, lo que permite construir asistentes que invocan APIs del sistema (calendario, contactos, clima) desde el propio telefono.
- Procesamiento de documentos en el borde con privacidad estricta: resumen y extraccion de informacion de notas o correos en dispositivos corporativos donde no se permite el envio a servicios externos, aprovechando que la memoria no crece con el contexto.
- Prototipado rapido de aplicaciones de IA generativa en iOS y macOS: con LiteRT-LM 0.16.0 en iPhone 17 Pro se midieron 45,7 tok/s de decodificacion y 588 tok/s de prefill, suficiente para demos interactivas sin infraestructura.
- Inferencia en equipos de sobremesa con GPU integrada: en Mac Studio M4 Max se alcanzan 126,2 tok/s de decodificacion y 1891 tok/s de prefill con TTFT de 154 ms, adecuado para herramientas de linea de comandos y asistentes de escritorio.
- Filtrado y clasificacion de texto en el dispositivo: tareas de moderacion o etiquetado que requieren baja latencia y no justifican una llamada a la nube, ejecutables en CPU con el fichero int8 de 0.19.x.

## Benchmarks y rendimiento

Rendimiento medido en dispositivo (LiteRT-LM 0.16.0, backend GPU):

| Dispositivo | Decodificacion (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|
| Galaxy S26 (Android 16) | 35,1 | 551 | 400 ms |
| iPhone 17 Pro | 45,7 | 588 | 1,68 s |
| Mac Studio M4 Max | 126,2 | 1891 | 154 ms |

En iPhone 17 Pro la decodificacion en GPU ronda 2,8 veces la velocidad en CPU. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero recomendado `Qwen3.5-0.8B_mixed48_h1024.litertlm` ocupa 487 MB; el int8 con composites GPU ocupa 888 MB; el int8 para CPU es de tamano similar. El repo completo ocupa 15 GB por incluir todas las variantes.
- GPU recomendadas: GPU moviles integradas en Galaxy S26 e iPhone 17 Pro (verificadas), GPU de Apple Silicon (M4 Max verificado). No se especifican requisitos para GPU de escritorio dedicadas.
- Cabe en hardware de consumo: si, en telefonos de gama alta y equipos Apple Silicon; no se documenta soporte para RTX 4090 u otras GPU dedicadas.
- Despliegue: exclusivamente mediante el runtime LiteRT-LM (`litert-lm run`), version 0.15 o superior; el fichero mixto 4/8 bits requiere 0.20.0 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; la ejecucion en GPU requiere activaciones fp32, lo que incrementa el coste de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (LiteRT-LM) | 0,8B | 4096 tokens KV | `.litertlm` | Apache 2.0 | Hibrido GatedDeltaNet, on-device |
| Qwen3.5-0.8B (original) | 0,8B | no disponible | safetensors | Apache 2.0 | Multimodal completo, requiere runtime estandar |
| Qwen3.5-0.8B-VL (LiteRT-LM) | 0,8B | 4096 tokens KV | `.litertlm` | Apache 2.0 | Variante con vision para 0.19.x |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo texto: la torre de vision y las cabezas MTP se han eliminado; para imagen hay que usar el fichero VL separado.
- Contexto limitado a 4096 tokens en las capas de atencion completa; las capas lineales no amplian la ventana efectiva.
- Dependencia estricta de la version del runtime: el fichero mixto 4/8 bits falla con LiteRT-LM 0.19.2 y requiere 0.20.0 o superior; algunas builds con LiteRT #11565 rechazan el fichero GPU de 0.19.x.
- La ejecucion en GPU exige activaciones fp32, con el consiguiente aumento de memoria.
- Riesgo de alucinacion inherente a modelos de 0,8B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se garantiza calidad fuera de los idiomas del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el modelo base Qwen3.5-0.8B recae en sus terminos originales.
- El modelo esta pensado para inferencia en dispositivo; no se documenta su uso en servidores de alta concurrencia.

## Enlaces

- [Hugging Face: litert-community/Qwen3.5-0.8B](https://huggingface.co/litert-community/Qwen3.5-0.8B)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [Runtime LiteRT-LM](https://github.com/google-ai-edge/litert-lm)
- [Issue LiteRT#9272](https://github.com/google-ai-edge/LiteRT/issues/9272)
- [Benchmark edge-compat (Galaxy S26)](https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-0.8b-vl-int8/CARD.md)
- [Benchmark apple-silicon-llm-bench](https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md)
