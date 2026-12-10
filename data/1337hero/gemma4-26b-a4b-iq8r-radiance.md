# 1337Hero/gemma4-26b-a4b-iq8r-radiance

## Resumen

Gemma 4 26B-A4B IQ8R + DFlash es un contenedor de inferencia cuantizado del modelo multimodal google/gemma-4-26B-A4B-it, empaquetado en formato `.rad` para el motor radiance sobre GPUs AMD RDNA4 con ROCm. Lo publica el usuario 1337Hero y combina el trunk del modelo base con el drafter de difusión por bloques z-lab/gemma-4-26B-A4B-it-DFlash en un unico fichero de 33,78 GiB, con decodificacion especulativa integrada.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26B parametros totales y 4B activos por token, ventana de contexto de 262.144 tokens y capacidades de texto, vision, tool calling y modo thinking. La contribucion de este contenedor es la cuantizacion int8 rotada (IQ8R con transformada Hadamard fwht128) calibrada con Hessianos GPTQ, que reduce el peso a la mitad aproximadamente manteniendo una divergencia KL muy baja frente a BF16.

Es relevante porque demuestra un flujo de despliegue completo para hardware AMD de consumo y profesional (RDNA4, R9700 de 32 GiB) con contexto largo (mas de 1,2M tokens de cache KV en 2 tarjetas), decodificacion especulativa y verificacion cuantitativa de la perdida de calidad. No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue optimizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), trunk de 30 capas, torre de vision de 27 capas |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ8R int8 rotado (fwht128) en atencion y MLP denso; int8 rotado en `gate_up` de expertos enrutados; bf16 en `down` de expertos, router, normas, embeddings y torre de vision; drafter int8 (grupo 128, escala f16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor propietario del motor radiance); pesos base originales en safetensors en el modelo google |
| Tamano del fichero | 33,78 GiB (36.268.294.144 bytes) |
| Tensor parallelism | `tp: 1` (una GPU de 48 GiB+) o `tp: 2` (2 GPU de 24–32 GiB) |
| Motor requerido | radiance 2.8.0 o superior |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer MoE con 26B parametros totales y 4B activos, con una torre de vision de 27 capas que habilita entrada image-text-to-text. Este contenedor no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre el checkpoint BF16. El trunk (atencion `qkv`/`q`/`k`/`output` y MLP denso `gate_up`/`down`) se cuantiza a int8 rotado con GPTQ calibrado contra Hessianos BF16 de 339.678 tokens repartidos en 862 documentos (chat multi-turno de no_robots, codigo de CodeFeedback, matematicas con thinking de GSM8K, function calling de Glaive y prosa tecnica de FineWeb-Edu). Los expertos enrutados usan int8 rotado con RTN y busqueda de escala en `gate_up`, mientras que `down` se mantiene en bf16 por su dimension K=704.

La innovacion tecnica principal es la rotacion Hadamard fwht128 (bloques de 128 columnas con escala bf16 por bloque), que reduce el error de cuantizacion en pesos con valores atipicos. El MLP denso se rellena con ceros de 2112 a 2304 para que tanto `tp: 1` como `tp: 2` mantengan alineacion de 128 columnas. Se incorpora ademas el drafter DFlash de 15 tokens por bloque de difusion como cabeza de decodificacion especulativa, lo que acelera la generacion sin cambiar la distribucion objetivo (hasta 435 de 790 tokens de borrador aceptados en la prueba de decodificacion de codigo).

## Capacidades

- Generacion de texto y razonamiento en modo thinking y no-thinking, verificado sobre `/v1/chat/completions`.
- Comprension de imagenes (image-text-to-text) mediante la torre de vision conservada en bf16.
- Tool calling estructurado compatible con la API de OpenAI, verificado en pruebas en vivo.
- Razonamiento multi-paso y agentes: el modo thinking y el contexto de 262K permiten cadenas largas de pasos.
- Generacion de codigo y matematicas (evaluado en el corpus de calibracion con GSM8K y CodeFeedback).
- Decodificacion especulativa integrada con DFlash (ventana adaptativa, 15 tokens de borrador).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Cache KV en int8 o bf16, configurable, para maximizar sesiones concurrentes.

## Casos de uso

- Asistente de codigo en produccion: con tool calling estructurado y modo thinking, el modelo puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores; la decodificacion especulativa da 457 tok/s en un solo flujo, adecuado para autocompletado interactivo.
- Analisis de documentos tecnicos largos: la ventana de 262K tokens permite procesar manuales, RFCs o expedientes completos en una sola pasada; con `tp: 2` y KV int8 caben 4,6 sesiones completas de 262K en 2×32 GiB.
- Atencion al cliente multimodal: el modelo acepta imagenes (capturas, fotos de producto) y texto, con conversaciones multi-turno largas y contexto de 262K para historial completo.
- Agentes autonomos con function calling: el soporte verificado de tool calling y el modo thinking permiten bucles de planificacion-accion sobre APIs externas, con contexto suficiente para trazas largas.
- Extraccion de datos de documentos escaneados: la torre de vision en bf16 mas el razonamiento del trunk permiten transcribir y estructurar informacion de facturas, formularios o capturas.
- Despliegue en hardware AMD de consumo: con `tp: 2` en 2×24–32 GiB (por ejemplo R9700) se sirve el modelo completo con ROCm y Docker, sin depender de CUDA.
- Prototipado de investigacion en cuantizacion: el contenedor incluye la receta y el flujo de calibracion, util para reproducir el estudio de divergencia KL frente a BF16.

