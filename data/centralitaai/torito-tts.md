# CentralitaAI/torito-tts

## Resumen

Torito TTS V1 es un modelo de síntesis de voz (text-to-speech) en español de España desarrollado por Centralita.ai. Se trata de una voz masculina a 24 kHz con 12,2 millones de parámetros, diseñada específicamente para ejecutarse en CPU sin necesidad de GPU, conexión a internet ni modelos auxiliares. El modelo se distribuye como un único script (`torito.py`) acompañado de un fichero de pesos de 49 MB en formato safetensors, bajo licencia Apache 2.0.

La propuesta de valor es la eficiencia extrema: en un solo núcleo de CPU genera audio aproximadamente 13 veces más rápido de lo que dura la locución. Incluye un mecanismo de variación de entonación que sortea entre 8 tipos de curva melódica aprendidos de las grabaciones originales, evitando la monotonía típica de los TTS deterministas. La arquitectura combina un módulo de predicción de entonación, un transformer no autorregresivo tipo FastSpeech con un refinador GRU autorregresivo para el espectrograma, y un vocoder convolucional estilo Vocos.

Es relevante ahora porque demuestra que es posible obtener síntesis de voz de calidad aceptable en español peninsular con un modelo de apenas 12 M de parámetros y despliegue trivial en entornos sin aceleración hardware, lo que abre la puerta a integraciones en dispositivos embebidos, aplicaciones de escritorio y servicios de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: predictor de entonación (0,81 M), transformer no autorregresivo tipo FastSpeech con refinador GRU (7,81 M) y vocoder convolucional estilo Vocos (3,60 M) |
| Parametros totales | 12,2 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa frases; las de más de 24 palabras se trocean por signos de puntuación) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de 49 MB; no se documentan cuantizaciones) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`torito.safetensors`) |

## Arquitectura y entrenamiento

El modelo se compone de tres módulos encadenados. El primero, de 0,81 M de parámetros, predice para cada palabra uno de 8 tipos de entonación (contorno melódico y duración) a partir de las letras, los signos y la posición de la palabra en la frase, condicionado por el tipo de la palabra anterior. Estos 8 tipos se aprendieron de forma no supervisada de las grabaciones. En inferencia se muestrean con temperatura 0,6 entre los tipos más probables que acumulan el 80 % de probabilidad, con una penalización para evitar repeticiones consecutivas.

El segundo módulo, de 7,81 M de parámetros, convierte el texto en fonemas del castellano mediante reglas fijas (sin espeak ni diccionarios) y genera el espectrograma (100 bandas, 100 cuadros por segundo) de forma no autorregresiva con 4 bloques de lectura y 4 de escritura de ancho 192, al estilo FastSpeech. El alineamiento texto-audio durante el entrenamiento se obtiene por búsqueda monótona tipo Glow-TTS, y un discriminador de espectrograma actúa como juez. Como novedad en la V1, un refinador GRU de 2 capas (0,97 M, integrado en este módulo) completa el espectrograma cuadro a cuadro de forma autorregresiva para evitar el artefacto de doble altura tonal en las transiciones, con una pre-red que aplica dropout aleatorio del 50 % al cuadro anterior. Este refinador se entrenó por separado con el resto de módulos congelados.

El tercer módulo, de 3,60 M de parámetros, es un vocoder convolucional estilo Vocos: 8 bloques convolucionales predicen módulo y fase por cuadro y una transformada de Fourier inversa fija reconstruye la onda a 24 kHz. Se entrenó con discriminadores de periodo y de espectro. Los datos de entrenamiento consisten en 65.568 frases (62 horas de audio) generadas con Qwen3-TTS-12Hz-1.7B-Base (Apache 2.0) a partir de la voz del autor del modelo.

## Capacidades

