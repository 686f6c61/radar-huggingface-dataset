# AmphionLive/AmphionLive-1.0-Talker

## Resumen

AmphionLive-1.0-Talker es el componente de síntesis de voz en streaming del sistema AmphionLive-1.0, un stack de conversación full-duplex desarrollado por el equipo AmphionLive. Su función es convertir en audio el texto generado por el módulo "Thinker" durante llamadas en tiempo real, actuando como el motor TTS compartido entre los distintos checkpoints del sistema. Está afinado a partir de Dots TTS SOAR con condicionamiento de voz por referencia fija, lo que permite mantener una identidad de voz estable a lo largo de la conversación.

El paquete contiene el núcleo del Talker en BF16 (unos 2.198 millones de parámetros según los metadatos del Hub), junto con el vocoder y el codificador de hablante en FP32, el tokenizador, la configuración del modelo y las estadísticas de normalización latente. El repositorio ocupa 14 GB e incluye checksums de exportación (`export.json`) y el manifiesto de los artefactos originales en FP32 (`SOURCE_MANIFEST.json`).

Su relevancia radica en que forma parte de un pipeline de voz completo y abierto (licencia Apache 2.0) que combina un codificador Nemotron en streaming, uno de los cuatro checkpoints Thinker (0.6B, 1.7B, 4B o 9B) y este Talker, con métricas de consumo de memoria publicadas para despliegue en una única A100 de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming basado en Dots TTS SOAR, con núcleo tipo transformer y vocoder + codificador de hablante separados |
| Parametros totales | 2.198.091.778 (metadatos del Hub, pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (núcleo Talker), FP32 (vocoder y codificador de hablante); el servidor soporta cuantización NF4 de las proyecciones de atención y MLP del Talker con cómputo en BF16 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` en BF16; vocoder y speaker encoder en FP32) |

## Arquitectura y entrenamiento

El Talker es un sintetizador de voz en streaming derivado de Dots TTS SOAR y ajustado con condicionamiento de voz por referencia fija. El paquete separa tres piezas: el núcleo del Talker (`model.safetensors`, en BF16), el vocoder y el codificador de hablante (ambos en FP32), además del tokenizador, la configuración y las estadísticas de normalización latente. El servidor de AmphionLive lo ejecuta como un componente compartido en proceso, con un Thinker que produce texto y un Talker que lo convierte en audio de forma continua dentro de la sesión full-duplex.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card sí menciona el dataset EmiliaDuplex (en ediciones completa y compacta) como recurso asociado al proyecto, y el repositorio incluye un manifiesto de los artefactos originales en FP32 junto con checksums de la exportación. El servidor soporta además cuantización NF4 de las proyecciones de atención y MLP del Talker manteniendo el cómputo en BF16, lo que reduce el pico de VRAM entre 1,9 y 2,0 GiB según el checkpoint Thinker emparejado.

## Capacidades

- Síntesis de voz en streaming: convierte el texto generado por el Thinker en audio durante llamadas full-duplex.
- Condicionamiento de voz por referencia fija: mantiene una identidad de voz consistente a lo largo de la sesión.
- Integración con el stack AmphionLive: se empareja con un codificador Nemotron en streaming y con cualquiera de los cuatro checkpoints Thinker (0.6B, 1.7B, 4B, 9B).
- Ejecución compartida en proceso: un único Talker sirve a la sesión del servidor de voz.
- Soporte de cuantización NF4 en las proyecciones de atención y MLP del Talker con cómputo BF16.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento, al tratarse de un componente TTS.

## Casos de uso

- Atención al cliente por voz en tiempo real: el Talker sintetiza las respuestas del Thinker dentro de una llamada full-duplex, manteniendo la voz de referencia fija durante toda la conversación gracias al condicionamiento por referencia.
- Asistentes de voz integrados en aplicaciones: se despliega el servidor de AmphionLive con un Thinker pequeño (0.6B o 1.7B) y este Talker para obtener respuestas habladas con un pico de GPU de 13,1 a 15,2 GiB en BF16 sobre una A100 de 80 GB.
- Sistemas de lectura de texto generado en streaming: el Talker convierte en audio la salida incremental del Thinker sin esperar a que la respuesta completa esté generada.
- Prototipado de agentes conversacionales: al ser un componente separado y con licencia Apache 2.0, permite sustituir el Thinker por otros checkpoints del proyecto (hasta 9B) sin cambiar el motor de voz.
- Despliegue con restricciones de memoria: la cuantización NF4 del Talker reduce el pico de GPU a 11,2 GiB con el Thinker de 0.6B y a 13,3 GiB con el de 1.7B, lo que facilita ejecutar el servidor completo en GPUs de menor capacidad.
- Investigación en conversación full-duplex: el proyecto publica el dataset EmiliaDuplex y una página de demostración, lo que permite reproducir y evaluar el pipeline completo de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye mediciones de consumo de memoria del servidor completo (una sesión, caché del Thinker de 8.192 slots, un Talker compartido en proceso, una fila DiT de 64 parches, subtítulos en directo desactivados, A100 de 80 GB):

| Checkpoint Thinker | BF16 pico GPU (GiB) | BF16 pico RAM host (GiB) | NF4 Talker pico GPU (GiB) | NF4 Talker pico RAM host (GiB) |
| --- | ---: | ---: | ---: | ---: |
| 0.6B (checkpoint anterior) | 13,1 | 19,2 | 11,2 | 19,1 |
| 1.7B | 15,2 | 19,4 | 13,3 | 19,4 |
| 4B | 19,9 | 19,2 | 18,0 | 19,4 |
| 9B | 28,4 | 20,4 | 26,5 | 20,4 |

También se publican estimaciones de solo pesos del backbone Thinker (sin componentes compartidos, adaptadores, cabezas ni buffers de ejecución):

| Backbone Thinker | Pesos BF16 o FP16 (GiB) | Pesos FP32 (GiB) |
| --- | ---: | ---: |
| 0.6B | 1,11 | 2,22 |
| 1.7B | 3,20 | 6,41 |
| 4B | 7,49 | 14,98 |
| 9B | 16,68 | 33,36 |

## Requisitos de hardware

- VRAM estimada: el paquete del Talker por sí solo ronda los 2,2 mil millones de parámetros en BF16 (aproximadamente 4,4 GB de pesos) más el vocoder y el codificador de hablante en FP32; el servidor completo con un Thinker emparejado requiere entre 11,2 y 28,4 GiB de VRAM según checkpoint y perfil de cuantización.
- GPU recomendadas: las mediciones publicadas se hicieron en una NVIDIA A100 de 80 GB; el perfil de 0.6B con Talker NF4 (11,2 GiB) y el de 1.7B con Talker NF4 (13,3 GiB) dejan margen en GPUs de 16 GB o superiores.
- Cabe en GPU de consumo: con el perfil NF4 del Talker y Thinker de 0.6B o 1.7B, el pico de 11,2 a 13,3 GiB es compatible con tarjetas de 16 GB como la RTX 4080 o la RTX 4090; los checkpoints de 4B y 9B (18,0 y 26,5 GiB en NF4) quedan fuera de las GPU de consumo habituales.
- RAM de host: los picos medidos se sitúan entre 16,6 y 20,4 GiB según el checkpoint.
- Opciones de despliegue: el proyecto se sirve mediante el directorio `model_serving/` del repositorio AmphionLive en GitHub, con descarga vía `hf download` y configuración en `config/model.yaml` (`dots_path` y `talker_bridge: false`). No se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card solo indica que las mediciones se realizaron con un proceso de servidor en frío y una respuesta en streaming.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia del propio ecosistema, el Talker se empareja con cuatro checkpoints Thinker del mismo proyecto:

| Componente | Parametros | Papel en el sistema | Licencia |
| --- | --- | --- | --- |
| AmphionLive-1.0-Talker | 2,20B (pesos completos) | Síntesis de voz en streaming | Apache 2.0 |
| AmphionLive-1.0-0.6B | 0,6B | Thinker (generación de texto) | Apache 2.0 |
| AmphionLive-1.0-1.7B | 1,7B | Thinker | Apache 2.0 |
| AmphionLive-1.0-4B | 4B | Thinker | Apache 2.0 |
| AmphionLive-1.0-9B | 9B | Thinker | Apache 2.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo TTS, hereda las características de las voces de referencia y de los datos de habla empleados en el ajuste.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero el Talker depende del texto producido por el Thinker, de modo que errores o artefactos del texto se trasladan al audio.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones de los artefactos de terceros incluidos (vocoder, codificador de hablante y base Dots TTS SOAR) antes de producción.
- Dependencia del stack: el Talker no funciona de forma aislada; requiere el servidor AmphionLive, un codificador Nemotron en streaming y uno de los checkpoints Thinker.
- Consumo de memoria sensible a la configuración: más sesiones concurrentes, cachés del Thinker más largas, más filas o parches DiT, más workers del Talker o subtítulos en directo elevan el uso de memoria por encima de los picos medidos.
- Ejecución en CUDA: el servidor CUDA actual expone ejecución del Thinker en BF16; las columnas FP16 y FP32 de la documentación son solo para dimensionar pesos.
- El repositorio ocupa 14 GB, por lo que la descarga y el almacenamiento requieren planificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Paper (arXiv): https://arxiv.org/abs/2612.13684
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Guía de servicio GPU: https://github.com/AmphionTeam/AmphionLive/blob/main/model_serving/README.md
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Página de demostración: https://emiliaduplex.github.io/
- Demo en vivo: https://amphionlive.github.io/
- Checkpoint Thinker 0.6B: https://huggingface.co/AmphionLive/AmphionLive-1.0-0.6B
- Checkpoint Thinker 1.7B: https://huggingface.co/AmphionLive/AmphionLive-1.0-1.7B
- Checkpoint Thinker 4B: https://huggingface.co/AmphionLive/AmphionLive-1.0-4B
- Checkpoint Thinker 9B: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Revisión original en FP32: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker/tree/728a2898160910ff22a4bd8df27fbe0ae32ad033
- Todos los checkpoints: https://huggingface.co/AmphionLive
