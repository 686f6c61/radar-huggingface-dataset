# Chingkheinganba/meiteilon-tts-web

## Resumen

MeiteiLon TTS es un sistema de síntesis de voz (text-to-speech) para el idioma manipuri (meitei), escrito en la variante de escritura Meitei Mayek y etiquetado con el código de idioma `mni`. Lo desarrolla Chingkheinganba y se distribuye como un conjunto de grafos ONNX pensados para ejecutarse en el navegador mediante ONNX Runtime Web, lo que permite generar audio en cliente sin depender de un servidor de inferencia.

La arquitectura combina un frontal de texto propio (normalizador de Meitei Mayek, segmentador de sílabas y tokenizador implementados en JavaScript), un modelo de duraciones y estados de token (`text.onnx`), un modelo de contorno de tono (`prosody.onnx`), un decodificador de mel por flow matching con un paso de Euler y guidance libre de clasificador (`flow.onnx`), y un vocodificador NVIDIA BigVGAN v2 a 24 kHz y 100 bandas (`vocoder.onnx`).

Su relevancia radica en dos factores: cubre un idioma de bajos recursos con muy pocas alternativas de TTS publicadas, y lo hace con un formato (ONNX float16 consumido como float32) y un tamaño de repositorio de 0,3 GB que lo hacen desplegable en navegador y en equipos de gama media. El modelo corresponde a la ejecución de ajuste ("polish run") con cabezas reajustadas en el paso 150k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en cuatro grafos ONNX: modelo de duraciones/estados de token, modelo de prosodia (contornos de tono por sílaba), decodificador de mel por flow matching (un paso de Euler con classifier-free guidance) y vocodificador BigVGAN v2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz, no de contexto largo) |
| Tipos de cuantizacion | Pesos almacenados en float16 y consumidos como float32; no se documentan otras cuantizaciones |
| Idiomas soportados | manipuri / meitei (`mni`), escritura Meitei Mayek |
| Licencia | no disponible |
| Formato de pesos | ONNX (`text.onnx`, `prosody.onnx`, `flow.onnx`, `vocoder.onnx`) más `meta.json` con voces, estilos, ajustes de muestreo, estadísticas de mel, símbolos de token y hashes |

## Arquitectura y entrenamiento

El sistema se organiza como una cadena de cuatro grafos ONNX orquestados desde JavaScript. `text.onnx` recibe tokens, voz, estilo y velocidad y produce duraciones de token, pausas de frase y estados de token. `prosody.onnx` genera contornos de tono por sílaba a partir del flujo de prosodia y ruido como entrada, y emite la condición por fotograma para el decodificador. `flow.onnx` ejecuta un único paso de Euler del decodificador de mel por flow matching con classifier-free guidance. Por último, `vocoder.onnx` convierte el log mel en forma de onda mediante NVIDIA BigVGAN v2 a 24 kHz y 100 bandas. El frontal de texto (normalizador de Meitei Mayek, analizador de sílabas y tokenizador) y el bucle entre grafos residen en `web/frontend.js` y `web/engine.js` del repositorio de GitHub, y el script `meiteilon/web_export.py` genera los ficheros y los verifica contra la implementación en PyTorch.

Los datos de entrenamiento citados son el conjunto AI4Bharat Rasa (licencia CC BY 4.0) y, para el componente de lenguaje MeiteiLon-BERT, la Wikipedia en manipuri (CC BY-SA). El vocodificador procede de NVIDIA BigVGAN v2 (MIT). No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. La model card indica que los pesos corresponden a la ejecución de ajuste con cabezas reajustadas en el paso 150k, sin más detalle sobre el procedimiento.

## Capacidades

