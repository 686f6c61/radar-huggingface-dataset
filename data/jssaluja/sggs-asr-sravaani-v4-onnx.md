# jssaluja/sggs-asr-sravaani-v4-onnx

## Resumen

SGGS ASR SraVaani V4 ONNX int8 es un modelo de reconocimiento automatico del habla (ASR) especializado en punyabi, concretamente en la variante gurmukhi empleada en el Shri Guru Granth Sahib (SGGS), el texto sagrado del sijismo. Lo desarrolla el usuario independiente jssaluja y se distribuye como exportacion ONNX cuantizada dinamicamente a int8, lista para ejecutarse en CPU mediante ONNX Runtime. El modelo deriva de un checkpoint promediado (epochs 17-21) de un ajuste fino CTC sobre el modelo base ARTPARK-IISc/SraVaani-1.0.

El problema que aborda es la transcripcion automatica de recitaciones y lecturas de Gurbani, un dominio linguistico muy especifico con vocabulario arcaico y pronunciacion particular que los modelos ASR generalistas no cubren bien. Al publicarse en formato ONNX int8, el modelo prioriza la portabilidad y el despliegue sin GPU, con un repositorio de apenas 0,6 GB.

La relevancia actual es acotada pero clara: ofrece una pieza reutilizable para proyectos de digitalizacion, busqueda y accesibilidad de textos sikhs, con una interfaz de inferencia documentada de forma explicita (entradas, salidas y procedimiento de decodificacion). No se dispone de informacion publica sobre arquitectura interna, numero de parametros ni volumen de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre modelo base SraVaani-1.0 (detalle de capas no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa un clip de audio por llamada) |
| Tipos de cuantizacion | int8 dinamica (ONNX Runtime) |
| Idiomas soportados | pa, pan (punyabi, escritura gurmukhi) |
| Licencia | no disponible |
| Formato de pesos | ONNX (.int8.onnx), tokenizador SentencePiece (bpe.model) |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX de un checkpoint PyTorch que promedia las epochs 17 a 21 de un ajuste fino con perdida CTC sobre ARTPARK-IISc/SraVaani-1.0. La cabeza de salida emite 513 clases: 512 tokens del vocabulario SentencePiece mas un ID de blank (512). El grafo recibe PCM mono float32 a 16 kHz con forma [1, samples] y la longitud en muestras como int64[1], y devuelve log_probs junto con out_len (numero de frames validos). La decodificacion es greedy: argmax sobre clases en frames validos, colapso de IDs duplicados consecutivos, eliminacion del blank y decodificacion con bpe.model.

No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de horas de audio, ni si hubo etapas de refinamiento adicionales mas alla del ajuste CTC. El autor advierte que las tasas de error reportadas en la model card del checkpoint PyTorch original corresponden al conjunto de desarrollo de ese checkpoint y no constituyen mediciones del fichero ONNX cuantizado. La exportacion se realizo con el script export_sravaani_onnx.py del repositorio gurbani-asr-tools.

## Capacidades

- Reconocimiento automatico del habla en punyabi (gurmukhi) con salida a nivel de subpalabra mediante SentencePiece de 512 piezas.
- Decodificacion CTC greedy integrada en el flujo de inferencia (argmax, colapso de duplicados, eliminacion de blank).
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- Procesamiento de un clip de audio por llamada de inferencia (no soporta streaming ni lotes multiples en el grafo documentado).
- Entrada estandarizada a 16 kHz mono float32, lo que facilita la integracion con pipelines de audio convencionales.
- No se documentan capacidades de tool calling, agentes, vision, audio multimodal ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de recitaciones de Gurbani: el modelo convierte audio de lecturas del Shri Guru Granth Sahib en texto gurmukhi, aprovechando el ajuste especifico sobre este dominio frente a ASR generalistas.
- Digitalizacion de archivos sonoros religiosos: permite generar transcripciones buscables de grabaciones historicas de kirtan o paath para su catalogacion en archivos digitales.
- Accesibilidad para personas con discapacidad auditiva: subtitulado de retransmisiones de ceremonias sikhs en comunidades y templos (gurdwaras).
- Herramientas de estudio y consulta: indexacion de audio por versos para localizar pasajes concretos dentro de largas grabaciones mediante busqueda sobre la transcripcion.
- Despliegue en entornos sin GPU: al ser ONNX int8, puede ejecutarse en servidores modestos, mini-PC o dispositivos edge donde no hay acelerador grafico disponible.
- Prototipado e investigacion en ASR de bajos recursos: sirve como punto de partida o referencia para experimentos con lenguas de bajos recursos como el punyabi, dado su formato abierto de pesos ONNX.
- Integracion en aplicaciones moviles o de escritorio: el tamano reducido del repositorio (0,6 GB) y el runtime ONNX facilitan empaquetar el modelo en clientes ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente que las tasas de error del checkpoint PyTorch de origen no deben interpretarse como mediciones de este fichero ONNX cuantizado.

## Requisitos de hardware

- VRAM: no aplica para el uso previsto; el modelo esta disenado para CPU via ONNX Runtime. El fichero int8 ocupa una fraccion del repositorio de 0,6 GB.
- GPU recomendadas: no disponibles; no se documenta ejecucion en GPU para este export.
- GPU de consumo: irrelevante para el flujo documentado, que es CPU-first.
- Opciones de despliegue: ONNX Runtime (CPU) con el fichero sggs-asr-sravaani-v4.int8.onnx y el tokenizador bpe.model. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR).
- Latencia y throughput: no disponibles. La model card indica usar un clip por llamada, sin datos de rendimiento medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jssaluja/sggs-asr-sravaani-v4-onnx | ASR CTC, int8 | pa, pan | ONNX | no disponible | Export cuantizado CPU-first |
| jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246 | ASR CTC | pa, pan | PyTorch | no disponible | Checkpoint de origen, con tasas de error en dev |
| ARTPARK-IISc/SraVaani-1.0 | ASR (modelo base) | no disponible en la informacion | no disponible | no disponible | Base sobre la que se ajusta el modelo |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial ni las condiciones de redistribucion; conviene contactar con el autor antes de integrarlo en produccion.
- Las metricas de error del checkpoint PyTorch original no son validas para este fichero ONNX int8; la cuantizacion puede degradar la precision y no se han publicado mediciones propias.
- Dominio muy restringido: entrenado para Gurbani en gurmukhi; el rendimiento fuera de ese registro linguistico o en punyabi conversacional es incierto.
- Una sola llamada procesa un unico clip; no hay soporte documentado de streaming ni de lotes.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos CTC, especialmente con audio ruidoso, acentos no vistos o solapamiento de voces.
- No se documentan sesgos especificos, pero al tratarse de un corpus religioso cabe esperar sesgo hacia el vocabulario y la pronunciacion de ese dominio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: poca validacion externa y escasa trazabilidad de calidad.
- El repositorio no incluye informacion sobre procedencia del dataset ni evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v4-onnx
- Checkpoint de origen (PyTorch): https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246
- Revision concreta del checkpoint promediado: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246/tree/807fea5c62f431c8b6c34e62175997c65c19c2e2
- Modelo base SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Script de exportacion a ONNX: https://github.com/jsaluja/gurbani-asr-tools/blob/main/export_sravaani_onnx.py
