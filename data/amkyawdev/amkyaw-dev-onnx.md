# amkyawdev/amkyaw-dev-onnx

## Resumen

amkyaw-dev-onnx es un conjunto de cuatro voces de sintesis de voz (text-to-speech) en birmano, empaquetadas como modelos VITS en formato ONNX de archivo unico. Lo desarrolla el usuario amkyawdev mediante fine-tuning de `facebook/mms-tts-mya` (VITS, 36,3 M de parametros) sobre 288 enunciados por hablante del dataset `amkyawdev/amkyaw-dev-dataset`. Cada archivo `.onnx` acepta texto en birmano y devuelve una forma de onda mono a 16 kHz, sin necesidad de tokenizador ni framework de inferencia mas alla de `onnxruntime` y `numpy`.

La relevancia practica del proyecto esta en la simplicidad de despliegue: cada voz ocupa 109 MB y se compone de un par `.onnx` + `.json` (vocabulario de caracteres, frecuencia de muestreo e id de blank) que puede copiarse a cualquier entorno. El modelo base esta congelado en su codificador de texto y predictor de duracion, de modo que la prosodia y el ritmo proceden del modelo original de Meta y solo se reentrenan decoder, flow y codificador posterior.

El proyecto es de nicho y de baja adopcion (25 descargas, 0 likes en el momento de la consulta), con licencia mixta derivada de un modelo base no comercial. Su utilidad principal es la generacion de audio en birmano en entornos con recursos limitados o sin acceso a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (codificador de texto, predictor estocastico de duracion, flow, decoder HiFi-GAN) |
| Parametros totales | 36,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la duracion de entrada no esta acotada explicitamente) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en fp32; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | birmano (`my`) |
| Licencia | mixta: modelo base CC-BY-NC-4.0, codigo MIT, datos con licencias propias |
| Formato de pesos | ONNX (un archivo `.onnx` por voz, acompanado de un `.json` de metadatos) |

Datos adicionales: frecuencia de muestreo de 16 000 Hz, salida mono en `float32` determinista, tamano de 109 MB por voz y 0,4 GB para el repositorio completo. Runtime: `onnxruntime` + `numpy` (+ `soundfile` para guardar WAV).

## Arquitectura y entrenamiento

La arquitectura es VITS, un modelo generativo adversario condicionado por texto que combina un codificador de texto, un predictor estocastico de duracion, un flujo normalizador y un decoder HiFi-GAN. El fine-tuning emplea el objetivo VITS original: perdida mel L1 con peso 45, termino KL, verosimilitud negativa del predictor estocastico de duracion y perdida adversaria LSGAN con feature matching frente a discriminadores MPD (periodos 2/3/5/7/11) y MSD (3 escalas). El codificador de texto y el predictor de duracion permanecen congelados para conservar el timing y la prosodia del modelo base; se entrenan decoder, flow y codificador posterior.

El entrenamiento usa AdamW con learning rate 1e-4 para generador y discriminador, batch de 4, recortes de 6 s, precision fp16 y 20 epocas, aproximadamente 45 minutos por voz en una unica GPU T4. Los datos son 288 enunciados por hablante, con fuentes a 44,1 kHz remuestreadas a 16 kHz y normalizadas en pico a 0,95. La exportacion se realiza con `torch.onnx.export` poniendo a cero las escalas de ruido, lo que produce salida determinista y longitud de texto dinamica. Las cuatro voces incluidas son Hein (masculina, 10,5 min de audio), Hazel (femenina, 14,6 min), yadanar (femenina, 32,4 min) y nway_nway (femenina, 25,8 min).

## Capacidades

- Sintesis de voz en birmano a partir de texto, con salida de forma de onda a 16 kHz.
- Cuatro voces preentrenadas: una masculina (Hein) y tres femeninas (Hazel, yadanar, nway_nway).
- Inferencia determinista con `onnxruntime` y `numpy`, sin dependencia de PyTorch en tiempo de ejecucion.
- API Python minima en `runtime/vits_tts.py`: carga del modelo, sintesis a array, guardado a WAV, obtencion de ids de tokens y acceso a metadatos.
- Vocabulario a nivel de caracter en escritura birmana; la puntuacion y los caracteres latinos fuera del vocabulario se descartan.
- Opcion de realce tonal: `brighten=6.0` aplica un shelf alto de +6 dB por encima de ~1,2 kHz, porque el modelo base tiene respuesta apagada en agudos; `brighten=0` devuelve la salida cruda.
- No soporta cambio de hablante dentro de un mismo archivo, clonacion de voz, SSML, control de prosodia ni code-switching.

## Casos de uso

