# drakulavich/parakeet-tdt-0.6b-ultra-onnx

## Resumen

`parakeet-tdt-0.6b-ultra-onnx` es una exportación a ONNX del modelo de reconocimiento automático de voz (ASR) `moondream/parakeet-ultra`, a su vez un post-entrenamiento de `nvidia/parakeet-tdt-0.6b-v3`. El modelo emplea la arquitectura híbrida TDT (Token-and-Duration Transducer) de NVIDIA, con aproximadamente 600 millones de parámetros, y mantiene el mismo tokenizador y arquitectura que la versión v3 de Parakeet. Esta copia concreta, publicada por el usuario `drakulavich`, es un espejo de `Masterx/parakeet-tdt-0.6b-ultra-onnx` fijado a una revisión concreta para garantizar que las descargas del proyecto `kesha-voice-kit` sobrevivan a cambios en el repositorio original.

La relevancia de esta ficha radica en que ofrece una alternativa de ASR de código abierto con licencia permisiva (CC-BY-4.0), distribuida en formato ONNX con variantes en fp32, fp16 e int8 dinámico, lo que facilita su despliegue en entornos de inferencia ligeros como `onnx-asr`, `onnxruntime` o WinSTT, incluyendo aceleración DirectML en Windows. El repositorio ocupa 2,5 GB e incluye únicamente los ficheros que consume el proyecto `kesha-voice-kit`, sin la cabeza VAD del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), híbrida con convoluciones depthwise y LSTM |
| Parametros totales | ~0,6 B (600 millones, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16 (pesos fp16 con IO fp32), int8 dinamico (QUInt8 per-tensor) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx`, `decoder_joint-model.onnx` y variantes `.fp16.onnx` e `.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT de NVIDIA Parakeet, un transductor que predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso de decodificación y reduce la latencia frente a transductores clásicos. Los grafos ONNX proceden de la exportación `istupakov/parakeet-tdt-0.6b-v3-onnx`, en la que todos los inicializadores se han sustituido por los pesos de Parakeet Ultra: las BatchNorm se han re-plegado en las convoluciones depthwise y las puertas LSTM se han reordenado al orden ONNX. El mapeo se validó reproduciendo los inicializadores de la exportación v3 desde el checkpoint de NVIDIA v3 con un error relativo máximo de 1,3e-7.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el post-entrenamiento de Parakeet Ultra. La cabeza VAD presente en el checkpoint original no se incluye en esta exportación. Los ficheros `vocab.txt` y `config.json` son idénticos a los de la versión v3.

## Capacidades

- Reconocimiento automático de voz (ASR) en streaming y offline mediante la arquitectura TDT.
- Decodificación conjunta de tokens y duraciones, con menor número de pasos que un transductor convencional.
- Ejecución en `onnxruntime`, con soporte de DirectML en Windows y compatibilidad con `onnx-asr` y WinSTT sin cambios en la interfaz de entrada/salida respecto a la exportación v3.
- Tres niveles de precisión (fp32, fp16, int8 dinámico) para ajustar el equilibrio entre calidad y recursos.
- No incluye cabeza VAD, por lo que la detección de actividad de voz debe gestionarse externamente.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües ni modos de razonamiento, al tratarse de un modelo específicamente de ASR.

## Casos de uso

- Transcripción de audio en aplicaciones de escritorio en Windows: el modelo puede cargarse con `onnx-asr` o WinSTT y ejecutarse sobre DirectML, aprovechando la variante fp16 o int8 para reducir el consumo de memoria en equipos sin GPU dedicada.
- Subtitulado y generación de actas de reuniones: la arquitectura TDT permite transcribir audio de forma eficiente en streaming, integrándose en pipelines que segmentan el audio con un VAD externo y alimentan el modelo por fragmentos.
- Integración en asistentes de voz locales: el proyecto `kesha-voice-kit` lo utiliza como motor ASR fijado a una revisión concreta, lo que garantiza reproducibilidad en despliegues de voz de código abierto.
- Procesamiento por lotes de grabaciones en servidores CPU: la variante int8 dinámica reduce el tamaño de los pesos y permite ejecutar la inferencia en CPU con `onnxruntime` sin necesidad de GPU.
- Investigación y evaluación de ASR: al ser una exportación ONNX con pesos verificados frente al checkpoint original, sirve como referencia reproducible para comparar cuantizaciones (fp32 vs fp16 vs int8) sobre el mismo modelo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia CC-BY-4.0 permite uso comercial con atribución, lo que facilita su incorporación en productos propietarios que necesiten un motor ASR local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 2,5 GB, pero cada variante (fp32, fp16, int8) tiene un tamaño menor que debe consultarse en los ficheros individuales.
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecutarse en `onnxruntime` con DirectML, por lo que cualquier GPU compatible con DirectML o CUDA puede utilizarse.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna gracias a las variantes fp16 e int8, aunque no se especifican modelos concretos.
- Opciones de despliegue: `onnxruntime`, `onnx-asr`, WinSTT y cualquier runtime compatible con ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drakulavich/parakeet-tdt-0.6b-ultra-onnx | ~0,6 B | no disponible | no disponible | CC-BY-4.0 | ONNX (fp32/fp16/int8) |
| Masterx/parakeet-tdt-0.6b-ultra-onnx | ~0,6 B | no disponible | no disponible | CC-BY-4.0 | ONNX (origen del espejo) |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | no disponible | no disponible | no disponible | checkpoint original NVIDIA |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~0,6 B | no disponible | no disponible | no disponible | ONNX (base de los grafos) |

## Limitaciones y advertencias

- Es un espejo de terceros: el autor no es el desarrollador original del modelo, y la ficha solo garantiza la correspondencia byte a byte con la revisión `99b09f030a5a6efeaa13cf2cf54592100ce2c3f1` de `Masterx/parakeet-tdt-0.6b-ultra-onnx`.
- No incluye la cabeza VAD del checkpoint original, por lo que la detección de actividad de voz debe resolverse con un componente externo.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación en la transcripción.
- La licencia CC-BY-4.0 exige atribución a los autores originales (moondream/parakeet-ultra y nvidia/parakeet-tdt-0.6b-v3) en usos derivados.
- Al ser una exportación ONNX, la calidad final depende de la cuantización elegida; la variante int8 dinámica puede degradar la precisión respecto a fp32.
- No se han publicado benchmarks ni métricas de latencia o throughput en la información disponible, lo que dificulta evaluar su rendimiento en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/drakulavich/parakeet-tdt-0.6b-ultra-onnx
- Repositorio espejo original: https://huggingface.co/Masterx/parakeet-tdt-0.6b-ultra-onnx/tree/99b09f030a5a6efeaa13cf2cf54592100ce2c3f1
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Checkpoint NVIDIA v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportación ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Runtime onnx-asr: https://github.com/istupakov/onnx-asr
- Proyecto kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Issue de referencia: https://github.com/drakulavich/kesha-voice-kit/issues/1740
