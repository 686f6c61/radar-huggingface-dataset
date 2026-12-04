# aidsoid/sat-3l-sm-CoreML-int8

## Resumen

sat-3l-sm-CoreML-int8 es una conversión a Core ML del modelo segment-any-text/sat-3l-sm, la variante de tres capas de Segment any Text (SaT), un sistema de segmentación de frases (detección de límites de oración) entrenado para operar sobre texto en 85 idiomas, con o sin puntuación y mayúsculas. Lo publica el usuario aidsoid en Hugging Face como artefacto listo para ejecutarse en macOS 15 o posterior mediante Core ML, con los pesos cuantizados a 8 bits. El modelo original procede del trabajo de Markus Frohmann, Igor Sterner, Ivan Vulić, Benjamin Minixhofer y Markus Schedl (paper arXiv:2406.16678, repositorio wtpsplit).

El problema que resuelve es concreto: dado un flujo de texto sin puntuación, con puntuación atípica o con capitalización inconsistente, el modelo estima para cada token la probabilidad de que tras él termine una oración. Esto es útil en preprocesado de corpus, transcripción de audio, normalización de texto para TTS y pipelines de NLP donde la segmentación oracional fiable es un paso previo obligatorio.

La relevancia de esta ficha concreta es de despliegue: ofrece el modelo en formato Core ML con pesos int8, lo que reduce el paquete de 816 MB a 206 MB y permite inferencia local en Apple Silicon sin depender de PyTorch. La cuantización introduce una degradación medida y acotada: de 502 finales de oración detectados por el modelo en precisión completa sobre charlas TED con umbral 0,25, diez difieren en la versión int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 3 capas (derivado de XLM-RoBERTa), cabeza de token classification |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens por ventana de inferencia |
| Tipos de cuantizacion | pesos int8 (8 bits); la cuantizacion a media precision no funciono en la conversion |
| Idiomas soportados | 85 idiomas (multilingue) |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage); el modelo base original en formato PyTorch |

## Arquitectura y entrenamiento

El modelo base sat-3l-sm es un encoder transformer de tres capas inicializado desde XLM-RoBERTa (MIT) y afinado para token classification: la salida es una probabilidad por token de que la oración termine en esa posición. El vocabulario es el SentencePiece unigram de XLM-RoBERTa (sentencepiece.bpe.model de FacebookAI/xlm-roberta-base, commit e73636d4f797dec63c3081bb6ed5c7b0bb3f2089), con el texto normalizado en NFKC antes de la tokenización. El modelo forma parte de la familia Segment any Text, descrita en el paper arXiv:2406.16678 y en el repositorio wtpsplit.

La conversión documentada en esta ficha parte de los pesos PyTorch originales en el commit 137da054051ad9f1eac42025f758db4ac9f22535, aplica un trazado PyTorch y convierte con coremltools 8.3, tras lo cual cuantiza los pesos a ocho bits mediante conversion/convert.py con las versiones fijadas en conversion/requirements.txt. La reproducibilidad está garantizada: volver a ejecutar el script produce los mismos pesos y vocabulario byte a byte. El script verifica además que las probabilidades de salida se mantengan dentro de 0,1 de las del modelo PyTorch. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Segmentación de frases multilingüe en 85 idiomas, con o sin puntuación y con o sin mayúsculas.
- Detección de límites de oración a nivel de token: salida de probabilidad 0 a 1 por posición.
- Funcionamiento sobre texto sin puntuación (por ejemplo, transcripciones ASR en minúsculas y sin signos).
- Umbral configurable: 0,25 recomendado para texto sin puntuación; valores más altos producen cortes menos frecuentes.
- Tokenización SentencePiece unigram compatible con XLM-RoBERTa, con normalización NFKC.
- Inferencia local en Apple Silicon mediante Core ML, sin dependencia de PyTorch en tiempo de ejecución.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un modelo discriminativo de token classification.

## Casos de uso

