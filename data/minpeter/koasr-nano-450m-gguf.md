# minpeter/koasr-nano-450m-gguf

## Resumen

KoASR-Nano-450M GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) `minpeter/koasr-nano-450m` (V5.1.3), desarrollado por el usuario minpeter como parte de la suite KoASR Commercial-Safe Korean ASR Suite. El modelo esta disenado especificamente para transcripcion de coreano con soporte de code-switching coreano-ingles, eliminacion de disfluencias, sesgo por vocabulario (hotword biasing) y marcas de tiempo a nivel de palabra con resolucion de 10 ms.

Con 456 millones de parametros y un peso de tan solo 503 MiB en cuantizacion Q8_0, el modelo esta orientado a dictado por voz y transcripcion en produccion sobre hardware modesto (CPU, Metal, Vulkan), manteniendo una licencia Apache-2.0 y un entrenamiento libre de datos con restricciones no comerciales (0% AI Hub, 0% CC-BY-NC). Su relevancia actual radica en ofrecer una alternativa comercialmente segura y de muy bajo coste computacional frente a modelos ASR multilingues de mayor tamano, con un rendimiento declarado proximo a modelos de 2.0B en un compuesto de 7 benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR basado en transformer; mapeo de tensores `cohere_v2`) |
| Parametros totales | 456.018.823 (455.985.527 en el mapeo GGUF, 915 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (con tensores `ts.*` en F32) y BF16 (con tensores `ts.*` en F32) |
| Idiomas soportados | coreano (ko), ingles (en), japones (ja), aleman (de), frances (fr), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para `transcribe.cpp` y `hex`); safetensors en el repo base `minpeter/koasr-nano-450m` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que el mapeo de tensores sigue el esquema `cohere_v2` y que el modelo procede de un checkpoint base en PyTorch (`minpeter/koasr-nano-450m`). El artefacto GGUF preserva 33 tensores `ts.*` de alineamiento forzado a 10 ms fijados en F32, lo que permite emitir marcas de tiempo por palabra sin perder precision por la cuantizacion. Los pesos se ofrecen en Q8_0 y BF16, ambos con esos tensores en F32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si declara explicitamente que el entrenamiento es comercialmente seguro: 0% de datos de AI Hub y 0% de datos con licencia CC-BY-NC, con una procedencia documentada en `DATA_ATTRIBUTION.md`. Entre las innovaciones tecnicas destacables estan el soporte nativo de vocabulario/hotword biasing mediante el token `<|startofcontext|>`, la eliminacion de disfluencias en estilo `clean` (frente a `verbatim`), y la verificacion de 0 alucinaciones en 290 clips de silencio y 0 bucles en 481 clips de la Gate 6B.

## Capacidades

- Reconocimiento automatico del habla en coreano, con soporte multilingue para ingles, japones, aleman, frances y chino.
- Code-switching coreano-ingles (evaluado en el benchmark HiKE 1.121).
- Eliminacion de disfluencias y muletillas en coreano (estilo `clean`) o transcripcion literal (`verbatim`).
- Marcas de tiempo a nivel de palabra con resolucion de 10 ms (33 tensores `ts.*` en F32).
- Sesgo por vocabulario / hotword biasing nativo mediante `<|startofcontext|>`, con mejora declarada de 80,0% a 91,7% en nombres no vistos.
- Dictado por voz y transcripcion de audio en tiempo real o por lotes.
- Resistencia a alucinaciones en silencio (0/290) y a bucles repetitivos (0/481).
- No se menciona soporte de tool calling, agentes ni vision.

## Casos de uso

- Dictado por voz en coreano para aplicaciones de escritorio o movil: el modelo elimina muletillas y tartamudeos en estilo `clean` y devuelve marcas de tiempo por palabra, lo que permite integrarlo en editores de texto o herramientas de notas con resaltado sincronizado.
- Transcripcion de reuniones con code-switching coreano-ingles: su buen resultado en HiKE (16,26% de error, por delante de modelos de 2.0B) lo hace adecuado para equipos que mezclan ambos idiomas en la misma conversacion.
- Subtitulado automatico con timestamps: los 33 tensores `ts.*` en F32 a 10 ms permiten generar subtitulos alineados sin post-procesado de alineamiento externo.
- Atencion al cliente o call centers en coreano: el bajo coste (503 MiB en Q8_0, 580 MiB de RSS pico en CPU) permite desplegar muchas instancias en paralelo sobre CPU o GPU consumer.
- Sesgo de vocabulario en dominios tecnicos: con `--vocabulary` se pueden inyectar nombres propios, marcas o terminos tecnicos para mejorar la precision en transcripciones de nicho (por ejemplo, nombres de productos o jerga de ingenieria).
- Transcripcion en dispositivos con recursos limitados: al caber en CPU con un RTF combinado de 1,337 en 4 hilos (2,34x tiempo real) y en GPUs consumer via Metal o Vulkan, es apto para portatiles y equipos de gama media.
- Pipeline de transcripcion multilingue en seis idiomas: con FLEURS 6-Lang Mean de 5,77% en BF16, puede usarse como motor unico para audios en ko, en, ja, de, fr y zh.

## Benchmarks y rendimiento

