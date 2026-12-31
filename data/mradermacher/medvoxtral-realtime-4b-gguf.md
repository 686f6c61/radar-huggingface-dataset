# mradermacher/MedVoxtral-Realtime-4B-GGUF

## Resumen

MedVoxtral-Realtime-4B-GGUF es la version cuantizada en formato GGUF de MedVoxtral-Realtime-4B, un modelo de reconocimiento automatico del habla (ASR) en streaming orientado al dominio medico y clinico. El modelo original lo desarrolla latentvoice y esta construido sobre la familia Voxtral de Mistral, con un adaptador LoRA identificado en la model card; esta conversion a GGUF la realiza mradermacher. El modelo esta pensado para transcripcion en tiempo real en entornos sanitarios.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR especializado en dominio clinico con cuantizaciones que van desde 1,6 GB (Q2_K) hasta 7,0 GB (f16), lo que facilita su despliegue en hardware modesto y en entornos con requisitos de privacidad, algo critico cuando se procesan datos de salud. El nombre del modelo indica 4B parametros y la model card etiqueta la base como Voxtral y el adaptador como LoRA.

No se dispone de informacion sobre arquitectura detallada, longitud de contexto ni datos de entrenamiento en la informacion proporcionada; los campos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como familia Voxtral con adaptador LoRA; no se detalla la arquitectura interna) |
| Parametros totales | no disponible (el nombre indica 4B; el recuento no esta verificado) |
| Parametros activos | no disponible (MoE no indicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; suplemento multimodal mmproj en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card identifica el modelo base como latentvoice/MedVoxtral-Realtime-4B y lo etiqueta con las categorias voxtral, lora, mistral-common, vllm y transformers. Esto indica que se trata de un modelo de la familia Voxtral de Mistral con un adaptador LoRA especializado en ambito medico/clinico, y que la inferencia puede hacerse con vLLM mediante mistral-common. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La especializacion a dominio sanitario viene dada por el nombre y las etiquetas medical, clinical y healthcare. El modelo incluye un suplemento multimodal (mmproj) en los ficheros GGUF, lo que sugiere componentes de entrada de audio/vision que acompanan al modelo de lenguaje, pero no se detalla su arquitectura interna ni las innovaciones tecnicas empleadas.

## Capacidades

- Reconocimiento automatico del habla en modo streaming y en tiempo real (etiquetas streaming y realtime).
- Carga y ejecucion mediante transformers y, segun las etiquetas, vLLM con mistral-common.
- Suplemento multimodal (mmproj) incluido en el repositorio GGUF, necesario para el procesamiento de la entrada de audio/vision.
- Especializacion en terminologia y contextos medicos, clinicos y sanitarios.
- No se indica soporte de tool calling, function calling, agentes ni modos de razonamiento en la informacion proporcionada.

## Casos de uso

- Transcripcion de consultas medicas en tiempo real: el modelo, por su etiqueta streaming y su dominio clinico, permite transcribir la conversacion medico-paciente a medida que ocurre, integrarlo en el software de la consulta y reducir el tiempo de documentacion.
- Dictado clinico para notas de historia: el personal sanitario dicta observaciones y el modelo genera texto en ingles con vocabulario medico, desplegado en local para no enviar datos de salud a terceros.
- Triaje y atencion telefónica: transcripcion de llamadas a lineas de triaje con reconocimiento de terminos clinicos, util para derivar casos y revisar protocolos.
- Documentacion en ensayos clinicos: transcripcion de entrevistas o visitas de seguimiento, con la cuantizacion Q4/Q5 reduciendo el coste de ejecucion frente a un modelo de 7B o mayor.
- Accesibilidad en entornos asistenciales: convertir el habla del personal o del paciente en texto en quioscos o terminales con GPU de consumo, gracias a los tamanos reducidos de las cuantizaciones Q3/Q4.
- Pipeline de investigacion abierta: uso del modelo para reproducir o comparar resultados ASR en dominio sanitario, con licencia Apache 2.0 y ficheros GGUF para ejecucion local en entornos sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: aproximadamente 1,6-2,0 GB para Q2_K y Q3_K; 2,2-2,6 GB para Q4_K_S a Q5_K_M; 2,9-3,8 GB para Q6_K y Q8_0; 7,0 GB para f16. A esto se suma el suplemento multimodal mmproj, de 1,2 GB (Q8_0) o 2,1 GB (f16), que debe cargarse anadida.
- Total en f16 con mmproj f16: entorno a 9,1 GB; con Q4_K_M y mmproj Q8_0: entorno a 3,5 GB.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060/4060/4070/4090 en cuantizaciones Q4-Q8; en cuantizaciones bajas (Q2-Q3) puede ejecutarse incluso en GPUs de 4 GB. Para f16 se recomienda al menos una GPU con 10-12 GB de VRAM.
- Cabe en consumer GPU en cuantizaciones Q2_K a Q8_0; f16 requiere GPU de gama alta o workstation.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM con mistral-common segun las etiquetas del repositorio; transformers para la version original en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedVoxtral-Realtime-4B-GGUF | no disponible (nombre indica 4B) | no disponible | apache-2.0 | GGUF (Hugging Face, mradermacher) | ASR en streaming, dominio medico, ingles |
| MedVoxtral-Realtime-4B | no disponible (nombre indica 4B) | no disponible | apache-2.0 | safetensors/transformers (latentvoice) | Version base sin cuantizar |
| Whispers (variantes Voxtral de Mistral) | no disponible | no disponible | no disponible | HF (Mistral) | Comparativa no detallada en la informacion disponible |

No se proporcionan datos de rendimiento ni especificaciones de los modelos comparables en la informacion disponible, por lo que la comparativa se limita a los datos verificables.

## Limitaciones y advertencias

- El modelo solo representa el idioma en (ingles); no se garantiza soporte multilingue.
- Es una cuantizacion del modelo original: las cuantizaciones bajas (Q2, Q3) presentan degradacion de calidad; la model card recomienda Q4_K_S, Q4_K_M o superiores.
- No se han publicado benchmarks, por lo que el rendimiento real en transcripcion medica no esta cuantificado y debe validarse antes de uso en produccion.
- El ambito sanitario implica datos sensibles (HIPAA/RGPD); aunque el despliegue local con GGUF favorece la privacidad, la precision de la transcripcion de terminos clinicos debe evaluarse clinicamente.
- La salida del modelo puede contener errores de transcripcion o interpretacion; no debe usarse como unico criterio en decisiones clinicas.
- La ficha del modelo base y la documentacion de arquitectura y datos de entrenamiento no estan disponibles, lo que limita la evaluacion de sesgos.
- Licencia Apache 2.0: uso comercial permitido, pero se recomienda revisar las obligaciones de atribucion del modelo base y del adaptador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MedVoxtral-Realtime-4B-GGUF
- Modelo base: https://huggingface.co/latentvoice/MedVoxtral-Realtime-4B
- Pagina de vista general de cuantizaciones: https://hf.tst.eu/model#MedVoxtral-Realtime-4B-GGUF
- Solicitud de cuantizaciones de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comentarios sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
