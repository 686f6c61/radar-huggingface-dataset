# dogenthq/TrillTTS

## Resumen

TrillTTS es un modelo de sintesis de voz (text-to-speech) orientado a vietnamita desarrollado por dogenthq, disenado para ejecutarse en CPU convencional mediante ONNX. Ofrece seis voces fijas, dos por cada region dialectal de Vietnam (Norte, Centro y Sur), con capacidades de generacion de audio a partir de texto que puede incluir palabras en ingles intercaladas en frases vietnamitas.

El modelo se distribuye como un conjunto de ficheros ONNX (`text.onnx`, `lm.onnx`, `local.onnx`, `codec.onnx`) acompanados de tablas y configuracion, con un tamano de repositorio de 0,3 GB. Su propuesta de valor es la inferencia ligera sin GPU, con un paquete de Python (`trilltts`) y una interfaz de linea de comandos que permite generar audio directamente desde terminal.

Es relevante por su enfoque en dialectos regionales vietnamitas y su bajo coste computacional, aunque su alcance es acotado: seis voces fijas, sin clonacion de voz, y rendimiento optimizado para vietnamita mas que para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline ONNX con modulos text, lm, local y codec) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`text.onnx`, `lm.onnx`, `local.onnx`, `codec.onnx`) y `tables.npz` |

## Arquitectura y entrenamiento

La informacion disponible describe un pipeline modular en ONNX compuesto por: `text.onnx` (procesa el texto), `lm.onnx` (planifica el habla fotograma a fotograma y aloja las seis voces), `local.onnx` junto con `tables.npz` (completan cada fotograma) y `codec.onnx` (convierte los fotogramas en audio de 48 kHz, aunque el paquete entrega 24 kHz). El codec utilizado es MOSS-Audio-Tokenizer-Nano, con licencia Apache-2.0.

No se han publicado datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el modelo toma un numero de voz como entrada (no una grabacion) y no dispone de clonacion de voz.

## Capacidades

- Sintesis de voz en vietnamita con seis voces fijas: Minh My y Quoc Long (Norte), Truc Tram y Duc Huy (Centro), Phuong Ngan y The Quan (Sur).
- Mezcla de palabras en ingles dentro de frases vietnamitas.
- Lectura de horas, fechas y porcentajes en vietnamita.
- Inferencia en CPU sin necesidad de GPU.
- Interfaz de linea de comandos via `trilltts say "texto" -o salida.wav`.
- Salida de audio a 24 kHz mediante el paquete (48 kHz en el codec).
- No soporta clonacion de voz ni voces personalizadas.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Narracion de contenido para YouTube y redes sociales en vietnamita: el modelo genera voz natural con acento regional (Norte, Centro o Sur) para videos con texto mixto vietnamita-ingles, como anuncios que mencionan marcas o plataformas como YouTube.
- Audiolibros y lectura de articulos: la generacion por lotes desde CLI permite convertir textos largos a WAV en un servidor sin GPU, seleccionando la voz adecuada al publico regional.
- Sistemas de megafonia o avisos automatizados: lectura correcta de horas, fechas y porcentajes en vietnamita para paneles de informacion, transporte o comercio.
- Integracion en aplicaciones de escritorio o embebidas: al ejecutarse en CPU via ONNX, puede incorporarse en entornos sin acelerador grafico, como kioscos o herramientas de escritorio.
- Accesibilidad y lectura de pantalla: sintetizar notificaciones o mensajes en vietnamita para usuarios con discapacidad visual en dispositivos de bajo recursos.
- Prototipado de asistentes de voz: usar las seis voces para pruebas rapidas de interfaz conversacional en vietnamita antes de integrar un TTS comercial con mayor variedad de voces.
- Localizacion de contenido para audiencias regionales: elegir voz del Norte, Centro o Sur segun el mercado objetivo para aumentar la cercania dialectal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado y probado para ejecutarse en CPU convencional, sin requerir GPU.
- VRAM estimada: no aplica en CPU; no se proporcionan datos para ejecucion en GPU.
- GPU recomendadas: no disponible (no se documentan requisitos de GPU).
- Cabe en consumer GPU: no disponible, aunque el diseno es para CPU.
- Opciones de despliegue: paquete de Python `trilltts` (interfaz CLI) y ejecucion directa de los ficheros ONNX con un runtime compatible (por ejemplo ONNX Runtime).
- Latencia y throughput: no disponibles. Tamano de repositorio: 0,3 GB.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. No obstante, como referencia de categoria, un TTS en ONNX para CPU podria compararse con soluciones ligeras de sintesis de voz, pero no se aportan datos de parametros, contexto ni rendimiento de alternativas concretas. Comparativa: no disponible.

## Limitaciones y advertencias

- Solo seis voces fijas: el modelo recibe un numero de voz, no una grabacion, y carece de clonacion de voz.
- Mejor rendimiento en vietnamita; los pasajes largos exclusivamente en ingles no son su punto fuerte.
- Riesgo de alucinacion o pronunciacion incorrecta: no se documentan metricas de calidad ni tasas de error; en TTS, la mala lectura de terminos extranjeros o simbolos es un riesgo practico.
- Sesgos: no se documentan sesgos, pero las voces estan fijadas por region y genero (una femenina y una masculina por region), lo que limita la representatividad.
- Licencia Apache-2.0 con pesos incluidos, permisiva para uso comercial; el codec (MOSS-Audio-Tokenizer-Nano) tambien es Apache-2.0.
- Uso responsable: el autor prohibe emplear el modelo para enganar o suplantar a personas y recomienda indicar que el habla es sintetica cuando un oyente podria confundirla con una persona real.
- Para clonacion de voz, mas de 100 voces o API, el autor remite a un servicio externo (dogent.io), que no forma parte de este modelo.
- Uso en produccion: al haber 0 descargas y ser un lanzamiento reciente, no existe evidencia publica de estabilidad en produccion; conviene validar la calidad de audio y la latencia en el entorno objetivo.
- Compatibilidad y datos de entrenamiento no documentados: faltan detalles sobre el corpus, su licencia y posibles restricciones derivadas.

## Enlaces

- Hugging Face: https://huggingface.co/dogenthq/TrillTTS
- Repositorio de codigo y documentacion: https://github.com/dogenthq/TrillTTS
- Muestras de audio: https://huggingface.co/dogenthq/TrillTTS/resolve/main/samples/1-minh-my.wav (y analogos 2 a 6 en la misma carpeta)
- Servicio externo mencionado por el autor (clonacion, API): https://dogent.io
