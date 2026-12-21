# abdullahnaeem1234/indicconformer-urdu-asr

## Resumen

IndicConformer Urdu ASR es un modelo de reconocimiento automático del habla (ASR) especializado en urdu, desarrollado por el usuario abdullahnaeem1234 como un ajuste fino (fine-tuning) del modelo base ai4bharat/indicconformer_stt_ur_hybrid_ctc_rnnt_large de AI4Bharat. El modelo emplea una arquitectura Conformer con cabezales híbridos CTC y RNNT, y está orientado a tareas de transcripción de voz en urdu, un idioma de bajos recursos con cobertura limitada en los sistemas ASR comerciales.

El modelo se distribuye a través de la librería NeMo de NVIDIA, con un tamaño de repositorio de 0,5 GB, licencia MIT y acceso restringido (gated) que requiere aceptar condiciones en Hugging Face. Su relevancia radica en que ofrece una alternativa open source a Whisper para urdu, con resultados declarados de WER del 12,98 % en Common Voice Urdu y del 18,13 % en UrduSpeech, lo que lo hace útil para aplicaciones de transcripción, agentes de voz y sistemas de atención al cliente en urdu.

El ajuste fino se realizó sobre un dataset propio de números, fechas y nombres en urdu (abdullahnaeem1234/urdu-numbers-dates-names-asr), lo que sugiere una especialización en entidades numéricas y nominales, aunque el modelo mantiene capacidades generales de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (híbrido CTC + RNNT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | MIT |
| Formato de pesos | NeMo (.nemo), safetensors no confirmado |
| Libreria | NeMo |
| Tamano del repo | 0,5 GB |
| Modelo base | ai4bharat/indicconformer_stt_ur_hybrid_ctc_rnnt_large |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Conformer, un híbrido entre Transformer y convoluciones que combina mecanismos de auto-atención con capas convolucionales para capturar dependencias locales y globales en secuencias de audio. El modelo base de AI4Bharat emplea un esquema híbrido de decodificación con cabezales CTC (Connectionist Temporal Classification) y RNNT (Recurrent Neural Network Transducer), lo que permite elegir entre decodificación rápida (CTC) y decodificación más precisa con modelado de dependencias (RNNT).

El ajuste fino se realizó sobre el dataset abdullahnaeem1234/urdu-numbers-dates-names-asr, orientado a números, fechas y nombres en urdu. No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de aumento de datos o regularización. El modelo base fue entrenado por AI4Bharat como parte de la familia IndicConformer para idiomas de la India, y este fine-tuning adapta el modelo al urdu (pakistaní) con un enfoque en entidades numéricas y nominales.

## Capacidades

- Transcripción automática de voz en urdu (speech-to-text).
- Decodificación híbrida CTC y RNNT, lo que permite optimizar latencia o precisión según el caso de uso.
- Especialización en números, fechas y nombres en urdu gracias al dataset de ajuste fino.
- Reconocimiento de habla en un idioma de bajos recursos con cobertura limitada en sistemas comerciales.
- Integración con la librería NeMo de NVIDIA para pipelines de ASR en producción.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento (no aplica a un modelo ASR).

## Casos de uso

- Transcripción de llamadas de atención al cliente en urdu: el modelo puede convertir grabaciones de voz en texto para su posterior análisis, búsqueda o archivado, aprovechando su especialización en números, fechas y nombres, que son habituales en interacciones de servicio al cliente.
- Sistemas de agentes de voz en urdu: integrado en un pipeline de ASR + NLU, el modelo permite construir asistentes conversacionales que entiendan consultas habladas en urdu, con la ventaja de ser open source y desplegable en infraestructura propia.
- Generación de subtítulos para contenido audiovisual en urdu: el modelo puede transcribir vídeos, podcasts o emisiones para generar subtítulos automáticos, con un WER declarado del 12,98 % en Common Voice Urdu.
- Digitalización de formularios y registros hablados: gracias a su ajuste fino en números, fechas y nombres, es adecuado para transcribir dictados de datos personales o numéricos en contextos administrativos o sanitarios.
- Investigación en ASR para idiomas de bajos recursos: el modelo sirve como punto de partida para experimentos de fine-tuning, evaluación de técnicas de decodificación híbrida CTC/RNNT o comparación con Whisper en urdu.
- Integración en pipelines de CI/CD para evaluación de modelos ASR: al estar disponible en NeMo y con licencia MIT, puede incorporarse en flujos de evaluación automática de transcripciones en urdu.
- Transcripción de encuestas o entrevistas en urdu: el modelo permite procesar audio de campo y convertirlo en texto para análisis cualitativo o cuantitativo, con la ventaja de no depender de APIs comerciales.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Verificado |
|---|---|---|---|
| Common Voice Urdu (40 hablantes held-out) | WER (normalizado) | 12,98 % | No |
| Common Voice Urdu (40 hablantes held-out) | CER (normalizado) | 4,34 % | No |
| UrduSpeech (60 hablantes held-out) | WER (normalizado) | 18,13 % | No |
| UrduSpeech (60 hablantes held-out) | CER (normalizado) | 10,83 % | No |

Los resultados son declarados por el autor del modelo y no han sido verificados de forma independiente. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,5 GB, lo que sugiere que el modelo puede cargarse en GPUs con al menos 2-4 GB de VRAM en precisión completa, aunque no se confirma.
- GPU recomendadas: no disponible; al ser un modelo Conformer de tamaño moderado (0,5 GB), es probable que funcione en GPUs consumer como RTX 3060, RTX 4090 o superiores, así como en A100 o H100 para despliegues de alto rendimiento.
- Cabe en GPU consumer: probablemente sí, en GPUs con 4 GB o más de VRAM, aunque no se dispone de confirmación oficial.
- Opciones de despliegue: NeMo (librería nativa), y posiblemente exportación a ONNX o TensorRT; no se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI (no aplican a modelos ASR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER urdu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicConformer Urdu ASR (este modelo) | no disponible | no aplica (ASR) | 12,98 % (Common Voice) / 18,13 % (UrduSpeech) | MIT | Hugging Face (gated) |
| Whisper (OpenAI) | no disponible en la informacion | no aplica (ASR) | no disponible | MIT | Abierto |
| ai4bharat/indicconformer_stt_ur_hybrid_ctc_rnnt_large | no disponible | no aplica (ASR) | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de WER para Whisper en urdu ni para el modelo base de AI4Bharat en la información proporcionada, por lo que la comparativa se limita a la disponibilidad y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos específicos; al ser un modelo entrenado en urdu, puede tener un rendimiento inferior en variantes dialectales o acentos no representados en el dataset de ajuste fino.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones incorrectas o inventar palabras en audio ruidoso o con habla solapada; el WER del 18,13 % en UrduSpeech indica un margen de error significativo.
- Limitaciones de contexto o idioma: el modelo solo soporta urdu; no se ha evaluado en otros idiomas. La longitud de contexto de audio no está especificada.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el acceso al modelo está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: los benchmarks no están verificados de forma independiente; el modelo tiene solo 5 descargas y 1 like, lo que indica una validación comunitaria muy limitada. El tamaño del repo (0,5 GB) y la falta de datos sobre cuantización o latencia dificultan la planificación de despliegues en producción. Se recomienda evaluar el modelo en el dominio específico antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/abdullahnaeem1234/indicconformer-urdu-asr
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_ur_hybrid_ctc_rnnt_large
- Dataset de ajuste fino: https://huggingface.co/datasets/abdullahnaeem1234/urdu-numbers-dates-names-asr
- Librería NeMo: https://github.com/NVIDIA/NeMo
