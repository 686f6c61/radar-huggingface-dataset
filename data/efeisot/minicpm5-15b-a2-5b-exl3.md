# efeisot/minicpm5-15b-a2.5b-exl3

## Resumen

MiniCPM5-15B-A2.5B EXL3 es una cuantización de tipo EXL3 (ExLlamaV3, con trellis QTIP) del modelo base openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario efeisot. No se trata de un modelo nuevo, sino de una redistribución en pesos EXL3 que carga mediante la librería exllamav3 y que está pensada específicamente para GPUs AMD con ROCm (medida sobre una RX 9060 XT de 16 GB, arquitectura gfx1200), aunque también funciona en NVIDIA CUDA tras recompilar la extensión para la tarjeta correspondiente. El modelo base es un transformer con mezcla de expertos (MoE) de 15.000 millones de parámetros totales y 2.500 millones activos, con licencia Apache 2.0 y soporte de inglés, turco y chino.

El interés de esta publicación radica en que ofrece tres variantes con presupuestos de peso distintos (balanced a 4,07 bpw, mini a 3,13 bpw y nano a 2,29 bpw) que permiten ejecutar un MoE de 15B en tarjetas de consumo de 6, 8 y 12 GB respectivamente, con una pérdida de calidad medida en perplejidad y divergencia KL. La variante balanced reproduce exactamente la perplejidad del modelo en BF16, lo que la convierte en una alternativa sin pérdida práctica para equipos con 12 GB o más de VRAM.

La relevancia actual es doble: por un lado, demuestra que la cuantización EXL3 con recetas por tensor es viable en ROCm para arquitecturas MoE; por otro, documenta de forma rigurosa el comportamiento en contexto largo (verificado con needle-in-a-haystack hasta 128k tokens de forma fiable y con un techo práctico en torno a 200k), algo poco habitual en publicaciones de cuantización comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); soporte de arquitectura `minicpm5_moe` en exllamav3 |
| Parametros totales | 15.000 millones (15B) |
| Parametros activos | 2.500 millones (2,5B) |
| Longitud de contexto | Hasta 256k tokens en el modelo base; fiable hasta 128k en las tres variantes y techo práctico en torno a 200k |
| Tipos de cuantizacion | EXL3 (ExLlamaV3, trellis QTIP) en tres variantes: balanced 4,07 bpw, mini 3,13 bpw, nano 2,29 bpw; KV cache configurable (fp16, k8v8, k8v4, k4v4) |
| Idiomas soportados | Ingles, turco, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), cargados mediante exllamav3; no es GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 15B parámetros totales y 2,5B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La publicación de efeisot no entrena el modelo: aplica una cuantización EXL3 con recetas de bits por tensor (archivos `metadata/recipe-*.yaml`) y calibración documentada en `docs/QUANTIZATION.md`. La arquitectura `minicpm5_moe` se incorpora al runtime mediante la rama `exl3-minicpm5` del repositorio de exllamav3.