- Lectura de contenido en birmano para aplicaciones moviles: el modelo se integra con `onnxruntime` en Android o iOS sin stack de PyTorch, y su tamano de 109 MB por voz permite empaquetar una o dos voces dentro de la aplicacion.
- Audiolibros y boletines breves en birmano: con 16 kHz y salida determinista, es adecuado para narraciones de noticias o articulos donde no se exige calidad de estudio y se prioriza el coste de inferencia.
- Sistemas de anuncios y avisos en comercios o transporte: la API de dos llamadas (`VitsOnnx(path)` y `.save()`) permite generar avisos cortos en un script de servidor sin GPU, ya que el modelo es lo bastante pequeno para ejecutarse en CPU.
- Prototipado de interfaces de voz para investigacion en lenguas de bajos recursos: sirve como linea base reproducible en birmano con cuatro hablantes y pesos ONNX de facil inspeccion.
- Generacion de datos sinteticos de audio para entrenar o evaluar sistemas ASR en birmano, siempre que la licencia no comercial del modelo base sea compatible con el uso previsto.
- Accesibilidad en entornos sin conectividad: al ser un par de archivos autocontenido, puede desplegarse en dispositivos aislados para leer texto en birmano a personas con discapacidad visual.
- Evaluacion comparativa de vocoders: el codigo de entrenamiento y el procedimiento de exportacion permiten reproducir el fine-tuning sobre otros hablantes del mismo dataset y comparar el efecto del realce tonal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye muestras de audio (`samples/hazel_intro.wav` y `samples/yadanar_intro.wav`) como unica evidencia cualitativa, sin metricas MOS, WER de ASR inverso ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 36,3 M de parametros en fp32 (unos 145 MB de pesos) la huella es minima y cabe con holgura en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican; el autor reporta que el entrenamiento de cada voz se completo en una unica T4 en ~45 minutos, lo que da una referencia del orden de magnitud.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta con soporte de `onnxruntime` (incluidas GTX y RTX de gama baja), y tambien en CPU.
- Opciones de despliegue: `onnxruntime` (Python, C++, Java, C#, movil) con `numpy`; `soundfile` solo para escribir WAV. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amkyaw-dev-onnx (este) | 36,3 M | texto de longitud dinamica, birmano | audio 16 kHz, 4 voces | mixta (base CC-BY-NC-4.0) | ONNX, 0,4 GB repo |
| facebook/mms-tts-mya | 36,3 M | texto, birmano | audio 16 kHz, 1 voz | CC-BY-NC-4.0 | PyTorch/transformers |
| Otros modelos TTS multilingues (p. ej. XTTS, MMS-TTS de otros idiomas) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo base: amkyaw-dev-onnx anade cuatro voces fine-tuneadas y exportacion ONNX determinista, a costa de heredar la licencia no comercial y de perder la flexibilidad de un modelo multilingue.

## Limitaciones y advertencias

- Salida a 16 kHz: la calidad esta acotada por el vocoder del modelo base y no alcanza calidad de estudio.
- Una sola voz por archivo: sin cambio de hablante, sin clonacion, sin SSML ni control de prosodia.
- Sin code-switching: solo escritura birmana; los caracteres latinos y los numeros se descartan antes de la sintesis, por lo que hay que transliterar manualmente.
- Entrenamiento con 10 a 33 minutos de audio por hablante: las palabras poco frecuentes y las frases largas pueden derivar en errores de pronunciacion o de ritmo.
- Riesgo de alucinacion acustica: como todo modelo generativo, puede producir artefactos o pronunciaciones incorrectas en entradas fuera de distribucion; no hay mecanismo de confianza.
- Licencia: el modelo base `facebook/mms-tts-mya` es CC-BY-NC-4.0 (no comercial). Cualquier uso comercial requiere revisar esa licencia y las de los datasets de audio (MIG corpus y `amkyawdev/zero-vc-lite`), que el autor no detalla en profundidad.
- Adopcion muy baja (25 descargas, 0 likes) y sin validacion externa publicada: no hay benchmarks ni evaluaciones independientes que respalden la calidad.
- El realce tonal por defecto (`brighten=6.0`) es una correccion heuristica aplicada fuera del modelo; conviene evaluar si introduce artefactos en el dominio de la frecuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amkyawdev/amkyaw-dev-onnx
- Modelo base: https://huggingface.co/facebook/mms-tts-mya
- Dataset de entrenamiento: https://huggingface.co/datasets/amkyawdev/amkyaw-dev-dataset
- Codigo de entrenamiento VITS: https://huggingface.co/datasets/amkyawdev/amkyaw-vits-code
- Dataset zero-vc-lite: https://huggingface.co/datasets/amkyawdev/zero-vc-lite
- Muestra de audio (Hazel): https://huggingface.co/amkyawdev/amkyaw-dev-onnx/resolve/main/samples/hazel_intro.wav
- Muestra de audio (yadanar): https://huggingface.co/amkyawdev/amkyaw-dev-onnx/resolve/main/samples/yadanar_intro.wav
