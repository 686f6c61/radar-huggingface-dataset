# nehi-h/modernbert_reazon-speech-large_L3_student

## Resumen

`nehi-h/modernbert_reazon-speech-large_L3_student` es un modelo encoder de 3 capas basado en ModernBERT, derivado por destilacion de `sbintuitions/modernbert-ja-30m`, especializado en la tarea G2P (grapheme-to-phoneme) en japones con capacidad de streaming. Su proposito no es generar texto, sino decidir en tiempo real si el modelo dispone de contexto suficiente para emitir la pronunciacion de un caracter o debe esperar a recibir mas entrada (decision de "hold" o look-ahead). Forma parte del proyecto `stream_jpg2p` (Streaming Japanese G2P with Adaptive Look-ahead Optimization).

El modelo se ha destilado a partir de un teacher de 10 capas (`nehi-h/modernbert_reazon-speech-large_L10_teacher`) sobre el corpus ReazonSpeech large (2.186.110 enunciados), y se distribuye en formato ONNX con cuantizacion INT8 dinamica de 28,52 MB. La cabeza LM se elimina en la exportacion (`aux_only`), quedando solo el encoder de 3 capas y las cabezas de clasificacion de hold. Esta disenado para inferencia en CPU con un solo hilo, lo que lo hace adecuado para TTS de baja latencia en dispositivos sin GPU.