La innovación técnica principal es la cuantización trellis QTIP de EXL3, que permite alcanzar 2,29 bpw con una degradación controlada (perplejidad de 10,3838 frente a 9,5168 de la variante balanced, un 9% de incremento) y un KLD de 0,132 respecto a la variante balanced. La variante balanced iguala la perplejidad del BF16 a cuatro decimales en wiki2, lo que la convierte en referencia de teacher en las mediciones. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto en inglés, turco y chino.
- Razonamiento y matemáticas: la variante nano obtiene un 77,33% en GSM8K (1319 ítems, prompt crudo, greedy, sin plantilla de chat).
- Conocimiento multilingüe: TurkishMMLU del 38,89% en 9 materias con la variante nano; XCOPA-TR del 56,20% en 500 ítems.
- Generación de código: el KLD de la variante mini se concentra en prosa turca e inglesa (0,050 cada una) y es casi nulo en código (0,006), lo que indica que la cuantización preserva bien las capacidades de código.
- Procesamiento de contexto largo: recuperación fiable de agujas en contexto hasta 128k tokens en las tres variantes y hasta 192k en balanced.
- No se menciona en la información disponible soporte explícito de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Despliegue en GPU AMD de consumo: la variante balanced (7,62 GiB, 10,03 GiB de VRAM con contexto de 6144) permite ejecutar un MoE de 15B en una RX 9060 XT de 16 GB mediante ROCm, algo que un modelo denso de ese tamaño no permitiría con holgura.
- Asistencia en turco e inglés con contexto largo: con recuperación fiable a 128k tokens y un techo práctico de 200k, es adecuado para resumir documentos extensos o responder preguntas sobre corpus de varios cientos de páginas, usando `--kv-bits 8` para reducir el coste de la caché KV.
- Generación de código en pipelines locales: el KLD casi nulo en código de la variante mini y su velocidad de prefill (2994 tok/s a contexto 6144) la hacen apta para autocompletado o generación de tests en entornos de desarrollo con GPU de 8 GB.
- Servidor local compatible con OpenAI: la documentación incluye `docs/USAGE.md` con instrucciones para levantar un servidor local compatible con la API de OpenAI, con guarda de VRAM y caché KV cuantizada, útil para prototipado de aplicaciones.
- Evaluación de cuantizaciones en ROCm: la publicación incluye recetas por tensor, resultados brutos (`metadata/bench-results.json`) y un informe de ingeniería en turco (`docs/RAPOR.tr.md`), lo que la convierte en referencia para quien quiera reproducir o extender el proceso en hardware AMD.
- Razonamiento matemático en hardware limitado: la variante nano, con 4,37 GiB y 6,54 GiB de VRAM a contexto 6144, alcanza un 77,33% en GSM8K y permite ejecutar tareas de matemáticas de nivel escolar en tarjetas de 6 GB.
- Procesamiento de documentos multilingües (turco, inglés, chino): la combinación de contexto largo y soporte de tres idiomas permite clasificación, extracción y resumen de documentación técnica en esos idiomas, prefiriendo la variante mini para cargas con mucho turco (KLD 0,050 frente a 0,19 de nano).

## Benchmarks y rendimiento

Resultados de velocidad, VRAM y calidad medidos por el autor sobre una RX 9060 XT 16 GB (gfx1200), contexto 6144, decodificación greedy de un solo flujo:

| Variante | bpw | Tamano | PPL (wiki2, 16x2048) | KLD vs balanced | Decode tok/s | Prefill 2048 tok/s | VRAM @ ctx 6144 |
|---|---:|---:|---:|---:|---:|---:|---:|
| balanced | 4,07 | 7,62 GiB | 9,5168 (= BF16) | 0 (referencia) | 113,1 | 2914 | 10,03 GiB |
| mini | 3,13 | 5,79 GiB | 9,7751 | 0,039 | 125,7 | 2994 | 8,42 GiB |
| nano | 2,29 | 4,37 GiB | 10,3838 | 0,132 | 141,8 | 1480 | 6,54 GiB |

Resultados de tareas con la variante nano (prompt crudo, greedy, sin plantilla de chat):

| Benchmark | Resultado | Ítems |
|---|---:|---:|
| GSM8K | 77,33% | 1319 |
| TurkishMMLU | 38,89% | 9 materias |
| XCOPA-TR | 56,20% | 500 |

Needle-in-a-haystack (7 códigos únicos, coincidencia exacta, tokens verificados con el tokenizador):

| Tokens | nano | mini | balanced | Prefill tok/s (balanced) |
|---:|---|---|---|---:|
| 8k | 7/7 | 7/7 | 7/7 | 2698 |
| 32k | 7/7 | 7/7 | 7/7 | 1957 |
| 64k | 7/7 | 7/7 | 7/7 | 1387 |
| 128k | 7/7 | 7/7 | 7/7 | 888 |
| 192k | - | - | 7/7 | 650 |
| 256k | - | 4/7 | 4/7 | 515 |

No se han publicado resultados de benchmarks del modelo base frente a modelos similares en la información disponible; los datos anteriores corresponden solo a las variantes cuantizadas.

## Requisitos de hardware

