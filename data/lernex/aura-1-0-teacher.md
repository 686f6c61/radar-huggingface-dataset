# Lernex/Aura-1.0-Teacher

## Resumen

Aura 1.0 Teacher es un modelo de síntesis de voz (text-to-speech) de 1.000 millones de parámetros aproximados desarrollado por Lernex, diseñado para clonar una voz a partir de unos pocos segundos de audio de referencia y para interpretar etiquetas de emoción y reacciones escritas directamente en el texto de entrada. Genera audio a 44,1 kHz, una frecuencia de muestreo de calidad de estudio que lo sitúa por encima de la mayoría de los sistemas TTS open source, que suelen trabajar a 22,05 o 24 kHz.

El modelo no es un producto final, sino el "profesor" (teacher) utilizado para destilar Aura 1.0, la versión pequeña de 53 millones de parámetros de cuerpo (unos 150 millones en total con códec y director) pensada para uso cotidiano. Se publica con licencia Apache 2.0 para que la comunidad pueda escucharlo, evaluarlo y construir sobre él. Su relevancia radica en que combina clonación zero-shot, control expresivo mediante etiquetas y una arquitectura de flow matching con códec neuronal, todo bajo una licencia permisiva y con los pesos en abierto.

El repositorio ocupa 2,3 GB e incluye tres componentes: el modelo acústico teacher (980,9 M de parámetros), un director de 41,8 M de parámetros que decide la duración de cada sonido y pausa, y un códec de 187 MB que convierte latentes en audio de 44,1 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching acustico (teacher) + director de duraciones + codec neuronal; no es un transformer autoregresivo de texto |
| Parametros totales | 980,9 M (teacher) + 41,8 M (director); codec en archivo de 187 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (cada llamada renderiza hasta unos 30 segundos de habla) |
| Tipos de cuantizacion | BF16 (teacher, ~2 GB) y FP32 (director y codec, ~4 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`teacher.safetensors`, `director.safetensors`, `codec.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura se compone de tres piezas encadenadas. El director (41,8 M de parámetros) fija la temporización de fonemas y pausas. El teacher (980,9 M de parámetros) es un modelo acústico de flow matching que transforma fonemas, etiquetas y una voz de referencia en latentes de códec. El códec (187 MB) decodifica esos latentes a audio de 44,1 kHz con 50 fotogramas por segundo y 64 dimensiones, y también se encarga de codificar la voz de referencia. Los fonemas se obtienen mediante un diccionario de pronunciación del Montreal Forced Aligner (`g2p/english_us_mfa.dict`, CC BY 4.0), con reglas de respaldo para palabras desconocidas.

El entrenamiento se divide en dos fases. El preentrenamiento utiliza unas 100.000 horas de habla en inglés (99.810 horas exactas, 46,1 millones de clips de 1 a 30 segundos), filtradas y deduplicadas a partir de unas 526.000 horas brutas. Las fuentes principales son YODAS3 English (más del 90 % de las horas, con 3.921 horas de banda completa con reacciones y emoción naturales), YODAS2 English, LibriVox (4.118 horas de banda completa), LibriTTS-R, Hi-Fi TTS y VCTK 0.92. El postentrenamiento incluye un "cooldown" de estudio de banda completa sobre 8.100 horas (80 % audio de estudio con referencias simuladas de micrófono de consumo y 20 % habla de YouTube) y una fase de refuerzo con 24 pasos de Flow-DPO sobre 228 prompts, puntuada con ReDimNet2+ (similitud de hablante), PE-A-Frame (detección de reacciones), NVMOS (calidad), Qwen3-ASR (precisión) y comprobaciones de audio a 44,1 kHz.

## Capacidades

- Generación de voz a 44,1 kHz a partir de texto y una referencia de voz de 1 a 12 segundos (clonación zero-shot).
- Control expresivo mediante etiquetas de estilo al inicio del texto: `[happy]`, `[amused]`, `[excited]`, `[surprised]`, `[sad]`, `[calm]`, `[angry]`, `[dramatic]`, `[whispering]`.
- Reacciones insertadas en el texto: `[laughs]`, `[chuckle]`, `[sighs]`, `[gasp]`, `[cough]`.
- Control de variación mediante semilla (`--seed`), que produce distintas interpretaciones de la misma entrada.
- Fonemización en inglés estadounidense mediante diccionario MFA con reglas de respaldo.
- Renderizado de hasta unos 30 segundos de habla por llamada.
- No dispone de tool calling, modo de razonamiento, visión ni capacidades de agente: es exclusivamente un modelo de síntesis de voz.

## Casos de uso

- Doblaje y locución de contenido en inglés: el modelo clona una voz de referencia de pocos segundos y permite añadir etiquetas de emoción y reacciones, adecuado para generar narraciones expresivas a 44,1 kHz sin locutor.
- Prototipado de asistentes de voz: al aceptar referencias de 1 a 12 segundos y semillas para variar la entrega, sirve para generar muestras de voz personalizada en fase de diseño antes de pasar al modelo destilado Aura 1.0.
- Generación de audio para videojuegos y animación: las etiquetas de reacción (`[laughs]`, `[gasp]`, `[sighs]`) permiten producir líneas de diálogo con expresividad sin grabación adicional, aunque con la fiabilidad limitada documentada.
- Investigación en destilación y TTS: al publicarse como profesor de Aura 1.0 con código de entrenamiento sin modificar (`aura/`), sirve de base para experimentos de destilación, flow matching y RL aplicado a síntesis de voz.
- Evaluación comparativa de sistemas TTS: su salida a 44,1 kHz y su conjunto de etiquetas lo convierten en un punto de referencia para medir calidad, naturalidad y control expresivo frente a otros modelos open source.
- Creación de audiolibros y contenido educativo en inglés: con referencias limpias y textos divididos en fragmentos de hasta 30 segundos, puede generar narraciones largas eligiendo la mejor toma entre varias semillas.
- Generación de voces sintéticas para pruebas de sistemas de ASR: permite crear datasets de audio de 44,1 kHz con voces clonadas y condiciones controladas para validar pipelines de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una prueba interna de fiabilidad de reacciones sobre 78 reacciones en 12 voces, con un 65 % detectadas según lo previsto:

| Etiqueta | Detectadas |
|---|---|
| `[laughs]` | 19 de 24 |
| `[gasp]` | 19 de 24 |
| `[sighs]` | 8 de 12 |
| `[cough]` | 0 de 12 |

## Requisitos de hardware

- VRAM estimada: unos 2 GB para los pesos del teacher en BF16; unos 4 GB si se carga en FP32 (más el director, el códec y el margen de inferencia).
- GPU recomendada: se indica que se recomienda GPU, sin especificar modelos concretos; por tamaño de pesos, cualquier GPU con 4-6 GB de VRAM libre debería ser suficiente.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos (2-4 GB), aunque la model card no detalla modelos concretos.
- Opciones de despliegue: el repositorio incluye `inference.py` (script de línea de comandos) y la API de Python `aura.release` (`load`, `encode_reference`, `synthesize`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conocen los valores por defecto de muestreo: 24 pasos y escala de guía de 1,8.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia interna del propio proyecto, el modelo destilado Aura 1.0 tiene un cuerpo de 53 M de parámetros (unos 150 M en total con códec y director) y se espera que supere al teacher en calidad global, ritmo y fiabilidad de reacciones tras su fase de RL.

## Limitaciones y advertencias

- El teacher no es el modelo final: su función es aprender patrones de unas 100.000 horas de habla para transferirlos a un modelo mucho más pequeño, y no está pensado para ser el de mejor sonido.
- La etiqueta `[cough]` rara vez funciona (0 de 12 en la prueba interna).
- Solo soporta inglés.
- Algunas voces presentan una ligera vibración y el ritmo puede sonar irregular.
- La clonación es menos precisa con grabaciones ruidosas o con eco.
- Fiabilidad de reacciones del 65 % en la prueba interna: conviene generar varias tomas (los demos se eligieron entre 3 y 5 semillas) y quedarse con la mejor.
- Cada llamada renderiza como máximo unos 30 segundos de habla; los textos más largos deben dividirse.
- Licencia Apache 2.0: permite uso comercial, pero el diccionario de pronunciación incluido (`g2p/english_us_mfa.dict`) tiene licencia CC BY 4.0 y requiere atribución.
- Riesgo de artefactos y de pronunciación incorrecta en palabras fuera del diccionario, resueltas mediante reglas de respaldo.

## Enlaces

- Hugging Face: https://huggingface.co/Lernex/Aura-1.0-Teacher
- Repositorio de datos YODAS3: `espnet/yodas3.1` (referenciado en la model card)
- Repositorio de datos YODAS2: `espnet/yodas2` (referenciado en la model card)
- LibriTTS-R: OpenSLR 141 (referenciado en la model card)
- Hi-Fi TTS: OpenSLR 109 (referenciado en la model card)
- VCTK 0.92 (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la información disponible.
