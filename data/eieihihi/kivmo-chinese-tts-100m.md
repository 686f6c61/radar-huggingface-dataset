# eieihihi/kivmo-chinese-tts-100M

## Resumen

Kivmo Chinese TTS 100M es un modelo de sintesis de voz (text-to-speech) en mandarin desarrollado por el usuario eieihihi, disenado para funcionar de forma completamente offline incluso en CPU. El modelo surge de un proceso de destilacion de conocimiento tomando Qwen3-TTS como profesor para entrenar un estudiante pequeno e independiente. Su objetivo es empaquetar una voz concreta (denominada Serena en la model card) en un artefacto de menos de 100 MB que un ordenador corriente pueda usar sin GPU ni conexion a la nube.

Aunque el identificador del repositorio indica 100M, la model card precisa que el modelo tiene aproximadamente 49,31 millones de parametros. Se distribuye en dos variantes: FP16 original de 99,78 MB e INT8 cuantizado de 50,85 MB, ambas con el vocoder y el diccionario de pronunciacion incluidos en el propio archivo de pesos. La salida es audio WAV a 24 kHz y se controla mediante estilo y velocidad de habla, con soporte para texto que contiene numeros y palabras en ingles.

Su relevancia estriba en la combinacion de tamano minimo, inferencia en CPU y ausencia total de dependencias externas en tiempo de ejecucion (no requiere cargar el modelo profesor ni grabaciones de referencia). Es una propuesta orientada a lectura de historias, notificaciones y locucion de mensajes en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de destilacion de conocimiento con vocoder y diccionario integrados) |
| Parametros totales | ~49,31 millones (aprox. 50M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limite practico de 200 caracteres por peticion en la demo online) |
| Tipos de cuantizacion | FP16 e INT8 (cuantizacion simetrica por canal de salida en pesos 2D y 3D, con escala FP16 por canal; parametros 1D y diccionario sin cuantizar) |
| Idiomas soportados | chino mandarin (zh), con manejo de numeros y texto en ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP16: 99,78 MB; INT8: 50,85 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de red, capas, atencion ni estructura del vocoder). Lo que si se especifica es el paradigma de entrenamiento: destilacion de conocimiento a partir de Qwen3-TTS como modelo profesor, con un estudiante disenado y entrenado de forma independiente. El estudiante integra en un unico paquete el modelo acustico, el vocoder y el diccionario de pronunciacion, de modo que la inferencia no necesita componentes externos ni audios de referencia.

La cuantizacion INT8 aplicada a la variante reducida usa cuantizacion simetrica por canal de salida sobre los tensores bidimensionales y tridimensionales, guardando una escala FP16 por canal. Los parametros unidimensionales y el diccionario se mantienen en su precision original y los pesos se descomprimen a punto flotante en la carga, por lo que el flujo de inferencia es identico al de FP16. Segun el autor, la reduccion de tamano es del 49,04% y no hay garantia de mejora proporcional en memoria de ejecucion ni en velocidad. No se indican el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Sintesis de voz en mandarin con salida WAV a 24 kHz.
- Control de estilo expresivo (la model card muestra muestras de sorpresa, consuelo, conversacion cotidiana, cuento infantil y locucion informativa).
- Control de velocidad de habla.
- Pronunciacion de numeros y de texto en ingles dentro de frases en mandarin (por ejemplo, horarios y marcadores de tiempo como 12:10 o 19:30).
- Incluye vocoder y diccionario de pronunciacion en el propio archivo de pesos.
- Ejecucion offline en CPU, sin necesidad de GPU, de conexion de red ni de grabaciones de referencia al profesor.
- Generacion determinista mediante semilla (las muestras del autor usan semilla 85153).
- No dispone de tool calling, razonamiento multimodal, vision, audio de entrada ni modo de razonamiento extendido; es un modelo puramente de texto a voz.

## Casos de uso

