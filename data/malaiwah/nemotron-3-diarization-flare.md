# malaiwah/Nemotron-3-Diarization-FLARE

## Resumen
`malaiwah/Nemotron-3-Diarization-FLARE` es un conjunto de paquetes de ejecucion especializados (runtime cores) derivados de `nvidia/Nemotron-3-Diarization`, un modelo de diarizacion de hablantes basado en un encoder Sortformer de 31 capas NeOX-RoPE con cabeza de sobremuestreo subpixel `Conv1d` (`80 ms -> 10 ms`) y 8 canales de hablante ordenados por llegada. El modelo origen tiene 99,2 M de parametros y produce posteriores multi-hablante sin estado dentro de ventanas de 30,40 s.

Lo desarrolla el usuario `malaiwah` a partir del modelo base de NVIDIA. Su relevancia reside en que reparte las ponderaciones en cuatro ramas con contrato de servicio concreto: dos de codificacion por lotes (`gb202` en BF16 y `gb202-compact` en MXFP8 blockscaled) sobre `POST /v1/embeddings` mediante `flare v0.8.1`, y dos de streaming con estado (`gb202-stream` y `gb202-stream-compact`) sobre `WS /v1/realtime` mediante Helios `#1658`, con pasos de 80 ms y cache de hablante ordenado por llegada (AOSC) en GPU.

La clave tecnica es que replica las posteriores del modelo oficial en FP32 con errores MAE del orden de 1e-5 a 1e-4 en BF16 (acuerdo binario del 100 %) y de 7e-4 a 2e-3 en MXFP8 (acuerdo del 99,99 % a 99,96 %), manteniendo latencias de decenas de milisegundos por ventana y hasta 8 hilos concurrentes segun la rama. Todo esta sujeto a OpenMDW-1.1 y orientado exclusivamente a GPU Blackwell `SM120` (`GB202`).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Sortformer de 31 capas NeOX-RoPE con cabeza subpixel `Conv1d` (`80 ms -> 10 ms`), 8 canales de hablante ordenados por llegada y AOSC (Arrival-Order Speaker Cache) |
| Parametros totales | 99,2 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30,40 s por ventana (`486.400` muestras a 16 kHz, `3040` tramas de 10 ms) en modo codificacion; streaming con pasos de 80 ms y estado AOSC + FIFO de 264 tramas |
| Tipos de cuantizacion | BF16 tower + BF16/FP32 en cabeza subpixel y STFT; `b12x` blockscaled MXFP8 en torre + BF16/FP32 en cabeza (ramas compact) |
| Idiomas soportados | no disponibles (el modelo procesa audio de 16 kHz mono; no hay lista de idiomas declarada) |
| Licencia | OpenMDW-1.1 (`other`) |
| Formato de pesos | no disponible (repos de 0,6 GB totales con cuatro ramas; el tag indica pesos en safetensors/artefactos propios de FLARE, sin detalle explicito) |

## Arquitectura y entrenamiento
El modelo base es un Sortformer de 31 capas con RoPE en estilo NeOX que actua sobre audio mono a 16 kHz y emite posteriores por trama a 100 Hz (tramas de 10 ms) para hasta 8 hablantes ordenados por llegada. La cabeza de sobremuestreo es una `Conv1d` aprendida que pasa de la cadencia nativa de 80 ms a 10 ms (factor 8), y el estado de streaming se gestiona con un AOSC mas un FIFO de 264 tramas que viven en `STATE_ROWS`.

Las modificaciones de ``malaiwah`` consisten en casting de la torre `audio_tower` a BF16 (ramas `gb202` y `gb202-stream`) o cuantizacion de las proyecciones lineales de `audio_tower` a MXFP8 blockscaled `b12x` manteniendo LayerNorms, cabeza subpixel y AOSC en BF16/FP32 (ramas compact). No se informa en la informacion disponible de datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO; el trabajo es un derivado de cuantizacion y empaquetado para ejecucion, no un reentrenamiento.

## Capacidades
- Diarizacion de hablantes en tiempo real y por lotes: devuelve \(P(\text{hablante activo en la trama } t)\) para 8 canales ordenados por llegada del hablante.
- Manejo de solapamiento de habla: los tests de referencia incluyen casos de dos, tres y cuatro hablantes con solapamiento.
- Audio de 16 kHz mono PCM16 en entrada; salida de posteriores por trama a 10 ms.
- Modo por lotes sin estado (`POST /v1/embeddings`, `GraphOperation::ENCODE`) sobre ventanas de hasta 30,40 s.
- Modo streaming con estado por WebSocket (`WS /v1/realtime`) con pasos de 80 ms y configuraciones de chunk/right-context `low` `(9, 4)`, `very_low` `(6, 2)` y `ultra_low` `(3, 1)`.
- Hasta 8 grafos concurrentes (o 8 hilos en streaming) en `gb202`/`gb202-stream` y 4-5 en las variantes compact.
- No se declaran capacidades de generacion de texto, tool calling, agentes ni vision; el modelo es exclusivamente de analisis de audio.

