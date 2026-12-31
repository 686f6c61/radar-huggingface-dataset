# dreambeltech/ailo-tinyasr

## Resumen

`dreambeltech/ailo-tinyasr` es un espejo versionado de los paquetes de reconocimiento automático del habla (ASR) en INT4 de TinyASR, originalmente publicados por Telegram (repositorio `TelegramMessenger/TinyASR`), junto con el modelo de detección de actividad vocal Silero VAD. Los pesos no han sido modificados: cada archivo es idéntico byte a byte a la revisión `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239` del repositorio original. Su propósito es servir al modelo opcional de escucha de la aplicación Android Ailo, que verifica la longitud y el SHA-256 de cada archivo antes de cargarlo.

El modelo está basado en arquitectura Zipformer, cuantizado a INT4 y dividido en paquetes multilingües (`fr-de`, `en-es-it-pt`, `ja` y `ko`) que cubren ocho idiomas: francés, alemán, inglés, español, italiano, portugués, japonés y coreano. Cada paquete ocupa entre 32 y 39 MB comprimido y entre 37 y 43 MB descomprimido, lo que permite su despliegue en dispositivos Android mediante la librería nativa `libailo_tinyasr.so`.

El interés técnico reside en que el modelo es totalmente on-device: el audio no sale del dispositivo y la cuantización INT4 reduce el tamaño y el consumo de recursos lo suficiente para ejecutar ASR en tiempo real en un teléfono. La licencia Apache 2.0 y el uso de datos de entrenamiento YODAS v3 (CC BY 3.0) facilitan su integración en aplicaciones comerciales con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transformer de salida gigante bajo licencia Apache 2.0; ASR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (cuantiza pesos a 4 bits) |
| Idiomas soportados | fr, de, en, es, it, pt, ja, ko (8 idiomas) |
| Licencia | Apache 2.0 (pesos y motor); Silero VAD: MIT |
| Formato de pesos | `.tzf` empaquetado como `.gz` (y `silero_vad.onnx.gz` para VAD); binarios INT4 |
| Tamano total del repositorio | 0,1 GB (aproximadamente 100 MB) |
| Paquetes de idioma | 4 paquetes: `fr-de`, `en-es-it-pt`, `ja`, `ko` |
| Modelo base | `TelegramMessenger/TinyASR` (revision `0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239`) |
| Tensor de entrada / VAD | Silero VAD ONNX (2,2 MB descomprimido) |
| Integracion | `libailo_tinyasr.so`, libreria nativa Android |
| Fecha de creacion | 2026-12-31 |

## Arquitectura y entrenamiento

Los pesos son paquetes Zipformer cuantizados a INT4, un tipo de transformer diseñado para ASR que procesa secuencias de audio con un encoder de gran tamaño y ventanas de atención reducidas. El repositorio incluye además Silero VAD (Modelo ONNX de detección de actividad vocal, bajo licencia MIT) para segmentar el audio antes de la transcripción.