- Lectura de historias infantiles en aplicaciones de escritorio: el modelo permite generar narracion en mandarin con estilo de cuento a partir de parrafos cortos, ejecutandose en CPU en equipos sin GPU.
- Notificaciones y avisos locales con voz: integrado en un asistente de escritorio o en un sistema domestico, convierte mensajes breves en audio sin salir a la nube y con un peso en disco inferior a 100 MB.
- Accesibilidad para personas con discapacidad visual: lectura en voz alta de mensajes, articulos o correos en mandarin, aprovechando que el modelo no requiere conexion y funciona en hardware modesto.
- Locucion de contenidos con numeros y tiempos: boletines deportivos, resultados o anuncios con cifras y horarios (la model card muestra ejemplos con 12:10 y 19:30), que el modelo pronuncia en mandarin correctamente.
- Generacion de audiolibros o podcast de bajo coste: procesamiento por lotes en servidores sin GPU, donde el bajo consumo de VRAM/RAM y el tamano reducido simplifican el despliegue en contenedores.
- Prototipado y demos interactivas: la demo Hugging Face Space permite introducir hasta 200 caracteres y descargar el WAV en FP16 o INT8, util para validar voces y estilos antes de integrar el modelo en produccion.
- Sistemas empotrados o dispositivos sin GPU donde la sintesis en la nube no es viable por privacidad o conectividad, como terminales de informacion o paneles de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, CER ni comparativas cuantitativas); solo ofrece muestras de audio de ejemplo en FP16 e INT8 con las duraciones de cada clip.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, un modelo de aproximadamente 49M de parametros cabe holgadamente en kurang de 1 GB de VRAM en FP16 y aun menos en INT8.
- GPU recomendadas: cualquier GPU discreta moderna es suficiente; el diseno esta orientado a CPU, por lo que no se especifican modelos concretos.
- Aptitud para GPU de consumo: si, cabe en cualquier GPU de consumo e incluso en equipos integrados; tambien funciona en CPU sin aceleracion.
- Opciones de despliegue: no se mencionan soportes como vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM, no a TTS). El despliegue previsto es cargar los archivos Python del repositorio junto a uno de los pesos safetensors, y existe una demo en Hugging Face Spaces.
- Latencia y throughput: la model card no aporta cifras. Se ofrecen duraciones de salida de ejemplo (entre 3,00 y 9,25 segundos para las frases de muestra), pero no tiempos de sintesis reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Observaciones |
|---|---|---|---|---|
| Kivmo Chinese TTS 100M | ~49,31M | no disponible (demo: 200 caracteres) | no disponible | FP16 e INT8, vocoder y diccionario integrados, offline en CPU |
| Qwen3-TTS | no disponible | no disponible | no disponible | Modelo profesor usado en la destilacion; no se detallan especificaciones en la informacion disponible |
| Kivmo Chinese TTS 100M V2 | no disponible | no disponible | no disponible | Version posterior mencionada en la model card; sin especificaciones en la informacion disponible |

No se dispone de datos de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta indicada en el repositorio, por lo que no puede confirmarse si se permite el uso comercial; debe consultarse con el autor antes de integrarlo en un producto.
- El idioma soportado es unicamente mandarin (zh); el manejo de texto en ingles se limita a fragmentos embebidos y no equivale a soporte multilingue completo.
- La cuantizacion INT8 reduce el peso en disco un 49,04%, pero no hay garantia de mejora en memoria en ejecucion ni en velocidad.
- No se han publicado evaluaciones objetivas de calidad de voz ni de inteligibilidad; las unicas referencias son muestras subjetivas.
- El limite de 200 caracteres por peticion en la demo online puede reflejar limitaciones practicas del modelo en secuencias largas, si bien no se especifica la longitud maxima real.
- Existe riesgo de errores de pronunciacion con texto no previsto (nombres propios, abreviaturas o extranjerismos no cubiertos por el diccionario).
- Al tratarse de un modelo destilado de un profesor concreto, el timbre y la expresividad estan limitados a la voz de referencia de entrenamiento (Serena).
- El proyecto parece de caracter personal (un solo autor, 0 descargas y 1 like en el momento de la consulta), sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M
- Version V2 en Hugging Face: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M-v2
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/eieihihi/kivmo-tts
- Peso FP16 en Hugging Face: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/kivmo-tts.safetensors
- Peso INT8 en Hugging Face: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/kivmo-tts-int8.safetensors
- Repositorio GitHub del autor: https://github.com/ClarkWain/kivmo-chinese-tts-100M
- Peso FP16 en GitHub: https://raw.githubusercontent.com/ClarkWain/kivmo-chinese-tts-100M/main/kivmo-tts.safetensors
- Peso INT8 en GitHub: https://raw.githubusercontent.com/ClarkWain/kivmo-chinese-tts-100M/main/kivmo-tts-int8.safetensors
- Muestra de audio (lectura): https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/samples/reading.wav
- Muestras adicionales: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/samples/surprise.wav , https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/samples/comfort.wav , https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/samples/chat.wav , https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/samples/kids.wav , https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/samples/news.wav
