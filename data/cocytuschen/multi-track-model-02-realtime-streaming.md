# CocytusChen/multi-track-model-02-realtime-streaming

## Resumen

Multi-Track Model 02: real-time streaming (B3 final) es un modelo de investigación desarrollado por CocytusChen dentro del proyecto Multi-Track Model. Se trata de un Qwen3-1.7B completamente ajustado (fine-tuned) para procesar texto que llega de forma incremental en el tiempo: el modelo escucha mientras el usuario "habla" (texto simulado que llega palabra a palabra), piensa mientras el usuario sigue escribiendo y decide por sí mismo cuándo responder, cuándo seguir escuchando, cuándo hacer un check-in tras un silencio y cuándo detenerse ante una interrupción. Aborda así el problema del turn-taking en tiempo real en conversaciones full-duplex, un área poco explorada en modelos de lenguaje convencionales.

El modelo no es un chat model convencional: requiere un driver dirigido por eventos que inserte los tokens del usuario en sus momentos de llegada y avance un reloj simulado con cada token generado. Con una plantilla de chat estándar se comporta como un Qwen3-1.7B degradado. Es relevante como base de investigación sobre modelos de lenguaje en streaming, latencia de respuesta y gestión de interrupciones, no como asistente de propósito general. La licencia es Apache 2.0 y los pesos están en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) con marcadores de tiempo y reloj simulado |
| Parametros totales | 1.720.574.976 (~1,7 B) |
| Parametros activos | no disponible (no se indica si es MoE; Qwen3-1.7B es denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; RoPE base 1e6) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | Ingles (unicamente texto, no audio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y añade 42 marcadores de un solo token que ocupan filas de embedding no utilizadas (ids 151669-151710), sin crear filas nuevas. Los marcadores escritos por el modelo incluyen `[t]` (pensar), `[r]` (responder), `[sleep]`, `[sleep k]` (dormir k ticks) y `[/]` (fin de segmento); los escritos por el entorno incluyen `<in Δ>` seguido de los tokens del usuario que llegan, `<wake k>` y `<now s>` (tiempo desde la última palabra de entrada). Los tiempos se cuantizan en buckets logarítmicos. El reloj simulado avanza a 50 pasos por segundo (1 tick = 10 pasos = 0,2 s) y cada token escrito por el modelo, marcadores incluidos, avanza el reloj un paso; los tokens del entorno se insertan entre pasos sin avanzarlo.

El entrenamiento consta de dos fases: primero se entrenó BT (boundary-teacher SFT), un Qwen3-1.7B con los 42 marcadores sobre episodios en streaming, disponible como `CocytusChen/multi-track-model-02-realtime-streaming-bt-init`; después se realizó una época de fine-tuning sobre la mezcla build-3: 23.527 filas y 15,84M de tokens. El dataset publicado excluye 49 filas de WildChat (45 filas distintas) eliminadas tras una revisión de privacidad posterior al entrenamiento. La decodificación de los números reportados usa la regla `tsample`: en cada paso de escucha, la decisión de abrir una respuesta (`[r]`) se muestrea de la probabilidad del modelo a temperatura 1, y el resto de tokens son greedy. La decodificación es dirigida por eventos, con prefix caching que solo prefill la cola nueva, sobre vLLM.

## Capacidades

- Escucha incremental de texto que llega en el tiempo (streaming de entrada simulado, palabra a palabra con estadísticas de pausas y muletillas).
- Decisión autónoma de turn-taking: cuándo responder, cuándo seguir escuchando y cuándo detenerse ante una interrupción del usuario.
- Gestión de silencios: puede emitir `[sleep k]` para esperar un número determinado de ticks o `[sleep]` para esperar la siguiente entrada (hasta 40 ticks).
- Check-ins tras silencios prolongados.
- Razonamiento intercalado mientras el usuario sigue "hablando" (marcador `[t]`).
- Generación de texto en inglés únicamente; la entrada es texto simulado de habla, no audio.
- No es apto como chat model convencional ni como asistente general.

## Casos de uso

- Investigación en turn-taking full-duplex: estudiar políticas de cuándo interrumpir, esperar o responder en conversaciones en tiempo real, usando los episodios y drivers del repositorio.
- Prototipado de asistentes de voz en streaming: simular el flujo de un agente conversacional que escucha y decide la latencia de respuesta antes de integrar audio real.
- Estudio de gestión de interrupciones: evaluar cómo un modelo reacciona cuando el usuario interrumpe a mitad de respuesta, con los scripts de demostración como `interjection.json`.
- Investigación en modelado temporal: analizar cómo cuantizar el tiempo en buckets logarítmicos afecta a la decisión de respuesta, reutilizando los marcadores y el reloj simulado.
- Benchmarking de decodificación dirigida por eventos: comparar reglas de muestreo (como `tsample`) en episodios concurrentes sobre vLLM con prefix caching.
- Base para transfer learning: usar los pesos o el dataset como punto de partida para modelos full-duplex con entrada de audio real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones de streaming (comando `rtstream.eval.threshold_eval`) y filas de evaluación de chat que muestran un comportamiento degradado frente a Qwen3-1.7B con plantilla estándar, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,5 GB en bfloat16 para los pesos, más overhead de KV cache; una GPU de 8-12 GB debería ser suficiente para episodios individuales.
- GPU recomendadas: cualquier GPU moderna de consumo (RTX 3060/4090) o de datacenter (A100, H100) para ejecutar muchos episodios concurrentes con vLLM.
- Cabe con holgura en GPUs de consumo dado el tamaño de ~1,7 B parámetros.
- Opciones de despliegue: vLLM (entorno del repositorio, con drivers en `rtstream/drivers/`), Transformers 4.57.1 y 5.19.0 (verificados para carga correcta con RoPE base 1e6). No se menciona soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: el reloj simulado corre a 50 pasos/s (1 tick = 0,2 s); no hay driver de tiempo real (wall-clock) en el repositorio, toda la decodificación usa el reloj simulado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Multi-track model 02 (B3 final) | ~1,7 B | no disponible | Streaming full-duplex, turn-taking simulado | Apache 2.0 |
| Qwen3-1.7B (base) | ~1,7 B | no disponible | Chat general, razonamiento | Apache 2.0 |
| CocytusChen/multi-track-model-02-realtime-streaming-bt-init | ~1,7 B | no disponible | SFT boundary-teacher, fase inicial del mismo experimento | Apache 2.0 |

Es un modelo especializado: frente a Qwen3-1.7B estándar, sacrifica capacidad de chat general a cambio de políticas temporales de streaming; frente a su propio checkpoint inicial (BT), añade una época adicional de fine-tuning sobre la mezcla build-3.

## Limitaciones y advertencias

- No es un chat model convencional: con plantilla de chat estándar se comporta como un Qwen3-1.7B más débil; requiere el driver dirigido por eventos del repositorio.
- Solo inglés; el stream del usuario es texto simulado de habla, no audio, por lo que no cubre directamente casos de uso de voz real.
- No apto para producción, entornos críticos de seguridad ni como asistente general, según indica el propio autor.
- El repositorio no incluye driver de tiempo real (wall-clock): toda la decodificación corre sobre reloj simulado.
- `generation_config.json` refleja los valores por defecto de chat del modelo base, no la decodificación usada en los números reportados (regla `tsample`).
- Versiones antiguas de Transformers (por ejemplo 4.57) pueden cargar silenciosamente RoPE base 10000 en lugar de 1e6 si no se respeta el campo `rope_theta` de `config.json`; los loaders del repositorio verifican que sea 1e6.
- El dataset publicado omite 49 filas de WildChat eliminadas por privacidad tras el entrenamiento, por lo que no reproduce exactamente la mezcla de entrenamiento (sha256 documentado en la model card).
- Sesgos y riesgo de alucinación: no se documentan evaluaciones específicas; al derivar de Qwen3-1.7B, hereda sus sesgos generales y su riesgo de alucinación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CocytusChen/multi-track-model-02-realtime-streaming
- Checkpoint inicial BT: https://huggingface.co/CocytusChen/multi-track-model-02-realtime-streaming-bt-init
- Dataset de entrenamiento: https://huggingface.co/datasets/CocytusChen/multi-track-model-02-realtime-streaming
- Repositorio con código, receta de datos, informe y comandos de evaluación: https://github.com/CocytusChen/multi-track-model (carpeta `experiments/02-realtime-streaming/`)