- Síntesis de voz a partir de texto en manipuri con escritura Meitei Mayek, con salida de audio a 24 kHz.
- Control de voz y estilo: el grafo de texto acepta identificadores de voz y estilo, además de un parámetro de velocidad.
- Control de prosodia: el modelo de prosodia genera contornos de tono por sílaba y pausas de frase, con ruido como entrada para variación.
- Generación de mel mediante flow matching con classifier-free guidance en un solo paso de Euler, lo que reduce el coste de inferencia.
- Ejecución en navegador mediante ONNX Runtime Web, sin servidor de inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Lectura de contenido web en manipuri: integración del pipeline ONNX en una página con ONNX Runtime Web para leer artículos o avisos en Meitei Mayek en el propio navegador, sin enviar texto a un servidor.
- Accesibilidad para personas con discapacidad visual: conversión de texto en manipuri a voz en aplicaciones de lectura de pantalla o asistentes locales, aprovechando que el modelo se ejecuta en cliente.
- Aplicaciones educativas de aprendizaje del idioma: reproducción de palabras, frases y ejercicios con control de velocidad, útil para practicar pronunciación y prosodia.
- Señalización y anuncios en espacios públicos: generación de avisos de voz pregrabados en manipuri para transporte, comercio o administración local, con voces y estilos seleccionables.
- Contenido audiovisual de bajos recursos: doblaje o locución de vídeos cortos y materiales divulgativos en manipuri, donde la oferta de voces comerciales es escasa.
- Integración en asistentes de voz locales: uso del modelo como módulo TTS en un asistente que ya disponga de ASR y NLU para manipuri, con el pipeline ejecutándose en el dispositivo.
- Prototipado de investigación en idiomas de bajos recursos: base para experimentos de prosodia, estilos y ajuste fino sobre un pipeline TTS ya exportado y verificado frente a PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,3 GB, lo que da una cota superior del espacio en disco necesario para los cuatro grafos ONNX y `meta.json`.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño en disco (0,3 GB en float16) y el consumo en float32, el pico de memoria debería situarse en el orden de 1 GB o menos, aunque no se documenta una medición.
- GPU recomendadas: no se especifican. El destino principal es la ejecución en navegador con ONNX Runtime Web, que puede usar WebGPU o WebAssembly según el navegador.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no hay datos publicados de pruebas en tarjetas concretas.
- Opciones de despliegue: ONNX Runtime Web en navegador; ONNX Runtime en servidor o escritorio; el repositorio de GitHub incluye el frontal y el motor en JavaScript. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada. Como referencia cualitativa, el ecosistema TTS multilingüe incluye sistemas como XTTS de Coqui o MMS-TTS de Meta, pero no se han encontrado en la búsqueda datos que permitan comparar parámetros, contexto, rendimiento o licencia con MeiteiLon TTS para el idioma manipuri.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeiteiLon TTS (ONNX) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Conviene contactar con el autor antes de desplegarlo en producción.
- El modelo está especializado exclusivamente en manipuri con escritura Meitei Mayek; no se documenta soporte para otros idiomas ni para texto en alfabeto latino.
- El frontal de texto (normalizador, segmentador de sílabas y tokenizador) vive en JavaScript en el repositorio de GitHub, no en el repositorio de Hugging Face; el despliegue requiere ambos.
- Los pesos están en float16 pero se consumen como float32, lo que incrementa el uso de memoria respecto a una ejecución nativa en float16.
- No se documentan métricas objetivas de calidad (MOS, WER, similitud de hablante) ni evaluaciones comparativas, por lo que la calidad de la síntesis no está cuantificada.
- El repositorio registra 0 descargas y 0 likes, lo que indica que el modelo no ha sido validado por la comunidad.
- No se detallan sesgos, comportamiento ante texto fuera de dominio ni tasas de error en la conversión de texto a fonemas.
- Al tratarse de un modelo entrenado sobre AI4Bharat Rasa y Wikipedia en manipuri, la cobertura de vocabulario y de estilos puede estar limitada a la distribución de esos conjuntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chingkheinganba/meiteilon-tts-web
- Space asociado: https://huggingface.co/spaces/Chingkheinganba/meiteilon-tts
- Repositorio GitHub (Manipuri-TTS): https://github.com/chingkheinganba231005/Manipuri-TTS/tree/f8966a57a90e91090bea45c4ec5e08264362bcf2
- ONNX Runtime Web: https://onnxruntime.ai
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Vocodificador NVIDIA BigVGAN v2: https://huggingface.co/nvidia/bigvgan_v2_24khz_100band_256x
