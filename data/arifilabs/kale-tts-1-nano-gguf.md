# ArifiLabs/Kale-TTS-1-Nano-GGUF

## Resumen

Kale-TTS-1-Nano-GGUF es una conversión a formato GGUF del modelo de síntesis de voz Kale-TTS-1-Nano, desarrollado originalmente por KaleComputer y empaquetado por ArifiLabs para su uso con el runtime nativo en C++20 `llama-voice.cpp`. El resultado es un único fichero de 22,6 MiB que integra el modelo acústico neuronal, diez embeddings de voz para inglés estadounidense y británico, los léxicos de pronunciación CMUdict de EE. UU. y GB, y el sistema neural de respaldo KG2P (BiGRU) para conversión grafema-fonema.

La propuesta principal es eliminar por completo la pila habitual de Python, ONNX Runtime y Node.js G2P, sustituyéndola por un único artefacto GGUF ejecutable en CPU pura sin uso de VRAM. Según los datos del autor, alcanza 118,5x tiempo real en un Ryzen 7 7840HS con 0 MiB de VRAM y una paridad de forma de onda de coseno 0,9996 frente a ONNX Runtime.

El modelo base cuenta con 16.259.571 parámetros según los metadatos del Hub y está orientado exclusivamente a inglés. Es relevante para despliegues en dispositivos sin GPU, entornos embebidos o aplicaciones de bajo consumo donde se requiere TTS local sin dependencias pesadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico neuronal con frontend KG2P (BiGRU) y léxicos CMUdict embebidos |
| Parámetros totales | 16.259.571 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantización | GGUF (fichero único `kale-nano.gguf`, 22,6 MiB) |
| Idiomas soportados | inglés (variantes US y UK) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo acústico neuronal más allá de su naturaleza de red neuronal para síntesis de voz. El paquete GGUF integra en un solo fichero: el modelo acústico, 10 embeddings de hablante (voces US/UK), los léxicos de pronunciación CMUdict para inglés estadounidense y británico, y un sistema neural de respaldo KG2P basado en BiGRU para la conversión grafema-fonema cuando una palabra no está en el léxico.

El modelo original fue desarrollado por KaleComputer bajo licencia Apache-2.0, incluyendo las tablas léxicas `dizione`. La conversión a GGUF y el runtime nativo C++20 (`tools/convert_kale_gguf.py` y `src/models/kale_tts.cpp`) son obra de ArifiLabs dentro del proyecto `llama-voice.cpp`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz a 24 kHz en inglés estadounidense y británico.
- Diez voces de hablante embebidas (US/UK).
- Conversión grafema-fonema mediante léxicos CMUdict embebidos y respaldo neural KG2P (BiGRU).
- Ejecución en CPU pura sin uso de GPU (0 MiB de VRAM).
- Fichero GGUF autocontenido de 22,6 MiB, sin dependencias de Python, ONNX Runtime ni Node.js.
- Integración con el runtime `llama-voice.cpp` mediante CLI (`llama-voice-cli`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz local en dispositivos sin GPU: el modelo se ejecuta íntegramente en CPU con 0 MiB de VRAM, lo que permite integrar TTS en Raspberry Pi, mini-PC o portátiles sin acelerador gráfico.
- Asistentes de voz embebidos en aplicaciones de escritorio: el fichero GGUF único de 22,6 MiB se distribuye junto al binario de `llama-voice.cpp`, evitando instalar Python, ONNX Runtime y Node.js en el entorno del usuario final.
- Generación de avisos y notificaciones habladas en inglés: con 118,5x tiempo real en CPU, se pueden sintetizar mensajes cortos en milisegundos sin latencia perceptible.
- Narración de contenido en inglés en herramientas de accesibilidad: las diez voces US/UK embebidas permiten ofrecer varias opciones de timbre sin descargar modelos adicionales.
- Prototipado rápido de interfaces de voz: la CLI `llama-voice-cli` permite generar archivos WAV desde línea de comandos para validar guiones y pronunciaciones antes de integrar TTS en producción.
- Sistemas de megafonía o kioscos con recursos limitados: el reducido tamaño del modelo y la ausencia de dependencias externas simplifican el despliegue en entornos con almacenamiento y memoria restringidos.
- Pruebas de regresión de calidad de voz: la paridad de coseno 0,9996 frente a ONNX Runtime permite usar la conversión GGUF como referencia en pipelines de verificación de audio.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del autor:

| Métrica | Valor | Entorno |
|---|---|---|
| Velocidad de síntesis | 118,5x tiempo real | Ryzen 7 7840HS, CPU pura |
| Uso de VRAM | 0 MiB | CPU pura |
| Paridad de forma de onda (coseno) | 0,9996 frente a ONNX Runtime | — |
| Tamaño del fichero GGUF | 22,6 MiB | — |
| Frecuencia de muestreo de salida | 24 kHz | — |

No se han publicado resultados de benchmarks estándar (MOS, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (ejecución en CPU pura).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier CPU moderna; el benchmark de referencia usa un Ryzen 7 7840HS.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20 con CLI `llama-voice-cli`).
- Latencia y throughput: 118,5x tiempo real en Ryzen 7 7840HS según el autor.
- Almacenamiento: 22,6 MiB para el fichero `kale-nano.gguf`.
- Checksum SHA256 del fichero: `5cebbf01a6584ec02a3da837a4cd71c7ee3a938e4db3204aa244874df6424da3`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada. Como referencia estructural:

| Modelo | Parámetros | Formato | Licencia | Ejecución |
|---|---|---|---|---|
| Kale-TTS-1-Nano-GGUF | 16.259.571 | GGUF único (22,6 MiB) | Apache-2.0 | CPU pura, `llama-voice.cpp` |
| Kale-TTS-1-Nano (original) | 16.259.571 | no disponible | Apache-2.0 | Pila Python + ONNX Runtime + Node.js |
| Alternativas TTS comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés (variantes US y UK); no hay soporte multilingüe documentado.
- El modelo está orientado exclusivamente a síntesis de voz; no es un LLM y no realiza generación de texto, razonamiento ni tool calling.
- La información sobre sesgos, riesgo de alucinación en pronunciación y calidad subjetiva (MOS) no está disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las atribuciones exigidas al modelo original de KaleComputer y las tablas léxicas `dizione`.
- El runtime `llama-voice.cpp` es un proyecto de ArifiLabs; la disponibilidad y mantenimiento del mismo condicionan el despliegue.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se documentan mecanismos de control de prosodia, emoción ni clonación de voz más allá de las diez voces embebidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Kale-TTS-1-Nano-GGUF
- Modelo base: https://huggingface.co/KaleComputer/kale-tts-1-nano
- Runtime `llama-voice.cpp`: https://github.com/ArifiLabs/llama-voice.cpp
- Hub del producto: https://arifilabs.com/llama-voice-cpp/
