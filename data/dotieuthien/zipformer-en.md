# dotieuthien/zipformer-en

## Resumen

Zipformer-en es un modelo de reconocimiento automatico del habla (ASR) de tipo transducer, desarrollado originalmente por el equipo de k2-fsa / icefall y redistribuido en este repositorio por el usuario dotieuthien. El modelo implementa la arquitectura Zipformer2 como codificador, un decodificador sin estado y un joiner RNN-T, lo que lo situa en la familia de modelos transducer (tambien llamados RNN-T) para transcripcion de voz a texto. Con 65.035.994 parametros y un tamano de repositorio de 0,3 GB, es un modelo compacto pensado para inferencia offline de enunciados completos.

El modelo fue entrenado sobre LibriSpeech, un corpus de 960 horas de audio en ingles, y produce como salida 500 tokens BPE. La entrada es un vector de caracteristicas fbank de Kaldi de 80 dimensiones a 16 kHz. Su relevancia actual radica en que ofrece una alternativa ligera y de codigo abierto (Apache-2.0) para pipelines de ASR en ingles, con pesos en formato safetensors y compatibilidad con el ecosistema k2/icefall, lo que facilita su integracion en entornos de investigacion y produccion con requisitos de recursos moderados.

Este repositorio concreto redistribuye los pesos originales sin modificaciones (salvo la omision de tensores exclusivos de entrenamiento) y anade un `config.json` con los ajustes de arquitectura, fbank y tokens, ademas del modelo SentencePiece. Es, por tanto, una version empaquetada y lista para cargar del checkpoint original de icefall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 encoder + stateless decoder + joiner (RNN-T / transducer) |
| Parametros totales | 65.035.994 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa el enunciado completo de una vez, sin ventana fija documentada) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32, 739 tensores) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer, una variante de codificador transformer disenada para ASR que emplea atencion con sesgo relativo y una estructura de downsampling por etapas, lo que reduce el coste computacional frente a transformers convencionales. Sobre ese codificador se monta un decodificador sin estado (stateless) y un joiner que combina las representaciones del codificador y del decodificador para producir la distribucion sobre los 500 tokens BPE. El modo de decodificacion es offline: se procesa el enunciado completo de una vez, no en streaming.

El entrenamiento se realizo sobre LibriSpeech (960 horas de audio en ingles) por parte del equipo de k2-fsa / icefall. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset mas alla de LibriSpeech, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). La innovacion tecnica principal es la propia arquitectura Zipformer2, que combina eficiencia computacional con calidad de transcripcion, y el uso del framework k2 para grafos de decodificacion con transductores. Los tensores `simple_am_proj` y `simple_lm_proj`, usados solo en entrenamiento, se han omitido en esta redistribucion.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio de 16 kHz con caracteristicas fbank de 80 dimensiones.
- Transcripcion offline de enunciados completos (whole-utterance), adecuada para ficheros de audio ya grabados.
- Salida en 500 tokens BPE mediante modelo SentencePiece incluido.
- Decodificacion con grafos k2 (transducer / RNN-T), incluyendo posibles modos de decodificacion con y sin LM externo segun la configuracion de icefall.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de ASR.
- No dispone de capacidades multimodales (vision, audio mas alla de la transcripcion) ni de modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo procesa el audio completo de una reunion grabada y devuelve la transcripcion en ingles, aprovechando su naturaleza offline para maximizar la calidad al disponer de todo el contexto del enunciado.
- Generacion de subtitulos para contenido audiovisual en ingles: se puede integrar en un pipeline que extraiga audio, calcule fbank y ejecute el modelo para producir subtitulos, con un coste de recursos bajo (0,3 GB de pesos).
- Investigacion en ASR con k2/icefall: sirve como checkpoint de referencia para experimentos de decodificacion transducer, comparacion de tecnicas de decoding o fine-tuning sobre dominios especificos.
- Prototipado rapido de asistentes de voz en ingles: al ser un modelo compacto, permite desplegar un servicio de transcripcion en una sola GPU consumer para demos y pruebas de concepto.
- Indexacion y busqueda de archivos de audio: transcribir grandes volumenes de grabaciones en ingles para hacerlas buscables por texto, aprovechando el bajo coste de inferencia del modelo.
- Evaluacion comparativa de arquitecturas ASR: util como baseline ligero frente a modelos mas grandes en estudios de relacion calidad/recursos.
- Preprocesamiento para pipelines de NLP: convertir audio en ingles a texto antes de tareas posteriores de analisis, resumen o clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 65 M de parametros ocupan aproximadamente 0,26 GB, por lo que cabe holgadamente en cualquier GPU con 2 GB o mas; con cuantizacion a float16 o int8 el consumo seria aun menor (no se documentan pesos cuantizados oficiales).
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes o baja latencia se recomiendan A100, H100 o RTX 4090, aunque el modelo no las requiere.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1060 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: el ecosistema nativo es k2/icefall (scripts de decodificacion con k2); no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zipformer-en (este) | 65,0 M | Enunciado completo, fbank 80 dim, 16 kHz | Ingles | Apache-2.0 | Hugging Face (k2) |
| Whisper small | ~244 M | Ventana de 30 s | Multilingue | MIT | Hugging Face / OpenAI |
| Wav2Vec2 base (ASR) | ~95 M | Audio completo (con pooling) | Ingles (segun checkpoint) | Apache-2.0 / MIT (variable) | Hugging Face |

La comparativa se ofrece a titulo orientativo de categoria (ASR en ingles de tamano pequeno-medio); los datos de rendimiento de los modelos alternativos no se han verificado en la informacion disponible y no se incluyen cifras de benchmarks.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Entrenado exclusivamente sobre LibriSpeech (audio de lectura), por lo que puede degradarse en dominios con ruido, acentos marcados o habla espontanea.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio de baja calidad.
- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta tool calling; no debe usarse para tareas fuera de ASR.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la procedencia y los terminos del checkpoint original de icefall.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria; conviene probar el modelo antes de usarlo en produccion.
- No se documentan pesos cuantizados oficiales ni soporte para frameworks de inferencia de alto rendimiento distintos de k2/icefall.

## Enlaces

- Hugging Face: https://huggingface.co/dotieuthien/zipformer-en
- Checkpoint original: https://huggingface.co/Zengwei/icefall-asr-librispeech-zipformer-2023-05-15
- Repositorio icefall (k2-fsa): https://github.com/k2-fsa/icefall
- Framework k2: https://github.com/k2-fsa/k2
