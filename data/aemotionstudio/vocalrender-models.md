# AEmotionStudio/vocalrender-models

## Resumen

VocalRender es un modelo de síntesis de voz cantada (singing voice synthesis, SVS) condicionado por partitura, desarrollado originalmente por el usuario pymaster y redistribuido en este repositorio por AEmotionStudio como espejo para el sistema de descarga bajo demanda de la DAW Mæstræa. El modelo parte de openbmb/VoxCPM2, un modelo base de voz de openbmb, y se ha afinado para generar voces cantadas a partir de una representación de partitura en lugar de texto plano, lo que lo sitúa en la categoría de modelos de síntesis musical y no en la de TTS conversacional.

El repositorio incluye dos variantes: `base/`, el checkpoint VocalRender entrenado con preentrenamiento sintético y afinado sobre el corpus CrawlSinger-OS, y `pro/`, una versión VocalRender-Pro entrenada durante más tiempo sobre el corpus real de canto CrawlSinger, de mayor tamaño. Cada variante se distribuye con pesos en safetensors (bf16, convertidos desde la release original en fp32), un autoencoder de audio (`audiovae.safetensors`, fp32, convertido desde `audiovae.pth`), tokenizer y ficheros de configuración.

La relevancia actual del modelo es doble: por un lado, cubre un nicho poco poblado como es la síntesis de canto condicionada por partitura con licencia permisiva; por otro, arrastra una advertencia de licencia importante, ya que el autor original relicenció las descargas posteriores a CC BY-NC-SA 4.0 alegando datos de entrenamiento no comerciales, mientras que esta copia concreta se redistribuye bajo Apache-2.0 por haber sido capturada antes del cambio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de openbmb/VoxCPM2; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (copia capturada el 2026-08-29 de la revision c2ba9d06); el upstream relicenció a CC BY-NC-SA 4.0 el 2026-12-09 |
| Formato de pesos | safetensors (modelo y audiovae), tokenizer y ficheros de config |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo único verificable es que se trata de un fine-tune de openbmb/VoxCPM2, un modelo base de voz, y que la tarea objetivo es la síntesis de voz cantada condicionada por partitura. El pipeline declarado en los tags es `singing-voice-synthesis` con condicionamiento por score, lo que implica que la entrada no es texto libre sino una representación musical (notas, duración, posiblemente letra alineada), aunque el formato exacto de esa representación no se documenta en el repositorio.

En cuanto a datos, la model card distingue dos regímenes de entrenamiento: la variante `base` combina preentrenamiento sobre datos sintéticos con un afinado sobre CrawlSinger-OS, mientras que `pro` se entrena durante más tiempo sobre el corpus CrawlSinger de canto real, de mayor tamaño. No se especifican número de tokens, horas de audio, composición del dataset ni si hubo etapas de RLHF o DPO. El autoencoder de audio se distribuye por separado en fp32, lo que sugiere una arquitectura de dos etapas (modelo acústico más decoder de audio), habitual en síntesis de voz, pero es una inferencia y no un dato confirmado por el autor.

## Capacidades

- Síntesis de voz cantada condicionada por partitura: genera audio de canto a partir de una representación musical, no de texto plano.
- Dos variantes con distinto equilibrio: `base` (preentrenamiento sintético más afinado CrawlSinger-OS) y `pro` (entrenamiento más largo sobre canto real).
- Generación de audio mediante un autoencoder dedicado (`audiovae`), distribuido en fp32.
- Integración prevista en un flujo de DAW: el repositorio existe para el sistema de descarga bajo demanda de Mæstræa.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplicable según la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio de entrada: no disponibles.

## Casos de uso

