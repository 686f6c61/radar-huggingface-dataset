# loom-ai-org/hubert-large-ls960-ft-loom

## Resumen

HuBERT Large (LS960 fine-tuned) es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Meta AI y exportado al ecosistema loom.cpp por el usuario loom-ai-org. Se trata de un transformer de 315 millones de parámetros entrenado con el objetivo CTC (Connectionist Temporal Classification) sobre el corpus LibriSpeech de 960 horas, y esta exportación empaqueta los pesos originales sin modificar en un único fichero GGUF autodescriptivo que incluye las topologías del grafo, el tokenizador y el script de control necesarios para su ejecución.

La relevancia de esta ficha no reside en el modelo base, ampliamente conocido desde 2021, sino en el formato de distribución: loom.cpp propone un contenedor GGUF que transporta no solo los pesos sino también la lógica de inferencia específica del modelo, de modo que el runtime no necesita código ad-hoc por arquitectura. El modelo está pensado exclusivamente para inglés, decodifica mediante CTC y no emite marcas de tiempo por token, por lo que los segmentos devueltos cubren el clip completo.

Con 51 descargas y ninguna interacción social, el repositorio es de nicho y su interés es principalmente técnico: sirve como referencia de cómo se empaqueta un modelo acústico clásico en el formato loom y de qué garantías (y limitaciones) ofrece esa integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer HuBERT (encoder convolucional + transformer, cabeza CTC) |
| Parametros totales | 315.466.786 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo acústico; ventana de entrada definida por el driver, no documentada en la información disponible) |
| Tipos de cuantizacion | no disponible (el repo distribuye un GGUF; no se detallan variantes de cuantización) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exportado con loom-exporter); modelo base original en safetensors/PyTorch |
| Tamano del repo | 2,5 GB |
| Frecuencia de muestreo de entrada | 16 kHz, mono, float |
| Libreria de inferencia | loom-py-rt (PyPI), motor loom.cpp |

## Arquitectura y entrenamiento

El modelo base `facebook/hubert-large-ls960-ft` es un HuBERT Large: un extractor de características convolucional seguido de un encoder transformer de 24 capas y dimensión oculta 1024, con aproximadamente 315 millones de parámetros. HuBERT se preentrena de forma auto-supervisada prediciendo unidades discretas obtenidas por clustering de características MFCC y luego de representaciones intermedias; el ajuste fino sobre LibriSpeech (960 horas de audio inglés leído) añade una cabeza CTC que mapea las representaciones del encoder a caracteres. La exportación a loom.cpp no altera los pesos, según declara la model card.

La innovación de esta distribución es de empaquetado, no de modelado: el GGUF es autodescriptivo e incorpora las topologías del grafo, el tokenizador (si lo hubiera) y el script de control que implementa el preprocesado de audio, el windowing y el ensamblado de la salida. El runtime `loom-py` expone una API de alto nivel (`model.speech2text.infer`) y una puerta de bajo nivel (`model.infer`) que pasa los argumentos directamente al driver embebido. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de LibriSpeech 960, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo CTC de ASR).

## Capacidades