El entrenamiento original de TinyASR, según la documentación de este espejo, se realizó sobre YODAS v3 (CC BY 3.0), un conjunto de datos multilingüe de YouTube. La contribución de Dreambel Tech no modifica los pesos: los archivos son copias exactas de la revisión fijada de `TelegramMessenger/TinyASR`, con verificación de integridad por longitud y SHA-256 para el despliegue en la aplicación Ailo. Los datos de configuración del entrenamiento (número de tokens, composición exacta del dataset, fases de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en ocho idiomas: francés, alemán, inglés, español, italiano, portugués, japonés y coreano.
- Detección de actividad vocal mediante Silero VAD para segmentar el audio y evitar transcripciones de silencio o ruido.
- Ejecución totalmente local en dispositivo (on-device) sin envío de audio a servidores.
- Carga bajo demanda de paquetes por idioma: solo se descarga el paquete de la lengua activa y, si se activa otra, se descarga su paquete correspondiente.
- Integración nativa en Android a través de `libailo_tinyasr.so`.
- Verificación de integridad de cada archivo antes de su uso (longitud y SHA-256).
- No soporta tool calling ni agentes; es un modelo exclusivamente de transcripción de voz.

## Casos de uso

- Dictado por voz en la aplicación Ailo: el modelo transcribe localmente la voz del usuario en el idioma activo (francés, alemán, inglés, español, italiano, portugués, japonés o coreano) sin enviar audio a la nube, lo que reduce latencia y preserva la privacidad.
- Transcripción de notas de voz en mensajería: con los paquetes INT4 de ~32-39 MB, un sistema de mensajería puede ofrecer transcripción en el dispositivo para los ocho idiomas cubiertos sin depender de un servidor externo.
- Subtitulado de grabaciones de audio en local: Silero VAD segmenta los tramos con voz y el Zipformer transcribe cada segmento, útil para generar subtítulos de notas de voz o grabaciones cortas.
- Aplicaciones de accesibilidad: dictado y lectura de transcripciones en dispositivos Android de gama media gracias al tamaño reducido de los paquetes y a la cuantización INT4.
- Asistentes de voz offline: tras la detección de actividad vocal por Silero VAD, el ASR entrega el texto para comandos o consultas sin requerir red.
- Transcripción multilingüe bajo demanda: la carga selectiva de paquetes (`fr-de`, `en-es-it-pt`, `ja`, `ko`) permite instalar solo el idioma necesario y añadir otros cuando el usuario los active.
- Integración en flujos de búsqueda o indexación de audio local: indexar grabaciones por sus transcripciones sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye valores de WER ni comparativas con otros modelos.

## Requisitos de hardware

- Almacenamiento: paquete `silero_vad.onnx.gz` (~1,9 MB comprimido, ~2,2 MB descomprimido) más el paquete del idioma activo (~32-39 MB comprimido, ~37-43 MB descomprimido); instalación inicial de aproximadamente 34 MB comprimidos y ~39 MB en disco según la model card.
- Memoria: no disponible (no se especifican requisitos de RAM ni VRAM; el despliegue objetivo es un teléfono Android).
- GPU: no aplica; el modelo está pensado para ejecución en CPU del dispositivo Android mediante `libailo_tinyasr.so`.
- Dispositivos objetivo: Android (aplicación Ailo). No se especifican versiones mínimas de Android ni de SoC.
- Opciones de despliegue: librería nativa Android `libailo_tinyasr.so` (construida a partir de `dkaraush/tinyasr`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dreambeltech/ailo-tinyasr` (Zipformer INT4) | no disponible | no disponible | 8 | Apache 2.0 | HF (`dreambeltech/ailo-tinyasr`) |
| `TelegramMessenger/TinyASR` (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 | HF (`TelegramMessenger/TinyASR`) |
| Silero VAD | no disponible (ONNX ~2,2 MB) | no aplica (detección de voz) | no disponible | MIT | GitHub (`snakers4/silero-vad`) |

No se dispone de datos de benchmarks ni de parámetros para comparar el rendimiento con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no están modificados por Dreambel Tech; cualquier limitación del modelo base `TelegramMessenger/TinyASR` se mantiene.
- Es un espejo no oficial de Telegram, destinado a la aplicación Ailo; la versión oficial y las actualizaciones están en `TelegramMessenger/TinyASR`.
- Los datos de entrenamiento originales (YODAS v3) tienen licencia CC BY 3.0, lo que implica obligaciones de atribución.
- Silero VAD tiene licencia MIT, distinta de la Apache 2.0 de los pesos TinyASR.
- La cuantización INT4 puede degradar la precisión del reconocimiento respecto a versiones de mayor precisión, aunque no se aportan cifras de WER.
- No existe soporte documentado para plataformas distintas de Android; el uso en servidores o escritorio no está cubierto por la librería incluida.
- El repositorio no incluye arquitectura, parámetros, contexto ni resultados de evaluación; no es posible estimar rendimiento comparativo con datos objetivos.
- La carga de paquetes por idioma debe hacerse con verificación de integridad (longitud y SHA-256) como hace Ailo; usar archivos no verificados puede comprometer la ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/dreambeltech/ailo-tinyasr
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio del motor: https://github.com/dkaraush/tinyasr
- Silero VAD: https://github.com/snakers4/silero-vad
- Sitio de Dreambel Tech: https://dreambel.tech
