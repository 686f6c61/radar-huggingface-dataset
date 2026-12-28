# cstr/gemma4-e2b-it-GGUF

## Resumen

`cstr/gemma4-e2b-it-GGUF` es una conversion a formato GGUF del modelo `google/gemma-4-E2B-it`, publicada por el usuario cstr y orientada especificamente a reconocimiento automatico del habla (ASR) mediante el runtime CrispASR. A diferencia de las conversiones GGUF convencionales de Gemma 4 (unsloth, ggml-org), esta incluye la ruta de audio completa: el encoder conformer de 12 capas, el adaptador multimodal audio-LLM y los escalares QAT de las capas ClippableLinear, que suelen omitirse en las conversiones genericas de texto/vision.

El modelo combina un encoder de audio USM Conformer (12 capas, 1024 dimensiones, atencion local por chunks con sesgo de posicion relativa) con un decoder Gemma 4 de 35 capas y 1536 dimensiones que emplea GQA (8 cabezas de query por 1 de key/value), embeddings por capa, atencion hibrida deslizante/completa y activaciones GeGLU. El total ronda los 5.1B parametros con embeddings (4.954.660.403 segun metadatos del Hub), de los cuales 2.3B son efectivos segun la model card.

Su relevancia practica radica en que permite ejecutar transcripcion y traduccion de voz en 140+ idiomas con un modelo compacto cuantizable hasta ~2.1 GB, sin necesidad de GPU de datacenter, y con una licencia Apache 2.0 permisiva. El repositorio ocupa 64.0 GB y se actualizo por ultima vez el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: encoder de audio USM Conformer (12 capas, 1024 d) + decoder LLM Gemma 4 (35 capas, 1536 d) |
| Parametros totales | 4.954.660.403 (metadatos Hub); 5.1B con embeddings segun la model card |
| Parametros activos | 2.3B efectivos (segun model card; no se detalla si es MoE o simplemente embeddings no computados) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (~9.5 GB), Q8_0 (~5.0 GB), Q4_K (~2.8 GB), Q2_K/Q4_K mixto (~2.1 GB) |
| Idiomas soportados | 140+ (ASR y traduccion de voz); tags del Hub: en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / GGML (libreria ggml) |

## Arquitectura y entrenamiento

El modelo es multimodal de audio a texto. El encoder es un USM Conformer de 12 capas y 1024 dimensiones con atencion local por chunks y sesgo de posicion relativa, bloques LightConv1d y capas ClippableLinear con escalares de clipping QAT. La entrada pasa por un `Gemma4AudioFeatureExtractor` que extrae 128 bins mel a 16 kHz con `frame_length=320`, `hop=160`, `fft_length=512`, padding semicausal y `log(mel + 0.001)` sin normalizacion posterior. Un adaptador `Gemma4MultimodalEmbedder` proyecta las representaciones de audio al espacio del LLM tras un RMSNorm previo a la proyeccion.

El decoder es Gemma 4 con 35 capas, 1536 dimensiones, GQA 8Q/1KV, embeddings por capa, atencion hibrida (deslizante y completa segun `layer_full_mask`), `partial_rotary_factor` y `global_head_dim` configurables, MLP GeGLU con `use_double_wide_mlp` y atencion con `attention_k_eq_v`. La model card no detalla el proceso de entrenamiento (datos, tokens, RLHF/DPO), y remite al modelo original `google/gemma-4-E2B-it` para esa informacion, que no se ha incluido en la fuente disponible. Esta conversion no implica entrenamiento ni ajuste: solo cambia la representacion numerica de los pesos. Las pruebas diferenciales reportadas comparan cada etapa contra la referencia PyTorch de Hugging Face: `mel_spectrogram` con similitud coseno 1.0000 (exacta a nivel de bit), `audio_subsample_output` 0.9994 y capas del encoder entre 0.97 y 0.99.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 140+ idiomas.
- Traduccion de voz a texto (speech translation) segun la model card.
- Procesamiento de audio a 16 kHz con extraccion mel estandar (128 bins).
- Decodificacion con el LLM Gemma 4 de 35 capas, con atencion hibrida deslizante/completa.
- Soporte de cuantizacion a Q8_0, Q4_K y Q2_K/Q4_K mixto para despliegue en hardware modesto.
- Integracion con CrispASR mediante backend `gemma4-e2b`.
- Vision: los tensores del vision tower estan explicitamente excluidos de esta conversion.
- Tool calling, function calling y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio mono a 16 kHz en texto en 140+ idiomas; las variantes Q4_K (~2.8 GB) caben en GPUs de consumo y permiten procesar audios largos sin depender de la nube.
- Subtitulado y doblaje multilingue: la capacidad de traduccion de voz a texto permite generar subtitulos en otro idioma directamente desde el audio, usando el modelo compacto en servidores modestos.
- Asistentes de voz locales: al ejecutarse como GGUF con CrispASR, puede integrarse en aplicaciones de escritorio o movil con privacidad de datos, sin enviar audio a servicios externos.
- Pipelines de atencion al cliente: transcripcion de llamadas grabadas para analisis de calidad y busqueda sobre el contenido, aprovechando la licencia Apache 2.0 para uso comercial.
- Accesibilidad: generacion de transcripciones para contenido audiovisual y herramientas de apoyo a personas con discapacidad auditiva, con despliegue en hardware sin GPU dedicada usando Q2_K/Q4_K (~2.1 GB).
- Investigacion en ASR: punto de partida para evaluar el encoder Conformer de Gemma 4 con pesos cuantizados y comparar similitud coseno por etapa frente a la referencia PyTorch mediante las herramientas diferenciales de CrispASR.
- Traduccion de contenido en directo: sobre audio de baja latencia en entornos controlados, con un modelo de pocos GB y sin necesidad de conectividad a servicios externos.

