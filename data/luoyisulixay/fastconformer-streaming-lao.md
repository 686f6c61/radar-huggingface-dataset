# LuoYiSULIXAY/fastconformer-streaming-lao

## Resumen

fastconformer-streaming-lao es un modelo de reconocimiento automático del habla (ASR) especializado en el idioma lao, desarrollado por el usuario LuoYiSULIXAY y publicado en Hugging Face bajo licencia CC-BY-4.0. Se trata de un ajuste fino (fine-tuning) del modelo inglés nvidia/stt_en_fastconformer_hybrid_large_streaming_multi, adaptado a un idioma de bajos recursos como el lao mediante transferencia de aprendizaje desde un checkpoint multilingüe ya entrenado.

El modelo emplea la arquitectura FastConformer en configuración híbrida (RNN-T y CTC) con capacidad de streaming mediante mecanismos cache-aware, lo que permite transcripción en tiempo real con una ventana de look-ahead de 480 ms. Su relevancia radica en que cubre una laguna importante: el lao es un idioma con escasísimos recursos ASR públicos, y este modelo ofrece una alternativa funcional con métricas razonables en dominios controlados.

El repositorio ocupa 0,9 GB y el acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. Con solo 16 descargas y 2 likes en el momento de la consulta, se trata de un modelo de nicho, orientado a investigadores y desarrolladores que trabajan con lenguas del sudeste asiático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrida (encoder Conformer + decoder RNN-T y CTC), cache-aware para streaming |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de look-ahead de 480 ms en modo streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lao (lo) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (.nemo); no disponible la lista completa de artefactos |
| Modelo base | nvidia/stt_en_fastconformer_hybrid_large_streaming_multi |
| Libreria | NeMo |
| Tamano del repositorio | 0,9 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/stt_en_fastconformer_hybrid_large_streaming_multi, un FastConformer de NVIDIA entrenado originalmente en inglés y con soporte nativo de streaming. La arquitectura FastConformer es una variante del Conformer que reduce el coste computacional del encoder mediante downsampling de las secuencias de entrada, manteniendo la capacidad de modelar dependencias locales y globales. La configuración híbrida combina una cabeza RNN-T (transducer) y una cabeza CTC, lo que permite elegir entre decodificación de mayor precisión (RNN-T) o de menor latencia (CTC) según el caso de uso.

El ajuste fino se realizó sobre el modelo inglés para adaptarlo al lao, un idioma tonal de la familia tai-kadai escrito en alfabeto lao. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de aumento de datos o regularización específicas. Tampoco hay datos sobre si se empleó decodificación especulativa u otras optimizaciones de inferencia. El mecanismo cache-aware del modelo base se conserva, permitiendo inferencia en streaming con una ventana de look-ahead de 480 ms.

## Capacidades

- Reconocimiento automático del habla en lao, en modo offline y en streaming.
- Decodificación dual: RNN-T (mayor precisión) y CTC (menor latencia).
- Inferencia en streaming con look-ahead de 480 ms, apta para transcripción en tiempo real.
- Manejo de audio de conversación telefónica y de reuniones, según los conjuntos de evaluación reportados.
- Integración con el ecosistema NeMo de NVIDIA para entrenamiento, evaluación y despliegue.
- No se ha documentado soporte de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones en lao: el modelo se evaluó específicamente sobre un conjunto de reuniones (meeting2, 529 clips) con un CER del 10,06 %, lo que lo hace adecuado para actas y resúmenes de reuniones en entornos controlados.
- Subtitulado en tiempo real de emisiones o vídeos en lao: gracias al modo streaming con 480 ms de look-ahead, puede generar subtítulos con latencia baja para retransmisiones o plataformas de vídeo.
- Atención al cliente telefónica: el conjunto de evaluación IARPA Babel Lao dev (359 segmentos de conversación telefónica) refleja su aplicabilidad a la transcripción de llamadas, aunque con un CER del 29,87 % que exige revisión humana.
- Investigación en ASR de bajos recursos: sirve como punto de partida para experimentos de adaptación de dominio, aumento de datos o comparación de arquitecturas en lenguas del sudeste asiático.
- Digitalización de archivos orales: transcripción de entrevistas, testimonios y grabaciones históricas en lao para su indexación y búsqueda textual.
- Sistemas de dictado y notas de voz: integración en aplicaciones móviles o de escritorio que conviertan audio en texto para usuarios laoparlantes.
- Pipeline de análisis de medios: procesamiento por lotes de audio en lao para extraer transcripciones y alimentar motores de búsqueda o sistemas de análisis de contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (CER sin espacios, decodificación RNN-T, look-ahead de 480 ms). No verificados de forma independiente.