- Producción musical asistida en DAW: el modelo se integra en Mæstræa como descarga bajo demanda para generar pistas vocales preliminares (demos) a partir de una partitura ya compuesta en el secuenciador, evitando contratar un vocalista para cada iteración de maqueta.
- Previsualización de arreglos corales: al estar condicionado por partitura, permite renderizar cada cuerda por separado y comprobar el empaste antes de grabar voces reales.
- Composición de bibliotecas de producción musical: generación de locuciones cantadas para stock musical o música de catálogo donde no se requiere un intérprete humano identificable.
- Prototipado rápido en investigación sobre SVS: al publicarse pesos en safetensors con tokenizer y configuración, sirve como punto de partida reproducible para experimentos de condicionamiento por score.
- Doblaje y localización de canciones en fase de prueba: generar una versión cantada de referencia para validar sincronía y métrica antes de encargar la versión final a intérpretes.
- Educación musical y práctica de transcripción: renderizar una partitura para escuchar cómo suena una línea melódica con timbre vocal, útil en herramientas de aprendizaje de armonía o contrapunto.
- Integración en pipelines de generación musical por lotes: el formato safetensors y la separación entre modelo y autoencoder facilitan el despliegue en servidores con carga por etapas, aunque no hay datos publicados de throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 9,5 GB e incluye dos variantes más el autoencoder, por lo que una sola variante en bf16 requiere bastante menos espacio en disco que el total, pero no se publica el número de parámetros ni la VRAM pico.
- GPU recomendadas: no disponibles. Sin datos de tamaño de parámetros no es posible determinar si cabe en GPU de consumo.
- Compatibilidad con GPU de consumo: no determinable con la información disponible.
- Opciones de despliegue: no se documentan. Los pesos están en safetensors, lo que permite cargarlos con librerías estándar de PyTorch/Hugging Face, pero no hay instrucciones de inferencia, scripts de ejemplo ni soporte declarado para vLLM, llama.cpp, Ollama o TGI (este último, además, está orientado a modelos de lenguaje, no a SVS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VocalRender (este repo) | no disponible | no disponible | SVS condicionada por partitura | Apache-2.0 en esta copia; upstream CC BY-NC-SA 4.0 desde 2026-12-09 | Hugging Face (espejo) |
| openbmb/VoxCPM2 | no disponible | no disponible | Modelo base de voz | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de SVS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de otros modelos de síntesis de canto comparables en la información proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Ambigüedad de licencia crítica: esta copia se distribuye bajo Apache-2.0 por haber sido capturada el 2026-08-29 (revisión c2ba9d06), pero el autor original relicenció las descargas posteriores el 2026-12-09 a CC BY-NC-SA 4.0 citando datos de entrenamiento no comerciales (GTSinger, M4Singer). Para uso comercial es imprescindible verificar la procedencia y obtener asesoramiento propio.
- Trazabilidad: el repositorio es un espejo de terceros, no la fuente original; conviene contrastar los digests sha256 de origen y salida que se mencionan en el fichero NOTICE.
- Datos de entrenamiento parcialmente no comerciales: el propio autor original justifica el relicenciamiento por el uso de corpus como GTSinger y M4Singer, lo que afecta a la seguridad jurídica incluso si los pesos se obtuvieron antes del cambio.
- Ausencia total de documentación técnica: no hay número de parámetros, arquitectura, contexto, idiomas ni instrucciones de inferencia, lo que dificulta la reproducibilidad y la planificación de despliegue.
- Riesgo de alucinación y artefactos de audio: no hay evaluación publicada de calidad, inteligibilidad ni naturalidad; en SVS es habitual encontrar problemas de afinación, dicción y estabilidad en notas largas, pero no se documenta nada al respecto.
- Idiomas no declarados: se desconoce qué lenguas cubre el corpus de canto (CrawlSinger y CrawlSinger-OS), lo que limita su uso fuera del ámbito lingüístico entrenado.
- Sin métricas de rendimiento ni benchmarks: no es posible comparar objetivamente con alternativas ni estimar latencia en producción.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- Riesgo de suplantación de voz: como todo modelo de síntesis vocal, puede emplearse para generar canto con timbres que imiten intérpretes reales; requiere controles de consentimiento y etiquetado de contenido sintético.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AEmotionStudio/vocalrender-models
- Repositorio upstream original: https://huggingface.co/pymaster/VocalRender
- Revisión upstream capturada: https://huggingface.co/pymaster/VocalRender/tree/c2ba9d06
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
