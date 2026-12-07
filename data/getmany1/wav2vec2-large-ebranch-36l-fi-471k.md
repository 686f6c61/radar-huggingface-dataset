# GetmanY1/wav2vec2-large-ebranch-36l-fi-471k

## Resumen

wav2vec2-large-ebranch-36l-fi-471k es un modelo de representación acústica auto-supervisado para finés, desarrollado por Yaroslav Getman y el grupo de investigación de Aalto Speech (Universidad de Aalto) junto con miembros del equipo de reconocimiento de voz. Sustituye el encoder Transformer estándar de wav2vec 2.0 Large por un encoder E-Branchformer de 36 capas y 317 millones de parámetros, preentrenado sobre 471.000 horas de audio de radiodifusión finlandesa.

El problema que aborda es la escasez de modelos fundacionales de voz específicos para finés, un idioma con recursos limitados en comparación con el inglés. En lugar de depender de modelos multilingües genéricos, este modelo se entrena exclusivamente con audio finlandés procedente de archivos de radio y televisión, el corpus parlamentario, VoxPopuli y Lahjoita puhetta, lo que permite obtener representaciones más ajustadas a la fonética y prosodia del idioma.

Es relevante ahora porque forma parte de una línea de trabajo que escala el preentrenamiento auto-supervisado a 2,1 millones de horas de audio bruto y analiza qué arquitecturas funcionan mejor a esa escala. El modelo se publica bajo licencia Apache 2.0 y como extractor de características (sin cabecera CTC ni tokenizer), pensado para ser afinado posteriormente en tareas de reconocimiento automático del habla (ASR) u otras tareas de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (encoder híbrido de atención y convolución) sobre wav2vec 2.0 |
| Parametros totales | 316.211.136 (aproximadamente 317 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa audio de 16 kHz; la ventana depende del uso, no se especifica un límite formal) |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo principal), más checkpoint original en fairseq (`fairseq/checkpoint.pt`) |
| Dimension del modelo | 640 |
| Dimension feed-forward | 1280 |
| Capas del encoder | 36 |
| Frecuencia de muestreo | 16 kHz mono |
| Tamano del repo | 2,5 GB |

## Arquitectura y entrenamiento

El encoder es un E-Branchformer de 36 capas con dimensión de modelo 640 y dimensión feed-forward 1280, que combina atención global con convoluciones locales en un esquema de ramas paralelas. Esta arquitectura se ha mostrado competitiva frente a Conformer y Transformer puros en tareas de voz, y en este caso concreto el modelo de 36 capas obtiene los mejores resultados de la comparativa a igual número de parámetros en varios de los conjuntos de evaluación. El preentrenamiento sigue el paradigma wav2vec 2.0 (enmascarado y predicción contrastiva sobre representaciones latentes), con 167.000 actualizaciones, tasa de aprendizaje 4e-4 y aproximadamente 2 minutos de audio por GPU en un clúster de 512 GPU.

Los datos de preentrenamiento son 471.000 horas de voz finlandesa: el archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. El pipeline de filtrado partió de 2,1 millones de horas de audio bruto y aplicó detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (umbral τ = −0,10). El modelo requiere `trust_remote_code=True` porque incluye código de modelado personalizado que reproduce el encoder de fairseq. No se menciona en la información disponible el uso de RLHF ni DPO, algo coherente con un modelo auto-supervisado de representación.

## Capacidades

- Extracción de representaciones acústicas auto-supervisadas a partir de audio de 16 kHz en finés.
- Base para afinado en reconocimiento automático del habla (existe una versión afinada publicada por el mismo autor).
- Aprendizaje de características robustas a ruido de radiodifusión real, gracias al filtrado por confianza de ASR y a la diversidad del corpus.
- Soporte para tareas derivadas de voz: identificación de hablante, detección de emociones, clasificación de audio y segmentación, mediante afinado supervisado.
- No incluye cabecera CTC ni tokenizer: no genera transcripciones directamente sin un afinado previo.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo de representación, no un modelo generativo de texto.
- Capacidad monolingüe: solo finés.

## Casos de uso

