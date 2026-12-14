# alphaedge-ai/whisper-medium-nno-16384

## Resumen

`whisper-medium-nno-16384` es una version podada (*trimmed*) de `openai/whisper-medium`, un modelo de reconocimiento automatico del habla (ASR) basado en la arquitectura encoder-decoder de tipo transformer de Whisper. Lo publica el usuario `alphaedge-ai` y esta especializado en noruego nynorsk (`nn`) mediante la reduccion del vocabulario del tokenizer de 51.865 a 16.384 tokens, lo que elimina el 68,41 % de las entradas del vocabulario y reduce el numero de parametros un 4,76 %, hasta 727.525.376.

La motivacion es doble: por un lado, disminuir la huella de memoria del modelo; por otro, eliminar tokens poco frecuentes en el idioma objetivo, lo que puede mejorar la eficiencia de decodificacion en ese idioma concreto. El precio es una perdida de cobertura multilingue: los tokens eliminados ya no estan disponibles, por lo que el modelo no deberia usarse para transcribir otros idiomas.

Es relevante ahora porque el metodo de *trimming* se ha popularizado como tecnica sencilla para adaptar modelos grandes de proposito general a un idioma o dominio concreto sin reentrenar, y este modelo es un ejemplo aplicado a un idioma de bajos recursos como el nynorsk. La licencia Apache 2.0 y el formato `safetensors` compatible con `transformers` facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con atencion completa) |
| Parametros totales | 727.525.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no se indica en la informacion) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos `safetensors` en precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | noruego nynorsk (`nn`); el autor advierte que puede rendir mal en otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper medium: un encoder que procesa espectrogramas log-Mel de 30 segundos a 16 kHz y un decoder autorregresivo que genera tokens de transcripcion, con atencion completa en ambas partes. El modelo original fue entrenado por OpenAI con 680.000 horas de audio debilmente supervisado (paper arXiv:2212.04356). Este derivado no se reentrena: parte de los pesos de `openai/whisper-medium` y aplica una reduccion de vocabulario.

El procedimiento de *trimming* consiste en identificar los tokens mas frecuentes para el idioma objetivo y conservar solo esos 16.384 tokens del vocabulario original. Segun la model card, la seleccion se hizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Las filas de la matriz de embeddings y de la cabeza de salida correspondientes a tokens eliminados se descartan, de ahi la reduccion de 763.857.920 a 727.525.376 parametros. No se documenta ningun ajuste fino posterior ni uso de RLHF/DPO.

## Capacidades

- Transcripcion de voz a texto (ASR) en noruego nynorsk, con la tarea `transcribe`.
- Traduccion de voz a texto en ingles mediante la tarea `translate` de Whisper (no verificada para este derivado; el autor no la menciona).
- Procesamiento de audio en ventanas de 30 segundos con remuestreo obligatorio a 16 kHz.
- Compatible con la pipeline `automatic-speech-recognition` de `transformers` y con `AutoProcessor`.
- Soporte de endpoints compatibles (tag `endpoints_compatible` en el Hub).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento; son funciones ajenas a un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en nynorsk: el modelo convierte audio de 16 kHz en texto; su ventaja frente al Whisper original es un vocabulario mas pequeno y centrado en el idioma, lo que reduce el coste de decodificacion por token.
- Subtitulado de contenido audiovisual en nynorsk: integrable en un pipeline `transformers` que segmenta el audio en bloques de 30 s y concatena las transcripciones.
- Archivado y busqueda de audio historico en nynorsk: transcripcion masiva de grabaciones para indexar y permitir busqueda textual, con un modelo de 727 M de parametros que cabe en una sola GPU.
- Asistentes de voz para servicios publicos noruegos: el modelo actua como capa ASR en un sistema de dialogo; el autor advierte que no debe usarse con otros idiomas, por lo que encaja en despliegues monolingues.
- Evaluacion de tecnicas de trimming: como referencia reproducible para comparar el impacto de reducir el vocabulario de 51.865 a 16.384 tokens en un idioma de bajos recursos.
- Prototipado en entornos con memoria limitada: al reducir parametros y vocabulario, es una opcion para pruebas en GPU de gama media o en CPU con `transformers`, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo "deberia rendir de forma similar al original" en el idioma objetivo, sin cifras de WER ni comparaciones medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 727 M de parametros en `safetensors` (repo de 1,5 GB), la inferencia en fp32 requiere del orden de 3 GB de VRAM; en fp16/bf16, alrededor de 1,5 GB. Son estimaciones a partir del tamano, no datos publicados.
- GPU recomendadas: no se especifican. Por tamano, cabe en cualquier GPU consumer con 4 GB o mas (por ejemplo, RTX 3050, RTX 4060, RTX 4090) y en GPU de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: si, segun la estimacion anterior; no hay confirmacion del autor.
- Opciones de despliegue: `transformers` con `pipeline("automatic-speech-recognition")`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documentan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-medium-nno-16384` | 727.525.376 | 16.384 | 30 s por ventana | apache-2.0 | Especializado en nynorsk por trimming |
| `openai/whisper-medium` | 763.857.920 | 51.865 | 30 s por ventana | apache-2.0 (MIT en el repo original, segun el paper) | Multilingue; base del modelo |
| `openai/whisper-small` | no disponible en esta informacion | no disponible | 30 s por ventana | apache-2.0 | Alternativa mas pequena de la familia Whisper |

La comparativa se limita a la familia Whisper porque la informacion proporcionada no incluye otros modelos ASR comparables (por ejemplo, wav2vec2 o MMS). No hay datos de rendimiento para comparar.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede rendir mal en otros idiomas distintos del nynorsk, porque se eliminaron tokens del vocabulario.
- Riesgo de alucinacion en ASR: como todo Whisper, puede generar texto plausible en silencios o audio ruidoso; no se documenta mitigacion especifica.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; hereda los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se indican restricciones adicionales.
- El metodo de trimming se basa en 200.000 textos de `fineweb-2-trimming`; si la distribucion de esos textos no representa el audio real, la cobertura de tokens puede ser suboptima.
- No se publican metricas de calidad (WER) ni de latencia, por lo que no hay evidencia cuantitativa de que el rendimiento iguale al original.
- El modelo tiene 30 descargas y 0 likes en el Hub; es un artefacto reciente y poco validado por la comunidad.
- Requiere remuestreo a 16 kHz y ventanas de 30 s; no se documenta soporte para audio de mayor duracion sin segmentacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-nno-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Imagen de estadisticas del modelo: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-medium-16384.png
