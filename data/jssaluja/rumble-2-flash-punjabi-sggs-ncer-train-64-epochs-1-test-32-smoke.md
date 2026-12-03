# jssaluja/rumble-2-flash-punjabi-sggs-ncer-train-64-epochs-1-test-32-smoke

## Resumen

Rumble-2-Flash Punjabi SGGs NCER es un ajuste fino supervisado de modelo completo sobre el checkpoint base Reson8/Rumble-2-Flash, orientado a transcripcion automatica de habla (ASR) de textos Gurbani en punyabi, en escritura Gurmukhi. Lo publica el usuario jssaluja en Hugging Face bajo licencia Apache 2.0. El modelo resuelve la transcripcion de recitaciones (paath) y canto devocional (kirtan) del Sri Guru Granth Sahib, un dominio con vocabulario arcaico y pronunciacion especifica que los sistemas ASR genericos no cubren.

Arquitectura derivada de la familia Qwen3-ASR (tag `qwen3_asr`), con 508.631.552 parametros totales y pesos en safetensors. El repositorio ocupa 3,1 GB. El ajuste se ha realizado con un conjunto de entrenamiento muy reducido (64 filas, 1 epoca) y evaluado sobre 32 filas retenidas, por lo que se trata de un experimento de validacion (smoke test) mas que de un modelo listo para produccion.

Su relevancia actual es acotada: demuestra el pipeline de ajuste sobre la infraestructura compartida de decodificacion de audio, normalizacion de texto y evaluacion del modelo base, pero los resultados de evaluacion son muy pobres (WER del 100,26 %), lo que indica que el modelo no transcribe correctamente el conjunto de prueba. La etiqueta `sggs-ncer` hace referencia a la metrica NCER (normalized character error rate) usada para seleccionar checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR (tag `qwen3_asr`), modelo multimodal de audio a texto |
| Parametros totales | 508.631.552 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | punyabi (pa); el checkpoint base no declara punyabi como idioma soportado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Modelo base | Reson8/Rumble-2-Flash |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de modelo completo (full-model supervised fine-tune) sobre Reson8/Rumble-2-Flash, que a su vez pertenece a la familia Qwen3-ASR segun las etiquetas del repositorio. Se reutiliza el pipeline compartido del repositorio base para decodificacion de audio, normalizacion de texto y evaluacion sobre conjuntos retenidos. No se detalla en la informacion disponible la composicion interna de la arquitectura (capas, atencion, encoder de audio), mas alla de su naturaleza multimodal audio-texto.

El entrenamiento se realizo en ambito `verse_only` (sggs), con 64 filas de entrenamiento y 32 filas retenidas, durante 1 epoca en `torch.bfloat16`. El conjunto de entrenamiento es `AndrewAngee/training_baru_sahib_sehaj_paath_tanti_saaz_kirtan` y el de evaluacion `jssaluja/paath_anand_sahib`. La seleccion de checkpoint se hizo por el menor NCER global en el conjunto retenido. Se registran metricas por epoca en TensorBoard y Weights & Biases, con metricas separadas para paath y kirtan (`eval_paath_*`, `eval_kirtan_*`). Los checkpoints de epoca incluyen estado de modelo, optimizador, scheduler, RNG y Trainer bajo `last-checkpoint/`. No se documenta uso de RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Transcripcion automatica de habla (ASR) de audio a texto en punyabi/Gurmukhi.
- Orientado especificamente a recitacion Gurbani (paath) y canto devocional (kirtan).
- Generacion de transcripcion mediante `AutoModelForMultimodalLM` y `AutoProcessor` con `apply_transcription_request`.
- Decodificacion determinista soportada (`do_sample=False`) con `max_new_tokens` configurable.
- Salida en formato `transcription_only` mediante el procesador.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a punyabi en este ajuste; el base no declara punyabi.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Prototipado de transcripcion de recitaciones Gurbani: util para validar el pipeline de audio, normalizacion y decodificacion antes de escalar el conjunto de datos; el modelo sirve como base experimental, no como transcriptor fiable.
- Generacion de subtitulos para grabaciones de paath: se podria integrar en un flujo que procese audio de recitacion y emita texto Gurmukhi, aunque los resultados actuales exigen revision humana obligatoria.
- Investigacion sobre ASR de bajo recurso: sirve como punto de partida para estudiar el comportamiento de un ajuste con 64 filas y 1 epoca, y para comparar tecnicas de aumento de datos en dominios religiosos.
- Evaluacion de metricas NCER/CCER en texto Gurbani: el repositorio documenta el calculo de NCER (sin matras ni espacios) y CCER (sin espacios), util para construir pipelines de evaluacion especializados.
- Base para ajustes posteriores: al ser un fine-tune completo sobre Rumble-2-Flash, puede reutilizarse como inicializacion para entrenamientos con mas datos y epocas.
- Demostracion tecnica del ecosistema Reson8: permite reproducir el flujo de entrenamiento con TensorBoard/W&B y checkpoints reanudables en un entorno controlado.
- Integracion en herramientas de transcripcion para comunidades punyabi: solo como componente experimental sujeto a validacion, dado el WER del 100,26 %.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto retenido (32 filas), en porcentajes sobre texto Gurbani normalizado:

| Split | Filas | WER | CER | NCER | CCER |
|:------|-----:|----:|----:|-----:|-----:|
| Overall | 32 | 100,26 % | 89,39 % | 155,64 % | 102,57 % |
| Paath | 32 | 100,26 % | 89,39 % | 155,64 % | 102,57 % |

Resultados de entrenamiento:

| Epoca | Training loss | Eval NCER | Eval WER | Eval CER | Eval CCER | Paath NCER | Kirtan NCER |
|:-----:|:-------------:|:---------:|:--------:|:--------:|:---------:|:----------:|:-----------:|
| 1 | 6,6943 | 155,64 % | 100,26 % | 89,39 % | 102,57 % | 155,64 % | - |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Los valores de WER superiores al 100 % y NCER del 155,64 % indican que la transcripcion no se aproxima al texto de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: con 508,6 M de parametros, en bfloat16 el peso ocupa aproximadamente 1,0 GB; en float32 unos 2,0 GB. A esto hay que sumar el encoder de audio y los buffers de activacion, no cuantificados en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en bfloat16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes por capacidad.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 6 GB o mas de VRAM, aunque no se documenta un perfil de memoria oficial.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `AutoModelForMultimodalLM` y `AutoProcessor`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este ajuste.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia estructural, se puede comparar con el checkpoint base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jssaluja/rumble-2-flash-punjabi-sggs-ncer-train-64-epochs-1-test-32-smoke | 508,6 M | no disponible | Apache 2.0 | Hugging Face, 41 descargas | Ajuste punyabi con 64 filas y 1 epoca; WER 100,26 % |
| Reson8/Rumble-2-Flash (base) | no disponible | no disponible | no disponible | Hugging Face | Base sin punyabi declarado como idioma soportado |
| Alternativas ASR multilingues (p. ej. Whisper) | no disponible en esta ficha | no disponible | no disponible | no disponible | No se han comparado resultados en la informacion disponible |

No se conocen modelos comparables directos para ASR de Gurbani en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en el conjunto retenido: WER del 100,26 % y NCER del 155,64 %, lo que indica transcripciones practicamente inutilizables sin revision.
- Entrenamiento minimo: 64 filas y 1 epoca; no es representativo de un ajuste robusto y probablemente sufre sobreajuste o infraentrenamiento.
- El checkpoint base no declara punyabi como idioma soportado; la idoneidad del ajuste debe evaluarse con datos propios.
- Sesgos conocidos: no documentados; al entrenar sobre un corpus religioso concreto, puede estar sesgado hacia ese estilo de recitacion y fallar en otras variantes de punyabi.
- Riesgo de alucinacion: alto en ASR con WER superior al 100 %; puede generar texto plausible pero incorrecto.
- Limitaciones de contexto e idioma: solo punyabi (pa); no se documenta ventana de contexto ni comportamiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Reson8/Rumble-2-Flash debe verificarse por separado; los datos de entrenamiento pueden tener sus propias condiciones.
- Caveat de produccion: no desplegar en produccion sin un conjunto de validacion amplio y revision humana; el nombre del repositorio indica explicitamente que es un smoke test.
- No se documenta cuantizacion ni soporte de frameworks de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/rumble-2-flash-punjabi-sggs-ncer-train-64-epochs-1-test-32-smoke
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Dataset de entrenamiento: https://huggingface.co/datasets/AndrewAngee/training_baru_sahib_sehaj_paath_tanti_saaz_kirtan
- Dataset de evaluacion: https://huggingface.co/datasets/jssaluja/paath_anand_sahib
