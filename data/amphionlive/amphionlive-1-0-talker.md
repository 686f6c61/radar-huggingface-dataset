# AmphionLive/AmphionLive-1.0-Talker

## Resumen

AmphionLive-1.0-Talker es el componente de síntesis de voz en streaming del sistema AmphionLive-1.0, un agente de interacción por voz full-duplex de código abierto desarrollado por el equipo AmphionLive. Su función es convertir en habla el texto generado por el módulo Thinker durante llamadas conversacionales en tiempo real, trabajando de forma acoplada a un codificador de audio Nemotron en streaming.

El modelo se ha afinado a partir de Dots TTS SOAR con condicionamiento de voz por referencia fija, lo que permite mantener una identidad vocal consistente a lo largo de la conversación. El núcleo del Talker (`model.safetensors`) se distribuye en BF16, mientras que el vocoder y el codificador de hablante conservan precisión FP32 original. El paquete incluye tokenizer, configuración del modelo y estadísticas de normalización latente.

Con 2.198.091.778 parámetros totales y un repositorio de 14,0 GB, el Talker no es un modelo autónomo: requiere emparejarse con uno de los cuatro checkpoints Thinker (0.6B, 1.7B, 4B o 9B) y con el encoder de streaming para formar el servidor de voz completo. Su relevancia actual radica en ser una pieza abierta (Apache 2.0) de un stack full-duplex, un área donde la mayoría de soluciones comerciales permanecen cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (componente TTS derivado de Dots TTS SOAR; pipeline `dots_tts`) |
| Parametros totales | 2.198.091.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (núcleo Talker), FP32 (vocoder y speaker encoder); NF4 para proyecciones de atención y MLP del Talker vía `--talker-llm-quantization nf4` con cómputo BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 núcleo; FP32 vocoder y speaker encoder) |

## Arquitectura y entrenamiento

El Talker es un componente de síntesis de voz en streaming que forma parte de una arquitectura de agente conversacional full-duplex. Se ha obtenido mediante fine-tuning de Dots TTS SOAR con condicionamiento de voz por referencia fija, lo que fija la identidad vocal del hablante durante la interacción. El paquete incluye tokenizer, configuración del modelo y estadísticas de normalización latente, además de un vocoder y un codificador de hablante en FP32.

El sistema completo AmphionLive combina un encoder de streaming Nemotron, un Thinker (LLM de 0.6B a 9B parámetros según checkpoint) y este Talker compartido, que convierte el texto del Thinker en audio en tiempo real. El entrenamiento se apoya en el dataset EmiliaDuplex. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El repositorio incluye `export.json` con checksums y `SOURCE_MANIFEST.json` con los artefactos originales en FP32.

## Capacidades

- Síntesis de voz en streaming a partir de texto generado por el Thinker durante llamadas full-duplex.
- Condicionamiento de voz por referencia fija para mantener una identidad vocal consistente.
- Integración con encoder de streaming Nemotron y con los cuatro checkpoints Thinker (0.6B, 1.7B, 4B, 9B).
- Soporte de cuantización NF4 en las proyecciones de atención y MLP del Talker para reducir memoria en GPU.
- Inclusión de vocoder y speaker encoder en FP32 para preservar calidad de audio.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, multilingüismo, visión ni audio de entrada.

## Casos de uso

- Agentes de voz full-duplex: el Talker convierte en habla las respuestas del Thinker en tiempo real, permitiendo conversaciones interactivas con latencia de streaming sobre una única GPU A100 80 GB.
- Asistentes telefónicos automatizados: con condicionamiento de voz por referencia fija se mantiene una identidad vocal estable en llamadas multi-turno, adecuado para atención al cliente.
- Sistemas de lectura de texto generado: integrado con un Thinker de 0.6B o 1.7B, permite narrar contenido generado dinámicamente con un consumo de VRAM de 13,1 a 15,2 GiB en BF16.
- Prototipado de investigación en interacción por voz: al ser Apache 2.0 y formar parte de un stack abierto, sirve para experimentar con agentes conversacionales full-duplex sin depender de APIs cerradas.
- Despliegue en servidores con GPU de 80 GB: el perfil medido con caché Thinker de 8.192 slots, una sesión y un worker Talker encaja en A100 80 GB, útil para servicios de voz internos.
- Evaluación comparativa de TTS en streaming: al estar emparejado con checkpoints Thinker de distinto tamaño, permite medir el impacto del LLM en la calidad y latencia del habla final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí incluye mediciones de memoria de despliegue del servidor completo (una sesión, A100 80 GB, caché Thinker de 8.192 slots):