## Benchmarks y rendimiento

Divergencia KL frente a BF16 sobre 90 documentos retenidos (25.237 tokens de respuesta, vocabulario completo de 262.144, sin solapamiento con el corpus de calibracion):

| Cache KV | KL media | KL mediana | KL p99 | Acuerdo top-1 | PPL vs BF16 (8,7579) |
|---|---|---|---|---|---|
| bf16 | 0,004704 | 0,000154 | 0,05885 | 98,23% | 8,7751 (×1,0020) |
| i8 | 0,007509 | 0,000274 | 0,09708 | 97,87% | 8,7682 (×1,0012) |

Desglose por dominio con KV bf16:

| Dominio | Tokens evaluados | KL media | KL mediana | KL p99 | Acuerdo top-1 |
|---|---|---|---|---|---|
| code (CodeFeedback) | 7.604 | 0,00120 | 0,000000 | 0,0195 | 99,40% |
| chat (no_robots) | 3.909 | 0,00494 | 0,000703 | 0,0796 | 97,70% |
| math_think (GSM8K, thinking) | 3.238 | 0,00523 | 0,000026 | 0,0749 | 98,55% |
| long_prose (FineWeb-Edu) | 9.864 | 0,00534 | 0,000893 | 0,0665 | 97,45% |
| tools (Glaive) | 622 | 0,03313 | 0,000000 | 0,2067 | 98,23% |

Rendimiento medido en 2× AMD Radeon AI PRO R9700 (gfx1201, 32 GiB, `tp: 2`), radiance 2.8.0:

| Metrica | Valor |
|---|---|
| Decodificacion monoflujo (512 tok, KV i8, DFlash) | 457,4 tok/s (435/790 tokens de borrador aceptados) |
| Decodificacion 4 flujos (1.024 tok) | 517,1 tok/s agregados (132,6–162,4 tok/s por flujo) |
| Prefill (2.226 tok) | 8.259 tok/s (TTFT 271,4 ms) |
| Autodiagnostico | 4/4 checks superados |

## Requisitos de hardware

- VRAM: 33,78 GiB de pesos; en `tp: 2` sobre 2×32 GiB se reparten 17,66 GiB por tarjeta de pesos y 12,18 GiB por tarjeta de cache KV (int8), lo que da 1,21M tokens de KV o 4,6 sesiones completas de 262K.
- Una sola GPU de 48 GiB o mas soporta `tp: 1`; dos GPU de 24–32 GiB soportan `tp: 2`.
- GPU verificadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4, 32 GiB). Compatibilidad con otras tarjetas RDNA4 no documentada.
- No hay soporte indicado para CUDA ni para GPUs de consumo de 24 GiB sin verificar; el motor radiance es especifico de ROCm/RDNA4.
- Despliegue mediante Docker (`stilldeadcode/radiance:2.8.0`) con acceso a `/dev/kfd` y `/dev/dri`, o binario radiance 2.8.0.
- Opciones de servidor: `max-model-len: 262144`, `max-num-seqs: 8`, `kv-cache-dtype: i8`, `num-speculative-tokens: 15`, `draft-window: adaptive`, `max-num-batched-tokens: 2048`.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI; el formato `.rad` es exclusivo de radiance.
- Throughput y latencia: ver tabla de benchmarks (457 tok/s monoflujo, 517 tok/s en 4 flujos, TTFT 271 ms con prefill de 2.226 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B IQ8R + DFlash (este) | 26B totales, 4B activos | 262.144 | `.rad`, radiance (ROCm/RDNA4) | Apache 2.0 | Contenedor cuantizado, 0 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales, 4B activos | 262.144 | safetensors, bf16 | Apache 2.0 | Modelo oficial en Hugging Face |
| z-lab/gemma-4-26B-A4B-it-DFlash (drafter) | no disponible | no disponible | safetensors | no disponible | Modelo oficial en Hugging Face |

La comparativa con otros modelos de la misma categoria (por ejemplo otros MoE de 20–30B con vision) no esta disponible en la informacion proporcionada. Frente al modelo base, este contenedor reduce el peso a int8 (33,78 GiB) y anade decodificacion especulativa, a costa de requerir el motor radiance y hardware AMD RDNA4.

## Limitaciones y advertencias

- El contenedor solo funciona con el motor radiance 2.8.0 o superior y hardware AMD RDNA4 con ROCm; no es portable a vLLM, llama.cpp, Ollama ni CUDA.
- La cuantizacion int8 introduce divergencia frente a BF16: KL media de 0,0047 (KV bf16) y 0,0075 (KV i8), con picos p99 de 0,059 y 0,097. El dominio de tool calling es el mas afectado (KL media 0,033, p99 0,207).
- El modo thinking puede aumentar la latencia y el consumo de tokens; conviene desactivarlo en tareas de baja complejidad.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo ni de robustez en esta ficha.
- Idiomas soportados no documentados en la informacion proporcionada; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base google/gemma-4-26B-A4B-it y del drafter z-lab antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-10); no hay validacion de la comunidad ni historial de mantenimiento.
- El relleno con ceros del MLP denso (2112 a 2304) es una modificacion estructural: no usar estos pesos fuera del contenedor `.rad` ni con el modelo base original.
- La decodificacion especulativa depende de la tasa de aceptacion del drafter; en dominios distintos al codigo puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1337Hero/gemma4-26b-a4b-iq8r-radiance
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker: `stilldeadcode/radiance:2.8.0` (no se proporciona URL directa)