## Benchmarks y rendimiento

La model card solo reporta tasas de error por caracteres en grabaciones de FLEURS para las variantes cuantizadas con QAT correctamente conservados; no hay benchmarks estandar (WER, MMLU, etc.) publicados en la informacion disponible.

| Prueba | Variante | En | Aleman |
|---|---|---|---|
| Caracteres erroneos (FLEURS) | Q4_K (QAT correcto) | 3.7 % | 1.6 % |
| Caracteres erroneos (FLEURS) | Q2_K con todos los tensores en Q2_K (version descartada) | 4.7 % | 2.3 % |

No se han publicado resultados de benchmarks additionales (WER completo, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del archivo de pesos): F16 ~9.5 GB, Q8_0 ~5.0 GB, Q4_K ~2.8 GB, Q2_K/Q4_K ~2.1 GB.
- GPU recomendadas: la conversion se realizo en nodos Kaggle T4 (16 GB de RAM) segun la model card; no se especifican GPU objetivo de inferencia. Para F16 se necesita al menos una GPU con 10 GB o mas (T4, RTX 3080 12 GB, RTX 4070 Ti). Para Q4_K y Q2_K/Q4_K cabe en hardware mas modesto.
- Wrapper de CUDA/ROCm: no especificado en la informacion disponible.
- Opciones de despliegue: CrispASR (runtime GGML especifico con backend `gemma4-e2b`). Soporte en llama.cpp, vLLM, Ollama o TGI no esta indicado en la informacion disponible.
- Latencia y throughput: no disponibles; la model card no incluye mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| cstr/gemma4-e2b-it-GGUF (este) | 4.95B metadatos; 2.3B efectivos | No disponible | ASR + speech translation multimodal | Apache 2.0 | Conversion GGUF con ruta de audio completa; excluye vision tower |
| google/gemma-4-E2B-it | 2.3B efectivos / 5.1B con embeddings | No disponible | Modelo base multimodal completo (texto, vision, audio) | Apache 2.0 | Modelo original upstream en PyTorch (HF), requiere stack HF |
| Conversiones GGUF genericas de Gemma 4 (unsloth, ggml-org) | Similar al base | No disponible | Texto / vision | Apache 2.0 | Omiten el encoder de audio y adaptador multimodal; no sirven para ASR |
| Otros modelos ASR compactos GGUF (p. ej. Whisper GGUF) | No comparado en la informacion disponible | No disponible | ASR | Variable | No se dispone de datos comparativos directos en la fuente |

No hay comparativa cuantitativa de rendimiento entre este modelo y alternativas en la informacion disponible.

## Limitaciones y advertencias

- La variante Q2_K publicada originalmente tenia todos los tensores en Q2_K y no reconocia nada; fue reemplazada por una mezcla Q2_K/Q4_K. Verificar el archivo descargado.
- Si se omiten los escalares QAT de clipping (`input_min/max`, `output_min/max`) de las ClippableLinear, el encoder se colapsa mas alla de la capa 5. Solo bypasses GGUF que preserven estos tensores son utilizables.
- La vision tower esta excluida: no se puede usar el modelo para tareas de imagen o multimodal imagen-texto en esta conversion.
- No se especifica la longitud de contexto; no se puede asumir ventanas largas de audio sin validacion.
- La model card no documenta datos de entrenamiento, sesgos ni riesgos de alucinacion; son responsabilidad del modelo upstream `google/gemma-4-E2B-it`.
- La conversion solo cambia el formato numerico; no aporta mejoras de capacidades. Cualquier limitacion del upstream se hereda.
- Bajo el Reglamento (UE) 2024/1689, el proveedor del modelo sigue siendo el autor upstream (Google); esta conversion no convierte al autor del repo en proveedor de un nuevo modelo de IA de proposito general ni otorga derechos adicionales a los de la licencia Apache 2.0.
- El ecosistema de ejecucion esta limitado a CrispASR en la documentacion disponible; otros runtimes GGML no estan soportados oficialmente para la ruta de audio.
- No hay benchmarks estandar de WER ni comparativas publicadas frente a Whisper u otros ASR, lo que dificulta evaluar calidad relativa.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/gemma4-e2b-it-GGUF
- Modelo base upstream: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio CrispASR: https://github.com/CrispStrobe/CrispASR
