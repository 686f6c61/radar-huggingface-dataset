# monydochev/bgmtts3-fast

## Resumen

bgmtts3-fast es un modelo de síntesis de voz (text-to-speech) en búlgaro, desarrollado por el usuario monydochev en el marco del proyecto Glas BG (Глас БГ), una iniciativa de BRAIN++ y colaboradores para crear modelos abiertos y gratuitos de procesamiento del lenguaje para el búlgaro. El modelo es un ajuste fino (finetune) de SebastianBodza/Kartoffel-TinyVoca-v0.4, una arquitectura TTS compacta, y se distribuye en formato ONNX con el objetivo declarado de ejecutarse en CPU, incluso en dispositivos móviles de gama media-baja.

La propuesta de valor de bgmtts3-fast es la velocidad: según la model card, ofrece seis voces (tres femeninas y tres masculinas) seleccionables mediante etiquetas en el texto, y es aproximadamente 2 veces más rápido que bgmtts3 en teléfonos y 3 veces más rápido en portátil, ejecutándose en un solo hilo de CPU. El repositorio ocupa 0,1 GB y el modelo completo pesa 59 MB (33 MB en la variante reducida `small=True`), lo que lo hace apto para despliegues con recursos muy limitados.

Se trata de una versión muy temprana (0.1.0) con entrenamiento breve, por lo que la calidad de síntesis debe evaluarse con cautela. El modelo está publicado bajo licencia CC-BY-4.0 y declara soporte para búlgaro (bg) e inglés (en), aunque los ejemplos y la documentación se centran en el búlgaro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en el modelo base Kartoffel-TinyVoca-v0.4 (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (es un modelo TTS, no un LLM) |
| Tipos de cuantizacion | FP16 (modelo completo) y Q8 (modelo reducido, `small=True`) |
| Idiomas soportados | búlgaro (bg), inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`text.fp16.onnx` + `sound.fp16.onnx`; `text.q8.onnx` + `sound.q8.onnx`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada. El modelo es un finetune de SebastianBodza/Kartoffel-TinyVoca-v0.4, y la distribución en dos componentes ONNX (`text` y `sound`) sugiere una arquitectura en dos etapas típica de los sistemas TTS neuronales: un módulo de procesamiento de texto/fonemas y un módulo de generación de audio. La model card menciona además un "modelo de acentuación" (stress model) de 18 MB, lo que indica que el pipeline incluye predicción de acentos léxicos para el búlgaro.

El autor indica explícitamente que el modelo "ha sido entrenado poco" (very early release, versión 0.1.0) y remite a la comparación de muestras de audio para evaluar la calidad. No se especifican el número de tokens o horas de audio de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables habitualmente a TTS). La innovación técnica destacable es la optimización para inferencia en CPU en un solo hilo mediante ONNX Runtime, con cuantización Q8 opcional.

## Capacidades

- Síntesis de voz en búlgaro con seis voces diferenciadas: tres femeninas (`[жена]`, `[жена2]`, `[жена3]`) y tres masculinas (`[мъж]`, `[мъж2]`, `[мъж3]`).
- Selección de voz mediante etiquetas en corchetes insertadas en el texto, justo antes de la frase.
- Soporte declarado de inglés (en), aunque los ejemplos de la model card son en búlgaro.
- Modelo de acentuación integrado (18 MB) para la correcta pronunciación del búlgaro.
- Ejecución en CPU en un solo hilo, con soporte para ONNX Runtime Web en navegador (Chrome y Safari en móvil).
- Dos variantes de tamaño: completa (59 MB, FP16) y reducida (33 MB, Q8) mediante el parámetro `small=True`.
- No se declara soporte de clonación de voz, control de emociones, tool calling ni capacidades de agente.

## Casos de uso