| Checkpoint | BF16 pico GPU (GiB) | BF16 pico RAM host (GiB) | NF4 Talker pico GPU (GiB) | NF4 Talker pico RAM host (GiB) |
|---|---:|---:|---:|---:|
| 0.6B (checkpoint anterior) | 13,1 | 19,2 | 11,2 | 19,1 |
| 1.7B | 15,2 | 19,4 | 13,3 | 19,4 |
| 4B | 19,9 | 19,2 | 18,0 | 19,4 |
| 9B | 28,4 | 20,4 | 26,5 | 20,4 |

Estimaciones de pesos del backbone Thinker (solo pesos, sin componentes compartidos):

| Backbone Thinker | Pesos BF16 o FP16 (GiB) | Pesos FP32 (GiB) |
|---|---:|---:|
| 0.6B | 1,11 | 2,22 |
| 1.7B | 3,20 | 6,41 |
| 4B | 7,49 | 14,98 |
| 9B | 16,68 | 33,36 |

## Requisitos de hardware

- VRAM estimada: el servidor completo medido requiere entre 13,1 GiB (Thinker 0.6B, BF16) y 28,4 GiB (Thinker 9B, BF16) en pico; con NF4 Talker baja a 11,2–26,5 GiB.
- RAM host: pico medido de 16,6–20,4 GiB según checkpoint.
- GPU recomendadas: NVIDIA A100 80 GB para los perfiles medidos; los checkpoints 0.6B y 1.7B dejan margen amplio en GPUs de 24 GB o más.
- GPU de consumo: los perfiles 0.6B y 1.7B (13,1–15,2 GiB en BF16) podrían caber en RTX 4090 (24 GB) o similares, aunque no se han publicado mediciones en esas tarjetas.
- Opciones de despliegue: servidor CUDA de AmphionLive (`model_serving/`), con descarga vía `hf download` y configuración en `config/model.yaml` (`dots_path`, `talker_bridge: false`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este componente.
- Latencia y throughput: no se han publicado cifras de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros TTS en streaming en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AmphionLive-1.0-Talker | 2,20B | No disponible | Apache 2.0 | Hugging Face |
| Dots TTS SOAR (modelo base) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Alternativas TTS en streaming | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere emparejarse con un encoder Nemotron de streaming y uno de los cuatro checkpoints Thinker para funcionar.
- Los datos de memoria y rendimiento están medidos en un perfil concreto (una sesión, A100 80 GB, caché de 8.192 slots); más sesiones concurrentes, cachés mayores o más workers elevan el consumo.
- El perfil de 1.7B requirió un prompt de saludo en inglés y mayor sesgo de apertura para obtener respuesta tras un timeout en la prueba estándar, lo que sugiere fragilidad en el arranque de la conversación.
- No se documentan idiomas soportados ni sesgos conocidos del modelo.
- Riesgo de alucinación y errores de pronunciación no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el Talker deriva de Dots TTS SOAR (también Apache 2.0); conviene revisar los términos de los artefactos fuente.
- La cuantización NF4 del Talker reduce VRAM pero puede afectar a la calidad del audio; no se han publicado evaluaciones subjetivas (MOS) al respecto.

## Enlaces

- [Hugging Face: AmphionLive/AmphionLive-1.0-Talker](https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker)
- [Repositorio y documentación en GitHub](https://github.com/AmphionTeam/AmphionLive)
- [Guía de serving en GPU](https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md#the-checkpoint)
- [Dataset EmiliaDuplex](https://huggingface.co/datasets/AmphionLive/EmiliaDuplex)
- [Todos los checkpoints AmphionLive](https://huggingface.co/AmphionLive)
- [Checkpoint Thinker 0.6B](https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B)
- [Checkpoint Thinker 1.7B](https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B)
- [Checkpoint Thinker 4B](https://huggingface.co/AmphionLive/AmphionLive-1.0-4B)
- [Checkpoint Thinker 9B](https://huggingface.co/AmphionLive/AmphionLive-1.0-9B)
- [Modelo base Dots TTS SOAR](https://huggingface.co/dots-studio/dots.tts-soar)
- [Paper AmphionLive (arXiv 2612.13684)](https://arxiv.org/abs/2612.13684)
- [Revisión original en FP32](https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker/tree/728a2898160910ff22a4bd8df27fbe0ae32ad033)
- [Vídeo de demo](https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1)