Resultados declarados en la model card (Q8_0 en CLI C++ salvo indicacion):

| Benchmark | KoASR-Nano-450M V5.1.3 (456M) | KoASR-Pico-300M V5.1.3 (308M) |
|---|---|---|
| Compuesto de 7 benchmarks (↑) | 89,11% | 84,16% |
| TeamUNIVA 16k / 8k (BF16) (↓) | 3,33% / 3,70% (0 CJK) | 6,21% / 7,29% (0 CJK) |
| HiKE 1.121 KO-EN CS (BF16) (↓) | 16,26% | 24,70% |
| FLEURS 6-Lang Mean (BF16) (↓) | 5,77% (ko 4,33 / en 4,64 / ja 4,69 / de 5,07 / fr 5,42 / zh 10,49) | 19,90% (ko 6,42 / en 15,37) |
| Silence-290 alucinaciones (Q8_0) (↓) | 0 / 290 | 0 / 290 |
| Gate 6B disfluencias (481, Q8_0) | 12,48% clean (74,21% rem, 0 bucles, 0 CJK) | 77,06% rem (17,33% excl. 2 bucles, 0 CJK) |
| AirPods-53 / X1C KO / EN (Q8_0) (↓) | 11,20% / 8,25% / 13,58% | 19,13% / 12,00% / 25,93% |
| Gate 5B nombres no vistos (Q8_0 CLI 240 / `--vocabulary` 60) (↑) | 70,42% / 80,0% → 91,7% @ 1,67% FTR | 66,25% / 75,0% → 95,0% @ 1,67% FTR |
| panel40 clips dificiles (Q8_0) (↓) | 12,76% (0 CJK) | 16,47% (0 CJK) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso en disco es de 503,35 MiB (Q8_0) y 898,27 MiB (BF16).
- Memoria RAM pico en CPU: 579,9 MiB con Q8_0 y 2.640 MiB con BF16.
- GPU recomendadas: no se listan modelos concretos; la model card indica soporte de Metal, Vulkan y CPU. Por el tamano, cabe en cualquier GPU consumer actual (por ejemplo, RTX 3060 o superiores) y en Apple Silicon via Metal.
- Cabe en GPU consumer: si, con amplio margen en Q8_0; BF16 tambien cabe en GPUs con al menos 4 GB de VRAM.
- Opciones de despliegue: `transcribe.cpp` y `hex` (repositorio `anomalyco/hex`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: RTF combinado de 1,337 en 4 hilos (2,34x tiempo real) con Q8_0 en CPU. Para BF16 no se reporta RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KoASR-Nano-450M V5.1.3 | 456M | no disponible | Compuesto 89,11%; HiKE 16,26%; FLEURS 5,77% | Apache-2.0 | Hugging Face (GGUF + safetensors) |
| KoASR-Pico-300M V5.1.3 | 308M | no disponible | Compuesto 84,16%; HiKE 24,70%; FLEURS 19,90% | Apache-2.0 | Hugging Face (GGUF) |
| Modelo de 2.0B (no identificado en la card) | 2.0B | no disponible | Compuesto dentro de 0,46 p.p. del Nano; HiKE 17,61% | no disponible | no disponible |
| Qwen3 1.7B / Kanana | 1,7B | no disponible | Peor que Pico en HiKE segun la card | no disponible | no disponible |

La model card cita comparaciones con un modelo de 2.0B y con Qwen3 1.7B y Kanana, pero no identifica el modelo de 2.0B ni aporta sus cifras completas. No se dispone de comparativas detalladas con Whisper u otros ASR de referencia.

## Limitaciones y advertencias

- El modelo esta optimizado para coreano; el rendimiento en chino (10,49% en FLEURS) es notablemente peor que en el resto de idiomas.
- No se dispone de datos sobre sesgos demograficos, acentos o variedades dialectales del coreano.
- Aunque se declaran 0 alucinaciones en 290 clips de silencio, el riesgo de alucinacion en audio ruidoso o fuera de dominio no esta cuantificado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero la model card enfatiza que el entrenamiento evita datos no comerciales; conviene revisar `DATA_ATTRIBUTION.md` para confirmar la procedencia.
- El modelo esta pensado para `transcribe.cpp` y `hex`; no se documenta compatibilidad con otros runtimes GGUF (llama.cpp, Ollama) ni con frameworks de inferencia estandar.
- No se especifica la longitud de contexto ni el maximo de audio procesable de una sola vez.
- Los tensores `ts.*` deben permanecer en F32 para conservar la precision de las marcas de tiempo; cuantizarlos degradaria el alineamiento.
- No hay soporte declarado de tool calling, agentes ni modalidades distintas del audio.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/minpeter/koasr-nano-450m-gguf
- Modelo base (safetensors): https://huggingface.co/minpeter/koasr-nano-450m
- Version companion Pico-300M GGUF: https://huggingface.co/minpeter/koasr-pico-300m-gguf
- Coleccion KoASR Commercial-Safe Korean ASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite-6b1130d82680527dad7389bd
- Repositorio `hex`: https://github.com/anomalyco/hex
- Rama/tag v4.0: https://huggingface.co/minpeter/koasr-nano-450m-gguf/tree/v4.0
