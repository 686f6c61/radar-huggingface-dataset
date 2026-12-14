# alphaedge-ai/whisper-tiny-bul-16384

## Resumen

whisper-tiny-bul-16384 es una variante podada (trimmed) de openai/whisper-tiny, el modelo de reconocimiento automatico del habla (ASR) de OpenAI publicado en 2022. Lo desarrolla el usuario alphaedge-ai y aplica la tecnica de trimming descrita por Loick Bourdois en el blog de Hugging Face: se reduce el vocabulario del tokenizer de Whisper eliminando los tokens poco frecuentes en bulgaro, conservando solo 16.384 entradas frente a las 51.865 originales. El resultado es un modelo un 36,08% mas pequeno en parametros (24.135.936 frente a 37.760.640) sin cambiar la arquitectura transformer encoder-decoder subyacente.

El modelo esta especializado exclusivamente en bulgaro (codigo ISO `bg`) y esta pensado para entornos con restricciones de memoria o latencia donde no se necesita cobertura multilingue. Al recortar el vocabulario, se reduce el tamano de la matriz de embeddings y de la cabeza de salida, lo que disminuye la huella de memoria y acelera ligeramente la decodificacion, manteniendo un comportamiento similar al original en el idioma objetivo segun el autor.

Es relevante para quienes despliegan ASR en produccion sobre hardware modesto o en el borde (edge), o para pipelines que solo procesan audio en bulgaro y quieren minimizar el coste de inferencia. La licencia Apache 2.0 facilita su uso comercial. No obstante, el propio autor advierte de que el rendimiento en otros idiomas se degrada notablemente porque los tokens eliminados ya no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parametros totales | 24.135.936 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors admite cuantizacion posterior (int8, fp16, GGUF via conversion) |
| Idiomas soportados | bulgaro (`bg`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper tiny: un transformer encoder-decoder con aproximadamente 39 millones de parametros en su version original, entrenado por OpenAI con supervision debil a gran escala sobre 680.000 horas de audio multilingue y multitarea (transcripcion, traduccion, deteccion de idioma, alineacion). El modelo base no se ha reentrenado; la variante aqui descrita solo modifica el vocabulario del tokenizer y, en consecuencia, las matrices de embedding y la proyeccion de salida, que se recortan a las filas correspondientes a los 16.384 tokens retenidos.

El proceso de trimming se apoya en un dataset de mineria de 200.000 textos (lbourdois/fineweb-2-trimming) para identificar los tokens mas frecuentes en bulgaro y conservarlos. No se documenta en la model card ningun ajuste fino adicional, RLHF ni DPO; se trata, por tanto, de una poda estructural del vocabulario sobre los pesos originales. La innovacion tecnica es precisamente esa reduccion del 68,41% del vocabulario, que se traduce en una reduccion del 36,08% de parametros totales y en un menor consumo de memoria, a costa de perder cobertura en otros idiomas.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en bulgaro.
- Deteccion implicita del idioma mediante el token de idioma forzado en la generacion (`language="bulgarian"`).
- Transcripcion de audio muestreado a 16 kHz, con ventanas de hasta 30 segundos por pasada.
- Integracion directa con el pipeline `automatic-speech-recognition` de transformers.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM conversacional).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues muy limitadas: solo bulgaro de forma fiable.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y llamadas en bulgaro: el modelo convierte audio de hasta 30 segundos por segmento en texto, adecuado para actas automaticas en empresas bulgaras con recursos de computo limitados.
- Subtitulado de video en bulgaro: se puede encadenar con un segmentador de audio para generar subtitulos `.srt` en pipelines de postproduccion, gracias a su bajo coste de inferencia.
- Asistentes de voz para atencion al cliente en bulgaro: integrado en un sistema de IVR, transcribe la consulta del usuario antes de pasarla a un LLM o a un agente humano.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de podcasts o grabaciones para construir un indice de texto searchable, donde el reducido tamano del modelo permite procesar grandes volumenes en CPU.
- Despliegue en el borde (edge) o en dispositivos con poca memoria: al tener 24 millones de parametros y un vocabulario reducido, cabe en entornos con pocos cientos de MB de RAM, como una Raspberry Pi o un movil.
- Prototipado rapido de ASR en bulgaro: util para investigadores que necesitan un baseline ligero antes de escalar a modelos mayores, con tiempos de carga y ejecucion minimos.
- Preprocesado en pipelines de datos: transcripcion de corpus de audio bulgaro para generar datasets de entrenamiento o evaluacion de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y parametros) y afirma que el modelo "deberia comportarse de forma similar al original" en bulgaro, sin cifras de WER (word error rate) ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 100 MB de pesos (24,1 M de parametros x 4 bytes); en fp16, unos 50 MB; en int8, unos 25 MB. A esto hay que sumar el overhead del runtime y del feature extractor.
- GPU recomendadas: cualquier GPU moderna es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece latencia muy baja. Tambien funciona en CPU sin problema.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), Hugging Face Inference Endpoints (tag `endpoints_compatible`), ONNX Runtime tras conversion, y llama.cpp/whisper.cpp tras conversion a GGUF (no documentado en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera decodificacion en tiempo real o mas rapida en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-tiny-bul-16384 | 24,1 M | ventanas de 30 s | bulgaro | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 37,8 M | ventanas de 30 s | multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74,4 M | ventanas de 30 s | multilingue | Apache 2.0 | Hugging Face |
| alphaedge-ai/whisper-tiny-bul-32768 | ~30 M (vocabulario 32.768) | ventanas de 30 s | bulgaro | Apache 2.0 | Hugging Face (mismo autor) |

La ventaja frente a whisper-tiny original es el menor tamano y la especializacion en bulgaro; la desventaja es la perdida de cobertura multilingue. Frente a whisper-base, este modelo es aproximadamente tres veces mas pequeno, aunque con menor capacidad de reconocimiento. La variante bul-32768 del mismo autor conserva mas tokens y, por tanto, algo mas de cobertura a costa de mayor tamano.

## Limitaciones y advertencias

- Solo soporta bulgaro de forma fiable; el rendimiento en otros idiomas se degrada porque los tokens correspondientes se han eliminado del vocabulario.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible en silencios o audio ruidoso, especialmente en segmentos sin habla.
- Sesgos conocidos: hereda los sesgos del dataset de entrenamiento de Whisper (mayoritariamente audio de dominio publico y de determinadas variedades dialectales), no documentados en la model card.
- Limitaciones de contexto: Whisper procesa ventanas de 30 segundos; audios mas largos requieren segmentacion manual o pipelines de chunking.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset de mineria.
- Caveat de produccion: el autor no reporta metricas de WER; conviene evaluar el modelo en el dominio concreto (acento, ruido, jerga) antes de desplegarlo.
- La model card de ejemplo usa el identificador `whisper-tiny-bul-32768` en el codigo, lo que puede inducir a error; el identificador correcto de este modelo es `whisper-tiny-bul-16384`.
- El repositorio figura con 0.0 GB y solo 26 descargas, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-tiny-bul-16384
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
