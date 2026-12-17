# CocytusChen/multi-track-model-02-realtime-streaming

## Resumen

Multi-Track Model 02: real-time streaming es un modelo de investigación de 1.720.574.976 parámetros construido a partir de Qwen3-1.7B mediante fine-tuning completo. Lo desarrolla el autor independiente CocytusChen dentro del proyecto Multi-Track Model, y su objetivo no es conversar de forma convencional, sino investigar modelos de lenguaje en streaming y full-duplex: escuchar texto que llega por partes, pensar mientras el usuario todavía habla y decidir con su propio reloj cuándo responder, cuándo seguir escuchando, cuándo comprobar tras un silencio o cuándo detenerse ante una interrupción.

La propuesta técnica consiste en 42 marcadores de un solo token (ids 151669-151710) que ocupan filas de embedding sin usar de Qwen3, junto con un reloj simulado donde un paso de decodificación equivale a 1/50 s y un tick a 10 pasos (0,2 s). El modelo se entrenó con un mix de 23.527 filas y 15,84 millones de tokens, y se distribuye bajo licencia Apache 2.0 en formato safetensors para Transformers.

Es relevante ahora porque explora una línea poco cubierta en modelos abiertos: la gestión explícita del turno de palabra y del tiempo en lugar de la generación por turnos cerrados. Conviene subrayar que no es un modelo de chat listo para usar: requiere un driver event-driven que inserte los tokens del usuario en sus instantes de llegada y avance el reloj con cada token del modelo; con una plantilla de chat estándar se comporta como un Qwen3-1.7B más débil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3-1.7B, con 42 marcadores adicionales en filas de embedding sin usar |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-1.7B no se especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 3,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y añade 42 marcadores de un solo token que ocupan filas de embedding sin utilizar (ids 151669-151710), sin crear filas nuevas. Los marcadores escritos por el modelo son `[t]` (pensar), `[r]` (responder), `[sleep]`, `[sleep k]` con k en {1, 2, 3, 5, 8, 12, 16, 25, 40 ticks} y `[/]` (fin de segmento); los escritos por el entorno son `<in Δ>` seguido de los tokens del usuario que llegan, `<wake k>` y `<now s>`. Los tiempos se truncan a buckets de tick con espaciado logarítmico. El reloj es simulado: un paso de decodificación son 1/50 s, un tick son 10 pasos (0,2 s), cada token del modelo (marcadores incluidos) avanza el reloj un paso, y los tokens de entorno se insertan entre pasos sin avanzar el reloj. Tras cada evento de entrada o wake, el modelo escribe un marcador de modo; `[sleep k]` despierta a los k ticks y `[sleep]` despierta con la siguiente entrada o a los 40 ticks.

La decodificación es event-driven: el driver (en `rtstream/drivers/` del repositorio de GitHub, con vLLM) ejecuta muchos episodios por rondas, entrega los tokens de entorno que tocan, deja decodificar a cada episodio despierto hasta su siguiente llegada, un sleep o un fin de segmento, y usa prefix caching para prellenar solo la cola nueva. Los números reportados usan la regla `tsample` (`rtstream/drivers/steprule.py`): en cada paso de escucha, la decisión de abrir respuesta (`[r]` frente a cualquier otra cosa) se muestrea de la probabilidad del propio modelo con temperatura 1, y el resto de tokens se decodifican de forma greedy. El `generation_config.json` incluido es el valor por defecto de chat del modelo base y no corresponde a la decodificación usada en los resultados reportados.

El entrenamiento parte de BT, el modelo SFT boundary-teacher del experimento (Qwen3-1.7B con los 42 marcadores, entrenado antes con episodios en streaming y publicado como `CocytusChen/multi-track-model-02-realtime-streaming-bt-init`). Se hizo una época sobre el mix build-3: 23.527 filas y 15,84 millones de tokens (sha256 `34cb62fba3a95f42da5597a9835be717277b85a466fdee79da9ae145f18a5144`). El dataset publicado contiene ese mix sin 49 filas de WildChat (45 filas distintas) retiradas en una revisión de privacidad posterior al entrenamiento; la model card indica que el dataset card da los digests reducidos. Este checkpoint es el guardado final de la build 3 ("B3 final" en el informe).

## Capacidades

- Decisión autónoma de turno de palabra: el modelo elige entre pensar (`[t]`), responder (`[r]`), dormir (`[sleep]` / `[sleep k]`) y cerrar segmento (`[/]`).
- Gestión de silencios: comprobaciones (check-ins) tras pausas mediante `<now s>` y `[sleep k]`.
- Interrupciones: capacidad de detenerse ante una interjección del usuario.
- Razonamiento durante la escucha: piensa mientras el usuario todavía está hablando, antes de decidir responder.
- Procesamiento de entrada en streaming: consume texto que llega palabra a palabra con estadísticas de pausa y muletillas (habla simulada, no audio).
- Generación de texto en inglés, heredada de Qwen3-1.7B, aunque degradada respecto al base cuando se usa con plantilla de chat.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en el sentido habitual de los modelos de chat; el "pensamiento" aquí es el marcador `[t]` dentro del reloj simulado.

