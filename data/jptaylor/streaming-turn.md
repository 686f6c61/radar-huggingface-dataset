# jptaylor/streaming-turn

## Resumen

Streaming Turn es un modelo ONNX de detección de turno (turn-taking) para agentes de voz construidos sobre Pipecat, desarrollado por jptaylor. No es un modelo generativo: es un clasificador de audio en streaming que, cada 40 ms de audio del usuario, estima la probabilidad de que su turno haya terminado, además de clasificar la intención del habla (continuación, evaluación, negación, toma de palabra, no habla). Su función es resolver el problema clásico de los agentes de voz: decidir cuándo el usuario ha acabado de hablar para que el bot responda sin cortar ni esperar de más.

Técnicamente es muy pequeño: 4,0 M de parámetros (4,2 M en v0.6 y v0.7), con entrada log-mel, un encoder convolucional causal y una GRU. Consume audio mono a 16 kHz y produce 25 frames por segundo, con un coste de 0,37 ms por chunk de 40 ms en un núcleo Apple M-series con ONNX Runtime. Nunca ve transcripción: opera únicamente sobre audio.

La relevancia actual está en que las versiones v0.6 y v0.7 añaden señales predictivas: `eot_soon` (probabilidad de que el turno termine en 240 o 480 ms, mientras el usuario aún habla) y `bc_cue` (probabilidad de que un oyente emita un backchannel como "mm-hmm" en medio segundo). El autor lo marca explícitamente como experimental, con poca validación en vivo. Licencia BSD-3-Clause, solo inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder convolucional causal + GRU (log-mel de entrada) |
| Parametros totales | 4,0 M (v0.5); 4,2 M (v0.6 y v0.7) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (streaming por chunks de 40 ms; estado recurrente) |
| Tipos de cuantizacion | No disponible (solo se distribuye `streaming-turn-fp32.onnx`) |
| Idiomas soportados | Inglés (en) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (`streaming-turn-fp32.onnx`), `model.json` y `.pt` (config y pesos PyTorch) |
| Entrada de audio | 16 kHz mono, chunks de 640 muestras float32 |
| Salida | 25 frames/s (uno por chunk de 40 ms) |
| Tamano del repo | 0,2 GB |
| Latencia | 0,37 ms por chunk de 40 ms en un núcleo Apple M-series (ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo procesa audio crudo mediante características log-mel, un encoder convolucional causal y una GRU que mantiene el estado entre chunks, lo que permite inferencia estrictamente en streaming sin ventana futura. La entrada es `chunk` (640 muestras float32) más `bot_state` (si el bot está hablando y desde cuándo), y las versiones v0.6 y v0.7 añaden un tensor de estado adicional `cue_state`. En v0.7, la salida `bc_cue` se obtiene reutilizando la misma cabeza que `eot_soon` sin entrenamiento nuevo.

El entrenamiento no está detallado en la información disponible (número de tokens, composición exacta del dataset, uso de RLHF/DPO: no disponible). La model card indica que v0.5 es v0.4 entrenado el doble de tiempo, con sesiones sintéticas de una persona hablando con un agente (pausas al dictar, respuestas de una palabra, "mm-hmm" sobre el bot) en una décima parte de cada batch. La cabeza de `eot_soon` en v0.6 se entrenó sobre la red congelada de v0.5, de modo que el resto de salidas son idénticas bit a bit a las de v0.5.

## Capacidades

- Detección de fin de turno en streaming: salida `eot` con probabilidad de que el turno del usuario haya terminado.
- Detección de fin de turno para usuario en silencio: salida `eot_late` (desde v0.4).
- Clasificación de intención (`intent`): continuer, assessment, negative, floor_take, non_speech; permite distinguir backchannel (continuer + assessment) de toma de palabra (negative + floor_take).
- Predicción de fin de turno inminente (`eot_soon`, v0.6+): probabilidad de que el turno termine en 240 ms y en 480 ms mientras el usuario aún habla.
- Cue de backchannel (`bc_cue`, v0.7): probabilidad de que un oyente emita un backchannel en medio segundo.
- Salidas auxiliares de actividad de voz (`vad`) y actividad de ambos hablantes en los próximos 2 s (`vap`); el tercer valor de `vap` (usuario hablando entre 0,6 y 1,2 s después) sirve como comprobación de mitad de turno para v0.7.
- Clasificación de `leadin` (none, acknowledgement, hesitation, marker, reaction), aunque el autor advierte que apenas supera el azar.
- Integración nativa con Pipecat mediante `TurnAnalyzerUserTurnStopStrategy` y `StreamingTurnAnalyzer`.
- No soporta tool calling, generación de texto, visión ni audio de salida: es exclusivamente un clasificador de audio.

## Casos de uso

- Agentes de voz en atención al cliente: el modelo decide cuándo el usuario ha terminado de hablar, evitando que el bot interrumpa o espere en exceso, gracias a `eot` y `eot_late` con umbrales configurables (0,6 y 0,4 en v0.5).
- Reducción de latencia percibida en asistentes telefónicos: con `eot_soon` (v0.6+) la aplicación puede empezar a preparar la respuesta o emitir un lead-in ("ok, so...") antes de que el usuario termine, recortando la pausa percibida.
- Bots conversacionales con backchannels naturales: `bc_cue` (v0.7) indica cuándo el bot podría emitir un "mm-hmm" o "right" mientras el usuario mantiene el turno, con un presupuesto de unos pocos por minuto.
- Diferenciación entre backchannel y toma de palabra: la salida `intent` permite distinguir si el habla del usuario sobre el bot es una confirmación ("mm-hmm") o una interrupción real, evitando que el bot ceda el turno indebidamente.
- Pipelines de voz en producción con Pipecat: se integra como estrategia de parada de turno junto a Silero VAD, con un coste de 0,37 ms por chunk que permite ejecutarlo en CPU sin GPU.
- Despliegue en dispositivos de borde: el tamaño de 4-4,2 M de parámetros y el formato ONNX permiten ejecutarlo en portátiles y hardware modesto, sin necesidad de aceleradores.
- Evaluación de sistemas de diálogo: las salidas `vad` y `vap` permiten analizar patrones de actividad de ambos hablantes en los próximos 2 s para instrumentar y depurar agentes de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento indicada es la latencia de inferencia: 0,37 ms por chunk de 40 ms en un núcleo Apple M-series con ONNX Runtime. El autor señala que v0.5 no se ha comparado aún con v0.4 en vivo y que nadie ha escuchado todavía un bot actuando sobre las salidas de v0.6 y v0.7.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo corre en CPU. El repo ocupa 0,2 GB y el modelo tiene 4-4,2 M de parámetros en fp32.
- GPU recomendadas: no necesarias; el autor reporta 0,37 ms por chunk en un núcleo Apple M-series.
- Cabe en cualquier GPU de consumo y en CPU sin problema; también es viable en dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (formato distribuido) e integración con Pipecat mediante `agent.turn_analyzers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 0,37 ms por chunk de 40 ms (ONNX Runtime, Apple M-series). Throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros detectores de turno (por ejemplo, clasificadores de end-of-turn basados en VAD o modelos específicos de turn detection). La información proporcionada no incluye alternativas comparables con parámetros, contexto o rendimiento verificables.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Streaming Turn (v0.7) | 4,2 M | No aplica (streaming) | BSD-3-Clause | Hugging Face (jptaylor/streaming-turn) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Modelo experimental: el autor indica poca validación en vivo, que v0.5 no se ha comparado con v0.4 en vivo y que nadie ha escuchado aún un bot actuando sobre las salidas de v0.6 y v0.7.
- La salida `leadin` apenas supera el azar según el propio autor; no debe usarse como señal fiable.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento; cualquier expectativa en ese sentido es incorrecta.
- Dependencia de integración: el uso previsto es con Pipecat y requiere alimentar `bot_state` y los tensores de estado correctamente; un uso incorrecto degrada la detección.
- Umbrales sensibles: los valores por defecto (0,6 para `eot`, 0,4 para `eot_late` en v0.5) condicionan el comportamiento y pueden requerir ajuste según el dominio.
- Riesgo de falsos positivos/negativos en la detección de fin de turno no cuantificado en la información disponible.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero conviene revisar las condiciones de atribución.
- Sin datos publicados de sesgos, robustez ante ruido o acentos distintos del inglés.

## Enlaces

- Hugging Face: https://huggingface.co/jptaylor/streaming-turn
- Repositorio del código (integrantes de Pipecat): https://github.com/jptaylor/streaming-turn
- Pipecat: https://github.com/pipecat-ai/pipecat
