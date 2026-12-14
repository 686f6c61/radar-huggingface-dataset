# minpeter/koasr-pico-300m-gguf

## Resumen

KoASR-Pico-300M GGUF es la distribucion cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) `minpeter/koasr-pico-300m`, desarrollado por el usuario minpeter como parte de la suite KoASR Commercial-Safe Korean ASR Suite. Se trata de un modelo encoder-decoder de 308 millones de parametros (14 capas de encoder y 4 de decoder) especializado en transcripcion de coreano con soporte de code-switching coreano-ingles, pensado para ejecutarse en CPU y dispositivos de borde mediante el runtime `transcribe.cpp` (proyecto `hex`).

El modelo resuelve el problema de la transcripcion de voz en coreano con requisitos de licencia permisiva (Apache-2.0) y sin dependencia de datasets no comerciales, algo relevante para productos de dictado por voz, subtitulado y asistentes embebidos. Frente a alternativas como Whisper o Qwen3-ASR, apuesta por un tamano muy reducido y un consumo de memoria inferior a 450 MiB en la cuantizacion Q8_0, manteniendo alineacion temporal a nivel de palabra con resolucion de 10 ms.

La version documentada es la V5.1.3, publicada con tres variantes de cuantizacion (Q8_0, Q5_K_M y BF16) y verificacion de checksums SHA-256. Incluye soporte de hotword biasing mediante vocabulario y esta etiquetada como "commercial-safe" por su procedencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (14 capas encoder / 4 capas decoder), mapeo de tensores `cohere_v2` |
| Parametros totales | 308.284.423 (308M); 308.251.127 en los artefactos GGUF verificados |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, BF16 (tensores `ts.*` de alineacion forzada fijados a F32) |
| Idiomas soportados | Coreano (ko), ingles (en), japones (ja), aleman (de), frances (fr), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (runtime `transcribe.cpp` / `hex`); safetensors en el repo base `minpeter/koasr-pico-300m` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder con 14 capas en el encoder y 4 en el decoder, con un total de 585 tensores en los artefactos GGUF. La arquitectura sigue el mapeo de tensores `cohere_v2`, lo que facilita la conversion desde los pesos PyTorch originales. Una innovacion destacable es la incorporacion de 33 tensores `ts.*` de alineacion forzada (forced alignment) con resolucion de 10 ms, que se mantienen siempre en F32 incluso en las cuantizaciones reducidas para preservar la precision de las marcas temporales a nivel de palabra.

