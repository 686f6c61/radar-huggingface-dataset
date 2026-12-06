# danyalmalik/Qwen3-ASR-0.6B-ONNX-WebGPU

## Resumen

Qwen3-ASR-0.6B-ONNX-WebGPU es una conversión a ONNX del modelo de reconocimiento automático del habla Qwen3-ASR 0.6B de Alibaba Qwen, publicada por el desarrollador independiente danyalmalik. El objetivo no es reentrenar ni mejorar el modelo original, sino empaquetarlo en grafos ONNX Runtime ejecutables en el navegador mediante el backend WebGPU de ONNX Runtime Web, de modo que la inferencia de voz a texto ocurra íntegramente en el cliente sin servidor. Es la pieza central del proyecto Quick Inference del mismo autor.

El modelo recibe audio a 16 kHz y produce texto, con soporte para 30 idiomas configurables y detección automática de otros. La conversión cuantiza el codificador de audio a 8 bits, los embeddings de tokens a 4 bits y el modelo de lenguaje a 4 bits con activaciones y caché KV en float16. El resultado es un repositorio de 0,7 GB, apto para descarga desde un navegador de escritorio con GPU integrada o dedicada.

Su relevancia radica en demostrar que un ASR de 0,6B parámetros puede desplegarse sin infraestructura de servidor, con una penalización de precisión medida y acotada (4,2 % WER frente a 3,8 % del original en 73 clips de LibriSpeech). Es una referencia útil para quien necesite transcripción privada en el navegador o quiera estudiar el pipeline de exportación de modelos multimodales a ONNX Runtime GenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador de audio convolucional + proyector + LLM Qwen3 (decoder-only) |
| Parametros totales | 0,6B (heredados del modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Codificador de audio int8, embeddings de tokens int4 (GatherBlockQuantized), LLM int4 (k-quant, block size 32), activaciones y KV cache float16 |
| Idiomas soportados | 30 idiomas configurables mediante prompt; deteccion automatica de otros |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (audio.onnx, embed.onnx, lm/model.onnx + lm/model.onnx.data, lm/genai_config.json) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B combina un codificador de audio con un modelo de lenguaje Qwen3. En esta conversión, el codificador procesa chunks de 1 segundo a través de tres convoluciones y aplica atención dentro de ventanas de 8 segundos, tal como lo ejecuta la librería transformers; su salida pasa por un proyector que genera los embeddings de audio (13 por segundo completo). La entrada es un log-mel de 128 bandas al estilo Whisper con forma `[1, 128, F]`, donde F es múltiplo de 100.

La parte lingüística se construyó con el model builder de ONNX Runtime GenAI a partir de los embeddings (`exclude_embeds`, `-p int4 -e webgpu`, block size 32). Los nodos de atención incorporan las normalizaciones q/k por cabeza propias de Qwen3, que ONNX Runtime ejecuta en WebGPU y CUDA pero no en su backend CPU. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; esos datos pertenecen a la model card del modelo base, no incluida en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio a 16 kHz, con salida de texto plano.
- Selección explícita de idioma mediante el prompt (`language English<asr_text>`), con 30 idiomas configurables.
- Detección automática de idioma cuando no se fuerza uno: el modelo escribe la línea de idioma por sí mismo.
- Ejecución en navegador con ONNX Runtime Web y backend WebGPU, sin backend remoto.
- Decodificación greedy hasta `<|im_end|>` o `<|endoftext|>`, con extracción del texto posterior a `<asr_text>`.
- Procesamiento por ventanas: atención local de 8 segundos sobre chunks de 1 segundo, adecuado para audio de duración variable.
- No se documentan tool calling, capacidades de agente, visión ni modo de razonamiento extendido.

## Casos de uso

- Transcripción privada en el navegador: el usuario dicta audio que nunca sale de su equipo, ya que los grafos ONNX se ejecutan en WebGPU local; adecuado para notas de voz o diarios personales.
- Subtitulado de vídeo en herramientas web: integración en un editor que transcribe pistas de audio a 16 kHz y genera subtítulos en uno de los 30 idiomas configurables sin coste de servidor.
- Accesibilidad en aplicaciones web: dictado por voz en formularios o chats, con detección automática de idioma para usuarios multilingües.
- Prototipado de pipelines ASR: el pipeline de exportación (`tools/export/export_qwen3_asr.py` en qi-runtime) sirve como referencia para convertir otros modelos multimodales a ONNX Runtime GenAI.
- Transcripción de reuniones en aplicaciones de escritorio Electron o PWA: el tamaño de 0,7 GB permite empaquetar el modelo en la aplicación y ejecutarlo en la GPU del usuario.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de int4/int8 frente a float32 en WER sobre corpus propios, usando la referencia de 3,8 % frente a 4,2 % publicada.

## Benchmarks y rendimiento

| Benchmark | Modelo original (transformers, float32) | Esta conversion (ONNX WebGPU, grafos tal cual) |
|---|---|---|
| WER en 73 clips de validacion de LibriSpeech (greedy, normalizador de texto ingles de Whisper) | 3,8 % | 4,2 % |

No se han publicado otros resultados de benchmarks en la informacion disponible (MMLU, GSM8K u otros no aplican a un modelo ASR y no se aportan datos adicionales).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,7 GB en disco, con LLM int4 y activaciones float16, por lo que la huella en memoria de la GPU debería situarse en el orden de 1-2 GB, aunque el dato no está confirmado.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (Chrome con WebGPU habilitado); el autor valida en Chrome con ONNX Runtime Web sobre WebGPU.
- Compatibilidad con GPU de consumo: sí, previsiblemente en GPUs integradas modernas y dedicadas de gama media; no se especifican modelos concretos.
- El backend CPU de ONNX Runtime no soporta los nodos de atención con normalización q/k por cabeza, por lo que la ejecución sin WebGPU o CUDA no es viable.
- Opciones de despliegue: ONNX Runtime Web (WebGPU) en navegador; ONNX Runtime GenAI para escritorio; el backend CUDA también soporta los nodos de atención.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-ONNX-WebGPU (esta ficha) | 0,6B | no disponible | 30 configurables + deteccion | Apache 2.0 | ONNX, WebGPU en navegador |
| Qwen/Qwen3-ASR-0.6B-hf (original) | 0,6B | no disponible | 30 configurables + deteccion | Apache 2.0 | safetensors, transformers |
| Whisper large-v3 (referencia de la industria) | 1,55B | ventana de 30 s | ~99 idiomas | MIT | safetensors, GGUF, multiples runtimes |
| Whisper small | 244M | ventana de 30 s | ~99 idiomas | MIT | safetensors, GGUF, multiples runtimes |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de resultados de benchmarks cruzados en la información proporcionada, por lo que no se pueden comparar WER entre ambos.

## Limitaciones y advertencias

- Los grafos son archivos modificados: sus salidas son cercanas pero no idénticas a las del modelo original, con una degradación medida de 3,8 % a 4,2 % WER en el conjunto de validación citado.
- La ejecución requiere WebGPU; el backend CPU de ONNX Runtime no soporta los nodos de atención con normalización q/k por cabeza, lo que limita el despliegue a navegadores con WebGPU o a GPUs CUDA.
- Solo se ha validado en Chrome; el comportamiento en otros navegadores con WebGPU no está documentado.
- El repositorio no registra descargas ni likes y fue creado y actualizado el mismo día, lo que sugiere una publicación reciente sin validación comunitaria amplia.
- No se documentan sesgos, tasas de alucinación ni comportamiento en audio ruidoso o con acentos no ingleses; la única métrica publicada es WER en inglés sobre LibriSpeech.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversión de un modelo de terceros conviene revisar también las condiciones del modelo base Qwen3-ASR-0.6B.
- El prompt de decodificación es sensible: omitir la línea de idioma hace que el modelo la genere por sí mismo, lo que puede alterar el formato de salida esperado por la aplicación.
- No se especifican requisitos de memoria máximos ni límites de duración de audio más allá del procesamiento por ventanas de 8 segundos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danyalmalik/Qwen3-ASR-0.6B-ONNX-WebGPU
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Runtime de exportación (qi-runtime): https://github.com/mdanyalmalik/qi-runtime
- Proyecto Quick Inference: https://github.com/mdanyalmalik/quick-inf