- Lectura de textos en búlgaro en aplicaciones móviles: el modelo está optimizado para ONNX Runtime Web y alcanza entre 1,3 y 5,7 segundos de audio por segundo de cómputo en teléfonos, lo que permite integrar lectura en voz alta en apps web sin servidor.
- Audiolibros y narración de ficción: los ejemplos de la model card (relato, cuento, diálogo directo) muestran que el cambio de voces por etiqueta permite narrar diálogos con personajes diferenciados en un solo pasaje.
- Anuncios y promociones locutadas: el ejemplo de "Реклама" demuestra el uso para generar locuciones publicitarias con voz femenina energética (`[жена3]`) sin coste de estudio.
- Accesibilidad para personas con discapacidad visual: al ejecutarse en CPU y ocupar menos de 60 MB, puede empaquetarse en aplicaciones de lectura de pantalla para búlgaro en dispositivos de gama baja.
- Sistemas de megafonía y avisos automatizados: la velocidad de inferencia en CPU permite generar avisos en tiempo casi real en equipos sin GPU, como quioscos o terminales de transporte.
- Prototipado de asistentes de voz en búlgaro: el modelo sirve como componente TTS en pipelines de voz (ASR + LLM + TTS) para experimentación en investigación, dado su tamaño reducido y licencia permisiva con atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye mediciones de velocidad (segundos de audio generados por segundo de cómputo, en un hilo de CPU):

| Dispositivo | bgmtts3-fast | bgmtts3 (small) |
|---|---|---|
| Samsung Galaxy M32 | 1,3 | 0,6 |
| Samsung Galaxy Tab A9 Plus | 1,6 | 0,7 |
| Motorola Moto G71 5G | 1,7 | 0,8 |
| Samsung Galaxy S20 | 2,3 | 1,1 |
| Samsung Galaxy S24 | 3,6 | 1,7 |
| iPhone 13 | 4,8 | 2,2 |
| iPhone 15 | 5,7 | 2,6 |
| MacBook (M5 Max), Python | 17 | 5 |

Las mediciones en teléfonos se realizaron con ONNX Runtime Web en Chrome o Safari, con la media de tres frases; en bgmtts3-fast no se contabiliza la preparación del texto.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU. En memoria del sistema, el modelo completo ocupa 59 MB y la variante reducida 33 MB, más el modelo de acentuación de 18 MB.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU. No se documenta rendimiento en GPU.
- Cabe en cualquier dispositivo: desde teléfonos de gama baja (Samsung Galaxy M32) hasta portátiles (MacBook con chip M5 Max) y navegadores móviles.
- Opciones de despliegue: ONNX Runtime (Python y Web). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo TTS.
- Latencia y throughput: entre 1,3 y 5,7 segundos de audio por segundo de cómputo en teléfonos (un hilo de CPU) y 17 segundos de audio por segundo en MacBook M5 Max con Python, según la tabla de la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bgmtts3-fast | TTS ONNX (CPU) | 59 MB (33 MB reducido) | bg, en | CC-BY-4.0 | Versión rápida, 6 voces, entrenamiento breve |
| bgmtts3 (small) | TTS ONNX (CPU) | no disponible | bg, en | no disponible | Modelo hermano más lento (0,6-2,6 s audio/s en móvil) y presumiblemente más entrenado |
| Kartoffel-TinyVoca-v0.4 | TTS (modelo base) | no disponible | no disponible | no disponible | Modelo base sobre el que se ajusta bgmtts3-fast |

No se dispone de datos de benchmarks comparativos ni de otros modelos TTS búlgaros en la información proporcionada.

## Limitaciones y advertencias

- Versión muy temprana (0.1.0) con entrenamiento breve: la calidad de la síntesis puede ser irregular y el autor recomienda comparar las muestras de audio antes de usarlo.
- El soporte de inglés está declarado en los metadatos, pero no hay ejemplos ni documentación que lo respalden; la fiabilidad en inglés es incierta.
- El modelo de acentuación añade 18 MB y forma parte del pipeline; no se detalla si es obligatorio para un funcionamiento correcto.
- No se documentan sesgos vocales ni sesgos de género más allá de la disponibilidad de tres voces por género.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio de entrenamiento, nombres propios o extranjerismos, dado el entrenamiento limitado.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero no se especifican términos adicionales del proyecto Glas BG ni del modelo base Kartoffel-TinyVoca-v0.4 que puedan condicionar la redistribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monydochev/bgmtts3-fast
- Modelo hermano bgmtts3: https://huggingface.co/monydochev/bgmtts3
- Modelo base Kartoffel-TinyVoca-v0.4: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-v0.4
- Proyecto Glas BG (BRAIN++): https://brainplusplus.bg/bg/glas-bg/
- Muestras de audio: https://huggingface.co/monydochev/bgmtts3-fast/resolve/main/samples/story.wav (y `six_voices.wav`, `ad.wav`, `direct_speech.wav`, `tale.wav` en la misma ruta)
