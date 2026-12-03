# alkove-ai/alkove-cue-1-preview

## Resumen

alkove-cue-1-preview es un modelo de detección de actividad de voz (VAD) y detección de fin de turno desarrollado por alkove-ai, pensado para ejecutarse en el propio dispositivo (navegador o teléfono) dentro del SDK de voz Alkove. No es un modelo generativo: recibe audio mono a 16 kHz en bloques de 480 muestras (30 ms) y devuelve tres probabilidades por paso —si alguien está hablando, si el turno termina y si termina sobre una hesitación—, lo que lo convierte en una pieza de infraestructura para agentes de voz conversacionales más que en un LLM.

Su relevancia práctica está en el tamaño y la latencia: los pesos ocupan 1,2 MB en int8 y el coste declarado es de 1,9 ms por segundo de audio en un Galaxy Z Fold8 y 3,0 ms por segundo en un Apple M1 Max, con una sola hebra. Eso permite integrarlo en pipelines de voz en tiempo real sin servidor. La model card indica que esta versión preview ha sido sustituida por `alkove-cue-1` a partir de Alkove 0.6 y se mantiene únicamente por compatibilidad con Alkove 0.5 y anteriores.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card del autor; no hay datos de arquitectura interna, número de parámetros ni composición del dataset de entrenamiento más allá de lo que se cita explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio en tiempo real; pesos int8 para el motor Alkove) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa ventanas de 480 muestras (30 ms) con estado recurrente de 5976 floats |
| Tipos de cuantización | int8 (único formato publicado) |
| Idiomas soportados | no disponible como lista; evaluado en inglés, francés, español, italiano, portugués, alemán y neerlandés en eot-bench |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propio del motor Alkove, documentado en el repositorio) |

## Arquitectura y entrenamiento

No se publica la arquitectura interna (tipo de red, número de capas, dimensión oculta). Lo que sí se documenta es la interfaz: una llamada por cada 480 muestras de audio float32 mono a 16 kHz en el rango -1..1, con tres salidas (`speech`, `turn`, `hesitation`), todas con un paso de retardo (30 ms). El motor mantiene estado entre llamadas (5976 floats, inicializados a cero); el estado de la cabeza de fin de turno son los últimos 128 floats y debe reiniciarse al final de cada turno.

Los datos de evaluación citados son streams de un minuto construidos con Common Voice French dev (CC0), LibriTTS-R dev-clean (CC BY 4.0) y MUSAN (CC BY 4.0) para ruido y música, ejecutados detrás de alkove-focus. Para fin de turno se usa LiveKit eot-bench (CC BY 4.0) en validación, con siete idiomas. No se especifica el volumen de tokens, horas de audio ni si hubo ajuste fino con RLHF/DPO; tampoco se detalla ninguna innovación de atención o decodificación más allá de la doble cabeza sobre las mismas capas.

## Capacidades

- Detección de actividad de voz: probabilidad de que alguien esté hablando cada 30 ms, con decisión sugerida de inicio en 0,5 y fin tras 600 ms por debajo de 0,1.
- Detección de fin de turno: probabilidad de que el usuario haya terminado, pensada para leerse durante las pausas (primer valor por encima de 0,6 cada 0,1 s de pausa, a partir de 0,3 s de pausa, o forzado a los 1,5 s).
- Detección de hesitación: probabilidad de que el turno termine sobre una duda o hesitación del hablante.
- Ejecución en tiempo real en una sola hebra, nativa o en WebAssembly.
- Integración como VAD y detector de turno en LiveKit Agents (`livekit-plugins-alkove`), como analizador en Pipecat (`pipecat-alkove`) y como etapa previa al ASR en Home Assistant Assist (`wyoming-alkove`).
- SDKs oficiales para navegador (npm `alkove`), Python (`alkove`), Android y Swift.
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo: su alcance es exclusivamente la señalización de voz y turnos.

## Casos de uso

