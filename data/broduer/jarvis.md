# broduer/Jarvis

## Resumen

Jarvis LVM es un paquete de síntesis de voz (text-to-speech) en inglés británico con entrega de "mayordomo", desarrollado por el usuario broduer y publicado en Hugging Face. No es un modelo entrenado desde cero: empaqueta el modelo Kokoro-82M en formato ONNX cuantizado a INT8, junto con el conjunto completo de voces de Kokoro, tres vectores de estilo propios, un planificador de entrega y una CLI en Python, todo en un único repositorio de 0,1 GB. El objetivo es ofrecer una voz masculina británica grave y pausada que se ejecute íntegramente en CPU, sin claves de API ni peticiones de red durante la síntesis.

La relevancia del paquete radica en su enfoque "local-first" y en el ajuste de la prosodia: el vector de estilo combina tres voces masculinas británicas con un tono mediano de 105-114 Hz (frente a los 137 Hz de la voz estándar `bm_george`), y el planificador de entrega divide la respuesta en fronteras de frase y cláusula, inserta pausas medidas y ralentiza la cláusula final. Está pensado para el asistente de escritorio OpenJarvis y para productos que necesiten una voz de asistente en hardware CPU convencional.

El modelo subyacente, Kokoro-82M, tiene 82 millones de parámetros y genera audio a 24 kHz, mono, PCM de 16 bits. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS neuronal) exportado a ONNX; el paquete añade vectores de estilo y un planificador de entrega en Python |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | inglés británico (código `en-gb`); la model card declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (modelo) y `.npy` (vectores de estilo); audio de salida WAV 24 kHz mono 16-bit PCM |

## Arquitectura y entrenamiento

Jarvis LVM no entrena un modelo nuevo: reutiliza Kokoro-82M de hexgrad, un modelo de síntesis de voz de 82 millones de parámetros, y lo distribuye en formato ONNX cuantizado a INT8 para inferencia en CPU. Sobre esa base, el autor añade tres vectores de estilo (`jarvis-prime`, `jarvis-classic` y `jarvis-deep`) que se construyen mezclando tres voces masculinas británicas del conjunto de voces de Kokoro, y un planificador de entrega que controla la cadencia.

El planificador de entrega segmenta el texto en fronteras de frase y cláusula, inserta pausas medidas y ralentiza la cláusula terminal; la velocidad por defecto es 0,95. El paquete incluye además una CLI (`jarvis-lvm`) y una API Python (`JarvisLVM`) que carga la sesión ONNX una sola vez, serializa la síntesis internamente y es segura para llamadas desde hilos trabajadores. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que el autor no entrena el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés británico con entrega pausada y grave.
- Tres presets de voz: `jarvis-prime` (por defecto), `jarvis-classic` (más brillante) y `jarvis-deep` (la más grave).
- Modo de estilo `jarvis` (entrega medida, por defecto) o `off` (entrega plana).
- Control de velocidad (`--speed`, por defecto 0,95) y de idioma Kokoro (`--lang en-gb`).
- Limpieza opcional de Markdown y acrónimos antes de sintetizar; opción `--raw` para saltarla.
- Lectura de guiones desde fichero UTF-8 (`--text-file`).
- Fijado de hilos CPU de ONNX (`--intra-threads`).
- Listado de todas las voces disponibles (`--list-voices`).
- Ejecución íntegra en CPU, sin CUDA, sin clave de API y sin peticiones de red durante la síntesis.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un modelo TTS.

## Casos de uso

