# mradermacher/koasr-0.6b-GGUF

## Resumen

koasr-0.6b es un modelo de reconocimiento automatico del habla (ASR) especializado en coreano, desarrollado por minpeter y cuantizado a formato GGUF por mradermacher. El modelo parte de la arquitectura Qwen3-ASR y esta disenado especificamente para transcripcion de voz en coreano, incluyendo escenarios de code-switching coreano-ingles, un fenomeno muy comun en el habla real de hablantes coreanos que intercalan terminos en ingles.

Con aproximadamente 596 millones de parametros, es un modelo compacto orientado a dictado por voz y transcripcion en entornos de produccion donde los recursos de computo son limitados. Su licencia Apache 2.0 y su naturaleza "commercial-safe" lo hacen especialmente atractivo para integracion en productos comerciales sin restricciones de uso.

Esta ficha cubre la version cuantizada en GGUF publicada por mradermacher, que ofrece un abanico de cuantizaciones desde Q2_K (0,4 GB) hasta f16 (1,3 GB), permitiendo su despliegue en hardware muy modesto, incluyendo CPUs y GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para speech recognition) |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-ASR, un transformer disenado para reconocimiento automatico del habla que procesa audio y genera transcripciones de texto. Incluye componentes multimodales (archivos mmproj) que permiten el procesamiento de entrada de audio junto con el modelo de lenguaje subyacente. El modelo base fue desarrollado por minpeter y posteriormente cuantizado por mradermacher mediante el proceso estandar de conversion a GGUF.

El entrenamiento se realizo sobre el dataset minpeter/koasr-wildbench, orientado a escenarios de habla real ("wild") en coreano. El modelo esta optimizado para code-switching coreano-ingles, lo que sugiere que el dataset de entrenamiento incluye muestras donde los hablantes alternan entre ambos idiomas dentro de una misma frase. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en coreano con soporte de code-switching coreano-ingles.
- Transcripcion de dictado por voz (voice-dictation) en entornos de produccion.
- Procesamiento de audio multimodal mediante los archivos mmproj incluidos.
- Manejo de habla espontanea y no guionizada (entrenado sobre datos "wild").
- Soporte de conversacion multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Modelo "commercial-safe" segun los tags del autor, apto para uso comercial bajo Apache 2.0.
- No se ha documentado soporte de tool calling, agentes o razonamiento multi-paso; es un modelo especializado en ASR, no un LLM de proposito general.

## Casos de uso

- Transcripcion de reuniones en coreano: el modelo puede convertir audio de reuniones en texto, incluyendo terminos tecnicos en ingles que los hablantes intercalan habitualmente, gracias a su entrenamiento en code-switching.
- Dictado por voz en aplicaciones moviles: con cuantizaciones Q4_K_S o Q4_K_M (0,5 GB), el modelo cabe en dispositivos con recursos limitados y permite dictado en tiempo real para aplicaciones de notas o mensajeria.
- Subtitulado automatico de contenido audiovisual coreano: integrado en pipelines de postproduccion para generar subtitulos de videos, podcasts o streams donde aparecen mezclas de coreano e ingles.
- Atencion al cliente con transcripcion de llamadas: el modelo puede transcribir llamadas de soporte en coreano para su analisis posterior, registro o cumplimiento normativo, con la ventaja de su licencia Apache 2.0 para uso comercial.
- Asistentes de voz para el mercado coreano: integrado en sistemas de comandos por voz donde se requiere entender frases que mezclan coreano con terminos tecnicos en ingles (por ejemplo, "open the file" o "send email").
- Investigacion en ASR y code-switching: al ser un modelo compacto y de licencia permisiva, sirve como base para fine-tuning o experimentacion academica en reconocimiento de habla bilingue coreano-ingles.
- Despliegue en entornos edge: las cuantizaciones Q2_K y Q3_K permiten ejecutar el modelo en CPUs o dispositivos embebidos con menos de 1 GB de RAM para transcripcion offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K) y 1,3 GB (f16), segun la cuantizacion elegida. Los archivos mmproj anaden entre 0,3 y 0,5 GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Funciona en RTX 3060, RTX 4060, GTX 1650 y superiores. Para maxima calidad, una RTX 4090 o A100 no aportan ventaja significativa dado el reducido tamano del modelo.
- Cabe en cualquier GPU de consumo actual e incluso en GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Para la version safetensors, transformers con soporte de audio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano de 0,6 B, se espera una latencia muy baja en hardware moderno, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| koasr-0.6b | ~0,6 B | ko, en | Apache 2.0 | GGUF, safetensors | no disponible |
| Whisper large-v3 | ~1,55 B | multilingue (99 idiomas) | MIT | safetensors, GGUF | 30 s de audio |
| Whisper small | ~244 M | multilingue | MIT | safetensors, GGUF | 30 s de audio |
| Qwen2-Audio | ~7 B | multilingue | Apache 2.0 | safetensors | no disponible |

koasr-0.6b se posiciona como una alternativa especializada y compacta frente a Whisper, con la ventaja de estar optimizado especificamente para coreano y code-switching coreano-ingles, y con licencia Apache 2.0. Frente a Whisper small, ofrece un tamano similar pero con especializacion en coreano. Frente a modelos mas grandes como Qwen2-Audio, sacrifica cobertura multilingue y capacidades de razonamiento a cambio de eficiencia y enfoque en una tarea concreta.

## Limitaciones y advertencias

- Es un modelo especializado en ASR para coreano e ingles; no es un LLM de proposito general y no debe usarse para generacion de texto libre, razonamiento o codigo.
- La cobertura linguistica se limita a coreano e ingles; no se ha documentado soporte para otros idiomas.
- No se dispone de informacion sobre sesgos especificos del dataset de entrenamiento (minpeter/koasr-wildbench), aunque al tratarse de habla "wild" puede reflejar sesgos dialectales o de registro.
- Riesgo de errores en la transcripcion de audio con ruido de fondo, acentos muy marcados o terminologia especializada no vista en entrenamiento.
- No se han publicado metricas de WER (word error rate) ni benchmarks, lo que dificulta evaluar su calidad objetiva frente a alternativas.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero el autor la etiqueta como "commercial-safe", lo que sugiere que se ha verificado la procedencia de los datos; no obstante, no se aporta documentacion adicional sobre la procedencia del dataset.
- Las cuantizaciones muy agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de transcripcion; se recomienda Q4_K_M o superior para produccion.
- No se especifica la longitud maxima de audio que el modelo puede procesar en una sola pasada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/koasr-0.6b-GGUF
- Modelo base: https://huggingface.co/minpeter/koasr-0.6b
- Dataset de entrenamiento: https://huggingface.co/datasets/minpeter/koasr-wildbench
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#koasr-0.6b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