- Agentes de voz conversacionales en producción: el modelo actúa como VAD y detector de fin de turno dentro de LiveKit Agents o Pipecat, de modo que el agente sabe cuándo el usuario ha dejado de hablar y puede responder sin cortes prematuros; la latencia declarada (1,9-3,0 ms por segundo de audio) permite hacerlo en el dispositivo.
- Asistentes de voz en el navegador: mediante WebAssembly y el SDK npm, se puede ejecutar la detección sin enviar audio a un servidor, lo que reduce coste y mejora la privacidad en aplicaciones web de dictado o atención al cliente.
- Domótica y asistentes locales: con `wyoming-alkove` se coloca delante del speech-to-text de Home Assistant Assist para filtrar silencios y ruido antes de transcribir, reduciendo llamadas innecesarias al ASR.
- Aplicaciones móviles de notas de voz o transcripción: el SDK de Android y el paquete Swift permiten segmentar el audio en turnos de habla y pausas en el propio teléfono, con un modelo de 1,2 MB que no consume almacenamiento apreciable.
- Telefonía y call centers con detección de hesitaciones: la salida `hesitation` permite distinguir pausas dubitativas de finales de turno reales, útil para ajustar el tiempo de espera antes de que el agente virtual tome la palabra.
- Pipelines de subtitulado o diarización ligera: la señal `speech` a 30 ms sirve para recortar silencios y marcar regiones activas antes de un modelo mayor de reconocimiento, reduciendo cómputo aguas abajo.
- Evaluación y sustitución de VAD genéricos: al publicar comparación directa con Silero VAD v6 sobre los mismos streams, se puede usar como referencia para decidir qué VAD integrar en un producto de voz existente.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`), sobre 24 streams de un minuto ejecutados detrás de alkove-focus. La comparación con Silero VAD v6 (MIT, umbrales 0,65/0,5) fue medida por el propio autor en los mismos streams.

| Métrica | alkove-cue-1-preview | Silero VAD v6 |
|---|---|---|
| Voz perdida (missed speech) | 2,93 % | 2,96 % |
| Arranques falsos en 24 min | 4 | 4 |
| Abierto durante los silencios del hablante | 6,4 % | 5,9 % |
| Inicio de habla | 10 ms después de Silero | referencia |

Comportamiento aislado detrás de alkove-focus: sin arranques falsos sobre ruido en ninguno de los dos; 0,1 arranques falsos por minuto sobre música (Silero 0,4); abierto el 50 % del tiempo con voces de televisión (Silero 81 %).

Detección de fin de turno sobre LiveKit eot-bench (validación, 7 idiomas), con lectura cada 0,1 s de pausa:

| Métrica | Valor |
|---|---|
| Pausas cerradas erróneamente con 300 ms de latencia | 35,4 % |
| Latencia con un 10 % de pausas cerradas erróneamente | 661 ms |

Rendimiento de ejecución declarado:

| Plataforma | Coste |
|---|---|
| CPU nativa, 1 hebra, Galaxy Z Fold8 (Android 17) | 1,9 ms por segundo de audio |
| CPU nativa, 1 hebra, Apple M1 Max (macOS) | 3,0 ms por segundo de audio |
| Tamaño del modelo | 1,2 MB (int8) |

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU y no requiere GPU. El artefacto pesa 1,2 MB en int8.
- GPU recomendadas: no disponibles ni necesarias para el caso de uso previsto; el motor Alkove está documentado para ejecución nativa y WebAssembly en una sola hebra.
- GPU de consumo: irrelevante; cabe en cualquier dispositivo con CPU moderna, incluido un teléfono Android (medido en Galaxy Z Fold8) y un Apple M1 Max.
- Opciones de despliegue: motor Alkove (Rust, Apache-2.0, nativo o WebAssembly), SDK npm `alkove`, paquete Python `alkove`, SDK Android, paquete Swift, y plugins `livekit-plugins-alkove`, `pipecat-alkove` y `wyoming-alkove`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1,9 ms de CPU por segundo de audio en Galaxy Z Fold8 y 3,0 ms por segundo en M1 Max, con una hebra; el retardo de salida es de un paso (30 ms).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / ventana | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| alkove-cue-1-preview | VAD + fin de turno | 1,2 MB int8 | bloques de 30 ms, estado de 5976 floats | Apache-2.0 | Hugging Face, motor Alkove, SDKs web/Python/Android/iOS | Preview sustituida por alkove-cue-1 en Alkove 0.6 |
| Silero VAD v6 | VAD | no disponible | no disponible | MIT | ampliamente disponible | Comparado por el autor: 2,96 % de voz perdida, 4 arranques falsos en 24 min, 5,9 % abierto en silencios |
| alkove-spot-1-preview | VAD (misma salida `speech`) | no disponible | no disponible | no disponible en la información | Hugging Face (alkove-ai) | Según la model card, proporciona la misma salida `speech`, por lo que Cue no es necesario si ya se usa Spot |

No se dispone de datos de otros detectores de fin de turno comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una versión preview: la model card advierte que los pesos y la interfaz pueden cambiar antes de la versión 1, y que ha sido reemplazada por `alkove-cue-1` desde Alkove 0.6; solo se mantiene para Alkove 0.5 y anteriores.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); la comparación con Silero fue medida por el propio autor, no por un tercero independiente.
- El rendimiento en fin de turno es mejorable: un 35,4 % de pausas se cierran erróneamente con 300 ms de latencia, y se necesitan 661 ms para reducir los cierres erróneos al 10 %.
- La salida va un paso por detrás (30 ms de retardo) y el estado debe gestionarse explícitamente; el estado de la cabeza de turno (últimos 128 floats) debe reiniciarse al final de cada turno o las probabilidades se contaminan entre turnos.
- No se publica la lista de idiomas soportados; la evaluación multilingüe se limita a siete idiomas en eot-bench y a francés e inglés en los streams de VAD.
- No hay información sobre sesgos, robustness fuera de los conjuntos citados (Common Voice French, LibriTTS-R, MUSAN) ni comportamiento con acentos o audio de telefonía de banda estrecha.
- El formato `.alk` es propietario del motor Alkove; no se publican pesos en safetensors ni GGUF, lo que limita su uso fuera del ecosistema Alkove.
- Licencia Apache-2.0 permite uso comercial, pero al ser un preview conviene fijar la revisión exacta y prever la migración a `alkove-cue-1`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-cue-1-preview
- Versión sucesora: https://huggingface.co/alkove-ai/alkove-cue-1
- Modelo relacionado (VAD alternativo): https://huggingface.co/alkove-ai/alkove-spot-1-preview
- Modelo de aislamiento de voz: https://huggingface.co/alkove-ai/alkove-focus-1
- Sitio del proyecto: https://alkove.ai
- Motor Alkove (Rust): https://github.com/alkove-ai/alkove/tree/main/crates/engine
- Documentación del formato `.alk`: https://github.com/alkove-ai/alkove/blob/main/crates/engine/FORMAT.md
- SDK Android: https://github.com/alkove-ai/alkove/tree/main/android
- Paquete Swift (iOS): https://github.com/alkove-ai/alkove/tree/main/ios
- SDK npm: https://www.npmjs.com/package/alkove
- Paquete Python: https://pypi.org/project/alkove/
- Plugin LiveKit: https://pypi.org/project/livekit-plugins-alkove/
- Plugin Pipecat: https://pypi.org/project/pipecat-alkove/
- Plugin Wyoming (Home Assistant): https://pypi.org/project/wyoming-alkove/
- Dataset de evaluación de fin de turno: https://huggingface.co/datasets/livekit/eot-bench-data