| Conjunto de evaluacion | Clipos / segmentos | CER (%) |
|---|---|---|
| Lao ASR v1 (meeting2) | 529 clips | 10,06 |
| Lao ASR v1 (test_blind) | 247 clips | 2,76 |
| IARPA Babel Lao dev (telefono conversacional) | 359 segmentos | 29,87 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con un repositorio de 0,9 GB, la inferencia en FP32 requiere del orden de 2-4 GB de VRAM, aunque esta cifra es una estimacion orientativa y no un dato publicado.
- GPU recomendadas: no disponible. Por el tamano del modelo, una GPU consumer moderna (RTX 3060 en adelante) deberia ser suficiente para inferencia en tiempo real.
- Cabe en GPU consumer: probablemente si, aunque no hay confirmacion oficial.
- Opciones de despliegue: NeMo (nativo), con exportacion a otros runtimes no documentada. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. El modo streaming con look-ahead de 480 ms sugiere latencias compatibles con tiempo real, pero no se publican cifras de RTF ni de throughput.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Parametros | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fastconformer-streaming-lao | Lao | FastConformer hibrida (RNN-T + CTC) | no disponible | Streaming, look-ahead 480 ms | CC-BY-4.0 | Gated en Hugging Face |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi | Ingles | FastConformer hibrida | no disponible | Streaming, multi look-ahead | CC-BY-4.0 (segun model card de NVIDIA) | Publico |
| Whisper large-v3 (OpenAI) | Multilingue (incluye lao) | Transformer encoder-decoder | 1.550 M | Offline, ventana de 30 s | MIT | Publico |
| Modelos ASR especificos para lao | Lao | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con Whisper es la mas relevante: Whisper large-v3 cubre el lao entre sus idiomas, pero no ofrece streaming nativo y su rendimiento en lenguas de bajos recursos es variable. El modelo aqui descrito sacrifica cobertura multilingüe por especializacion y streaming, con la ventaja de un CER bajo en dominios controlados (2,76 % en test_blind) y la desventaja de un CER alto en conversacion telefonica (29,87 %).

## Limitaciones y advertencias

- El CER en conversacion telefonica (29,87 % en IARPA Babel Lao dev) es elevado y limita su uso en produccion sin revision humana en ese dominio.
- El modelo solo soporta lao; no es multilingüe y no debe usarse con otros idiomas.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado principalmente en ingles, puede heredar sesgos acusticos y lexicos de ese dominio.
- Riesgo de alucinacion en audio ruidoso o con solapamiento de hablantes; no se han publicado analisis de robustez.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- No hay informacion sobre el corpus de entrenamiento, lo que dificulta evaluar la cobertura dialectal y la representatividad del lao hablado en distintas regiones.
- El repositorio tiene muy poca traccion (16 descargas, 2 likes), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuoYiSULIXAY/fastconformer-streaming-lao
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Documentacion de NeMo: https://docs.nvidia.com/nemo-framework/
- Repositorio NeMo en GitHub: https://github.com/NVIDIA/NeMo
- Paper de FastConformer: https://arxiv.org/abs/2305.05084
- Paper de Conformer: https://arxiv.org/abs/2005.08100