## Casos de uso
- Transcripcion de reuniones con atribucion de hablantes: el modelo emite posteriores a 10 ms por hablante sobre ventanas de 30,40 s, de modo que se puede segmentar una reunion y asociar cada transcripcion de ASR a su hablante.
- Diarizacion en directo para subtitulado: la rama `gb202-stream` procesa incrementos de 80 ms con estado AOSC dentro de `STATE_ROWS`, lo que permite atribuir hablante mientras llega el audio con latencias de 10,96 ms por paso de 80 ms.
- Analisis de centros de llamadas: la rama `gb202-compact` en MXFP8 permite desplegar en una RTX 5090 de 32 GB con hasta 4 grafos concurrentes y 1967 MiB de VRAM pico, lo que abarata el procesado por lotes.
- Monitoreo de calidad de audio en pipelines de ASR: las posteriores de 10 ms se pueden usar para detectar solapamientos, turnos rapidos o hablantes no esperados antes de pasar la transcripcion aguas abajo.
- Investigacion en procesamiento de habla: como referencia reproducible de Sortformer en FP32, las cuatro ramas permiten medir el impacto de BF16 y MXFP8 en la tarea y comparar con la implementacion oficial de NVIDIA.
- Kioscos o dispositivos de borde en `SM120` con restricciones de VRAM: las variantes `compact` reducen el payload firmado a 108,50 MiB (`gb202-compact`) y 116,42 MiB (`gb202-stream-compact`) y mantienen la misma interfaz de servicio.
- Evaluacion de robustez multihablante: el test publicado de cuatro hablantes en reunion multilingue (`18,40 s`) con DER de 47,86 % identico a la referencia sirve como caso de prueba para comparar pipelines de diarizacion.

## Benchmarks y rendimiento
Resultados publicados en la model card, comparados contra la implementacion oficial de NVIDIA `Nemotron-3-Diarization` en FP32:

| Rama | Precision pesos | MAE posteriores 10 ms / acuerdo binario `0.5` | Latencia por paso | Concurrencia | VRAM pico |
|---|---|---:|---:|---:|---:|
| `gb202` | BF16 | 0,00007 / 100,00 % | 22,6 ms (627x RT) | 8 (6 grafos) | 2071 MiB |
| `gb202-compact` | MXFP8 blockscaled | 0,00117 / 99,98 % | 27,9 ms (521x RT) | 4 (5 grafos) | 1967 MiB |
| `gb202-stream` | BF16 | 0,11809 / 87,97 % | 10,96 ms por trama de 80 ms | 8 hilos | 2173 MiB |
| `gb202-stream-compact` | MXFP8 blockscaled | 0,11691 / 88,13 % | 6,64 ms por trama de 80 ms | 4 hilos | 1991 MiB |

Comparativa por grabacion de prueba contra la referencia oficial FP32:

| Grabacion (`16 kHz` mono con solapamiento) | `gb202` MAE / acuerdo | `gb202-compact` MAE / acuerdo | DER orden por llegada (`gb202` vs oficial) | Latencia ventana (`gb202`) |
|---|---:|---:|---:|---:|
| `two_speaker_turn_taking` (10,24 s) | 0,00003 / 100,00 % | 0,00070 / 99,99 % | 6,37 % (ref. 6,37 %) | 17,2 ms (596x RT) |
| `three_speaker_with_overlap` (14,08 s) | 0,00005 / 100,00 % | 0,00071 / 99,99 % | 5,86 % (ref. 5,86 %) | 21,5 ms (655x RT) |
| `four_speaker_multilingual_meeting` (18,40 s) | 0,00012 / 100,00 % | 0,00209 / 99,96 % | 47,86 % (ref. 47,86 %) | 29,1 ms (631x RT) |