- Reconocimiento automático del habla en finés: afinar el modelo con transcripciones para construir un sistema ASR, aprovechando que el autor publica una versión ya afinada y que el modelo base está entrenado sobre 471.000 horas del idioma.
- Transcripción de archivos de radiodifusión: el modelo se ha preentrenado precisamente con audio de radio y televisión (KUVI/KAVI), por lo que sus representaciones están adaptadas al ruido, la música de fondo y las condiciones reales de emisión.
- Subtitulado automático de contenido audiovisual finlandés: usar el extractor como base para un pipeline de ASR y alineación temporal en productoras y archivos públicos.
- Análisis del discurso parlamentario: el corpus del Parlamento finlandés forma parte del preentrenamiento, lo que lo hace adecuado para sistemas de transcripción y búsqueda en actas parlamentarias.
- Investigación en fonética y prosodia del finés: extraer embeddings por fotograma para estudiar duración vocálica, armonía vocálica y otros fenómenos del idioma con un modelo entrenado solo con datos finlandeses.
- Detección de hablante y diarización: afinar el encoder para tareas de segmentación por hablante en llamadas o reuniones en finés, reutilizando las representaciones auto-supervisadas.
- Clasificación de audio y detección de eventos: usar las representaciones como entrada a clasificadores ligeros para moderación de contenido o etiquetado de archivos sonoros.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Large afinados para ASR, con recuento de parámetros equivalente (tabla III del paper). LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = voz de radiodifusión real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 24 capas (baseline previo, 158K horas) | 317,4 M | 16,86 | 8,29 | 6,94 | 5,86 | 10,69 | 23,60 |
| Transformer, 24 capas | 317,4 M | 16,78 | 8,41 | 6,77 | 6,20 | 10,42 | 21,02 |
| Conformer, 24 capas | 317,2 M | 16,46 | 8,58 | 6,71 | 4,52 | 9,69 | 19,86 |
| Conformer, 36 capas | 317,1 M | 16,36 | 8,16 | 6,81 | 4,28 | 9,43 | 21,02 |
| E-Branchformer, 24 capas | 317,1 M | 16,30 | 8,22 | 6,84 | 4,33 | 9,59 | 20,01 |
| E-Branchformer, 36 capas (este modelo) | 317,4 M | 16,11 | 8,15 | 6,88 | 5,24 | 9,30 | 20,09 |

El modelo de 36 capas obtiene el mejor WER en Lahjoita puhetta (16,11), FP'16 (8,15) y FLEURS (9,30), mientras que el Conformer de 36 capas gana en Common Voice (4,28) y el Conformer de 24 capas en KAVI (19,86). No se han publicado resultados de benchmarks de este modelo base sin afinar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 317 M de parámetros, lo que en fp32 ocupa aproximadamente 1,3 GB de pesos; con overhead de activaciones y código personalizado, se recomienda al menos 4 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con 8 GB o más es suficiente para inferencia y afinado ligero; para afinado completo con lotes grandes se recomiendan A100 (40/80 GB) o H100, dado el coste de las 512 GPU usadas en preentrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090, incluso con lotes moderados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por el código personalizado), fairseq usando el fork del autor para el checkpoint original, y pipelines de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de extracción de características y no generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto / datos | WER FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Branchformer 36 capas (este modelo) | 317,4 M | 471K h de finés | 9,30 | Apache 2.0 | Hugging Face + fairseq |
| Conformer 36 capas (mismo paper) | 317,1 M | 471K h de finés | 9,43 | Apache 2.0 (según paper) | Hugging Face |
| Transformer 24 capas (baseline previo) | 317,4 M | 158K h de finés | 10,69 | Apache 2.0 (según paper) | Hugging Face |
| wav2vec 2.0 Large multilingüe (referencia externa) | ~317 M | Multilingüe (no finés específico) | No disponible | MIT/Apache según variante | Hugging Face |

La comparativa directa más fiable es la del propio paper, que mantiene el número de parámetros constante y varía la arquitectura y la profundidad. Frente a alternativas multilingües, este modelo tiene la ventaja de estar especializado en finés, pero carece de cobertura para otros idiomas.

## Limitaciones y advertencias

- Modelo monolingüe: solo procesa y representa audio en finés; su uso con otros idiomas degradará el rendimiento.
- No es un modelo generativo: no transcribe ni responde preguntas por sí mismo; requiere una cabecera y un afinado supervisado para ASR.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene revisar el código antes de usarlo en producción.
- Riesgo de sesgo hacia el dominio de radiodifusión: aunque el corpus es amplio, está dominado por audio de radio y televisión, lo que puede reducir el rendimiento en dominios muy distintos (conversación telefónica, audio médico, etc.).
- El filtrado por confianza de ASR (τ = −0,10) puede introducir sesgos hacia hablantes y condiciones que el sistema ASR de filtrado reconoce mejor, afectando a variedades dialectales o acentos menos representados.
- Sin datos publicados sobre alucinación o robustez fuera de los conjuntos de evaluación del paper; se recomienda validar en el dominio objetivo antes de desplegar.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y la atribución correspondiente.
- El checkpoint original en fairseq requiere un fork específico del autor, lo que añade una dependencia de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-large-ebranch-36l-fi-471k
- Versión afinada para ASR: https://huggingface.co/GetmanY1/wav2vec2-large-ebranch-36l-fi-471k-finetuned
- Paper (arXiv): https://arxiv.org/abs/2610.13102
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq del autor: https://github.com/Getmany1/fairseq
- Perfil de Hugging Face del autor: https://huggingface.co/GetmanY1