- Asistente de escritorio OpenJarvis: copiar `voices/jarvis-prime.npy` al directorio de voces de la aplicación como `jarvis-original.npy`, seleccionarlo en el selector de voz y configurar `voice_speed = 0.95` y `voice_style = "jarvis"` en `~/.openjarvis/config.toml`. El paquete ya incluye el modelo Kokoro y `voices-v1.0.bin`, por lo que funciona de forma autónoma.
- Productos de voz con requisito de privacidad: al no realizar peticiones de red durante la síntesis ni necesitar servidor de licencias, es adecuado para entornos con datos sensibles o sin conectividad.
- Notificaciones y avisos del sistema: la CLI permite generar un WAV a partir de un texto o de un fichero de guion, integrable en scripts de arranque, alertas de monitorización o avisos de estado.
- Atención al cliente automatizada con voz de marca: los tres presets permiten fijar un timbre consistente (grave y pausado) en respuestas generadas por un LLM, con la cadencia controlada por el planificador de entrega.
- Distribución comercial de software de escritorio: la licencia Apache 2.0 permite incorporar la carpeta tal cual en un producto, sin cuenta ni clave de API.
- Generación de audio para documentación o demos: la API Python (`JarvisLVM.synthesize`) devuelve el WAV en memoria junto con la duración y la frecuencia de muestreo, lo que facilita la generación por lotes desde un pipeline.
- Accesibilidad en equipos sin GPU: al ejecutarse solo en CPU con Python 3.10-3.12, cubre portátiles y equipos de oficina sin acelerador gráfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos cualitativos de prosodia: tono mediano de 105-114 Hz frente a 137 Hz de la voz estándar `bm_george`, y una velocidad de 0,95 por defecto (a 1,0 el preset suena aproximadamente un 5 % más rápido y algo más brillante).

## Requisitos de hardware

- VRAM: no aplica; el paquete es solo CPU y no requiere CUDA.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en cualquier equipo con CPU convencional; la model card no especifica requisitos mínimos de CPU ni de RAM, más allá de Python 3.10-3.12 y las dependencias de `requirements.txt`.
- Tamaño del repositorio: 0,1 GB, lo que incluye el modelo ONNX INT8, el conjunto de voces y los vectores de estilo.
- Opciones de despliegue: CLI `jarvis-lvm`, API Python `JarvisLVM`, integración con OpenJarvis y uso directo de `kokoro-onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponible. La model card solo muestra un ejemplo de ejecución (salida de 5,54 s con 3 segmentos y 6 hilos), sin cifras de rendimiento sistemáticas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jarvis LVM (broduer) | 82 M (Kokoro-82M INT8) | no aplica (TTS) | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 2 likes |
| Kokoro-82M (hexgrad) | 82 M | no aplica (TTS) | no disponible | Apache 2.0 | Modelo base del que deriva Jarvis LVM |
| Otras voces Kokoro (p. ej. `bm_george`) | 82 M | no aplica (TTS) | tono mediano de 137 Hz frente a 105-114 Hz de Jarvis | Apache 2.0 | Incluidas en el conjunto de voces de Kokoro |

No se dispone de datos de benchmarks ni de comparativas con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- No es un clon de voz de Paul Bettany: la model card indica explícitamente que no se entrenó con audio de películas de Marvel, que no reproduce su semejanza exacta y que un clon literal requeriría un modelo de voz de referencia con licencia y permiso del actor.
- Solo inglés británico (`en-gb`); no hay soporte multilingüe documentado.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí hay riesgo de pronunciación incorrecta de acrónimos o términos técnicos; la limpieza de Markdown y acrónimos es opcional (`--raw` la desactiva).
- La licencia Apache 2.0 permite uso comercial, pero el paquete no incluye servidor de licencias ni cuenta; el autor recomienda distribuir una etiqueta de commit concreta para reproducibilidad.
- La model card está truncada en la información disponible, por lo que pueden existir advertencias adicionales en la sección de despliegue en producto que no se han podido revisar.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/broduer/Jarvis
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Muestras de audio (relativas al repositorio): `samples/jarvis-prime-greeting.wav`, `samples/jarvis-prime-briefing.wav`, `samples/jarvis-prime-status.wav`, y equivalentes para `jarvis-classic` y `jarvis-deep`
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
