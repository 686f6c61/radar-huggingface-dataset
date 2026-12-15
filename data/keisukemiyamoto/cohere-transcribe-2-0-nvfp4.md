# KeisukeMiyamoto/cohere-transcribe-2.0-NVFP4

## Resumen

cohere-transcribe-2.0-NVFP4 es una conversión cuantizada a NVFP4 del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, publicada por el usuario KeisukeMiyamoto para la librería cohere-transcribe-trt. El checkpoint original pertenece a Cohere Labs y se distribuye bajo licencia Apache 2.0; esta versión modifica los pesos cuantizando 436 proyecciones lineales de TensorRT en el encoder y el decoder, incluidas proyecciones agrupadas.

La cuantización emplea valores FP4 E2M1 empaquetados con escalas FP8 E4M3 por bloques de 16 y una escala tensorial FP16. Las activaciones se cuantizan dinámicamente a NVFP4 con escalas calibradas sobre 192 clips de desarrollo de FLEURS en árabe, inglés, español, japonés, coreano y mandarín. Está pensada para GPUs NVIDIA Blackwell con TensorRT 11.5, y la librería compila los motores TensorRT específicos de cada GPU en el primer uso.

El modelo cuenta con aproximadamente 1.235 millones de parámetros de pesos completos y un repositorio de 1,3 GB. Es relevante porque permite ejecutar un modelo ASR de Cohere Labs en GPUs Blackwell con precisión FP4, reduciendo el consumo de memoria y aprovechando los aceleradores de tensor de cuarta generación, a cambio de depender de un stack muy específico (TensorRT y Blackwell).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer con proyecciones lineales TensorRT (arquitectura base no detallada en la información disponible) |
| Parametros totales | 1.234.960.250 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4: FP4 E2M1 empaquetado con escalas FP8 E4M3 por bloques de 16 y escala tensorial FP16; activaciones cuantizadas dinámicamente a NVFP4 |
| Idiomas soportados | Calibración en árabe, inglés, español, japonés, coreano y mandarín; lista oficial de idiomas soportados no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato cohere-transcribe-trt-nvfp4-v1), librería tensorrt |

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0, un sistema de reconocimiento automático del habla con pipeline automatic-speech-recognition. Esta release no reentrena el modelo: parte del checkpoint original (commit e317dfd3fbb332e2478a9d8f6672a5a73731ce6b) y cuantiza 436 proyecciones lineales de TensorRT repartidas entre encoder y decoder, incluyendo proyecciones agrupadas.

Los pesos cuantizados usan valores FP4 E2M1 empaquetados, escalas FP8 E4M3 por bloques de 16 y una escala tensorial FP16. Las activaciones se cuantizan dinámicamente a NVFP4 mediante escalas tensoriales calibradas sobre 192 clips de desarrollo de FLEURS en seis idiomas (árabe, inglés, español, japonés, coreano y mandarín). Las convoluciones, normalizaciones, embeddings usados para búsqueda de tokens y las cabezas de alineamiento conservan los tensores del checkpoint original.