- Síntesis de voz en español de España con voz masculina a 24 kHz.
- Generación de entonación variable y no determinista: cada inferencia sortea entre curvas melódicas plausibles; con semilla fija el resultado es reproducible.
- Control de velocidad de habla (`--velocidad`) y de número de hilos de CPU (`--hilos`).
- Procesamiento de frases largas mediante troceado automático por signos de puntuación con contexto a ambos lados.
- Ejecución íntegra en CPU sin GPU, sin conexión de red y sin modelos auxiliares.
- Interfaz de línea de comandos (`torito.py`) y API de Python (`Torito`, `guarda_wav`).
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Atención al cliente telefónica o por voz: el modelo puede sintetizar respuestas en español peninsular en tiempo real sobre CPU, integrándose en centralitas virtuales o IVR donde no hay GPU disponible.
- Sistemas embebidos y dispositivos IoT: con 12,2 M de parámetros y 49 MB de pesos, cabe en dispositivos con recursos limitados (Raspberry Pi, routers, electrodomésticos conectados) para avisos hablados.
- Aplicaciones de escritorio y accesibilidad: lectores de pantalla, asistentes locales o herramientas de accesibilidad que necesitan voz en español sin depender de servicios en la nube.
- Generación de audiolibros y contenido narrativo: la variación de entonación por sorteo evita la monotonía en locuciones largas, y el troceado automático permite procesar párrafos extensos.
- Pruebas y prototipado de asistentes conversacionales: al ser un único script con API Python sencilla, permite iterar rápidamente en pipelines de voz sin infraestructura de inferencia compleja.
- Sistemas de anuncios y megafonía automatizada: generación offline de avisos con cifras, fechas y horas (el modelo incluye muestras específicas para números y fechas), útil en transporte, comercio o instalaciones públicas.
- Generación de datos sintéticos de voz para aumento de datasets: al ser determinista con semilla fija y permitir variación de entonación, puede producir múltiples realizaciones de una misma frase para entrenar otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento proporcionado por el autor es que, en un solo núcleo de CPU, el modelo genera audio aproximadamente 13 veces más rápido de lo que dura la locución.

## Requisitos de hardware

- VRAM estimada: 0 GB (diseñado para CPU; no requiere GPU).
- GPU recomendadas: no aplica; el modelo está pensado para ejecutarse en procesador.
- Cabe en cualquier CPU moderna: el autor reporta ejecución en un solo núcleo con throughput ~13x tiempo real.
- Memoria RAM estimada: no disponible explícitamente, pero los pesos ocupan 49 MB en safetensors, por lo que el consumo total es del orden de cientos de MB incluyendo torch y numpy.
- Opciones de despliegue: script propio `torito.py` con dependencias `torch`, `numpy` y `safetensors` (versión CPU de torch); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un TTS de este tipo).
- Latencia y throughput: ~13x tiempo real en un núcleo de CPU según el autor.
- Requisitos de software: Python 3.10 o superior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Ejecución | Disponibilidad |
|---|---|---|---|---|---|
| Torito TTS V1 | 12,2 M | Frases (troceado >24 palabras) | Apache 2.0 | CPU, sin GPU | Hugging Face (CentralitaAI/torito-tts) |
| Qwen3-TTS-12Hz-1.7B-Base | 1.700 M | No disponible | Apache 2.0 | GPU recomendada | Hugging Face (Qwen) |
| Piper (voces es_ES) | No disponible | Frases | MIT (proyecto) | CPU | GitHub / Hugging Face |
| Coqui XTTS v2 | ~470 M | Multilingüe, clonación | CPML (no comercial) | GPU recomendada | Hugging Face (Coqui) |

Torito TTS se distingue por su tamaño extremadamente reducido (12,2 M frente a cientos o miles de millones en alternativas) y por su enfoque exclusivo en español de España con ejecución en CPU. Frente a Piper, que también apunta a CPU, Torito añade variación de entonación estocástica y un pipeline totalmente autocontenido en un solo script. Frente a XTTS v2, Torito no ofrece clonación de voz ni multilingüismo, pero su licencia Apache 2.0 es permisiva para uso comercial, a diferencia de la CPML de Coqui.

## Limitaciones y advertencias

- Solo soporta español de España y una única voz masculina; no hay clonación de voz ni selección de hablante.
- El audio de entrenamiento es sintético (generado con Qwen3-TTS a partir de la voz del autor), por lo que puede heredar sesgos o artefactos del modelo generador.
- No se han publicado métricas objetivas (MOS, WER, benchmarks) que permitan evaluar la calidad frente a alternativas.
- La variación de entonación por sorteo puede producir resultados inconsistentes entre ejecuciones si no se fija semilla; en producción conviene fijar semilla o validar el rango de variación.
- El troceado de frases de más de 24 palabras puede introducir discontinuidades prosódicas en los puntos de corte.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no incluye garantías de calidad ni soporte; el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto muy reciente y sin validación comunitaria.
- No se documentan cuantizaciones ni optimizaciones para otros formatos de despliegue.
- Riesgo de alucinación no aplica en el sentido habitual de LLM, pero sí existe riesgo de pronunciación incorrecta en palabras fuera del dominio de entrenamiento (nombres propios, extranjerismos, siglas).

## Enlaces

- Hugging Face: https://huggingface.co/CentralitaAI/torito-tts
- Sitio del autor: https://centralita.ai
- Modelo base usado para generar los datos de entrenamiento: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Muestras de audio: https://huggingface.co/CentralitaAI/torito-tts/tree/main/muestras
