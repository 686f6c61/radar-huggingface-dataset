# IOTEverythin/voxi-lite

## Resumen

Voxi Lite 1.1.6 es un sistema de texto a voz (TTS) optimizado para llamadas de agente telefónico en la India, desarrollado por IOTEverythin a partir de Mithi v1 Flash (Oomni, Apache-2.0). Su propuesta principal es la síntesis de voz en CPU sin GPU, con soporte de streaming, pensada para despliegues telefónicos donde el hardware disponible es limitado.

El modelo cubre 13 voces: nueve indias (hindi, tamil y kannada) con marcas prosódicas, estilos de habla y sonidos no verbales, y cuatro voces de inglés americano y británico basadas en Kokoro-82M. Cada voz india ocupa entre 60 M y 99 M de parámetros según la variante de decodificador empleada, lo que permite tamaños de descarga manejables (unos 1,3 GB completos, con un ONNX de 214 MB para la ruta rápida en CPU).

Su relevancia radica en combinar voz multilingüe india con despliegue puramente CPU y codificación telefónica (G.711 μ-law a 8 kHz), requisitos poco cubiertos por los modelos TTS habituales orientados a GPU. El modelo está publicado bajo licencia Apache-2.0, con uso comercial permitido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline TTS con decodificador neuronal, codificador de palabras y escritor de prosodia; voces en inglés basadas en Kokoro-82M |
| Parámetros totales | 99 M por voz india (59 M decodificador + 21 M codificador de palabras + 19 M escritor de prosodia); 60 M en payal, arjun, nila y meera; 82 M en voces Kokoro-82M |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | No disponible; pesos en bf16 (decodificador, codificador y voice packs), fp32 (escritores de prosodia y Kokoro-82M), más una copia ONNX del decodificador |
| Idiomas soportados | Hindi (hi), tamil (ta), inglés (en), kannada (kn, solo con nila); hinglish y tanglish (romanizaciones mixtas con inglés); inglés en acento indio, americano y británico |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 y fp32), ONNX |

## Arquitectura y entrenamiento

Voxi Lite es un pipeline TTS modular: un codificador de palabras de 21 M de parámetros, un decodificador de 59 M (o de 19,5 M en las variantes rápidas) y un escritor de prosodia de 19 M que controla el estilo de habla. Para las voces de inglés americano y británico (harper, ethan, amelia, oliver) se reutiliza Kokoro-82M como checkpoint PyTorch en fp32. La salida es audio mono a 24 kHz, reducible a 8 y 16 kHz, en WAV, PCM16 o G.711 μ-law, lo que encaja directamente con la telefonía.