## Casos de uso

- Investigación en modelos full-duplex: el escenario principal es reproducir episodios con el driver event-driven y comparar reglas de decisión (por ejemplo `tsample` frente a greedy) para estudiar cuándo un modelo debe abrir turno. Es adecuado porque el reloj y los marcadores hacen medible la latencia de respuesta en ticks.
- Estudio de turn-taking y check-ins: con los scripts de ejemplo `wait_checkin.json` y `spoken_math.json` se puede observar cómo el modelo espera, duerme y comprueba tras silencios, y ajustar los umbrales (`--taus`) en la evaluación.
- Análisis de interrupciones: el script `interjection.json` permite estudiar si el modelo se detiene ante una interjección, un comportamiento difícil de evaluar en modelos de chat por turnos.
- Simulación de diálogo hablado sin audio: al usar texto que llega con estadísticas de pausa y muletillas, sirve para prototipar pipelines de voz-a-texto que necesiten un módulo de decisión de turno antes de integrar TTS/ASR reales.
- Evaluación de técnicas de decodificación con prefix caching: el driver con vLLM y rondas de episodios es un banco de pruebas para medir el coste de prellenar solo la cola nueva en flujos de entrada incremental.
- Reproducción de experimentos académicos: el repositorio incluye receta de datos, informe y comandos de evaluación, por lo que es adecuado para replicar resultados y comparar con el modelo BT inicial (`...-bt-init`).
- No es adecuado como asistente general ni en entornos de producción o críticos para la seguridad, según la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona filas de evaluación ("chat rows of the evaluation") y un informe en el repositorio de GitHub, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otras) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1.720.574.976 parámetros, en bfloat16 los pesos ocupan aproximadamente 3,4 GB, a lo que hay que sumar caché KV y el overhead del driver; el repo pesa 3,5 GB.
- GPU recomendadas: la model card indica que la evaluación con vLLM se ejecutó en una sola GPU (`CUDA_VISIBLE_DEVICES=0`), sin especificar modelo. No se detallan GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: por tamaño de pesos es plausible en GPUs de 8-16 GB en bfloat16, pero no se documenta ningún requisito ni prueba concreta.
- Opciones de despliegue: vLLM con el driver del repositorio (`rtstream/drivers/`, `rtstream.eval.threshold_eval`, `rtstream.demo_replay`); carga con Transformers 4.57.1 y 5.19.0 verificada en CPU. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El reloj es simulado (1 paso = 1/50 s, 1 tick = 0,2 s) y el repositorio no tiene driver de reloj real ("no wall-clock driver"), por lo que no hay medidas de latencia en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multi-Track Model 02 (este) | 1.720.574.976 | No disponible | Streaming full-duplex con reloj simulado y 42 marcadores | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen3-1.7B (base) | ~1,7B | No disponible en la información | Chat/generación estándar por turnos | Apache 2.0 (según el modelo base) | Ampliamente disponible |
| Multi-Track Model 02 BT-init (`...-bt-init`) | No disponible | No disponible | SFT boundary-teacher previo, misma familia | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la model card solo señala cualitativamente que, con plantilla de chat, este modelo se comporta como un Qwen3-1.7B más débil.

## Limitaciones y advertencias

- No es un modelo de chat drop-in: requiere el driver event-driven y el formato de marcadores; con plantilla de chat estándar rinde peor que Qwen3-1.7B.
- Solo inglés; no hay soporte multilingüe documentado.
- La entrada de usuario es habla simulada en texto (llegada palabra a palabra con estadísticas de pausa y muletillas), no audio real.
- El repositorio no incluye driver de reloj real: toda la decodificación, incluida la demo, corre sobre reloj simulado, lo que limita su uso directo en producción.
- `generation_config.json` no refleja la decodificación usada en los resultados reportados; hay que usar la regla `tsample` y los ajustes del repositorio.
- Riesgo de incompatibilidad con Transformers antiguos: sin `rope_theta` a nivel superior, Transformers 4.57 carga RoPE base 10000 en silencio en lugar de 1e6; los loaders del repo rechazan cualquier base distinta de 1e6.
- Dataset reducido tras el entrenamiento por privacidad (49 filas de WildChat, 45 distintas, eliminadas), por lo que el dataset publicado no reproduce exactamente el mix de entrenamiento.
- Uso previsto exclusivamente de investigación; la model card desaconseja producción, entornos críticos para la seguridad y uso como asistente general.
- Sesgos conocidos y tasa de alucinación: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el uso previsto declarado es de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CocytusChen/multi-track-model-02-realtime-streaming
- Modelo base BT-init: https://huggingface.co/CocytusChen/multi-track-model-02-realtime-streaming-bt-init
- Dataset: https://huggingface.co/datasets/CocytusChen/multi-track-model-02-realtime-streaming
- Repositorio de código, receta de datos e informe: https://github.com/CocytusChen/multi-track-model (carpeta `experiments/02-realtime-streaming/`)
