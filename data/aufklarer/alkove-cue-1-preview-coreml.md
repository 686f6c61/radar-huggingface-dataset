# aufklarer/Alkove-Cue-1-Preview-CoreML

## Resumen

Alkove Cue 1 Preview es un detector en streaming de actividad de voz, finales de turno y vacilaciones, desarrollado por Alkove AI (copyright 2026 Eddy Bordi) y distribuido bajo licencia Apache-2.0. El modelo no genera texto: clasifica audio de 16 kHz en tramas de 30 ms (480 muestras) y emite puntuaciones que una política de turno externa utiliza para decidir cuándo cerrar un turno de habla. Resuelve un problema concreto en sistemas de voz conversacional: la detección fiable de fin de turno sin depender únicamente de silencios por umbral, incorporando además la detección de vacilaciones.

La ficha que nos ocupa, `aufklarer/Alkove-Cue-1-Preview-CoreML`, es una conversión no oficial de formato realizada por el usuario aufklarer a partir de los pesos fijados del modelo original. La conversión desquantiza los pesos int8 del origen a Float32 y hace explícito el estado de streaming, empaquetando todo como un ML Program compilado para Core ML, con objetivo en macOS 15 e iOS 18. El artefacto ocupa 5,40 MB y contiene 1,11 millones de escalares almacenados entre pesos y coeficientes DSP.

