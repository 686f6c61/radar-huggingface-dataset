# CentralitaAI/torito-tts

## Resumen

Torito TTS V1 es un modelo de síntesis de voz (text-to-speech) en español de España desarrollado por Centralita.ai, publicado en Hugging Face bajo el identificador `CentralitaAI/torito-tts`. Se trata de una voz masculina a 24 kHz con 12,2 millones de parámetros, diseñada explícitamente para ejecutarse en CPU sin necesidad de GPU, conexión a internet ni modelos auxiliares. El repositorio ocupa 0,1 GB y distribuye los pesos en un único fichero `torito.safetensors` de 49 MB.

El modelo resuelve el problema de generar voz natural en castellano en entornos con recursos muy limitados: según la model card, en un solo núcleo genera audio unas 15 veces más rápido de lo que dura. Su rasgo diferencial es la variación de entonación: en cada frase sortea la prosodia entre varias opciones plausibles (temperatura 0,6), de modo que una misma frase no suena idéntica en dos ejecuciones salvo que se fije una semilla.

Es relevante ahora porque propone una alternativa ligera, de código abierto (Apache 2.0) y totalmente local frente a los TTS neuronales de mayor tamaño, con una arquitectura en tres etapas (entonación, partitura acústica y vocoder) que suma poco más de 12 millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline en tres etapas: predictor de entonación (0,81 M), transformer no autorregresivo tipo FastSpeech con GRU autorregresiva para el espectrograma (7,81 M + 0,97 M) y vocoder convolucional estilo Vocos (3,60 M) |
| Parámetros totales | 12,2 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; procesa frases completas) |
| Tipos de cuantización | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Español (español de España) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`torito.safetensors`, 49 MB); salida de audio en WAV a 24 kHz |

## Arquitectura y entrenamiento

El modelo se compone de tres módulos encadenados. Primero, un predictor de entonación (0,81 M de parámetros) que lee las letras de cada palabra, los signos de puntuación y la posición de la palabra en la frase, y asigna a cada palabra uno de 8 tipos de entonación condicionado por el tipo de la palabra anterior. Los 8 tipos se aprendieron de las grabaciones sin etiquetado manual; se sortean con temperatura 0,6 entre los más probables que suman el 80 % de probabilidad y se evita repetir el mismo tipo tres palabras seguidas.

Segundo, un módulo de "partitura" (7,81 M) que convierte el texto en fonemas del castellano mediante reglas fijas con acento marcado, sin espeak ni diccionarios, y decide de una vez para toda la frase la duración y el tono de cada sonido para dibujar un espectrograma de 100 bandas y 100 cuadros por segundo. Es un transformer no autorregresivo de la familia FastSpeech con 4 bloques de lectura y 4 de escritura y ancho 192. El alineamiento texto-audio se obtiene durante el entrenamiento por búsqueda monótona (como Glow-TTS) y se usa un discriminador de espectrograma. Como novedad de la V1, un GRU de 2 capas (0,97 M) refina el espectrograma cuadro a cuadro de forma autorregresiva, entrenado por separado con el resto congelado, para evitar el artefacto de "doble voz" en las transiciones de altura.

Tercero, un vocoder (3,60 M) estilo Vocos: 8 bloques convolucionales producen módulo y fase por cuadro y una transformada de Fourier inversa fija genera la onda a 24 kHz, entrenado con discriminadores de periodo y de espectro. La model card no detalla el volumen de datos de entrenamiento ni si hubo fases de RLHF o DPO (no aplicables a un TTS).

## Capacidades

- Síntesis de voz en español de España con voz masculina a 24 kHz.
- Generación de prosodia variable: sorteo de entonación entre 8 tipos por palabra, con semilla fija opcional para resultados reproducibles.
- Control de velocidad de habla mediante el parámetro `velocidad`.
- Control del número de hilos de CPU mediante el parámetro `hilos`.
- Conversión de texto a fonemas mediante reglas fijas del castellano, sin dependencias de diccionarios externos.
- Manejo de cifras, fechas y símbolos en la lectura (las muestras incluyen "35,50 €" y "14 de diciembre").
- Ejecución íntegra en CPU, sin GPU ni conexión a red, con un único script (`torito.py`) y un fichero de pesos.
- Interfaz Python (`Torito`, método `di`, función `guarda_wav`) y CLI.
- No dispone de clonación de voz, control de emoción explícito, tool calling, capacidades de agente ni multimodalidad.