- Reconocimiento de voz a texto en inglés sobre audio mono a 16 kHz, con salida CTC.
- Inferencia por lotes sobre un clip completo mediante `model.speech2text.infer(audio, timestamps=True)`.
- Inferencia en streaming: `model.speech2text.stream()` permite empujar audio por fragmentos y leer la transcripción incremental; `update.revised` indica si el texto previo se ha corregido y `finish()` decodifica el resto.
- Soporte de marcas de tiempo a nivel de segmento, aunque el modelo no emite tokens de timestamp: `segments` devuelve un único intervalo que cubre todo el clip y `result.timestamped` es `False`.
- Modelo monolingüe: no acepta argumento `language=`; si se pasa, emite un aviso y lo ignora.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de salida ni modo thinking.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo procesa audio de 16 kHz y devuelve texto plano; su tamaño de 315 M permite ejecutarlo en CPU o GPU modesta para transcripciones por lotes de grabaciones corporativas.
- Subtitulado automático de material audiovisual en inglés: útil como primer paso de un pipeline que luego alinea el texto con el vídeo mediante herramientas externas, dado que el modelo no proporciona timestamps fiables por token.
- Dictado en aplicaciones de escritorio: la API de streaming permite alimentar audio desde micrófono en fragmentos de un segundo y mostrar la transcripción a medida que crece, con correcciones incrementales cuando `update.revised` es verdadero.
- Indexación y búsqueda de archivos de audio: transcripción masiva de un repositorio de grabaciones para construir un índice textual consultable, aprovechando el bajo coste de inferencia de un modelo de 315 M.
- Preprocesado para pipelines de NLP: convertir entrevistas, llamadas o podcasts en inglés a texto para su posterior análisis de sentimiento, extracción de entidades o resumen con un LLM.
- Evaluación y prototipado de runtimes: sirve como banco de pruebas para validar la integración de loom.cpp con modelos acústicos y comparar su salida frente a implementaciones de referencia en PyTorch.
- Transcripción embebida en entornos con recursos limitados: al distribuirse como un único GGUF de 2,5 GB, puede desplegarse sin gestor de modelos ni dependencias de framework pesadas, siempre que se use el runtime loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER sobre LibriSpeech test-clean/test-other ni comparaciones con otras implementaciones, y la búsqueda web no aporta datos del repositorio.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 2,5 GB, lo que sugiere pesos en precisión reducida; en FP32 los 315 M de parámetros ocuparían aproximadamente 1,26 GB, por lo que la huella en memoria es modesta en cualquier caso. No se detalla la cuantización exacta del GGUF distribuido.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia cómoda. Para lotes grandes, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada de los últimos años, e incluso en CPU para transcripciones por lotes con latencia aceptable.
- Opciones de despliegue: el runtime oficial es `loom-py` (`pip install -U "loom-py-rt[hub]>=1.0.0"`) sobre el motor loom.cpp. No se documenta soporte para vLLM, llama.cpp estándar, Ollama o TGI, ya que el GGUF incluye un driver propio que esos motores no interpretarían.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| hubert-large-ls960-ft-loom (este) | 315 M | audio 16 kHz, ventana definida por driver | en | Apache 2.0 | GGUF loom | Exportación loom.cpp con driver embebido |
| facebook/hubert-large-ls960-ft | 315 M | audio 16 kHz | en | Apache 2.0 | safetensors / PyTorch | Modelo base original, requiere transformers |
| facebook/wav2vec2-large-960h | 317 M | audio 16 kHz | en | Apache 2.0 | safetensors / PyTorch | Alternativa CTC clásica sobre LibriSpeech 960 |
| openai/whisper-large-v3 | 1.550 M | audio 16 kHz, ventanas de 30 s | multilingüe | MIT | safetensors / PyTorch | Mayor tamaño, multilingüe, timestamps nativos |

La comparación de rendimiento (WER) entre estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe inglés: no procesa otros idiomas y el argumento `language=` se ignora con un aviso.
- Sin timestamps reales: el modelo no emite tokens de timestamp, por lo que `result.timestamped` es `False` y los segmentos devueltos no reflejan fronteras elegidas por el modelo; no deben usarse como límites fiables en producción.
- Dependencia del runtime loom: el GGUF incorpora un driver propio y no es portable a llama.cpp, Ollama, vLLM ni TGI; migrar a otro motor exige volver al modelo base en PyTorch.
- Riesgo de alucinación en ASR: como todo modelo CTC entrenado sobre lectura, puede producir texto plausible en tramos con ruido, acentos no vistos o audio musical; la salida no incluye puntuación ni mayúsculas más allá de lo aprendido en LibriSpeech.
- Sesgos de dominio: el entrenamiento sobre LibriSpeech (audiolibros en inglés) infrarepresenta habla espontánea, acentos no nativos, jerga y audio telefónico de baja calidad.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de atribución del modelo base de Meta.
- Madurez del ecosistema: 51 descargas y cero likes indican poca validación comunitaria; el proyecto loom es reciente y la API puede cambiar entre versiones menores.
- Fecha de creación del repositorio (2026-09-17) posterior a la fecha de la información de referencia; verificar la vigencia de los enlaces antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-ai-org/hubert-large-ls960-ft-loom
- Modelo base: https://huggingface.co/facebook/hubert-large-ls960-ft
- Runtime loom-py: https://github.com/loom-ai-org/loom-py
- Motor loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Paquete PyPI: https://pypi.org/project/loom-py-rt/