El modelo parte de Mithi v1 Flash (Apache-2.0) y añade escritores de prosodia y voces propios afinados por IOTEverythin. Las voces indias (payal, arjun, nila, meera, varun, vijay, vysh) se aprendieron a partir de las personas integradas de Maya 2 Native. En la versión 1.1 se incorporaron dos voces nuevas (nila y meera), decodificadores más pequeños y rápidos para payal y arjun, y una nueva lectura de palabras escritas en alfabeto latino dentro de texto en hindi, tamil y kannada. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz con 13 voces: nueve indias y cuatro de inglés americano y británico.
- Estilos de habla en payal y arjun: happy, sad, angry, fearful, surprised y disgusted, con modificadores -soft, -x2 y -x3.
- Etiquetas de emoción en el texto (por ejemplo [sorry], [cheerful]) que aplican un estilo hasta la siguiente etiqueta.
- Sonidos no verbales mediante etiquetas o muletillas: risas, "hmm", "mm-hmm", "umm", suspiros y tos, con varias tomas rotatorias.
- Idiomas: hindi, tamil, inglés y kannada (con nila); hinglish y tanglish; acentos indio, americano y británico en inglés.
- Streaming de audio y ejecución exclusiva en CPU sin GPU.
- Salidas de 24, 16 y 8 kHz en WAV, PCM16 y G.711 μ-law.
- Lectura de palabras en alfabeto latino dentro de texto en hindi, tamil y kannada.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo genera voz a 8 kHz en G.711 μ-law, formato nativo de telefonía, lo que permite conectarlo directamente a centralitas y pasarelas VoIP sin transcodificación.
- Agentes de cobro y verificación de identidad: los estilos @happy (cercano) y @sad-soft (disculpa) y las etiquetas de emoción permiten modular el tono según la fase de la llamada, algo útil en guiones de cobro y soporte.
- Centros de contacto en hindi y tamil: la cobertura de hi, ta, hinglish y tanglish permite atender a usuarios que mezclan idiomas en la misma frase, sin forzar un idioma único por llamada.
- Despliegue en servidores de bajo coste: al ejecutarse solo en CPU (en un portátil de 8 hilos, la versión 1.0 calculaba unas 2× más rápido que tiempo real), es viable en infraestructura sin GPU o en equipos en el borde.
- Sistemas de respuesta de voz interactiva (IVR) con rellenos naturales: las muletillas ("Hmm", "Umm", "Mm-hmm") y los sonidos de risa o suspiro evitan pausas artificiales en respuestas largas o en esperas de base de datos.
- Lectura de contenidos mixtos hindi/inglés para servicios públicos: la nueva lectura de palabras en alfabeto latino dentro de texto en hindi, tamil y kannada cubre nombres propios, marcas y direcciones sin errores de pronunciación evidentes.
- Generación de avisos y notificaciones grabadas para call centers: las variantes rápidas de payal, arjun, nila y meera (60 M de parámetros) permiten alto rendimiento en batching de locuciones pregrabadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Ejecución exclusiva en CPU; no requiere GPU.
- Tamaño de descarga completo: aproximadamente 1,3 GB, con un ONNX del decodificador de 214 MB y tres decodificadores rápidos de 78 MB.
- Rendimiento medido: en un portátil con 8 hilos, la versión 1.0 calculaba unas 2× más rápido que tiempo real; la versión 1.1 no ha sido medida en ese entorno.
- VRAM estimada: 0 GB (ruta CPU); no disponible para ruta GPU.
- Opciones de despliegue: ruta CPU con ONNX y safetensors; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican al ser un modelo TTS).
- Latencia y throughput adicionales: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Voxi Lite 1.1.6 | 60-99 M por voz india; 82 M en voces inglés | hi, ta, kn, en, hinglish, tanglish | Apache-2.0 | CPU, streaming, G.711 μ-law |
| Mithi v1 Flash (Oomni) | No disponible | No disponible | Apache-2.0 | Modelo base de Voxi Lite |
| Kokoro-82M | 82 M | Inglés | Apache-2.0 | Usado por Voxi Lite para las voces americanas y británicas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Todas las voces son sintéticas; el autor recomienda avisar a los interlocutores telefónicos de que la voz no es humana.
- Las voces de inglés (harper, ethan, amelia, oliver) no tienen estilos de habla ni sonidos no verbales; con ellas, las etiquetas se descartan y las muletillas se leen como palabras.
- nila y meera tampoco tienen sonidos ni estilos: las etiquetas se descartan y los rellenos se leen literalmente.
- nila solo cubre hi, ta, kn, en, hinglish y tanglish; meera solo hi, en y hinglish.
- Las voces de inglés rechazan texto en hindi o tamil con error 400.
- Las frases muy cortas (dos o tres palabras) pueden sonar débiles en las voces de inglés.
- Las respiraciones no están disponibles.
- Las etiquetas desconocidas se descartan sin aviso.
- Las voces indias se aprendieron a partir de personas sintéticas de Maya 2 Native, lo que puede arrastrar sesgos de prosodia o acento de esa fuente.
- Licencia Apache-2.0: uso comercial permitido; revisar el archivo NOTICE para las atribuciones de Mithi v1 Flash y Kokoro-82M.
- En producción conviene validar la calidad de las voces nuevas (nila, meera) y los decodificadores rápidos, ya que la versión 1.1 no cuenta con medición de rendimiento publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IOTEverythin/voxi-lite
- Modelo base Mithi v1 Flash: https://huggingface.co/Oomni/mithi-v1-flash
- Banner del modelo: https://huggingface.co/IOTEverythin/voxi-lite/resolve/main/banner.png
