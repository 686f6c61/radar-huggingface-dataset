# Lumonopolis/vocal-cues

## Resumen

Vocal-cues es un clasificador de audio en streaming de 3,90 millones de parametros desarrollado por Lumonopolis. Detecta siete vocalizaciones humanas no verbales y respiraciones (risa, suspiro, tos, aclarado de garganta, estornudo, sorbo de nariz y respiracion) en audio PCM mono de 16 kHz, con el objetivo de evitar falsos barge-ins en asistentes de voz: un detector de actividad vocal (VAD) clasico se dispara cuando el usuario tose o suspira, mientras que vocal-cues permite ignorar esas interrupciones por defecto.

El modelo se distribuye en formato ONNX con grafo causal y estado explicito, lo que permite inferencia por tramas de 20 ms con un lookahead acotado de 40 ms. La variante INT8 ocupa 4,3 MiB y se ejecuta en 0,51 ms por trama en un nucleo de CPU Apple M4 Max, una relacion computo/latencia que lo hace apto para pipelines de borde, navegador (WASM) y arquitecturas de voz en tiempo real como WebRTC, Pipecat o LiveKit.

Su relevancia actual radica en que resuelve un problema de producto muy concreto (supresion selectiva de interrupciones no verbales) con un modelo diminuto, licencia Apache-2.0, entrenamiento con datasets de licencias permisivas y metricas de evaluacion emparejadas con la tasa de retencion de habla, lo que facilita su integracion en produccion sin degradar la experiencia de usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt causal dilatado 2D + GRU unidireccional de 1 capa, con estado explicito para streaming |
| Parametros totales | 3,90 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4,98 s de campo receptivo; lookahead acotado de 40 ms por trama de 20 ms |
| Tipos de cuantizacion | INT8 (4,3 MiB), FP16 (7,5 MiB), FP32 (14,9 MiB) |
| Idiomas soportados | Multilingue (senales acusticas no verbales independientes del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (streaming y offline) |

## Arquitectura y entrenamiento

La entrada es audio PCM mono a 16 kHz convertido a tramas Log-Mel de 80 bins (ventana Hann de 25 ms, hop de 10 ms, FFT de 512 puntos, rango 64-7800 Hz, normalizacion log fija). Un stem 2D de frecuencia sin estado por chunk alimenta 10 bloques ConvNeXt causales dilatados con kernel k=5, que acumulan un campo receptivo de 4,98 s, seguidos de un GRU(256) unidireccional y una cabeza de clasificacion mutuamente excluyente de 8 clases (`background` + 7 cues) mas dos cabezas auxiliares (`gasp`, `crying_sobbing`). La version streaming recibe `mel_chunk`, `h_in` y `conv_cache_in` y emite `cue_logits`, `aux_logits`, `h_out` y `conv_cache_out`, lo que permite un estado determinista entre chunks.

El entrenamiento se hizo con destilacion offline en los splits de entrenamiento desde `mispeech/ced-base` (Apache-2.0) y `Scicom-intl/Melati-AudioSet-EAT-Large` (MIT). Los corpus usados son VocalSound (CC-BY-SA-4.0, splits speaker-disjoint), FSD50K filtrado a clips CC0 y CC-BY-3.0/4.0 (se excluyen NC y Sampling+), LibriSpeech (CC-BY-4.0, train-clean-100 / dev-clean / test-clean), AMI Meeting Corpus (CC-BY-4.0) y 1.052 respuestas a impulso de sala de OpenRIR-CCBY para entrenamiento, con 247 RIR disjuntas de 22 salas no vistas para test. Todos los umbrales se recalibran estrictamente en validacion antes de evaluar en test.

## Capacidades

- Deteccion de siete vocalizaciones humanas no verbales: `laughter`, `sigh`, `cough`, `throat_clearing`, `sneeze`, `sniff` y `breathing`.
- Clasificacion por trama de 20 ms con estado causal explicito y lookahead de 40 ms, adecuada para audio en streaming.
- Cabeza auxiliar con clases adicionales (`gasp`, `crying_sobbing`) entrenada como supervision auxiliar.
- Gate de supresion de barge-in con politicas configurables: supresion de las seis clases no-risa por defecto y opcion de incluir risa en el gate.
- Modo offline para analisis de archivos completos (`vocal_cues_offline_fp16.onnx`).
- Ejecucion en navegador via `onnxruntime-web` (WASM) con paridad cross-ISA reportada.
- Integracion con stacks de voz en tiempo real: WebRTC, Pipecat, LiveKit.
- Uso como companion gate de un VAD existente (no sustituye al VAD de habla).

## Casos de uso

- Supresion de falsos barge-in en asistentes de voz: vocal-cues se coloca delante del VAD y bloquea interrupciones por tos, suspiro, estornudo o aclarado de garganta. En el punto de operacion por defecto con ventana de 64 ms, el falso barge-in baja de 68,9% a 3,0% manteniendo el 100% del habla en 400/400 enunciados de LibriSpeech/AMI.
- Atendimiento en call centers con ruido humano: al integrarse en Pipecat o LiveKit como etapa previa al endpointing, evita cortes del turno del bot cuando el interlocutor respira o suspira mientras escucha, con un coste de CPU de 0,51 ms por trama en INT8.
- Deteccion de eventos acusticos en borde para salud y bienestar: clasificacion local de tos, estornudo y respiracion en dispositivos de bajo consumo (4,3 MiB INT8) sin enviar audio a la nube.
- Analisis offline de grabaciones de reuniones (corpus AMI): uso del modelo offline para etiquetar risa, suspiros y aclarados en horas de audio y enriquecer transcripciones con anotaciones no verbales.
- Aplicaciones web en navegador: mediante `onnxruntime-web` (WASM) se puede ejecutar la deteccion en el cliente, por ejemplo en herramientas de accesibilidad o transcripcion en directo, sin backend de inferencia.
- Filtrado previo en pipelines de ASR: evitar que el reconocedor transcriba ruidos vocales no verbales como si fueran palabras, usando el gate para descartar segmentos clasificados como tos o estornudo.
- Juguetes interactivos y agentes conversacionales con supresion selectiva de risa: la opcion de gatear tambien la clase `laughter` permite desactivar interrupciones por risa en escenarios de atencion al cliente, con 0,5% de falso barge-in a ventana de 160 ms.
- Analisis de campo con microfono lejano: aunque con menor rendimiento que modelos offline mayores, sigue aportando deteccion de eventos vocales en audio de FSD50K eval (0,554 Laughter AP, 0,484 5-class mAP).

## Benchmarks y rendimiento

Metricas de evaluacion en test retenido, con umbrales recalibrados en validacion:

| Politica | Punto de operacion | Ventana | Falso barge-in (bruto -> con gate) | Reduccion | Habla preservada |
|---|---|---|---|---|---|
| Por clase (n=2.992) | calibrado en val., risa permitida | 64 ms | 68,9% -> 3,0% | 95,7% | 100,0% (400/400; med +96 ms, p95 +290 ms) |
| Por clase (n=2.992) | calibrado en val., risa permitida | 160 ms | 51,0% -> 0,8% | 98,5% | 100,0% (400/400; med +96 ms, p95 +320 ms) |
| Escalar (n=2.992) | th 0.06, risa permitida | 64 ms | 68,9% -> 6,2% | 91,0% | 100,0% (400/400; med +64 ms, p95 +256 ms) |
| Escalar (n=2.992) | th 0.06, risa permitida | 160 ms | 51,0% -> 1,1% | 97,8% | 100,0% (400/400; med +64 ms, p95 +288 ms) |
| 7 clases (n=3.591) | th 0.06, risa gateada | 64 ms | 73,4% -> 3,5% | 95,2% | 99,5% (398/400) |
| 7 clases (n=3.591) | th 0.06, risa gateada | 160 ms | 57,0% -> 0,5% | 99,1% | 99,0% (396/400) |

Metricas de clasificacion reportadas por el autor:

| Conjunto | Metrica | Valor |
|---|---|---|
| VocalSound test (n=3.591) | Laughter AP | 0,985 |
| VocalSound test (n=3.591) | Accuracy 6 clases | 92,3% |
| FSD50K eval (n=8.403) | Laughter AP | 0,554 |
| FSD50K eval (n=8.403) | mAP 5 clases | 0,484 |
| 120 streams de dialogo con pausas (held-out) | Frame mAP | 0,808 |
| 120 streams de dialogo con pausas (held-out) | Event overlap F1 | 0,735 |
| 120 streams de dialogo con pausas (held-out) | Error mediano de onset | 59 ms |

Perfecto: no hay comparativas con modelos externos en la model card, pero el autor indica que en audio de campo ruidoso los clasificadores offline mas grandes siguen liderando.

## Requisitos de hardware

- VRAM/modelo en memoria: 4,3 MiB para INT8, 7,5 MiB para FP16 y 14,9 MiB para FP32; el modelo cabe en cualquier dispositivo con CPU moderna.
- Latencia reportada: 0,51 ms/trama en INT8 y 0,73 ms/trama en FP16 sobre un nucleo de CPU Apple M4 Max, con trama de 20 ms y lookahead de 40 ms. El modelo FP32 tarda 0,63 ms/trama.
- GPU: no es necesario; el diseno esta orientado a CPU y a WASM en navegador. No hay requisitos de GPU publicados.
- Despliegue: ONNX Runtime (CPU), ONNX Runtime Web (WASM) y ejecucion offline para analisis por lotes; integrable como etapa en WebRTC, Pipecat y LiveKit. No se reporta soporte directo en vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo generativo.
- Throughput: al procesar tramas de 20 ms en 0,51 ms se dispone de amplio margen por nucleo para tiempo real (mas de 39x en tiempo real en un solo nucleo M4 Max).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vocal-cues | 3,90 M | 4,98 s de campo receptivo, lookahead 40 ms | Apache-2.0 | ONNX (INT8/FP16/FP32) | Hugging Face: Lumonopolis/vocal-cues |
| Detector VAD generico (clase de referencia conceptual) | no disponible | no disponible | no disponible | no disponible | no disponible |
| `mispeech/ced-base` (fuente de destilacion) | no disponible | no disponible | Apache-2.0 | no disponible en esta ficha | Hugging Face (referenciado en model card) |
| `Scicom-intl/Melati-AudioSet-EAT-Large` (fuente de destilacion) | no disponible | no disponible | MIT | no disponible en esta ficha | Hugging Face (referenciado en model card) |

No se han publicado comparativas directas frente a otros detectores de vocalizaciones no verbales en la informacion disponible.

## Limitaciones y advertencias

- En audio de campo ruidoso con musica solapada, multitudes o microfonos lejanos (FSD50K eval), los suspiros y respiraciones suaves son mas dificiles de separar, y los clasificadores offline mas grandes obtienen mejores metricas.
- Con un lookahead de 40 ms, las vocalizaciones precedidas por segmentos suaves de 200-400 ms pueden presentar retraso de onset; el error mediano de onset reportado en flujos de dialogo es de 59 ms.
- La clase `laughter` es activable o gatillable segun politica; el comportamiento cambia segun se permita o se bloquee.
- El modelo no sustituye a un VAD de habla: esta concebido como companion gate, y las metricas de preservacion de habla dependen de esa combinacion.
- La model card se interrumpe en la seccion de limitaciones; no hay informacion completa sobre sesgos, rendimiento por idioma natural ni comportamiento en audio no humano.
- Aunque la licencia Apache-2.0 permite uso comercial, los corpus tienen licencias propias (VocalSound CC-BY-SA-4.0, LibriSpeech y AMI CC-BY-4.0, FSD50K CC0/CC-BY); el autor declara evitar materiales CC-BY-NC, Sampling+ y residuos de sala sin licencia.
- Riesgo de alucinacion no aplicable de forma directa por ser un clasificador, pero si existe riesgo de falsos positivos en entornos de microfono abierto (se reportan tasas de falso positivo en habla limpia en BENCHMARKS.md).
- No hay datos publicados sobre sesgo por genero, edad, acento o condicion vocal; conviene validar umbrales en el dominio objetivo antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Lumonopolis/vocal-cues
- Datasets referenciados: https://huggingface.co/datasets/YuxinXie/VocalSound, https://huggingface.co/datasets/philgzl/fsd50k, https://huggingface.co/datasets/openslr/librispeech_asr, https://huggingface.co/datasets/edinburghcstr/ami
- Modelos de destilacion: https://huggingface.co/mispeech/ced-base, https://huggingface.co/Scicom-intl/Melati-AudioSet-EAT-Large
- Documentacion citada en la model card: docs/assets/vocal-cues-hero.png, BENCHMARKS.md (referenciado, sin URL directa en la informacion disponible)
- No estan disponibles en la informacion proporcionada URLs de paper, demo o repositorio adicionales.
