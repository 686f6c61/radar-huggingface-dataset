# neilonix88/DuplexTurn

## Resumen

DuplexTurn es una familia de cuatro modelos abiertos de detección de turnos de conversación (turn-taking) para agentes de voz, desarrollada por el autor de Hugging Face neilonix88 (repositorio de código en github.com/rittim/DuplexTurn). El problema que resuelve es el de la gestión de turnos en conversaciones habladas: distinguir una pausa dubitativa del final real de una frase, detectar interrupciones legítimas (barge-in) frente a muletillas de confirmación (backchannel) y evitar que el agente se interrumpa a sí mismo cuando hay eco acústico en altavoz.

A diferencia de los detectores de actividad de voz (VAD) clásicos, DuplexTurn procesa simultáneamente el audio del usuario y el audio que está reproduciendo el agente, y clasifica el estado de la conversación en seis acciones discretas: `WAIT`, `PREFILL`, `CANCEL_PREFILL`, `COMMIT`, `BACKCHANNEL` y `BARGE_IN`. Trabaja sobre señal de audio, no sobre transcripciones, y se integra como plugin en Pipecat y LiveKit o mediante una API de streaming propia con ventanas de 40 ms a 16 kHz.

La familia se distribuye en cuatro niveles (nano, small, large y ultra); el nivel nano se ejecuta en CPU con ONNX sin necesidad de PyTorch, mientras que los niveles superiores requieren GPU (el nivel ultra, a partir de 10 GB de VRAM). El repositorio ocupa 18,9 GB e incluye pesos en ONNX y safetensors bajo licencia Apache 2.0, con soporte para 14 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas del repo mencionan JEPA y world-model; no se detalla la arquitectura interna) |
| Parametros totales | No disponible (familia de cuatro niveles: nano, small, large, ultra; el adaptador del nivel ultra ocupa 745 MB segun la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (procesamiento en streaming con ventanas de 40 ms a 16 kHz) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX para CPU y safetensors para GPU) |
| Idiomas soportados | 14: ar, de, en, es, fr, hi, id, it, ja, ko, nl, pt, tr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Las etiquetas del repositorio mencionan JEPA (Joint Embedding Predictive Architecture) y world-model, lo que sugiere un enfoque de modelado predictivo del estado de la conversación, pero no se proporciona información técnica que permita confirmar los detalles.

La innovación técnica destacable que sí se documenta es el procesamiento conjunto de dos flujos de audio (usuario y agente) para proyectar la actividad de voz y filtrar el eco acústico (acoustic echo cancellation), de modo que el detector distingue una interrupción real del eco del propio agente. El modelo emite predicciones con probabilidades asociadas (`p_complete`, `p_true_interrupt`) y acciones discretas que el agente de voz consume directamente. La familia se ofrece en cuatro niveles de capacidad con distintos requisitos de hardware, y el nivel nano está optimizado para ejecutarse en CPU con ONNX.

## Capacidades

- Clasificación de estado de turno en seis acciones: `WAIT`, `PREFILL`, `CANCEL_PREFILL`, `COMMIT`, `BACKCHANNEL` y `BARGE_IN`.
- Detección de fin de turno (end-of-turn) y de pausas dubitativas.
- Detección de interrupciones legítimas (barge-in) frente a muletillas de confirmación (backchannel).
- Proyección de actividad de voz y cancelación de eco acústico para evitar autointerrupciones en altavoz.
- Procesamiento en streaming con ventanas de 40 ms (640 muestras a 16 kHz, float32 mono).
- Soporte multilingüe en 14 idiomas.
- Integración con Pipecat (como `TurnAnalyzer` y como `FrameProcessor`) y LiveKit (como detector de sala).
- API de streaming propia (`StreamingTurnDetector`) con métodos `push_audio`, `tick`, `set_agent_speaking` y `reset_turn`.
- Soporte de contexto del agente: el detector puede recibir el último texto del agente (`agent_context`) para condicionar la predicción.
- Ejecución en CPU sin PyTorch (nivel nano con ONNX) y en GPU (niveles small, large y ultra).

## Casos de uso

