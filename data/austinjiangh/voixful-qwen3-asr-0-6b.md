# AustinJiangH/voixful-qwen3-asr-0.6b

## Resumen

Voixful-qwen3-asr-0.6b es una conversión del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B (un LLM de 0,6 mil millones de parámetros aumentado con audio, compuesto por un codificador de audio y un decodificador Qwen3) al formato Apple Core AI (`.aimodel`) para el motor Voixful y la aplicación de dictado PrivoVoice. Lo desarrolla AustinJiangH y se publica bajo licencia Apache 2.0. El modelo original soporta 52 idiomas y dialectos; esta conversión declara 18 idiomas en sus metadatos.

El problema que resuelve es la inferencia ASR en dispositivo (on-device) sobre hardware Apple con pesos int8, evitando dependencias de servicios en la nube y preservando la privacidad de las grabaciones. La build actual (graph v4) sustituye a una build int8 anterior (graph v3) y requiere Voixful 0.7.0 o superior. El repositorio ocupa 2,6 GB y la descarga del asset ronda los 981 MB.

La relevancia de esta ficha es doble: por un lado documenta una optimización de inferencia muy concreta (kernels Metal fusionados, argmax exacto en dos etapas sobre un `lm_head` int8, ventanas de audio ajustadas); por otro, los datos de precisión publicados muestran que la cuantización int8 de esta build reproduce el texto del modelo original en 42 de 49 clips de prueba, muy por encima de las builds MLX de 4, 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + decodificador Qwen3 (speech-augmented LLM) |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 12 a 30 s; decodificación de hasta 400 tokens) |
| Tipos de cuantizacion | int8 (pesos del decodificador y `lm_head`); codificador de audio en fp16 exacto |
| Idiomas soportados | 18 declarados: en, zh, de, fr, es, it, pt, ru, ja, ko, ar, nl, tr, pl, id, vi, th, hi (el modelo base declara 52 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Apple Core AI (`.aimodel`: `main.mlirb`, `main.hash`, `metadata.json`, `qwen3_asr.json`, `tokens.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B combina un codificador de audio con un decodificador basado en Qwen3, de forma que la transcripción se genera como decodificación autorregresiva de tokens de texto condicionada por las representaciones de audio. Esta conversión no reentrena el modelo: transforma los pesos al formato Core AI y optimiza el grafo de inferencia. El codificador de audio se mantiene en fp16 exacto sobre la GPU, mientras que los pesos del decodificador y del `lm_head` se almacenan en int8.

La build v4 introduce varias optimizaciones de kernel: las RMSNorm de q/k y el RoPE se ejecutan ahora dentro del kernel Metal de atención personalizado (un kernel por capa); el argmax del `lm_head` int8 se calcula en dos etapas exactas (la mitad alta más una cota por fila selecciona 256 candidatos, se calculan sus logits int8 exactos y la mitad baja solo se lee cuando la cota no certifica el ganador, en torno al 3 % de los pasos); los Linears del decodificador usan una escala int8 por cada 64 canales de entrada (antes 32), mientras el codificador mantiene 32; y se usan seis ventanas de audio (12, 16, 20, 24, 27 y 30 s, antes 12, 20 y 30). La decodificación greedy completa se ejecuta como una única función de bucle en el grafo (bucle externo sobre bloques de 16 pasos, bucle interno que arrastra un bloque K/V de 16 filas). No se dispone de información sobre el dataset de entrenamiento ni sobre si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 18 idiomas declarados (inglés, chino, alemán, francés, español, italiano, portugués, ruso, japonés, coreano, árabe, neerlandés, turco, polaco, indonesio, vietnamita, tailandés e hindi).
- Detección automática de idioma en la transcripción (la comparación de precisión se hizo con idioma en modo automático).
- Inferencia on-device en hardware Apple mediante Core AI y la GPU Metal, sin llamadas a servicios externos.
- Procesamiento por ventanas de audio de 12 a 30 s con prefill dimensionado a cada ventana.
- Decodificación greedy de hasta 400 tokens por invocación.
- Detokenización en el host mediante `tokens.json` (mapeo de id de token a bytes crudos).
- Soporte de tool calling, function calling, agentes, visión, audio de entrada más allá del ASR o modo de razonamiento: no disponible.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio macOS: PrivoVoice usa este asset para transcribir audio capturado por micrófono en local, con latencia de 120 a 243 ms por clip en un M5 Pro y sin enviar audio a la nube.
- Transcripción privada de reuniones y notas de voz: al ejecutarse on-device con Core AI, el audio no sale del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Subtitulado de clips cortos: las ventanas de 12 a 30 s cubren fragmentos típicos de vídeo corto y la decodificación de hasta 400 tokens permite transcripciones de varias frases.
- Procesamiento por lotes de archivos de audio en un Mac: el modelo se mantiene cargado y cada pasada en caliente tarda entre 120 y 243 ms según la duración del clip, lo que permite encadenar muchos archivos con bajo coste por unidad.
- Aplicaciones de accesibilidad con entrada por voz: la inferencia local y la licencia Apache 2.0 permiten integrar la transcripción en productos comerciales sin coste de API.
- Transcripción multilingüe en flujos de trabajo de investigación: los 18 idiomas declarados permiten transcribir corpus en varios idiomas con el mismo asset, aunque la precisión publicada se midió solo sobre 49 clips y conviene validar el idioma concreto antes de producción.
- Integración en pipelines de ingeniería de datos de audio: el formato Core AI y el contrato de motor de Voixful permiten invocar la transcripción desde scripts en macOS para enriquecer datasets con texto.

## Benchmarks y rendimiento

Los datos publicados son de velocidad y de coincidencia exacta con la salida del modelo original (`Qwen3ASRModel.transcribe` en fp32 sobre CPU), medidos en un Apple M5 Pro de 64 GB con macOS 27, GPU a través de Core AI, mediana de 10 ejecuciones en caliente tras descartar 2. Los clips son FLEURS `en_us` filas 110 (10,0 s) y 300 (25,7 s).

| Clip | Esta build (int8) | MLX 4-bit | MLX 6-bit | MLX 8-bit |
|---|---|---|---|---|
| 10,0 s | 120,7–128,1 ms | 126,7–136,0 ms | 134,1–144,8 ms | 159,2–173,8 ms |
| 25,7 s | 232,7–243,3 ms | 221,9–237,2 ms | 245,0–262,6 ms | 273,9–292,5 ms |

| Build | Clips idénticos al original (de 49) |
|---|---|
| Esta build (int8, graph v4) | 42 / 49 |
| Build anterior (int8, graph v3) | 42 / 49 |
| MLX 4-bit | 10 / 49 |
| MLX 6-bit | 23 / 49 |
| MLX 8-bit | 25 / 49 |

Mejora frente a la build anterior: aproximadamente 1,08× en el clip de 10,0 s (de 130,3–137,8 ms a 120,7–128,1 ms) y 1,10× en el de 25,7 s (de 255,1–267,8 ms a 232,7–243,3 ms). La build MLX de 4 bits sigue siendo un 3–5 % más rápida en el clip de 25,7 s. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- Hardware de referencia: Apple M5 Pro con 64 GB y macOS 27, con GPU a través de Core AI.
- Memoria pico: 2,1 GB con seis ventanas (frente a 1,35 GB con tres ventanas en la build anterior).
- Tamaño de descarga: 981 MB (frente a 960 MB en la build anterior).
- Carga en frío más primera pasada: 0,65 s con especialización en caché y 6,9 s en frío.
- No hay datos de VRAM para GPU NVIDIA ni de ejecución en CUDA; el asset está empaquetado para Apple Core AI y depende del motor Voixful 0.7.0 o superior.
- Opciones de despliegue: motor Voixful (comando `voixful transcribe`) y la aplicación PrivoVoice; no se contemplan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Throughput: con las cifras publicadas, un clip de 10 s se transcribe en unos 0,12 s y uno de 25,7 s en unos 0,24 s en el hardware de referencia (medidos bajo carga de GPU del 80–98 % de otros procesos, por lo que los números absolutos son conservadores).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Precisión (clips idénticos) | Licencia | Formato |
|---|---|---|---|---|---|
| voixful-qwen3-asr-0.6b (esta build) | 0,6 B | ventanas de 12–30 s | 42 / 49 | Apache 2.0 | Core AI int8 |
| MLX Qwen3-ASR-0.6B 4-bit | 0,6 B | no disponible | 10 / 49 | Apache 2.0 (heredada) | MLX 4-bit |
| MLX Qwen3-ASR-0.6B 6-bit | 0,6 B | no disponible | 23 / 49 | Apache 2.0 (heredada) | MLX 6-bit |
| MLX Qwen3-ASR-0.6B 8-bit | 0,6 B | no disponible | 25 / 49 | Apache 2.0 (heredada) | MLX 8-bit |

Las tres alternativas MLX son conversiones del mismo modelo base y se midieron con mlx-audio 0.6.10. No se dispone de comparación con otros modelos ASR de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La precisión publicada se basa en solo 49 clips de prueba (22 de inglés FLEURS, un fixture en inglés y 26 clips FLEURS en 13 idiomas); es una muestra pequeña y no cubre los 18 idiomas declarados de forma equilibrada.
- Esta build difiere del original en clips concretos: chino `cmn_hans_cn-1759`, griego `el_gr-1716` y `el_gr-1752`, japonés `ja_jp-1744`, coreano `ko_kr-1670`, neerlandés `nl_nl-1689` y polaco `pl_pl-1769`. Los 23 clips en inglés coinciden todos.
- La build int4 de la misma familia de grafos era más rápida (99 / 202 ms) pero solo coincidía con el original en 16 de 49 clips, por lo que no se distribuye; no debe asumirse que una cuantización menor mantenga la calidad.
- Dependencia estricta de Voixful 0.7.0 o superior y de hardware Apple con Core AI; no es portable a otras plataformas sin reconversión.
- El formato `.aimodel` no es compatible con los runners de inferencia habituales (vLLM, llama.cpp, TGI), lo que limita su integración en infraestructura no Apple.
- Las mediciones se tomaron con la GPU ocupada al 80–98 % por otras aplicaciones; los tiempos absolutos son pesimistas y las comparaciones entre builds se alternaron bajo la misma carga, pero no deben extrapolarse a otros equipos.
- El modelo base declara 52 idiomas y dialectos, pero esta conversión solo declara 18; el rendimiento fuera de esos 18 idiomas no está documentado.
- Riesgo de alucinación y sesgos del modelo base: no se documentan en la información disponible.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales indicadas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-qwen3-asr-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Motor Voixful: https://github.com/AustinJiangH/voixful
- Aplicación PrivoVoice: https://github.com/AustinJiangH/PrivoVoice
- Build MLX de referencia: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B
- Build MLX 4-bit: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-4bit
