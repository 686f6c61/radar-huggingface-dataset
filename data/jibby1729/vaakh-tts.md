# Jibby1729/Vaakh-TTS

## Resumen

Vaakh es un sistema de texto a voz (TTS) para kashmiri escrito en alfabeto perso-árabe, desarrollado por el usuario Jibby1729 y publicado el 28 de diciembre de 2026 con licencia MIT. Se construye como un fine-tuning del checkpoint Matcha-TTS Bolbosh de Gaash Lab, adaptado al kashmiri mediante 216 horas de audio y un vocoder Vocos de 22,05 kHz. El modelo está pensado para funcionar localmente en CPU, sin depender de servicios en la nube ni de una cuenta de Hugging Face.

La arquitectura es ligera: un modelo acústico de 21 millones de parámetros basado en conditional flow matching y un vocoder Vocos de 13,5 millones de parámetros, con un total de aproximadamente 34,5 millones de parámetros. El repositorio ocupa 0,2 GB e incluye pesos, código de inferencia, scripts de entrenamiento, pipeline de limpieza de datos y recetas de voces. Ofrece seis voces sintéticas construidas a partir de embeddings de hablantes, agrupadas en dos acentos (estándar y del sur de Cachemira).

Su relevancia radica en cubrir una lengua con muy pocos recursos TTS de calidad y hacerlo con un despliegue muy económico. Al ejecutarse en CPU con audio mono a 22.050 Hz, resulta adecuado para aplicaciones de accesibilidad, lectura de contenidos y prototipos lingüísticos en entornos sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Matcha-TTS con conditional flow matching y vocoder Vocos |
| Parámetros totales | Aproximadamente 34,5 M (21 M modelo acústico + 13,5 M vocoder) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentación por frases de hasta 40 palabras por defecto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Kashmiri (ks), escritura perso-árabe |
| Licencia | MIT |
| Formato de pesos | Safetensors (repo en PyTorch, 0,2 GB) |

## Arquitectura y entrenamiento

Vaakh parte del checkpoint Bolbosh de Gaash Lab, un modelo Matcha-TTS, y le añade normalización con compuertas de query/key y normalización tipo sándwich para estabilizar el fine-tuning y mejorar la eficiencia de muestras. Las compuertas se inicializan a cero. También amplía el vocabulario de texto para incluir diacríticos del kashmiri y sustituye el vocoder por Vocos (mel de 22 kHz) para la síntesis de forma de onda.

El entrenamiento se realizó sobre 216 horas de habla kashmiri procedente de IndicVoices de AI4Bharat. Las grabaciones se restauraron con Sidon, se filtraron y se remuestrearon a 22,05 kHz. El conjunto de entrenamiento contiene 135.114 clips de 1.299 hablantes, con 400 clips reservados para validación. Se entrenó en dos etapas: 20.000 pasos para todos los hablantes y 6.000 pasos adicionales para cada acento (estándar y del sur), con learning rate base de 0,0001 y 0,00005 respectivamente, y una tabla de hablantes con 20 veces el learning rate base. Se usaron NorMuon y AdamW, batch global de 64 y decaimiento coseno hasta el 10 % del pico.

## Capacidades

- Síntesis de voz en kashmiri con alfabeto perso-árabe y audio mono a 22.050 Hz.
- Seis voces predefinidas: `standard_female`, `standard_male`, `south_female`, `standard_female_1131`, `standard_female_1131_936` y `standard_female_1131_472`.
- Normalización automática de números: cifras arábigas, persas y símbolos como `5k`, `5,000`, `25 thousand` y agrupación india de dígitos.
- Normalización de texto con diacríticos y correcciones ortográficas integradas (por ejemplo, `کران` a `کَران`).
- Segmentación automática de frases en fragmentos de hasta 40 palabras con pausas configurables.
- Modo de entrada estricta (`--strict-input`) que rechaza caracteres no soportados.
- Inferencia local en CPU sin necesidad de cuenta en Hugging Face.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: lectura de textos, noticias y documentos en kashmiri mediante un sistema que funciona en CPU y sin conexión a servicios externos.
- Lectura de contenidos web: integración en un sitio o aplicación para convertir artículos y avisos en audio con una voz estándar o del sur según el público objetivo.
- Aprendizaje de idiomas: generación de ejemplos de pronunciación con distintos acentos para estudiantes de kashmiri, aprovechando las voces regionales.
- Sistemas de anuncios y megafonía: síntesis de mensajes con normalización automática de números y precios, útil en comercios y transporte.
- Prototipado de asistentes de voz: uso como componente TTS en pipelines de voz para kashmiri, con latencia reducida al ejecutarse en CPU.
- Investigación lingüística: generación controlada de estímulos de audio con diferentes voces para experimentos de percepción y evaluación dialectal.
- Lectura de indicaciones y documentos administrativos: conversión de formularios, horarios y datos numéricos gracias al normalizador de cifras y fechas en palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU. En GPU, el footprint es de aproximadamente 0,2 GB de pesos, por lo que cabría en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no disponibles de forma específica; al ser un modelo de unos 34,5 M de parámetros, cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) puede ejecutarlo.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: inferencia local mediante el script `inference.py` del repositorio o la API Python `Vaakh.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor indica que funciona en CPU y que las versiones probadas corresponden a Python 3.13 en Windows con CPU PyTorch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vaakh | ~34,5 M | No disponible | Sin benchmarks publicados | MIT | Hugging Face |
| Bolbosh (Gaash Lab) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Modelos TTS multiidioma genéricos | No disponible | No disponible | No disponible | Variable | Variable |

No hay datos suficientes para comparar con alternativas de la misma tarea, ya que el resto de modelos TTS de kashmiri o de lenguas con pocos recursos no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Las voces son sintéticas y pueden parecerse a hablantes reales; el autor desaconseja usarlas para suplantar identidades o implicar respaldo.
- Las etiquetas de acento describen grupos de entrenamiento; el acento varía según el hablante y la frase.
- La escritura debe respetar el alfabeto perso-árabe: las palabras en latín deben transcribirse al kashmiri (por ejemplo, `گوگل` para Google). Los dígitos y letras latinas restantes generan un aviso y se omiten.
- Fechas, horas, porcentajes, teléfonos y decimales deben escribirse en palabras; la normalización automática cubre cifras y agrupación de dígitos, pero no todas las expresiones.
- La entrada se limita a español de España no aplica; el idioma de trabajo es solo kashmiri.
- No se han publicado benchmarks objetivos, por lo que la calidad subjetiva no está cuantificada.
- El entrenamiento se limitó a 216 horas de audio y 1.299 hablantes, lo que puede afectar a la cobertura de acentos y estilos.
- No se documentan métodos de cuantización ni rutas de despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jibby1729/Vaakh-TTS
- Demo/plataforma: https://kashmiri.ai
- Repositorio de Bolbosh (Gaash Lab): https://github.com/gaash-lab/Bolbosh
- Checkpoint base Bolbosh: https://huggingface.co/GAASH-Lab/Bolbosh-checkpoint
- Vocos mel 22 kHz: https://huggingface.co/BSC-LT/vocos-mel-22khz
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Restauración de audio Sidon: https://huggingface.co/sarulab-speech/sidon-v0.1