Su relevancia actual radica en el nicho concreto: G2P japones en streaming para sintesis de voz, donde la latencia efectiva y la precision fonemica son criticas. No es un modelo de proposito general y no debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder de 3 capas + cabeza de decision de hold G2P (`aux_only`, LM head eliminada en inferencia) |
| Parametros totales | no disponible (derivado de `sbintuitions/modernbert-ja-30m`; el modelo base tiene ~30M, pero el student de 3 capas no reporta cifra exacta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico (MatMul + per-row INT8 Embedding) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8_dynamic.onnx`, 28,52 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 3 capas destilado del modelo `sbintuitions/modernbert-ja-30m` (licencia MIT). Sobre el encoder se anade una cabeza de clasificacion binaria que decide si se debe retener la entrada (`needs_hold`) antes de emitir la transcripcion fonetica. En la exportacion a ONNX se elimina la cabeza LM auxiliar (`aux_only`), de modo que en inferencia solo permanecen el encoder de 3 capas y las cabezas de hold, cuantizadas con INT8 dinamico (MatMul + Embedding INT8 por fila).

El entrenamiento se realizo por destilacion desde un teacher de 10 capas (`nehi-h/modernbert_reazon-speech-large_L10_teacher`) sobre ReazonSpeech large (2.186.110 enunciados). Se emplearon tres tecnicas: muestreo aleatorio de fronteras de caracter, una perdida auxiliar de pseudo look-ahead LM con vocabulario podado de 32.768 entradas, y una perdida de hold G2P (`needs_hold`). El objetivo del diseno es reducir el lag efectivo en la emision de fonemas sin degradar la precision, permitiendo inferencia en streaming caracter a caracter.

## Capacidades

- Decision de look-ahead / hold para G2P japones en streaming: determina si emitir la pronunciacion de un caracter o esperar mas contexto.
- Conversion grapheme-to-phoneme (G2P) en japones, integrada en el pipeline `stream_jpg2p` junto con `pyopenjtalk-plus`.
- Inferencia en CPU con un solo hilo, orientada a baja latencia (0,338 ms/caracter de media en el benchmark reportado).
- Procesamiento incremental caracter a caracter con operacion `feed` y `flush`.
- No soporta generacion de texto libre, tool calling, agentes, vision, audio ni razonamiento multi-paso; la cabeza LM se elimina en inferencia.
- Capacidad multilingue: solo japones.

## Casos de uso

- Sintesis de voz (TTS) en tiempo real en dispositivos sin GPU: el modelo decide en streaming cuando emitir cada fonema, con 0,338 ms/caracter y 0,651 ms p95 en un hilo de CPU, lo que permite alimentar un sintetizador con latencia efectiva de 0,92 caracteres.
- TTS embebido en aplicaciones de escritorio o moviles: al ocupar 28,52 MB en ONNX INT8 y ejecutarse en CPU, cabe en dispositivos con recursos limitados sin necesidad de GPU.
- Lectura por voz de texto japones en asistentes conversacionales: el pipeline `stream_jpg2p` consume caracteres a medida que llegan (por ejemplo, de un LLM en streaming) y emite fonemas sin esperar a la frase completa.
- Sistemas de accesibilidad (lectores de pantalla en japones): la decision de hold adaptativa evita errores de pronunciacion en fronteras de caracter sin introducir latencia excesiva.
- Evaluacion y prototipado de pipelines G2P: el modelo sirve como componente de referencia para comparar estrategias de look-ahead en investigacion sobre G2P en streaming.
- Integracion en pipelines de CI/CD de TTS: al ser un artefacto ONNX pequeno y determinista, puede versionarse y validarse con el benchmark JSUT `basic5000` en cada cambio.
- Subtitulado o doblaje automatizado en japones: la baja latencia por caracter permite sincronizar la sintesis con la llegada de texto en tiempo real.

## Benchmarks y rendimiento

Evaluacion sobre JSUT `basic5000` (4.800 frases, 1 hilo de CPU, `pyopenjtalk-plus` 0.4.1.post10 + ONNX Runtime en Apple Silicon M5, `internal_threshold=0.25`):

| Metrica | Valor |
|---|---|
| Effective Lag [chars] (p95) | 0,92 (3,05) |
| PER [%] (Phoneme Exact [%]) | 1,58 (75,17) |
| Prosody F1 [%] | 84,23 |
| Step Time [ms/char] | 0,338 |
| Step Time p95 [ms] | 0,651 |

No se han publicado resultados comparativos con otros modelos G2P en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para inferencia en CPU. El artefacto ONNX INT8 ocupa 28,52 MB.
- GPU recomendadas: no requerida; el benchmark se ejecuta en CPU (Apple Silicon M5, 1 hilo).
- Cabe en cualquier CPU consumer y en dispositivos embebidos; no necesita GPU dedicada.
- Opciones de despliegue: ONNX Runtime (libreria `onnxruntime`), a traves del paquete `stream_jpg2p` (`OnnxModernBertLookahead`, `StreamingG2P`).
- Latencia y throughput estimados: 0,338 ms/caracter de media y 0,651 ms p95 con 1 hilo de CPU en Apple Silicon M5; el throughput no se reporta explicitamente.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `nehi-h/modernbert_reazon-speech-large_L3_student` | Encoder ModernBERT 3 capas + hold head, ONNX INT8 | no disponible (~30M base) | no disponible | PER 1,58 %, Prosody F1 84,23 %, lag 0,92 chars | MIT | Hugging Face |
| `nehi-h/modernbert_reazon-speech-large_L10_teacher` | Encoder ModernBERT 10 capas (teacher) | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| `sbintuitions/modernbert-ja-30m` | Encoder ModernBERT japones | ~30M | no disponible | no disponible en la informacion | MIT | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito muy especifico (G2P japones en streaming); no es un modelo de generacion de texto ni de proposito general.
- Solo soporta japones; no hay capacidades multilingues.
- La cabeza LM se elimina en inferencia (`aux_only`), por lo que no puede usarse para tareas de lenguaje general.
- El rendimiento reportado se ha medido con `pyopenjtalk-plus` 0.4.1.post10, ONNX Runtime, Apple Silicon M5, 1 hilo y `internal_threshold=0.25`; otros entornos o umbrales pueden variar los resultados.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si hay riesgo de errores de pronunciacion en fronteras de caracter segun la decision de hold.
- La licencia MIT cubre pesos y codigo; el corpus de entrenamiento (ReazonSpeech large) es CDLA-Sharing-1.0 y el de evaluacion (`sarulab-speech/jsut-label`) es CC-BY-SA-4.0, con las obligaciones que ello implica.
- El repo figura con 0 descargas y 0 likes; es un modelo reciente y poco validado por la comunidad.
- El tamano del repo en Hugging Face figura como 0.0 GB, lo que puede indicar metadatos incompletos.

## Enlaces

- Hugging Face: https://huggingface.co/nehi-h/modernbert_reazon-speech-large_L3_student
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Repositorio `stream_jpg2p`: https://github.com/i17oonaka-h/stream_jpg2p
- Teacher (referenciado en la model card): `nehi-h/modernbert_reazon-speech-large_L10_teacher` (URL no proporcionada en la informacion disponible)
- Corpus de evaluacion `sarulab-speech/jsut-label` (referenciado; URL no proporcionada en la informacion disponible)