- VRAM estimada: nano 6,54 GiB, mini 8,42 GiB y balanced 10,03 GiB con contexto de 6144 y caché KV en fp16. A 128k tokens: nano 6,7 GiB, mini 8,1 GiB y balanced 9,7 GiB con caché k8v8.
- GPU probada: AMD RX 9060 XT 16 GB (gfx1200) con ROCm. El autor indica que también funciona en NVIDIA CUDA tras recompilar la extensión para esa tarjeta.
- Cabe en GPU de consumo: sí. El autor recomienda nano para tarjetas de 6 GB, mini para 8 GB y balanced para 12 GB o más.
- Opciones de despliegue: exllamav3 (rama `exl3-minicpm5`), con servidor local compatible con OpenAI documentado en `docs/USAGE.md`. No es compatible con llama.cpp, Ollama ni TGI, ya que el formato es EXL3 y no GGUF.
- Latencia y throughput: decodificación de 113,1 tok/s (balanced), 125,7 tok/s (mini) y 141,8 tok/s (nano) a contexto 6144. Prefill de 2914, 2994 y 1480 tok/s respectivamente. En contexto largo, el prefill de balanced cae de 2698 tok/s a 8k hasta 515 tok/s a 256k; el prefill de 131k tokens tarda 148 s en mini y balanced. La variante nano es notablemente más lenta en prefill largo (908 tok/s a 8k frente a 2702 de mini) por el coste de sus kernels de bits bajos.
- Caché KV: a 128k, balanced ocupa 11,35 GiB en fp16, 9,71 GiB en k8v8, 9,27 GiB en k8v4 y 8,84 GiB en k4v4, todos con recuperación 7/7, por lo que el autor recomienda usar `--kv-bits 8`.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---:|---:|---|---|---|
| MiniCPM5-15B-A2.5B EXL3 (balanced) | 15B | 2,5B | 128k fiable | Apache 2.0 | EXL3 safetensors | Cuantización comunitaria; PPL idéntica a BF16 |
| MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | 256k (modelo base) | Apache 2.0 | safetensors BF16 | Referencia sin cuantizar; requiere más VRAM |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 15B | 2,5B | Según runtime | Apache 2.0 | GGUF, etc. | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks del modelo base frente a alternativas de la misma categoría en la información proporcionada, por lo que la comparación de rendimiento con modelos similares queda como no disponible.

## Limitaciones y advertencias

- El modelo base solo soporta inglés, turco y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Riesgo de alucinación en contexto muy largo: a 256k tokens, mini y balanced recuperan solo 4 de 7 códigos y empiezan a repetirlos; en una prueba se generó un código fabricado de 6 caracteres. El techo práctico es de unos 200k tokens.
- La variante nano degrada especialmente el turco (KLD 0,19 frente a 0,050 de mini); para cargas con mucho turco se recomienda mini.
- La decodificación de nano es la más rápida, pero su prefill largo es 2-3 veces más lento que el de mini por el coste de los kernels de bits bajos.
- La instalación requiere compilar la extensión de exllamav3 desde la rama `exl3-minicpm5` con el `PYTORCH_ROCM_ARCH` adecuado a la GPU; no es un despliegue plug-and-play.
- No es compatible con llama.cpp, Ollama ni TGI al no ser GGUF; el ecosistema de despliegue queda limitado a exllamav3.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el comportamiento del modelo en producción; los resultados de tareas solo están medidos para nano, y mini y balanced siguen en medición.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- No se han publicado datos sobre sesgos del modelo base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/efeisot/minicpm5-15b-a2.5b-exl3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio de exllamav3 con soporte MiniCPM5: https://github.com/Efeisot/exllamav3 (rama `exl3-minicpm5`)
- Documentación de uso y planificación de VRAM: `docs/USAGE.md` dentro del repositorio
- Documentación del proceso de cuantización: `docs/QUANTIZATION.md` dentro del repositorio
- Informe de ingeniería en turco: `docs/RAPOR.tr.md` dentro del repositorio
- Resultados brutos de benchmarks: `metadata/bench-results.json` dentro del repositorio