Los datos de entrenamiento (numero de tokens, composicion exacta del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card indica que la suite es "commercial-safe" con `0% AI Hub` y `0% CC-BY-NC`, es decir, sin datos de esas procedencias, y remite a `DATA_ATTRIBUTION.md` para la trazabilidad por dataset. El modelo base es `minpeter/koasr-pico-300m`, version V5.1.3.

## Capacidades

- Reconocimiento automatico del habla en coreano, con soporte declarado de ingles, japones, aleman, frances y chino.
- Code-switching coreano-ingles (evaluado en el benchmark HiKE 1.121).
- Alineacion temporal a nivel de palabra con resolucion de 10 ms (33 tensores `ts.*` en F32).
- Hotword biasing mediante el parametro `--vocabulary` del CLI (mejora de 75,0% a 95,0% en Q8_0 y de 73,3% a 93,3% en Q5_K_M con 60 terminos).
- Modo de estilo de salida (`--style clean`) y seleccion de idioma (`-l ko`).
- Eliminacion de disfluencias y muletillas (77,06% de filler removal en Gate 6B con Q8_0).
- Resistencia a alucinaciones en silencio: 0 de 290 casos en el benchmark Silence-290 (Q8_0).
- Ejecucion en CPU, Metal y Vulkan a traves de `transcribe.cpp`.
- No se menciona soporte de tool calling, function calling ni capacidades multimodales mas alla del audio.

## Casos de uso

- Dictado por voz en coreano en aplicaciones de escritorio: el modelo, con 352,85 MiB en Q8_0 y un pico de RSS de 429,3 MiB, cabe en portatiles sin GPU dedicada y ofrece marcas temporales por palabra utiles para edicion y correccion.
- Subtitulado y transcripcion con timestamps: la alineacion forzada de 10 ms permite generar subtitulos sincronizados a nivel de palabra, adecuado para videos y reuniones.
- Asistentes de voz embebidos en dispositivos de borde: la variante Q5_K_M (263,56 MiB, pico de 341,3 MiB) encaja en moviles y hardware con menos de 350 MiB de RAM.
- Transcripcion de reuniones con mezcla de coreano e ingles: el soporte de code-switching (24,70% CER en HiKE) lo hace util en entornos laborales bilingues.
- Biasing de vocabulario tecnico: el parametro `--vocabulary` permite mejorar el reconocimiento de nombres propios, marcas o jerga especifica (hasta 95,0% en Q8_0 con 60 terminos).
- Limpieza de transcripciones: el modo `--style clean` y la eliminacion de muletillas (77,06%) reducen el trabajo de postprocesado en actas y notas.
- Procesamiento por lotes en servidores sin GPU: con RTF combinado de 0,820 en 4 hilos (Q8_0), permite transcribir en tiempo casi real en CPU.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Compuesto de 7 benchmarks | 84,16% (primer puesto en la categoria de 300M) |
| HiKE 1.121 (code-switching KO-EN) | 24,70% CER (0 CJK) |
| TeamUNIVA 16k | 6,21% KoCER (0 CJK) |
| TeamUNIVA 8k | 7,29% KoCER (0 CJK) |
| AirPods-53 KO (Q8_0) | 19,13% |
| AirPods-53 EN (Q8_0) | 12,00% |
| X1C (Q8_0) | 25,93% |
| Silence-290 (Q8_0) | 0 de 290 alucinaciones |
| Gate 6B disfluency (Q8_0) | 77,06% de eliminacion de muletillas |

Rendimiento de inferencia en CPU (4 hilos, RTF combinado): Q8_0 con 0,820 (4,45x tiempo real); Q5_K_M con 1,178 (2,47x tiempo real).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU. Memoria RAM estimada segun cuantizacion: 429,3 MiB de pico (Q8_0), 341,3 MiB de pico (Q5_K_M) y 615,90 MiB de fichero en BF16.
- GPU recomendadas: no disponibles; el runtime objetivo es CPU, con soporte declarado de Metal (Apple) y Vulkan.
- Cabe en cualquier GPU de consumo y en hardware de borde; no se especifican modelos concretos de GPU.
- Opciones de despliegue: `transcribe.cpp` / `hex` (CLI `transcribe-cli`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,820 (Q8_0) y 1,178 (Q5_K_M) en CPU de 4 hilos; no se publican datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Compuesto 7 benchmarks | Licencia | Notas |
|---|---|---|---|---|
| KoASR-Pico-300M V5.1.3 | 308M | 84,16% | Apache-2.0 | Enfocado en coreano, GGUF para CPU |
| SenseVoiceSmall | No disponible | 65,51% | No disponible | Alternativa ASR ligera |
| Kanana-2-o-1.3b* | 1,3B | 68,72% | No disponible | Modelo mayor |
| Whisper-v3-turbo | No disponible | 73,03% | No disponible | Referencia ASR multilingue |
| Qwen3-ASR-0.6B | 0,6B | 79,22% | No disponible | ASR de Qwen |
| Qwen3-ASR-1.7B | 1,7B | 81,80% | No disponible | ASR de Qwen de mayor tamano |

Los datos de la comparativa proceden de la propia model card; no se dispone de verificacion independiente ni de detalles de licencia y contexto de los modelos alternativos.

## Limitaciones y advertencias

- El modelo esta optimizado para coreano; el rendimiento en el resto de idiomas declarados (en, ja, de, fr, zh) no se detalla en la informacion disponible.
- Los benchmarks son autoinformados por el autor; no se han verificado de forma independiente.
- No se especifica la longitud de contexto ni la duracion maxima de audio procesable.
- El modelo es pequeno (308M), por lo que su precision en dominios acusticos dificiles o vocabulario muy especializado puede ser inferior a la de modelos mayores.
- Aunque la model card declara "commercial-safe" y licencia Apache-2.0, conviene revisar `DATA_ATTRIBUTION.md` para confirmar la procedencia de los datos antes de un uso comercial.
- La inferencia esta ligada al runtime `transcribe.cpp` / `hex`; no se documenta compatibilidad con otros motores.
- Riesgo de alucinacion mitigado en silencio (0/290), pero no se aportan datos sobre otros tipos de alucinacion.
- No se dispone de informacion sobre sesgos demograficos o acentuales.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/minpeter/koasr-pico-300m-gguf
- Modelo base (safetensors): https://huggingface.co/minpeter/koasr-pico-300m
- Coleccion KoASR Commercial-Safe Korean ASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite-6b1130d82680527dad7389bd
- Repositorio del runtime `hex`: https://github.com/anomalyco/hex
- Trazabilidad de datos: `DATA_ATTRIBUTION.md` en el repositorio del modelo