## Casos de uso

- Atención telefónica o IVR en castellano: el modelo puede leer respuestas dinámicas generadas por un sistema de agente conversacional en un servidor sin GPU, con 15 veces más velocidad que tiempo real en un núcleo, lo que permite atender varias líneas concurrentes por máquina.
- Lectura de notificaciones y avisos en aplicaciones de escritorio: al requerir solo Python 3.10+, torch de CPU y 49 MB de pesos, se puede embeber en una herramienta local que lea recordatorios, correos o alertas sin enviar texto a la nube.
- Accesibilidad en dispositivos de bajo consumo: lectura de pantalla para personas con discapacidad visual en equipos sin tarjeta gráfica, con latencia baja y sin dependencia de servicios externos.
- Generación de audiolibros y contenido divulgativo: la variación de entonación por sorteo evita la monotonía en locuciones largas de párrafos repetitivos, y la licencia Apache 2.0 permite su uso comercial en la distribución del audio.
- Sistemas de megafonía y anuncios en transporte o comercio: lectura de avisos con cifras, horas y fechas (como en las muestras de la model card) en un mini-PC o Raspberry Pi con CPU.
- Prototipado rápido de asistentes de voz: el Space de Hugging Face permite probar el modelo en el navegador y la CLI permite integrarlo en scripts de pruebas sin infraestructura de GPU.
- Pruebas de integración continua de pipelines de audio: la reproducibilidad con semilla fija permite generar referencias estables para comparar regresiones en la salida de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta un dato de rendimiento: en un solo núcleo de CPU el modelo genera audio aproximadamente 15 veces más rápido de lo que dura.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo está pensado para CPU; con 12,2 M de parámetros y 49 MB de pesos en safetensors, la huella en memoria es de decenas de megabytes.
- GPU recomendadas: ninguna; el autor indica explícitamente que no necesita gráfica. En caso de usarse en GPU, cualquier modelo con soporte de PyTorch serviría, aunque no está documentado ni optimizado para ello.
- Cabe en cualquier consumer GPU y también en equipos sin GPU (mini-PC, Raspberry Pi, portátiles).
- Opciones de despliegue: script propio `torito.py` con PyTorch de CPU, numpy y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un TTS de estas características). Existe un Space de Hugging Face para prueba en navegador.
- Latencia y throughput: unas 15 veces más rápido que tiempo real en un solo núcleo, con opción de fijar el número de hilos (`--hilos`). No se publican cifras de latencia absoluta ni de tiempo de carga.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con otros modelos TTS en español. La tabla siguiente recoge únicamente los datos verificables del modelo descrito.

| Modelo | Parámetros | Frecuencia de muestreo | Ejecución en CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Torito TTS V1 | 12,2 M | 24 kHz | Sí, 15x tiempo real en 1 núcleo | Apache 2.0 | Hugging Face y Space |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta español de España y una única voz masculina; no hay voces femeninas ni otros idiomas documentados.
- Sin clonación de voz ni control explícito de emoción o estilo; la variación prosódica es aleatoria y no dirigida.
- Riesgo de artefactos prosódicos en textos largos o con estructuras sintácticas atípicas; la model card reconoce episodios previos de "doble voz" o "gallo" mitigados con el GRU autorregresivo, pero no cuantifica la tasa residual.
- La calidad en cifras, siglas y extranjerismos depende de reglas fijas de conversión a fonemas, sin diccionario; puede fallar en términos no contemplados.
- La aleatoriedad de la entonación implica que la salida no es determinista salvo que se fije semilla, lo que debe tenerse en cuenta en pruebas y producción.
- No se documentan el volumen ni la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos de origen de los datos.
- La licencia Apache 2.0 permite uso comercial y modificación, pero no se ofrecen garantías sobre la calidad del audio en producción.
- El proyecto registra 0 descargas y 1 like en el momento de la ficha, con creación el 15 de diciembre de 2026 y última actualización el 17 de diciembre de 2026: es un modelo muy reciente y con validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CentralitaAI/torito-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CentralitaAI/torito-tts
- Sitio del autor: https://centralita.ai