- Atención al cliente automatizada: el detector decide cuándo el agente debe esperar, empezar a redactar una respuesta o responder, evitando que el agente interrumpa al cliente cuando este hace una pausa para pensar. Es adecuado porque distingue `WAIT` de `COMMIT` sobre señal de audio, sin depender de transcripciones.
- Agentes de voz full-duplex en Pipecat o LiveKit: se integra como plugin de una línea (`DuplexTurnNanoTurnAnalyzer` o `DuplexTurnPipecatProcessor`) y sustituye a analizadores de turno locales, aportando detección de barge-in y backchannel.
- Sistemas de telefonía con altavoz: la cancelación de eco acústico y el procesamiento conjunto de audio del usuario y del agente evitan que el agente se interrumpa a sí mismo cuando su propia voz llega por el micrófono.
- Asistentes de voz en dispositivos sin GPU: el nivel nano en ONNX se ejecuta en CPU con `cpu_count` configurable, lo que permite desplegar detección de turnos en hardware modesto sin PyTorch.
- Detección de interrupciones en agentes de larga conversación: el detector recibe el contexto del último turno del agente (`reset_turn(agent_context=...)`) y emite `p_true_interrupt` para distinguir una interrupción real de una muletilla.
- Evaluación y prototipado en navegador: la demo en duplexturn.ai ejecuta el modelo nano en el navegador del usuario, útil para validar el comportamiento de espera ante pausas sin enviar audio a un servidor.
- Integración en pipelines propios: la API `StreamingTurnDetector` permite alimentar 40 ms de audio por tick y actuar sobre `prediction.action`, lo que facilita integrar la detección de turnos en bucles de voz personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección titulada "Benchmarks" enlazada desde la cabecera, pero no se han proporcionado las cifras en la información disponible.

## Requisitos de hardware

- Nivel nano: ejecución en CPU con ONNX, sin PyTorch; se configura `cpu_count` (por ejemplo, 4 hilos). Cabe en cualquier equipo con CPU.
- Nivel small y large: requieren GPU (`device="cuda"`), instalando `duplexturn[gpu]`.
- Nivel ultra: requiere GPU con 10 GB de VRAM o más, instalando `duplexturn[ultra]`; el adaptador ocupa 745 MB según la model card.
- Tamaño del repositorio completo: 18,9 GB (incluye los cuatro niveles en ONNX y safetensors).
- Opciones de despliegue: paquete PyPI `duplexturn` con extras `[hub]`, `[gpu]` y `[ultra]`; plugins para Pipecat (`pipecat-ai>=1.18.0`) y LiveKit; API de streaming propia; demo en navegador para el nivel nano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada que permitan contrastar DuplexTurn con alternativas de la misma categoría (detectores de turno como Smart Turn de Pipecat, referenciado en la model card como `LocalSmartTurnAnalyzerV3`). La model card se limita a afirmar que es "la familia de turn-taking abierta más fuerte que hemos probado", sin cifras que respalden la comparación.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez por idioma o acento.
- Riesgo de alucinación no aplicable en el sentido habitual (es un clasificador de audio), pero no se documentan tasas de error ni matrices de confusión.
- La arquitectura interna y los datos de entrenamiento no están documentados, lo que dificulta evaluar su comportamiento fuera de la distribución de entrenamiento.
- Aunque se listan 14 idiomas, no se especifica el rendimiento por idioma ni si el entrenamiento es equilibrado entre ellos.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni términos de uso aceptable.
- El modelo está orientado a detección de turnos y no genera texto ni respuestas; debe combinarse con un ASR y un LLM en un pipeline de voz completo.
- El repositorio ocupa 18,9 GB, lo que puede ser un inconveniente para despliegues con almacenamiento limitado; conviene descargar solo el nivel necesario.
- La model card fija una revisión concreta (`6a27d9c27e9a06edd3d9828b8773257bd5d91732`) en los ejemplos de código; conviene fijar la revisión en producción para evitar cambios no controlados.

## Enlaces

- Hugging Face: https://huggingface.co/neilonix88/DuplexTurn
- Demo en navegador: https://duplexturn.ai
- Documentación para agentes: https://duplexturn.ai/docs/AGENTS.md
- Código en GitHub: https://github.com/rittim/DuplexTurn
- Licencia: https://github.com/rittim/DuplexTurn/blob/main/LICENSE
- PyPI: https://pypi.org/project/duplexturn/
- Banner (modo oscuro): https://raw.githubusercontent.com/rittim/DuplexTurn/main/assets/banner-dark.webp
- Banner (modo claro): https://raw.githubusercontent.com/rittim/DuplexTurn/main/assets/banner-light.webp