Su relevancia es práctica: permite ejecutar un detector de turnos de baja latencia en hardware Apple sin GPU, con llamadas de CPU de 0,078 ms de mediana en un Apple M5 Pro, y con una tasa de acierto de finales de turno del 94,5% sobre el conjunto de evaluación Full-Duplex. Es, sin embargo, un modelo experimental de formato, no una versión oficial del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector en streaming para audio (clasificacion por trama); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 1,11 millones de escalares almacenados (pesos y coeficientes DSP), no disponibles como recuento de parametros de red |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa audio en streaming con estado de 5.976 valores Float32 por flujo |
| Tipos de cuantizacion | Float32 (el origen era int8; esta exportacion desquantiza a Float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ML Program compilado (`cue-preview-fp32.mlmodelc`), Core ML; no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (tipo de capas, atencion o convoluciones). Lo que sí detalla es la interfaz de inferencia: entrada de audio mono a 16 kHz en tramas de 480 muestras, un estado de streaming explícito de 5.976 valores Float32 por flujo y una salida de puntuaciones que se refiere a la trama de audio anterior de 30 ms y llega tras la trama siguiente. El estado debe realimentarse en cada llamada, empezando a cero por flujo, y solo se reinician los últimos 128 valores al confirmar un turno. El modelo requiere el preprocesado Band de Alkove aplicado al audio en vivo antes de la inferencia.

El modelo original se distribuye en int8; esta conversión desquantiza a Float32 y fija los pesos a una revisión concreta del repositorio upstream. No se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO, algo esperable en un modelo de clasificación de audio y no de generación. La evaluación publicada se realizó sobre el conjunto Full-Duplex con los valores 20, 21, 22, 38 y 40 y los ajustes por defecto del SDK original, y la exportación reprodujo los 610 timestamps de eventos nativos.

## Capacidades

- Detección de actividad de voz (VAD) en streaming sobre audio de 16 kHz.
- Detección de finales de turno (end-of-turn) con puntuaciones por trama.
- Detección de vacilaciones (hesitations) en el habla.
- Salida de puntuaciones, no de decisiones: la política de turno del SDK decide cuándo confirmar un evento.
- Estado de streaming persistente y explícito, adecuado para conversaciones de larga duración.
- Inferencia solo en CPU, sin necesidad de GPU ni Neural Engine.
- No soporta generación de texto, tool calling, agentes, visión ni audio más allá de la clasificación descrita.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Detección de fin de turno en asistentes de voz: el modelo emite puntuaciones cada 30 ms y la política del SDK confirma el turno, lo que permite respuestas más rápidas que un umbral de silencio fijo, con una mediana de decisión de 800 ms.
- Agentes conversacionales en iOS y macOS: al compilarse como ML Program para macOS 15 e iOS 18 y ejecutarse solo en CPU, se integra en apps nativas sin depender de servidores ni de GPU.
- Sistemas de atención al cliente telefónica: la detección de vacilaciones ayuda a distinguir pausas de duda de finales reales, reduciendo cortes prematuros en conversaciones multi-turno.
- Transcripción y subtitulado en streaming: el VAD segmenta el audio en tiempo real antes de enviarlo a un motor ASR, ahorrando cómputo en tramos de silencio.
- Interfaces de voz de baja latencia en dispositivos: con llamadas de CPU de 0,078 ms de mediana y 0,084 ms en el percentil 95, el coste por trama es despreciable frente al resto del pipeline.
- Evaluación y ajuste de políticas de turno: al exponer estado y puntuaciones, permite experimentar con distintas políticas de confirmación sobre el mismo detector sin reentrenar.
- Investigación en interacción hablada: sirve como referencia reproducible para comparar detectores de turno sobre el conjunto Full-Duplex.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark Full-Duplex (cinco conversaciones, ajustes por defecto del SDK, Apple M5 Pro solo CPU):

| Metrica | Resultado |
|---|---:|
| Finales de turno detectados | 225/238 (94,5%) |
| Cortes falsos en pausas etiquetadas | 70/202 (34,7%) |
| Retardo mediano de decision | 800 ms |
| Llamada en caliente de CPU, mediana | 0,078 ms |
| Llamada en caliente de CPU, percentil 95 | 0,084 ms |
| Timestamps de eventos nativos reproducidos | 610/610 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de clasificacion de audio (por ejemplo, AUC o F1 sobre otros conjuntos) ni comparaciones numericas con otros detectores de turno. La deteccion de interrupciones y el denoiser Focus quedaron fuera de la evaluacion.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es solo en CPU. El artefacto pesa 5,40 MB y el estado por flujo son 5.976 valores Float32 (unos 23,9 KB).
- GPU recomendadas: ninguna; el modelo está pensado para CPU. La medición de referencia se hizo en un Apple M5 Pro con `CPU_ONLY`.
- Cabe en cualquier hardware Apple compatible con macOS 15 o iOS 18, incluidos iPhone y iPad recientes; no se especifican requisitos mínimos de chip.
- Opciones de despliegue: Core ML mediante `coremltools` (`CompiledMLModel`) y el SDK de Alkove; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 0,078 ms de mediana y 0,084 ms en el percentil 95 por llamada en caliente de CPU, incluyendo el despacho de la API de Python. El retardo de decisión de eventos es de 800 ms de mediana y depende de la política del SDK, no solo del modelo.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alkove Cue 1 Preview (Core ML) | Detector VAD y de turnos en streaming | 1,11 M escalares | Estado de 5.976 Float32 por flujo | Apache-2.0 | Core ML, macOS 15 / iOS 18 |
| Alkove Cue 1 Preview (original) | Detector VAD y de turnos en streaming | Pesos int8, recuento no disponible | Estado equivalente | Apache-2.0 | Repositorio upstream de Alkove AI |
| Silero VAD | Detector VAD | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de alternativas que permitan una comparacion numerica rigurosa. La comparacion relevante es entre la exportacion Core ML y el modelo original int8, que comparten pesos y producen los mismos 610 timestamps de eventos en la evaluacion.

## Limitaciones y advertencias

- Es una conversion no oficial de formato: el autor de la conversion no es el autor del modelo original, y los pesos están fijados a una revisión concreta del upstream.
- Modelo experimental: la propia model card lo califica como experimental y no documenta garantías de estabilidad.
- Tasa de cortes falsos del 34,7% sobre pausas etiquetadas: en producción puede interrumpir al hablante si la política de turno no se ajusta con cuidado.
- Solo inglés: no hay soporte multilingüe documentado.
- Requiere el preprocesado Band de Alkove y una política de turno externa; el modelo por sí solo no confirma eventos.
- El estado debe gestionarse correctamente (realimentación por llamada, reinicio de los últimos 128 valores al confirmar turno); un manejo erróneo degrada las puntuaciones.
- La evaluación cubre cinco conversaciones; el tamaño muestral es reducido y no se han publicado resultados en otros conjuntos.
- No se evaluaron la detección de interrupciones ni el denoiser Focus, por lo que su comportamiento en esas condiciones es desconocido.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso de copyright de Eddy Bordi y la atribución incluida en `LICENSE` y `NOTICE`.
- No apta para tareas de generación, razonamiento o clasificación de audio distintas de VAD, turnos y vacilaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aufklarer/Alkove-Cue-1-Preview-CoreML
- Modelo original: https://huggingface.co/alkove-ai/alkove-cue-1-preview/tree/3c078e274496774e6d7592e65ca3d2d26405a072
- SDK de Alkove: https://github.com/alkove-ai/alkove/tree/084523e0abdd3f0ea44d57ff27e40e8eadf3f60f
- Resultado Full-Duplex: https://huggingface.co/spaces/aufklarer/full-duplex-leaderboard/blob/main/results/turn-taking/alkove-cue-preview-dev.json
- Dataset Mundo AI turn-benchmark-dev: https://huggingface.co/datasets/mundo-ai/turn-benchmark-dev/tree/8fa18a24be51528a45397b35cbcaecd84202062b
- speech-swift: https://github.com/soniqo/speech-swift
- Configuracion de Apple: https://soniqo.audio/getting-started
- soniqo.audio: https://soniqo.audio
- Blog: https://soniqo.audio/blog
