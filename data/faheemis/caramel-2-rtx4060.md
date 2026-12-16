# faheemis/caramel-2-rtx4060

## Resumen

Caramel-2 RTX 4060 es un port no oficial a PyTorch del modelo de síntesis de voz Caramel-2 de Cloudy (naklecha/caramel-2), adaptado por el usuario faheemis para ejecución local en GPU NVIDIA, específicamente en una RTX 4060 Laptop de 8 GB. Resuelve el problema de generar voz en inglés de forma totalmente offline en hardware de consumo, con soporte para dos voces (femenina y masculina), seis tonos, marcas de pausa, streaming y selección automática entre hasta cuatro tomas candidatas.

El repositorio no contiene pesos propios: es un runtime (código de inferencia, tests, ejemplos de audio y benchmarks) que descarga en la primera ejecución aproximadamente 2,4 GB de pesos y tokenizador desde el checkpoint original sin cuantizar ni fine-tuning. El modelo base pertenece a la familia Caramel-2 y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que demuestra una optimización práctica con CUDA graphs que acelera la inferencia 3,72× respecto al modo eager en la misma RTX 4060, alcanzando 3,49× tiempo real en generación de un solo take y 94 ms de latencia hasta el primer bloque en streaming. Es un caso de estudio útil para desarrolladores que quieran desplegar TTS local en portátiles con GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS tipo difusión/flow-matching con vocoder; detalles de la arquitectura base no publicados en la ficha) |
| Parametros totales | No disponible (pesos descargados ~2,4 GB en BF16, sin cuantizar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; recibe texto de entrada y genera audio) |
| Tipos de cuantizacion | No disponible; el port usa el checkpoint original sin cuantizar en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (model.safetensors, vocoder.safetensors, voices.safetensors) + config.json y tokenizer.json |
| Frecuencia de salida | 48 kHz, 24 bits, mono, WAV |
| Requisitos de GPU | NVIDIA con soporte nativo de BF16; probado en RTX 4060 Laptop 8 GB |
| Entorno probado | Windows, Python 3.12, PyTorch 2.6.0+cu124, CUDA 12.4 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Caramel-2 en la documentación proporcionada: no se especifica si emplea difusión, flow matching, transformer autoregresivo o un híbrido, ni el número de parámetros o la composición del dataset de entrenamiento. Tampoco se indica si hubo RLHF, DPO u otras etapas de alineación.

Lo que sí documenta el port es el pipeline de inferencia: un modelo principal que produce representaciones acústicas a partir de texto y condicionamiento de voz, seguido de un vocoder que las convierte en audio a 48 kHz, más un fichero `voices.safetensors` con las condiciones de las dos voces disponibles. El runtime incluye un pase opcional de condicionamiento de voz original que requiere FFmpeg con libopus. La innovación técnica destacable del repositorio es el uso de CUDA graphs para eliminar el overhead de lanzamiento de kernels: en la misma petición de 10 pasos y un take, el modo eager tarda 5,12 s y el modo con CUDA graph 1,38 s, con salidas WAV idénticas byte a byte en las seis ejecuciones medidas.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a 48 kHz, 24 bits, mono.
- Dos voces predefinidas: `caramel-2-female` (por defecto) y `caramel-2-male`.
- Seis tonos controlables: normal, thinking, happy, excited, serious y shout.
- Marcas de pausa aproximadas en el texto mediante etiquetas `<p:200>`, `<p:500>` y `<p:900>`.
- Control del número de pasos de muestreo: 7 para previsualizaciones, 10 por defecto, 16 para el ajuste de muestreo original.
- Selección automática de la mejor toma entre 1 y 4 candidatas generadas en un mismo batch, mediante una puntuación de calidad acústica estimada.
- Control de semilla (por defecto 697) para reproducibilidad y variación de tomas.
- Streaming de audio por bloques de 320 ms con vocoder con estado, pensado para reproducción en tiempo real.
- Interfaz web local (127.0.0.1:7860) y CLI en PowerShell.
- API Python (`CaramelEngine`) con métodos `generate()` y `stream()`.
- Ejecución completamente offline una vez descargados los pesos.
- No soporta tool calling, function calling, agentes, visión ni audio de entrada; es exclusivamente texto a voz.

## Casos de uso

- Audiolibros y narración de contenido largo: el modelo permite generar voz en inglés con control de tono y pausas, y el modo `--best-of 4` selecciona automáticamente la toma de mayor calidad acústica, lo que reduce el trabajo manual de revisión en producción de narraciones.
- Asistentes de voz locales y offline: al ejecutarse íntegramente en una RTX 4060 sin conexión, es adecuado para aplicaciones de escritorio o domóticas que necesiten TTS sin depender de APIs en la nube ni enviar texto a terceros.
- Prototipado de interfaces conversacionales: la API Python con streaming y bloques de 320 ms permite integrar el modelo en un bucle de diálogo donde la respuesta empieza a sonar antes de completarse la síntesis, con latencia de primer bloque de 94 ms en modo graph caliente.
- Generación de locuciones para vídeo y podcast: la salida a 48 kHz y 24 bits con seis tonos (incluido shout y excited) cubre necesidades de doblaje y locución publicitaria en inglés sin postprocesado pesado.
- Sistemas de accesibilidad: lectura en voz alta de notificaciones, correos o documentos en inglés para usuarios con discapacidad visual, ejecutándose en el propio equipo del usuario con una GPU consumer.
- Pruebas de UX y maquetas de producto: generación rápida de voces de relleno para prototipos de apps móviles o web, usando el modo de 7 pasos (0,82 s para 3,20 s de audio, 3,93× tiempo real) para iterar con rapidez.
- Investigación en TTS y benchmarking de inferencia: el repositorio incluye tests, ejemplos y resultados de benchmark reproducibles, útil como referencia para comparar técnicas de optimización como CUDA graphs en modelos de audio.