## Requisitos de hardware
- GPU objetivo: exclusivamente `SM120`/`GB202`. La documentacion apunta a RTX PRO 6000 Blackwell de 96 GB para `gb202` y `gb202-stream`, y a RTX 5090 de 32 GB o dispositivos de borde `SM120` para las variantes `compact`.
- VRAM pico de servicio declarada: 2071 MiB (`gb202`), 1967 MiB (`gb202-compact`), 2173 MiB (`gb202-stream`) y 1991 MiB (`gb202-stream-compact`).
- Tamano del payload firmado de cada core: 192,25 MiB, 108,50 MiB, 193,74 MiB y 116,42 MiB respectivamente; el repositorio completo ocupa 0,6 GB.
- Concurrencia: 8 grafos o 8 hilos en las ramas BF16; 5 grafos o 4 hilos en las `compact`.
- Capacidad en GPU de consumo: si, en RTX 5090 dentro de la familia Blackwell `SM120`; no se declara soporte para arquitecturas anteriores (Ampere, Ada) ni para CPU.
- Opciones de despliegue: `flare run` con `flare v0.8.1` para el modo de codificacion (`POST /v1/embeddings`, puerto 8014 en el ejemplo) y Helios `#1658` para el modo WebSocket (`WS /v1/realtime` con subprotocolo `realtime`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 22,6 ms por ventana de 30,40 s en `gb202` (627x tiempo real), 27,9 ms en `gb202-compact` (521x RT), y 10,96 ms (6,64 ms en compact) por trama de 80 ms en streaming.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nvidia/Nemotron-3-Diarization` (FP32, referencia) | 99,2 M | 30,40 s por ventana | Referencia oficial; DER 6,37 % en `two_speaker_turn_taking` | no disponible en la informacion (modelo origen NVIDIA) | Hugging Face, id `nvidia/Nemotron-3-Diarization` |
| `gb202` (esta ficha, BF16) | 99,2 M | 30,40 s | MAE 0,00007 vs FP32, DER identico al oficial | OpenMDW-1.1 | Rama `gb202` del repo `malaiwah/Nemotron-3-Diarization-FLARE` |
| `gb202-compact` (esta ficha, MXFP8) | 99,2 M | 30,40 s | MAE 0,00117 vs FP32, DER identico al oficial | OpenMDW-1.1 | Rama `gb202-compact` |
| `gb202-stream` (esta ficha, BF16) | 99,2 M | Streaming 80 ms con AOSC de 264 tramas | MAE 0,11809 en streaming; 10,96 ms por trama | OpenMDW-1.1 | Rama `gb202-stream`; requiere Helios `#1658` |

No existen en la informacion proporcionada comparativas con otros modelos de diarizacion (por ejemplo, familias basadas en clustering o en end-to-end de terceros); las unicas referencias son el modelo origen de NVIDIA y las propias ramas del paquete.

## Limitaciones y advertencias
- El repositorio tiene 0 descargas y 0 likes y se creo el 2026-12-31; no hay validacion externa ni mantenedor conocido para el autor `malaiwah`.
- El modelo esta atado a la arquitectura `SM120`/`GB202` (Blackwell) y a los runtimes `flare v0.8.1` y Helios `#1658`. No se declara funcionamiento en otras GPU ni en CPU.
- El DER en el test de reunion multilingue de cuatro hablantes con solapamiento es del 47,86 % tanto en la referencia como en las ramas derivadas, lo que indica una limitacion severa del propio modelo base en escenarios con solapamiento masivo y diversidad linguistica.
- En streaming el acuerdo binario baja al 87,97 %-88,13 % frente al 100 % del modo por lotes; el estado AOSC introduce una degradacion medible respecto a la codificacion de ventana completa.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las posteriores son probabilidades y pueden producir falsos positivos de hablante sin habla o cortes en turnos rapidos; la exactitud depende de la calibracion de umbral, no solo del MAE.
- Idiomas: el modelo esta entrenado o evaluado al menos con audio multilingue segun el test `four_speaker_multilingual_meeting`, pero no se publica una lista de idiomas soportados.
- La licencia declarada en Hugging Face es `openmdw-1.1` (`other`), truncada antes de completarse en la model card; conviene revisar el texto completo del acuerdo antes de uso comercial.
- La model card truncada deja sin cerar la descripcion de modificaciones y el plan de cuantizacion; los pesos y artefactos no se documentan en detalle, por lo que la reproducibilidad y la auditoria de las ramas es limitada.

## Enlaces
- Hugging Face: https://huggingface.co/malaiwah/Nemotron-3-Diarization-FLARE
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Paper de referencia: https://arxiv.org/abs/2611.12246
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorios de los runtimes: no disponibles en la informacion proporcionada (`flare`, Helios `#1658`).
