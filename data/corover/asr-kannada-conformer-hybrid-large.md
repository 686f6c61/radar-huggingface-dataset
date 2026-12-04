# CoRover/ASR-kannada-conformer-hybrid-large

## Resumen

CoRover/ASR-kannada-conformer-hybrid-large es un modelo de reconocimiento automatico del habla (ASR) especializado en kannada (kn), una de las lenguas dravidicas mas habladas de la India con mas de 40 millones de hablantes nativos. Lo desarrolla CoRover, empresa india conocida por su plataforma conversacional BharatGPT, y se distribuye a traves de Hugging Face con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargarlo. El modelo esta construido sobre la arquitectura FastConformer de NVIDIA NeMo con cabezas hibridas RNNT y CTC, un patron habitual en la familia de modelos ASR de NVIDIA que combina buena precision con flexibilidad de decodificacion.

El modelo resuelve el problema de transcribir audio en kannada, un idioma con relativamente pocos modelos ASR publicos en comparacion con ingles u otras lenguas mayoritarias, y resulta relevante para aplicaciones de voz en el mercado indio: asistentes, subtitulado, atencion al cliente telefonica y digitalizacion de contenido audiovisual. El tamano del repositorio (0,5 GB) sugiere un modelo de aproximadamente 115-120 millones de parametros en precision de 32 bits, coherente con la variante "large" de la familia Conformer, aunque el dato exacto de parametros no se detalla en la informacion disponible.