## Benchmarks y rendimiento

Resultados publicados por el autor en una RTX 4060 Laptop GPU (8 GB), prompt en inglés, voz femenina, tono normal, semilla 697. Mediana de tres llamadas cronometradas tras un warm-up, incluyendo procesamiento de texto, síntesis, vocoder, mastering con FFmpeg y escritura de fichero.

| Modo | Pasos | Tomas | Audio | Mediana generación | Velocidad vs. tiempo real | Pico asignado |
|---|---:|---:|---:|---:|---:|---:|
| Eager | 10 | 1 | 4,80 s | 5,12 s | 0,94× | 2.494 MiB |
| CUDA graph | 10 | 1 | 4,80 s | 1,38 s | 3,49× | 2.502 MiB |
| CUDA graph | 7 | 1 | 3,20 s | 0,82 s | 3,93× | 2.444 MiB |
| CUDA graph | 16 | 1 | 4,16 s | 1,69 s | 2,46× | 2.492 MiB |
| CUDA graph | 16 | 4 | 3,68 s | 2,56 s | 1,44× | 2.510 MiB |

Datos adicionales medidos:

| Metrica | Valor |
|---|---|
| Aceleración CUDA graphs vs. eager (10 pasos, 1 toma) | 3,72× |
| Latencia hasta primer bloque en streaming (graph caliente) | 94 ms (mediana) |
| Latencia hasta primer bloque tras cambiar ajustes | 694 ms |
| Tiempo de carga del modelo en caché | 1,98 s |
| Tiempo de la primera llamada graph de 10 pasos | 1,98 s |
| Pico de memoria (excluye overhead del driver) | ~2,5 GiB |

No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, etc.) en la información disponible. El propio autor advierte que estas cifras describen un portátil y una frase, y no miden calidad de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,5 GiB de pico asignado por PyTorch en BF16 sin cuantizar (el autor indica 2.444–2.510 MiB según configuración), más overhead del driver.
- GPU recomendadas: cualquier NVIDIA con soporte nativo de BF16; probado específicamente en RTX 4060 Laptop de 8 GB. Por el uso de memoria, cabe holgadamente en GPUs consumer con 4 GB o más de VRAM compatibles con BF16 (RTX 30/40 series, entre otras).
- Cabe en GPU consumer: sí, en RTX 4060 Laptop y previsiblemente en modelos equivalentes o superiores; el autor no verifica otros sistemas.
- Almacenamiento: ~2,4 GB de pesos y tokenizador descargados en la caché de Hugging Face.
- Opciones de despliegue: runtime propio en PyTorch (interfaz web local y CLI), más API Python `CaramelEngine`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput estimados: 3,49× tiempo real con CUDA graph a 10 pasos (1,38 s para 4,80 s de audio), 3,93× a 7 pasos, 2,46× a 16 pasos; streaming con primer bloque en 94 ms en graph caliente.
- Entorno probado: Windows, Python 3.12, PyTorch 2.6.0+cu124, driver NVIDIA con CUDA 12.4. FFmpeg con libopus es opcional (necesario para el pase de condicionamiento de voz original).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos TTS en la información proporcionada. Como referencia cualitativa de la categoría (TTS local en inglés), podrían considerarse alternativas como Piper, Coqui XTTS o Kokoro, pero no se han encontrado en la documentación datos que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2 RTX 4060 | No disponible (~2,4 GB en BF16) | No aplica (TTS) | 3,49× tiempo real en RTX 4060 Laptop (10 pasos) | Apache 2.0 | Hugging Face (port no oficial) |
| Alternativas de la categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- El modelo puede omitir o pronunciar mal palabras; el autor recomienda escuchar antes de usar una grabación en producción.
- El ranking de tomas candidatas estima calidad acústica pero no verifica la transcripción, por lo que puede seleccionar una toma con errores de contenido.
- Las etiquetas de pausa `<p:200>`, `<p:500>` y `<p:900>` son aproximadas, no exactas.
- El streaming omite el mastering de fichero y requiere terminar una petición antes de iniciar la siguiente.
- Los benchmarks se midieron en un único portátil y con una única frase; no son extrapolables a otros sistemas ni miden calidad de voz.
- El código exige una GPU NVIDIA con soporte nativo de BF16; el rendimiento en otros sistemas no está verificado.
- Es un port no oficial del modelo de Cloudy; la licencia Apache 2.0 se hereda del modelo base, pero conviene revisar las condiciones del repositorio original antes de uso comercial.
- No se han publicado datos sobre sesgos del modelo, riesgo de alucinación (aplicable aquí como errores de pronunciación o contenido) ni evaluaciones de robustez.
- La primera ejecución requiere conexión para descargar ~2,4 GB de pesos; después puede funcionar offline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/faheemis/caramel-2-rtx4060
- Modelo original de Cloudy (Caramel-2): https://huggingface.co/naklecha/caramel-2
- Checkpoint original usado (commit c9d3330): https://huggingface.co/naklecha/caramel-2/tree/c9d3330b16626cbbf49339387c67386326aed792
- Ejemplo de audio, voz femenina: https://huggingface.co/faheemis/caramel-2-rtx4060/resolve/main/female.wav
- Ejemplo de audio, voz masculina: https://huggingface.co/faheemis/caramel-2-rtx4060/resolve/main/male.wav
- Documentación de uv (gestor de paquetes usado en la instalación): https://docs.astral.sh/uv/
