# alphaedge-ai/whisper-large-v3-turbo-hrv-16384

## Resumen

`whisper-large-v3-turbo-hrv-16384` es una version "trimmed" (podada a nivel de vocabulario) de `openai/whisper-large-v3-turbo`, publicada por alphaedge-ai y optimizada especificamente para croata (codigo de idioma `hr`). El modelo reduce el vocabulario original de 51.865 tokens a 16.384 tokens, lo que elimina el 68,41% de las entradas del vocabulario y reduce el numero total de parametros en un 5,61% (de 808.878.080 a 763.461.120 parametros). El resultado es un checkpoint de reconocimiento automatico del habla (ASR) con una huella de memoria menor, pensado para despliegues en produccion donde solo se necesita transcripcion en croata.

La tecnica de trimming consiste en identificar, mediante un corpus de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, los tokens del vocabulario que son relevantes para el idioma objetivo y descartar el resto, reindexando el vocabulario y recortando las matrices de embeddings y de la cabeza de salida. Segun la model card, el rendimiento deberia ser similar al del modelo original para croata, aunque el modelo pierde capacidad para otros idiomas.

Es relevante ahora porque demuestra una via practica de especializacion de modelos ASR grandes sin reentrenamiento completo: se obtiene un modelo mas ligero, con licencia Apache 2.0, compatible con el pipeline `automatic-speech-recognition` de `transformers` y con endpoints, lo que facilita su integracion en servicios de transcripcion en la region europea (tag `region:eu`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text), version turbo de large-v3 |
| Parametros totales | 763.461.120 (frente a 808.878.080 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; el tag `base_model:quantized` indica que el modelo base fue cuantizado/recortado, no que se publiquen variantes GGUF) |
| Idiomas soportados | croata (`hr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales del Hub: tamano del repo 1,5 GB, pipeline `automatic-speech-recognition`, 26 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un encoder que procesa espectrogramas mel de audio (frecuencia de muestreo de 16 kHz) y un decoder autorregresivo que genera tokens de texto. La variante `large-v3-turbo` de OpenAI reduce el numero de capas del decoder respecto a `large-v3`, lo que baja el coste de inferencia manteniendo la calidad de transcripcion. El articulo de referencia es "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022, arXiv:2212.04356).

Sobre esa base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming" (Bourdois et al., 2026). El proceso usa 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario de 51.865 entradas son utiles en croata, conserva 16.384 y reindexa el vocabulario. Esto reduce el vocabulario un 68,41% y los parametros un 5,61%. No se indica en la informacion disponible si hubo un paso adicional de fine-tuning supervisado tras el recorte, ni datos sobre RLHF o DPO; el tag `base_model_relation: quantized` sugiere que la transformacion se limita al recorte de pesos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en croata, con audio de entrada a 16 kHz.
- Tareas propias de Whisper: transcripcion y traduccion (la model card muestra `task: transcribe`; la tarea de traduccion no se confirma para esta version recortada).
- Generacion de texto a partir de audio mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidad multilingue limitada: solo croata; los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el rendimiento en otros idiomas no esta garantizado.
- No se documentan capacidades de tool calling, agentes, vision, audio de salida ni modo de razonamiento extendido; no aplican a un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en croata: el modelo convierte audio de 16 kHz en texto mediante el pipeline de `transformers`, con un checkpoint mas ligero que el original (763 millones de parametros frente a 808 millones), lo que reduce el consumo de memoria en servidores de transcripcion.
- Subtitulado y generacion de actas para medios croatas: al estar especializado en croata, evita confusiones de vocabulario que aparecen cuando un modelo multilingue reparte capacidad entre decenas de idiomas.
- Atencion al cliente con voz en croata: integrado detras de un servicio de telefonia o VoIP, transcribe las llamadas para alimentar sistemas de analitica o busqueda sobre conversaciones.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de grabaciones historicas o de archivo en croata para indexar y permitir busqueda por texto.
- Accesibilidad: generacion de subtitulos automaticos para videos y directos en croata, con un modelo de licencia Apache 2.0 que permite uso comercial sin restricciones de atribucion adicionales.
- Pipelines de datos para entrenamiento de modelos de lenguaje en croata: transcripcion de corpus de audio para construir datasets de texto en ese idioma.
- Despliegue en el borde o en infraestructura limitada: al reducir el vocabulario y el numero de parametros, el modelo ocupa menos memoria y puede ejecutarse en GPUs de gama media; el tag `region:eu` sugiere despliegues orientados a cumplimiento europeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia rendir de forma similar al original" en croata y que puede no rendir bien en otros idiomas; no se aportan cifras de WER (word error rate) ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa basada en el tamano del checkpoint (763 millones de parametros, repo de 1,5 GB en safetensors), la inferencia en precision completa requiere del orden de 3-4 GB de VRAM, y en fp16/bf16 aproximadamente 1,5-2 GB; estas cifras son estimaciones y no aparecen en la model card.
- GPU recomendadas: no disponible. Por tamano, el modelo es apto para GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores) y para GPUs de datacenter (A100, H100) en despliegues de alto throughput; no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: si, segun la estimacion de tamano anterior; no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers` (documentado en la model card), endpoints compatibles del Hub (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-large-v3-turbo-hrv-16384` | 763.461.120 | 16.384 | croata | Apache 2.0 | no disponible (Whisper: ventanas de 30 s) |
| `openai/whisper-large-v3-turbo` (base) | 808.878.080 | 51.865 | multilingue | Apache 2.0 | no disponible (Whisper: ventanas de 30 s) |
| `openai/whisper-large-v3` | no disponible en la informacion proporcionada | no disponible | multilingue | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y a la variante `large-v3` de la misma familia; no se dispone de datos de rendimiento (WER) para comparar calidad. Frente al original, el modelo recortado reduce parametros un 5,61% y vocabulario un 68,41%, a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- Solo croata: los tokens de otros idiomas se eliminaron del vocabulario, por lo que el rendimiento en cualquier idioma distinto del croata puede degradarse gravemente.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible en segmentos de silencio o audio ruidoso; no se documentan mitigaciones especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; el modelo hereda los sesgos del corpus de entrenamiento de Whisper y del corpus de mineria `lbourdois/fineweb-2-trimming`.
- La model card no reporta evaluaciones de WER ni comparaciones con el modelo original, por lo que la afirmacion de rendimiento "similar" no esta respaldada con cifras.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se indican restricciones adicionales.
- Caveat de produccion: el modelo requiere audio a 16 kHz (la model card muestra remuestreo con `librosa`); el pipeline debe forzar `language: "croatian"` y `task: "transcribe"` en `generate_kwargs`.
- No se documentan variantes cuantizadas (GGUF, int8) ni soporte para motores de inferencia distintos de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-hrv-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
