# alphaedge-ai/whisper-large-v3-turbo-ukr-32768

## Resumen

`whisper-large-v3-turbo-ukr-32768` es una version "trimmed" (poda de vocabulario) de `openai/whisper-large-v3-turbo`, publicada por el usuario `alphaedge-ai` y especializada en ucraniano. El modelo reduce el vocabulario del Whisper original de 51.865 a 32.768 tokens (un 36,82 % menos), lo que se traduce en una reduccion del 3,02 % del numero de parametros (de 808.878.080 a 784.432.640) y en un menor consumo de memoria en inferencia, manteniendo el pipeline de reconocimiento automatico del habla (ASR) de la familia Whisper.

La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del ucraniano y eliminar el resto del vocabulario. El resultado es un checkpoint de 1,6 GB en formato safetensors, compatible con `transformers` y con endpoints de Inferencia, bajo licencia Apache 2.0.

Su relevancia practica es acotada pero clara: para despliegues de transcripcion en ucraniano, ofrece una huella de memoria menor que el Whisper large-v3-turbo original con un rendimiento esperado equivalente, a costa de perder cobertura en otros idiomas. El modelo tiene 23 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer seq2seq para ASR), version trimmed de large-v3-turbo |
| Parametros totales | 784.432.640 (original: 808.878.080; reduccion del 3,02 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors; el tag `base_model:quantized` indica relacion con el modelo base, no cuantizacion del checkpoint) |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales del Hub: tamano del repo 1,6 GB, pipeline `automatic-speech-recognition`, vocabulario de 32.768 tokens (frente a 51.865 del original), creado el 2026-06-01 y actualizado el 2026-12-14.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un transformer encoder-decoder disenado para reconocimiento automatico del habla con supervision debil a gran escala (paper arXiv:2212.04356). La variante `large-v3-turbo` de OpenAI reduce las capas del decoder respecto a `large-v3`, lo que acelera la inferencia. Sobre esa base, `alphaedge-ai` aplica una poda de vocabulario: se conservan 32.768 tokens considerados utiles para ucraniano y se eliminan los demas, con lo que se recortan las matrices de embedding y de proyeccion de salida asociadas al vocabulario.

El proceso de minado uso 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original aparecen en ucraniano y cuales pueden descartarse. No se indica en la informacion disponible si hubo reentrenamiento adicional, fine-tuning o ajuste de los pesos tras la poda; la model card solo describe la reduccion de vocabulario y afirma que el modelo "deberia comportarse de forma similar al original" con una huella de memoria mucho menor. No se documentan datos sobre RLHF, DPO ni composicion del corpus de entrenamiento original de Whisper.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en ucraniano, con la tarea `transcribe` configurada via `generate_kwargs`.
- Traduccion de audio a texto (tarea `translate` de Whisper), aunque la model card solo ejemplifica la transcripcion en ucraniano.
- Procesamiento de audio a 16 kHz, tal como exige Whisper (el ejemplo usa `librosa.load(..., sr=16000)`).
- Integracion directa con el pipeline `automatic-speech-recognition` de `transformers` (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`, `pipeline`).
- Compatibilidad con endpoints de Inferencia (tag `endpoints_compatible`).
- Capacidades multilingues: limitadas al ucraniano; la model card advierte explicitamente que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco usados en el idioma seleccionado.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento (no aplican a un modelo ASR).

## Casos de uso

- Transcripcion de reuniones y llamadas en ucraniano: el modelo convierte audio a 16 kHz en texto mediante el pipeline de `transformers`, con una huella de memoria menor que el Whisper large-v3-turbo completo, lo que facilita desplegarlo en servidores modestos.
- Subtitulado de video en ucraniano: se usa como etapa ASR en un pipeline de generacion de subtitulos, alimentando el texto resultante a un formateador de SRT/VTT; el menor tamano del checkpoint reduce el coste por instancia en procesamiento por lotes.
- Atencion al cliente en ucraniano: transcripcion de grabaciones de llamadas para analitica, control de calidad o generacion de resumenes posteriores con un LLM, aprovechando que el modelo esta especializado en el idioma del usuario.
- Accesibilidad y dictado: integracion en aplicaciones de dictado por voz o lectura de pantalla para usuarios ucranianos, ejecutando el modelo en local con `transformers` y pesos safetensors.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de archivos de audio en ucraniano para indexar y buscar por texto; el recorte de vocabulario reduce el coste de memoria por worker en despliegues paralelos.
- Investigacion en ASR de bajos recursos: punto de partida para experimentos de trimming y evaluacion de degradacion por idioma, comparando este checkpoint con el Whisper large-v3-turbo original en corpus ucranianos.
- Prototipado en entornos con GPU consumer: al requerir menos memoria que el modelo original, permite probar transcripcion en ucraniano en equipos con GPU de gama media antes de escalar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de reduccion (vocabulario: 51.865 a 32.768 tokens, -36,82 %; parametros: 808.878.080 a 784.432.640, -3,02 %) y afirma que el rendimiento "deberia ser similar al original" en ucraniano, sin cifras de WER ni comparativas medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 784.432.640 parametros en safetensors, la carga en fp32 ronda los 3,1 GB de pesos y en fp16/bf16 unos 1,6 GB, a lo que hay que sumar activaciones y buffers de audio (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es apto para GPU consumer con al menos 4-8 GB de VRAM en fp16, aunque el autor no lo confirma.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del checkpoint (1,6 GB en el repo), pero no hay confirmacion en la model card.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Inferencia de Hugging Face (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-large-v3-turbo-ukr-32768` | 784.432.640 | 32.768 | Ucraniano | Apache 2.0 | Version trimmed especializada en `uk` |
| `openai/whisper-large-v3-turbo` | 808.878.080 | 51.865 | Multilingue | Apache 2.0 | Modelo base; mayor cobertura de idiomas, mayor huella |
| `openai/whisper-large-v3` | No disponible en la informacion | No disponible | Multilingue | Apache 2.0 | Variante large no turbo; no se aportan datos comparativos |

La comparativa se limita al modelo base y a la variante large-v3 de la misma familia; no se han proporcionado datos de benchmarks ni de otros modelos ASR alternativos, por lo que no es posible comparar rendimiento medido (WER) entre ellos.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del ucraniano: la model card advierte que los tokens poco usados en el idioma seleccionado se eliminaron del vocabulario, por lo que el modelo "puede no funcionar bien para otros idiomas".
- Sin benchmarks publicados: no hay cifras de WER que confirmen la afirmacion de rendimiento equivalente al original; conviene validar en un corpus ucraniano propio antes de produccion.
- Riesgo de alucinacion propio de Whisper: los modelos Whisper pueden generar texto plausible en segmentos de silencio o ruido; no se documenta ningun mecanismo de mitigacion en esta ficha.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al derivar de Whisper, hereda los sesgos del entrenamiento original con supervision debil.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de OpenAI y del dataset de minado (`lbourdois/fineweb-2-trimming`).
- Proceso de poda sin documentar en detalle: no se especifica si hubo reentrenamiento tras el trimming ni como se seleccionaron exactamente los 32.768 tokens, lo que dificulta reproducir el resultado.
- Fecha de creacion futura en los metadatos del Hub (2026-06-01) y actualizacion posterior (2026-12-14): conviene verificar la vigencia y el mantenimiento del repositorio.
- Popularidad muy baja (23 descargas, 0 likes): no hay evidencia comunitaria de calidad ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-ukr-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