La ficha se basa unicamente en los metadatos publicos del repositorio. No se han publicado en la informacion disponible datos de entrenamiento, benchmarks, composicion del dataset ni detalles de la licencia mas alla de la etiqueta "other", por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (NeMo) con cabezas hibridas RNNT + CTC |
| Parametros totales | no disponible (repo de 0,5 GB, estimacion ~115-120 M en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ASR por ventanas; NeMo FastConformer suele usar ventanas de ~10-15 s con atencion relativa) |
| Tipos de cuantizacion | no disponible (NeMo permite exportar a ONNX y cuantizar, pero no se documenta en la model card) |
| Idiomas soportados | kannada (kn) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (formato nativo NeMo .nemo; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, una variante eficiente del Conformer que reduce el coste computacional mediante subsampling de las secuencias de entrada y atencion con profundidad variable, manteniendo la combinacion de convoluciones locales y autoatencion. La configuracion hibrida RNNT + CTC entrena simultaneamente una cabeza Transducer (RNNT) y una cabeza CTC sobre el mismo encoder, lo que permite elegir en inferencia entre decodificacion greedy CTC (mas rapida) o decodificacion RNNT con beam search (habitualmente mas precisa). Este esquema es el estandar en la coleccion de modelos ASR multilingues de NVIDIA NeMo.

No se dispone en la informacion proporcionada de detalles sobre el numero de horas de audio de entrenamiento, la composicion del corpus (por ejemplo, si proviene de Common Voice, FLEURS, IndicSUPERB u otros conjuntos en kannada), ni sobre el uso de tecnicas como SpecAugment, speed perturbation o entrenamiento con texto adicional. Tampoco se documenta si hubo ajuste fino especifico por parte de CoRover sobre un checkpoint base de NVIDIA o si se entreno desde cero. Cualquier afirmacion al respecto seria especulativa.

## Capacidades

- Transcripcion de audio a texto en kannada, con salida de transcripcion y, en su caso, marcas de tiempo por tokens.
- Decodificacion dual: CTC greedy (baja latencia) y RNNT con beam search (mayor precision).
- Procesamiento de audio de voz leida y conversacional dentro de los limites de ventana del encoder FastConformer.
- Integracion con la libreria NeMo para pipelines de inferencia y evaluacion (por ejemplo, `nemo.collections.asr`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de entrada mas alla del propio ASR, ni modo de razonamiento extendido: no es un modelo de lenguaje generativo general.
- Capacidades multilingues limitadas al kannada segun los metadatos (tag `kn`); no se confirma transferencia a otros idiomas.

## Casos de uso

- Subtitulado automatico de contenido audiovisual en kannada: el modelo transcribe pistas de audio de videos, peliculas o programas de television para generar subtitulos, aprovechando la decodificacion RNNT para mejorar la precision en habla continua.
- Atencion al cliente telefonica en kannada: integrado en un pipeline de telefonia (por ejemplo, Asterisk o Twilio) para transcribir llamadas en tiempo real o diferido y alimentar sistemas de analitica o agentes conversacionales de BharatGPT.
- Digitalizacion de archivos orales y patrimonio cultural: transcripcion de grabaciones historicas, entrevistas y material etnografico en kannada para su indexacion y busqueda textual.
- Asistentes de voz para el mercado indio: como modulo ASR en asistentes de dispositivos o aplicaciones moviles que necesitan entender ordenes en kannada, combinado con un LLM y un TTS para cerrar el bucle conversacional.
- Accesibilidad: generacion de transcripciones en vivo para personas con discapacidad auditiva en entornos donde se habla kannada (aulas, conferencias, television).
- Analitica de contact center: transcripcion masiva de grabaciones para extraer temas, sentimiento y cumplimiento normativo, usando la cabeza CTC para throughput alto y la RNNT para casos que requieren mayor exactitud.
- Investigacion en ASR de lenguas de bajos recursos: punto de partida o referencia para experimentos de ajuste fino, evaluacion comparativa o destilacion en kannada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de cifras de WER (word error rate) ni CER (character error rate) sobre conjuntos como Common Voice kn, FLEURS kn o IndicSUPERB, ni comparaciones con otros modelos ASR en kannada.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5-1 GB en fp32 para un modelo de ~115-120 M de parametros; en fp16 o int8 el consumo baja a ~0,3-0,6 GB, aunque estas cifras son estimaciones basadas en el tamano del repositorio y no en mediciones publicadas.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; una NVIDIA T4, L4, A10, RTX 3060 o superior cubre con holgura la inferencia en tiempo real.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para transcripcion diferida.
- Opciones de despliegue: NeMo (nativo, con `nemo.collections.asr`), exportacion a ONNX Runtime, NVIDIA Riva para despliegue en produccion y Triton Inference Server. No se documenta soporte de llama.cpp, Ollama ni vLLM, que no estan orientados a modelos ASR.
- Latencia y throughput: no disponibles; en FastConformer de este tamano es habitual obtener factor de tiempo real (RTF) inferior a 0,1 en GPU modernas, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoRover/ASR-kannada-conformer-hybrid-large | ~115-120 M (estimado) | no disponible | kn | other (gated) | Hugging Face, acceso restringido |
| ai4bharat/indicwav2vec-hindi (referencia de la familia Indic) | ~95 M | ventana variable | hi (y variantes) | MIT / otras segun checkpoint | Hugging Face, abierto |
| nvidia/stt_kn_conformer_transducer_large (familia NeMo) | ~120 M | ventana ~10-15 s | kn | CC-BY-4.0 (habitual en NeMo) | NGC / Hugging Face, abierto |
| openai/whisper-small | ~244 M | 30 s | multilingue (99 idiomas) | MIT | Hugging Face, abierto |

La comparativa se ofrece a titulo orientativo: los datos de los modelos alternativos provienen de sus fichas publicas y no de una evaluacion directa contra este checkpoint. No hay benchmarks publicados que permitan afirmar cual rinde mejor en kannada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face, lo que puede retrasar o impedir su uso en pipelines automatizados.
- Licencia "other": no se especifican los terminos exactos; es imprescindible revisar las condiciones antes de cualquier uso comercial o redistribucion.
- Idioma unico: solo se declara soporte de kannada; no se garantiza un comportamiento correcto con code-switching (kannada-ingles, frecuente en el habla real) ni con otras lenguas dravidicas.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede producir palabras plausibles pero incorrectas, especialmente con ruido de fondo, acentos marcados o audio de baja calidad.
- Sesgos: no se documenta la composicion del dataset de entrenamiento, por lo que no puede evaluarse el sesgo por genero, dialecto regional, edad o clase social; es probable que el rendimiento varie entre variedades del kannada.
- Sin datos de evaluacion: la ausencia de WER/CER publicados impide estimar la calidad real frente a alternativas; se recomienda evaluar en el dominio objetivo antes de desplegar.
- Limitaciones de ventana: el encoder FastConformer procesa audio por segmentos; audios muy largos requieren segmentacion externa y pueden sufrir perdida de contexto entre segmentos.
- Sin capacidades de lenguaje: no es un modelo generativo ni admite tool calling; debe combinarse con un LLM si se necesita comprension semantica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CoRover/ASR-kannada-conformer-hybrid-large
- Perfil de CoRover en Hugging Face: https://huggingface.co/CoRover
- Documentacion de NVIDIA NeMo ASR: https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/asr/intro.html
- Repositorio NeMo en GitHub: https://github.com/NVIDIA/NeMo
- Paper de FastConformer: https://arxiv.org/abs/2305.05084
- Paper original de Conformer: https://arxiv.org/abs/2005.08100
