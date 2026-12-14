# alphaedge-ai/whisper-small-est-16384

## Resumen

`alphaedge-ai/whisper-small-est-16384` es una version podada (trimming) de `openai/whisper-small` optimizada para estonio (codigo `et`). El autor, alphaedge-ai, reduce el vocabulario del modelo original de 51.865 a 16.384 tokens, lo que elimina el 68,41% de las entradas del vocabulario y reduce el numero total de parametros en un 11,27%, pasando de 241.734.912 a 214.485.504.

El modelo conserva la arquitectura encoder-decoder de Whisper (transformer con atencion estandar) y el pipeline de reconocimiento automatico del habla (ASR) de la libreria `transformers`. El objetivo del trimming es disminuir la huella de memoria del modelo y acelerar la inferencia para un unico idioma, manteniendo un rendimiento cercano al original en estonio a costa de degradar el reconocimiento en otros idiomas.

Es relevante porque muestra una tecnica practica de compresion de modelos ASR sin reentrenamiento completo: se mina un conjunto de 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens realmente necesarios en estonio y se recorta la matriz de embeddings y la capa de salida. El resultado es un modelo de 0,4 GB en el Hub, con licencia Apache 2.0 y compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | estonio (et) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de `openai/whisper-small`: un transformer encoder-decoder con atencion estandar, entrenado originalmente por OpenAI sobre 680.000 horas de audio debilmente supervisado (paper arXiv:2212.04356). El modelo base tiene 12 capas en encoder y decoder, dimensión de modelo 768 y 12 cabezas de atencion.

Sobre esa base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". El proceso mina 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original de 51.865 son relevantes para estonio, y reconstruye las matrices de embeddings y de salida con solo 16.384 tokens. No se indica que haya habido reentrenamiento adicional, fine-tuning supervisado ni RLHF/DPO tras el recorte; el modelo resultante es una version cuantizada/podada del original, tal como refleja el tag `base_model:quantized:openai/whisper-small`.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en estonio, con la tarea `transcribe` y el idioma `estonian` configurados en `generate_kwargs`.
- Traduccion de audio a texto en ingles mediante la tarea `translate` de Whisper (heredada del modelo base; no verificada especificamente para esta version podada).
- Deteccion de actividad de voz y segmentacion por ventanas de 30 s, propias del pipeline de Whisper.
- Procesamiento de audio a 16 kHz, con resampling obligatorio antes de la inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- No soporta vision ni audio multimodal mas alla del audio de entrada.
- Capacidad multilingue limitada: el vocabulario recortado elimina tokens poco frecuentes en estonio, por lo que el rendimiento en otros idiomas puede degradarse.

## Casos de uso

- Transcripcion de reuniones y llamadas en estonio: el modelo convierte audio de 16 kHz en texto con un pipeline de `transformers` en pocas lineas de codigo, adecuado para actas automaticas o subtitulado interno gracias a su tamano reducido (0,4 GB).
- Subtitulado de contenido audiovisual en estonio: se puede integrar en un pipeline de postproduccion que segmenta el audio en ventanas de 30 s y genera subtitulos con marcas de tiempo.
- Atencion al cliente por voz en estonio: transcripcion de llamadas o mensajes de voz para alimentar un sistema de tickets o busqueda, con menor huella de memoria que el Whisper-small original.
- Investigacion en compresion de modelos ASR: sirve como caso de estudio reproducible de trimming de vocabulario, comparando el rendimiento antes y despues del recorte en un idioma concreto.
- Despliegue en entornos con recursos limitados: al reducir parametros un 11,27% y el vocabulario un 68,41%, cabe en GPUs consumer y en CPU para transcripcion por lotes de baja latencia.
- Archivado y busqueda de audio historico en estonio: transcripcion masiva de grabaciones para indexacion y recuperacion de informacion, con coste de almacenamiento reducido (0,4 GB de pesos).
- Evaluacion comparativa de modelos podados frente al original: util para medir la perdida de calidad (WER) que introduce el trimming en estonio y en otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de WER, MMLU ni otros indicadores; solo reporta estadisticas de tamano (vocabulario y parametros) y la afirmacion cualitativa de que el modelo "deberia rendir de forma similar al original" en estonio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9-1,2 GB en fp16 (214,5 M de parametros mas activaciones y cache de atencion); en cuantizacion int8 o int4 no publicada, el modelo podria bajar de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100; el modelo es lo bastante pequeno para no requerir GPUs de datacenter.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU para transcripcion por lotes.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), y en principio cualquier runtime compatible con Whisper (llama.cpp, whisper.cpp, faster-whisper) siempre que se adapte el vocabulario recortado; el tag `endpoints_compatible` indica compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-est-16384 | 214.485.504 | 16.384 tokens | ventanas de 30 s | Apache 2.0 | Hugging Face (28 descargas) |
| openai/whisper-small | 241.734.912 | 51.865 tokens | ventanas de 30 s | Apache 2.0 | Hugging Face |
| openai/whisper-base | ~74 M | 51.865 tokens | ventanas de 30 s | Apache 2.0 | Hugging Face |
| openai/whisper-medium | ~769 M | 51.865 tokens | ventanas de 30 s | Apache 2.0 | Hugging Face |

La ventaja principal frente a `openai/whisper-small` es el menor tamano (11,27% menos parametros) y un vocabulario mucho mas compacto para estonio; la desventaja es la perdida de cobertura multilingue. Frente a `whisper-base` y `whisper-medium`, la comparativa depende de la precision y la latencia objetivo, datos que no estan publicados para esta version podada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base `openai/whisper-small` en datos de entrenamiento y transcripcion; no se documentan sesgos especificos del trimming.
- Riesgo de alucinacion: Whisper puede generar texto inventado en segmentos de silencio o ruido; el trimming no elimina este comportamiento y no hay evaluacion publicada al respecto.
- Limitaciones de contexto e idioma: el vocabulario recortado a 16.384 tokens elimina tokens poco frecuentes en estonio, por lo que el rendimiento en otros idiomas puede degradarse notablemente, tal como advierte la propia model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo tiene 28 descargas y 0 likes, sin evaluacion independiente publicada; el pipeline requiere audio a 16 kHz y configurar `language="estonian"` y `task="transcribe"` en `generate_kwargs`; no se han publicado cuantizaciones oficiales ni benchmarks de WER que permitan validar la afirmacion de rendimiento similar al original.
- No es un modelo de proposito general: no soporta tool calling, agentes, vision ni razonamiento; su unico uso previsto es ASR en estonio.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-est-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