El checkpoint es portable entre GPUs Blackwell compatibles: la librería cohere-transcribe-trt construye localmente los motores TensorRT específicos de cada GPU en el primer uso. Requiere TensorRT 11.5 y una GPU NVIDIA Blackwell. Los grupos de proyección almacenan tensores `packed`, `scales`, `weight_scale`, `activation_scale` y `widths` bajo el prefijo `nvfp4.<nombre de la primera proyección>.*`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline automatic-speech-recognition.
- Detección automática de idioma en la transcripción: la API de ejemplo acepta `language="auto"`.
- Soporte multilingüe parcial: calibración en árabe, inglés, español, japonés, coreano y mandarín; la lista completa de idiomas del modelo base no está disponible.
- Integración con la librería cohere-transcribe-trt mediante el cliente `CohereTranscribe2Client` y la API `audio.transcriptions.create`.
- Ejecución acelerada en GPUs NVIDIA Blackwell con motores TensorRT compilados localmente.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio a texto con detección automática de idioma, adecuado para entornos donde los participantes alternan entre inglés, español, árabe, japonés, coreano o mandarín, los idiomas usados en la calibración.
- Subtitulado y postproducción de vídeo: integración en pipelines de transcripción por lotes que generan subtítulos a partir de pistas de audio, aprovechando la inferencia en FP4 sobre GPUs Blackwell para reducir el coste por hora de audio.
- Servicios de atención al cliente con transcripción de llamadas: conversión de grabaciones a texto para análisis de calidad y búsqueda, desplegado en servidores con GPU Blackwell y TensorRT 11.5.
- Indexación y búsqueda de archivos de audio: transcripción masiva de archivos para construir índices de texto consultables, con el modelo ejecutándose en modo servidor mediante la librería cohere-transcribe-trt.
- Accesibilidad: generación de transcripciones para contenido audiovisual en los seis idiomas calibrados, orientada a usuarios con discapacidad auditiva.
- Investigación en ASR de baja precisión: evaluación del impacto de NVFP4 en la calidad de transcripción frente al checkpoint original, usando los clips de FLEURS como referencia de calibración.
- Prototipado en estaciones de trabajo Blackwell: pruebas locales de transcripción con el cliente Python de la librería, sin necesidad de infraestructura en la nube, gracias al tamaño de 1,3 GB del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER ni comparativas de calidad frente al checkpoint original en FP16/BF16.

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell (la model card indica explícitamente "Use TensorRT 11.5 and an NVIDIA Blackwell GPU").
- Software: TensorRT 11.5 y la librería cohere-transcribe-trt; los motores TensorRT se compilan localmente en el primer uso para la GPU concreta.
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,3 GB en safetensors cuantizados a FP4, por lo que el peso en memoria es del orden de 1-2 GB más las activaciones y el motor TensorRT.
- GPUs consumer: no disponible; la información solo cita GPUs Blackwell compatibles sin enumerar modelos concretos.
- Opciones de despliegue: exclusivamente la librería cohere-transcribe-trt sobre TensorRT; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-NVFP4 | 1.234.960.250 | no disponible | NVFP4 (FP4 E2M1 + escalas FP8/FP16) | apache-2.0 | Hugging Face, requiere TensorRT 11.5 y GPU Blackwell |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | pesos originales | apache-2.0 | Hugging Face |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa documentada es con el checkpoint original de Cohere Labs, del que esta release es una conversión cuantizada; no se dispone de datos de rendimiento para comparar calidad ni velocidad.

## Limitaciones y advertencias

- Dependencia estricta de hardware y software: solo funciona en GPUs NVIDIA Blackwell con TensorRT 11.5; no es ejecutable en GPUs Ampere, Ada ni en CPU.
- La cuantización NVFP4 puede degradar la precisión de transcripción frente al checkpoint original; no se han publicado métricas de WER que lo cuantifiquen.
- Las escalas de activación se calibraron solo con 192 clips de FLEURS en seis idiomas; el comportamiento en otros idiomas o dominios acústicos distintos no está documentado.
- La lista oficial de idiomas soportados por el modelo base no está disponible en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.
- Licencia Apache 2.0 heredada del modelo base; se permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Cohere Labs.
- Riesgo de alucinación en transcripciones con audio ruidoso o con idiomas fuera de la calibración; no hay datos publicados al respecto.
- El formato de pesos es específico de la librería cohere-transcribe-trt (`cohere-transcribe-trt-nvfp4-v1`) y no es directamente cargable por otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/KeisukeMiyamoto/cohere-transcribe-2.0-NVFP4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e317dfd3fbb332e2478a9d8f6672a5a73731ce6b
- Librería: https://github.com/KeisukeMiyamoto1324/cohere-transcribe-trt