- Preprocesado de corpus para NLP: dividir documentos largos en oraciones antes de alimentar modelos de resumen, traducción o análisis sintáctico, usando el umbral 0,25 sobre texto sin puntuar.
- Postprocesado de transcripciones ASR: las salidas de reconocimiento de voz suelen carecer de puntuación; el modelo inserta límites de oración fiables en 85 idiomas antes de la diarización o el resumen.
- Normalización para TTS: segmentar texto en unidades oracionales para controlar pausas y prosodia en síntesis de voz, con inferencia local en macOS.
- Limpieza de texto de usuarios: detectar límites de oración en mensajes de chat, correos o formularios sin puntuación para trocear y enrutar contenido en pipelines de atención al cliente.
- Segmentación de subtítulos y guiones: dividir subtítulos o guiones en oraciones para sincronización, traducción por segmentos o control de longitud en herramientas de edición.
- Procesamiento de documentos históricos o ruidosos: textos con puntuación inconsistente o capitalización irregular se segmentan sin depender de reglas heurísticas.
- Aplicaciones de escritorio macOS: integrar el .mlpackage en apps nativas con Core ML para segmentación en tiempo real sin servidor, aprovechando el paquete de 206 MB.

## Benchmarks y rendimiento

La información disponible incluye una única medida de degradación por cuantización, no benchmarks estándar (MMLU, HumanEval, GSM8K no aplican a este modelo):

| Metrica | Modelo precision completa | Modelo int8 |
|---|---|---|
| Finales de oración detectados en charlas TED (umbral 0,25) | 502 | 492 coincidentes, 10 diferentes |
| Tamano del paquete | 816 MB | 206 MB |
| Desviacion maxima de probabilidad frente a PyTorch | referencia | dentro de 0,1 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Inferencia exclusiva en macOS 15 o posterior (Core ML); no hay ruta de ejecución documentada para Linux o Windows con este artefacto.
- VRAM: no aplica; el modelo se ejecuta en el Neural Engine o GPU unificada de Apple Silicon. El paquete ocupa 206 MB en disco.
- GPU recomendadas: cualquier Mac con Apple Silicon y macOS 15 o superior; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en cualquier equipo consumer compatible con Core ML; el límite práctico es el sistema operativo, no la memoria.
- Despliegue: coremltools para Python o la API Core ML nativa en Swift; para el modelo original en PyTorch existen rutas alternativas (wtpsplit), no cubiertas en esta ficha.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| sat-3l-sm-CoreML-int8 (esta ficha) | no disponible (3 capas) | 128 tokens | 85 | MIT | Core ML int8 |
| segment-any-text/sat-3l-sm | no disponible (3 capas) | no disponible | 85 | MIT | PyTorch |
| Modelos SaT de mayor tamano (familia sat) | no disponible | no disponible | 85 | MIT | PyTorch |

La alternativa directa es el modelo base en PyTorch, con mayor tamaño (816 MB en precisión completa) y sin la restricción de plataforma Apple, pero sin la ventaja de despliegue nativo en Core ML. No se dispone de datos de benchmarks comparativos entre las variantes de la familia SaT en la información proporcionada.

## Limitaciones y advertencias

- Ventana fija de 128 tokens por inferencia: los textos más largos requieren troceado y gestión manual de los límites entre ventanas.
- La cuantización int8 introduce divergencias medibles: 10 de 502 finales de oración difieren del modelo completo en la prueba documentada.
- La cuantización a media precisión falló en la conversión (no detectó ningún final de oración); no debe intentarse como alternativa.
- Dependencia de plataforma: el .mlpackage solo se ejecuta en macOS 15 o posterior; no es portable a otros sistemas.
- Es un modelo discriminativo: no genera texto, no razona y no soporta agentes ni tool calling; usarlo fuera de la segmentación carece de sentido.
- Riesgo de error en idiomas con escrituras sin espacios o convenciones oracionales atípicas; el umbral óptimo puede variar por dominio e idioma.
- La licencia MIT permite uso comercial, pero se recomienda conservar la atribución a los autores originales (Frohmann, Sterner, Vulić, Minixhofer, Schedl) y a XLM-RoBERTa como base.
- El repositorio registra 10 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aidsoid/sat-3l-sm-CoreML-int8
- Modelo base: https://huggingface.co/segment-any-text/sat-3l-sm
- Paper Segment any Text: https://arxiv.org/abs/2406.16678
- Repositorio wtpsplit: https://github.com/segment-any-text/wtpsplit
- Vocabulario XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
