# AmphionLive/AmphionLive-1.0-Talker

## Resumen

AmphionLive-1.0-Talker es el componente Talker de un sistema de síntesis de voz (TTS) desarrollado por AmphionLive, afinado sobre el modelo base Dots TTS SOAR de dots-studio. El repositorio contiene únicamente el núcleo del Talker (`model.safetensors`) en BF16, junto con el vocoder y el codificador de hablante en FP32, el tokenizador, la configuración del modelo y las estadísticas de normalización latente. No es un modelo de lenguaje autónomo, sino una pieza de un pipeline TTS más amplio que requiere el servidor AmphionLive para funcionar.

El modelo se ha afinado con condicionamiento de voz de referencia fija, lo que lo orienta a la generación de habla con una identidad vocal concreta. Con aproximadamente 2.198 millones de parámetros en el checkpoint compartido, está pensado para integrarse en el servidor de voz de AmphionLive configurando la ruta `dots_path` al directorio local y desactivando `talker_bridge`.

La relevancia de esta ficha es limitada: se trata de un artefacto de despliegue interno (6 descargas, 0 likes, sin pipeline declarado), no de un modelo de propósito general. Su interés reside en la documentación de memoria de despliegue que incluye, con mediciones reales sobre una NVIDIA A100 de 80 GB para distintos checkpoints del ecosistema AmphionLive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dots TTS (Talker basado en transformer, derivado de Dots TTS SOAR); incluye vocoder y codificador de hablante |
| Parametros totales | 2.198.091.778 (checkpoint compartido, dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la documentación menciona una caché del Thinker de 8.192 slots en el servidor) |
| Tipos de cuantizacion | BF16 (Talker), FP32 (vocoder y codificador de hablante); el servidor soporta cuantización NF4 del Talker (`--talker-llm-quantization nf4`) con cómputo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Talker de TTS derivado de Dots TTS SOAR, con el núcleo almacenado en BF16 y los pesos de vocoder y codificador de hablante conservados en su precisión original FP32. El paquete incluye tokenizador, configuración, estadísticas de normalización latente y ficheros de integridad (`export.json` con checksums y `SOURCE_MANIFEST.json` con los artefactos fuente originales en FP32). Se ha afinado con condicionamiento de voz de referencia fija, lo que sugiere un entrenamiento supervisado sobre pares audio-texto con una voz de referencia constante.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona el uso de una caché del Thinker de 8.192 slots y una fila DiT de 64 parches en el servidor de referencia, lo que indica que el sistema completo combina un componente tipo LLM (Thinker), el Talker aquí publicado y un decodificador DiT, pero no se detalla la arquitectura interna del Talker más allá de su origen en Dots TTS SOAR.

## Capacidades

- Síntesis de voz (TTS) con condicionamiento de voz de referencia fija.
- Generación de audio en streaming dentro del servidor AmphionLive.
- Integración con un componente Thinker (backbone tipo LLM) y un decodificador DiT en el pipeline completo.
- Soporte de subtítulos en vivo (live captions) en el servidor, desactivables.
- Soporte de cuantización NF4 del Talker para reducir memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio de voz con identidad fija: el modelo se integra en el servidor AmphionLive apuntando `dots_path` al directorio del checkpoint y desactivando `talker_bridge`, adecuado para asistentes con una voz corporativa consistente.
- Despliegue en producción con presupuesto de memoria ajustado: la variante NF4 del Talker reduce el pico de GPU entre 1,9 y 2,1 GiB según el checkpoint, útil en A100 compartidas.
- Generación de audio en streaming: el servidor completa una respuesta de audio en streaming por sesión, apto para interfaces conversacionales de baja latencia.
- Reproducción de voz de referencia: al estar afinado con condicionamiento de voz fija, sirve para clonar o mantener una voz concreta en aplicaciones de narración.
- Integración en pipelines de subtitulado: el servidor soporta subtítulos en vivo, útil para accesibilidad en tiempo real.
- Evaluación de memoria y capacidad: las tablas de picos de GPU y RAM del repositorio permiten dimensionar despliegues de 0,6B a 9B en A100 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí incluye mediciones de memoria de despliegue medidas sobre una NVIDIA A100 80 GB con una sesión, caché del Thinker de 8.192 slots, un Talker compartido, una fila DiT de 64 parches y subtítulos desactivados:

| Checkpoint | BF16 pico GPU (GiB) | BF16 pico RAM host (GiB) | NF4 Talker pico GPU (GiB) | NF4 Talker pico RAM host (GiB) |
|---|---:|---:|---:|---:|
| 0.6B (checkpoint anterior) | 13,1 | 19,2 | 11,2 | 19,1 |
| 1.7B | 15,2 | 19,4 | 13,3 | 19,4 |
| 4B | 19,9 | 19,2 | 18,0 | 19,4 |
| 9B | 28,4 | 20,4 | 26,5 | 20,4 |

Estimaciones de pesos solo del backbone Thinker (sin componentes compartidos, adaptadores, cabezas ni buffers):

| Backbone Thinker | Pesos BF16 o FP16 (GiB) | Pesos FP32 (GiB) |
|---|---:|---:|
| 0.6B | 1,11 | 2,22 |
| 1.7B | 3,20 | 6,41 |
| 4B | 7,49 | 14,98 |
| 9B | 16,68 | 33,36 |

## Requisitos de hardware

- VRAM estimada: el checkpoint Talker publicado pesa unos 4,4 GB en BF16 (2.198 millones de parámetros); el pico del servidor completo depende del checkpoint Thinker elegido (13,1 GiB para 0,6B hasta 28,4 GiB para 9B en BF16).
- GPU recomendadas: NVIDIA A100 80 GB para las mediciones documentadas; no se documentan pruebas en otras GPU.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU consumer; el pico mínimo medido (11,2 GiB con NF4 en 0,6B) quedaría dentro de los 24 GB de una RTX 4090, pero no hay medición oficial.
- Opciones de despliegue: servidor AmphionLive (con `dots_path` y `talker_bridge: false`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que cada ejecución completó una respuesta de audio en streaming por sesión.
- RAM host: pico medido entre 16,6 y 20,4 GiB según checkpoint.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos TTS en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AmphionLive-1.0-Talker | 2.198 M (checkpoint compartido) | no disponible | Apache 2.0 | Hugging Face |
| Dots TTS SOAR (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas TTS | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el servidor AmphionLive y el resto del pipeline (Thinker, DiT, vocoder) para funcionar.
- El condicionamiento de voz es fijo, lo que limita la variedad de voces sin reentrenamiento.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- No se documentan sesgos conocidos ni tasas de alucinación, pero al ser un modelo TTS el riesgo se traslada a errores de pronunciación y prosodia.
- Los picos de memoria medidos corresponden a un perfil concreto (una sesión, caché de 8.192 slots, una fila DiT de 64 parches); más sesiones concurrentes, cachés mayores o subtítulos en vivo elevan el consumo.
- El modelo se distribuye como artefacto de despliegue interno con muy poca adopción (6 descargas, 0 likes) y sin pipeline declarado; no hay garantías de mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero los pesos derivan de Dots TTS SOAR, también Apache 2.0; conviene revisar los términos del modelo base.
- No se han publicado benchmarks de calidad de audio (MOS, WER) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Revisión original en FP32: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker/tree/728a2898160910ff22a4bd8df27fbe0ae32ad033
- Checkpoint 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Checkpoint 4B: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Checkpoint 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Guía de serving de AmphionLive: https://github.com/AmphionTeam/AmphionLive/blob/33f95782cf65badcea478c4a0e7cbe9c04fbc078/model_serving/README.md
- Modelo base Dots TTS SOAR: https://huggingface.co/dots-studio/dots.tts-soar
