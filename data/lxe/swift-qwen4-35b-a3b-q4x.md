# lxe/Swift-Qwen4-35B-A3B-q4x

## Resumen

Swift-Qwen4-35B-A3B-q4x es un checkpoint pre-cuantizado del modelo Swift-Qwen4-35B-A3B, un ajuste fino de Qwen4-35B-A3B, empaquetado en formato EXL3 Trellis de 5,20 bits por peso (bpw) para su uso con el motor de inferencia q4x. Lo publica el usuario lxe y esta pensado especificamente para equipos de escritorio con doble RTX 3090, con un limite de consumo de 230 W por tarjeta.

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35.000 millones de parametros totales con 3.000 millones activos por token, y una ventana de contexto que en la configuracion de referencia alcanza los 524.288 tokens (512K) con KV cache en INT8. El ajuste fino Swift modifica unicamente las 130 matrices densas de atencion; los 256 expertos enrutados son 100% identicos bit a bit al modelo base, lo que permite tambien ejecutarlo como un overlay en caliente de 1,36 GB sobre el checkpoint base.

La relevancia practica del checkpoint esta en la eficiencia de razonamiento: segun el autor, con `reasoning_effort` bajo reduce entre un 10% y un 34% los tokens de razonamiento, y con `reasoning_effort` alto recorta un 30% los tokens y un 38% el tiempo de pared manteniendo la calidad de la correccion. Ademas incorpora decodificacion especulativa MTP con una tasa de aceptacion del 98,11% (5,24 tokens por paso) y alcanza 449,3 tok/s en decodificacion 4K con MTP sobre doble RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion densa, torre de vision y decodificador especulativo MTP |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 524.288 tokens (512K) con KV cache INT8 en la configuracion de referencia |
| Tipos de cuantizacion | EXL3 Trellis a 5,20 bpw; drafter MTP en INT4 con q8d; KV cache INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | q4x (EXL3 Trellis), JSON auxiliares (rank de expertos, vocabulario del drafter) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados mas componentes densos, de los cuales solo una fraccion se activa por token (3B activos de 35B totales). El ajuste fino Swift, realizado por ukisai, modifica exclusivamente las 130 matrices densas de atencion, dejando los 256 expertos enrutados bit a bit identicos al modelo original. Esta decision de diseno permite dos modos de despliegue: el checkpoint completo independiente que nos ocupa, o un overlay de 1,36 GB intercambiable en caliente sin recarga.

La cuantizacion la realiza lxe con su receta v2 de Hessiano regularizado (alpha=256, sigma=0,5), calibrada sobre las activaciones de los expertos del propio modelo Swift. El checkpoint incluye un ranking por capa de expertos calientes y frios (`swift-expert-rank.json`) para repartir la carga entre dos GPU, y un mapeo de vocabulario de borrador de 40.960 tokens (`draft_vocab_ids.json`) para la decodificacion especulativa MTP. El drafter MTP de 1207 pasos, la tabla N-gram PLE y la torre de vision son identicos a los del modelo base y se descargan del repositorio lxe/Qwen4-35B-A3B-q4x. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el ajuste fino.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (niveles bajo y alto documentados).
- Generacion y edicion de codigo, con enfasis declarado en Rust y CUDA segun las etiquetas del modelo.
- Razonamiento multi-paso orientado a tareas de depuracion y agentes de codificacion en vivo.
- Vision por computador mediante torre de vision compatible con el modelo base.
- Decodificacion especulativa MTP con drafter dedicado y tasa de aceptacion del 98,11%.
- Soporte de endpoints compatibles con OpenAI y Anthropic a traves del servidor q4x.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Agente de codificacion en vivo: el modelo mantiene entre 384 y 452 tok/s sostenidos y picos de 982 tok/s con edicion en rafaga, lo que permite iterar sobre un repositorio en tiempo real con el editor conectado al endpoint local.
- Depuracion asistida con razonamiento controlado: usando `reasoning_effort: low` se reducen entre un 10% y un 34% los tokens de razonamiento, lo que abarata el coste por correccion en bucles de CI que ejecutan el modelo muchas veces al dia.
- Analisis de errores complejos con `reasoning_effort: high`: el recorte del 30% en tokens y del 38% en tiempo de pared con la misma calidad de correccion lo hace adecuado para diagnosticos largos donde el presupuesto de latencia importa.
- Asistencia sobre documentos extensos: con 512K tokens de contexto y KV cache INT8 cabe analizar bases de codigo completas o expedientes largos en una sola pasada sin trocear.
- Despliegue local en estacion de trabajo con doble RTX 3090: el reparto de expertos por ranking (`--gpu0-expert-frac 0.42`) y el consumo medido de 20,1 y 13,3 GiB de VRAM permiten servir el modelo en hardware de gama alta de consumo.
- Sustitucion en caliente del ajuste fino: si ya se dispone del checkpoint base, el overlay de 1,36 GB permite alternar entre el modelo base y Swift sin recargar pesos, util para comparar respuestas en produccion.
- Servicio compatible con OpenAI y Anthropic: el servidor q4x expone ambos formatos de API en el puerto 8090, lo que facilita integrarlo como backend local de herramientas que ya hablan esos protocolos.

## Benchmarks y rendimiento

Datos medidos por el autor sobre doble RTX 3090 con limite de 230 W, usando `swift-qwen4-best-v2.q4x` mas el drafter MTP base (`--kv-mode int8 --ctx 524288`):

| Carga de trabajo | Resultado | Comparacion con el base `qwen4-best-v2.q4x` |
|---|---|---|
| Aceptacion del borrador MTP | 98,11% (5,24 tok/paso) | El drafter MTP 1207 base se transfiere sin cambios a Swift |
| Decodificacion 4K + MTP | 449,3 tok/s | Throughput identico en el mismo hardware |
| Agente de codificacion en vivo (sostenido) | 384 - 452 tok/s | Pico de 982 tok/s con edicion en rafaga; acierto al primer intento en codificacion multi-turno |
| Depuracion (`reasoning_effort: low`) | -10% a -34% tokens | Menos tokens de razonamiento desperdiciados, sin bucles de pensamiento |
| Depuracion (`reasoning_effort: high`) | -30% tokens / -38% tiempo de pared | Trazas de razonamiento concisas con calidad de correccion identica |
| Huella de VRAM (KV INT8 a 512K) | 20,1 / 13,3 GiB | Incluye torre de vision, MTP y overlays de escritura y estilo |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 20,1 GiB en la GPU 0 y 13,3 GiB en la GPU 1 en la configuracion de referencia con KV cache INT8 a 512K, incluyendo torre de vision, MTP y overlays.
- GPU recomendadas: doble RTX 3090 (configuracion objetivo del autor, con limite de 230 W por tarjeta). No se documentan otras configuraciones.
- No cabe en una unica GPU de consumo: el checkpoint pesa 24,51 GB y el reparto entre dos GPU es parte del diseno.
- Memoria del sistema: se recomienda 128 GB o mas de RAM si se quiere apuntar `--ple` al directorio BF16 original de Qwen4-35B-A3B en lugar de la tabla PLE cuantizada.
- Despliegue: motor q4x (binario Rust, `./target/release/q4x serve`), que expone endpoints compatibles con OpenAI y Anthropic y una interfaz web en el puerto 8090. No se mencionan vLLM, llama.cpp ni Ollama para este formato.
- Throughput: 449,3 tok/s en decodificacion 4K con MTP; 384-452 tok/s sostenidos en agente de codificacion; pico de 982 tok/s con edicion en rafaga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-q4x (este) | 35B totales / 3B activos | 512K | Apache 2.0 | q4x (EXL3 Trellis) | Ajuste fino con razonamiento mas eficiente; requiere motor q4x |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | safetensors (BF16) | Modelo base sin ajuste; sin las optimizaciones de razonamiento de Swift |
| lxe/Qwen4-35B-A3B-q4x | 35B totales / 3B activos | 512K | Apache 2.0 | q4x (EXL3 Trellis) | Mismo empaquetado sobre el base; Swift se puede aplicar como overlay de 1,36 GB |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Ajuste fino original en precision completa antes de la cuantizacion |

## Limitaciones y advertencias

- El modelo depende del motor q4x y del formato propietario EXL3 Trellis; no es directamente cargable en vLLM, llama.cpp, Ollama ni TGI.
- La configuracion de referencia asume doble GPU; en una sola GPU no cabe con el contexto completo segun los datos de VRAM publicados.
- El ajuste fino solo modifica las matrices densas de atencion; las mejoras de razonamiento observadas son mediciones del autor sobre cargas de depuracion concretas, no resultados de benchmarks estandarizados.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del ajuste fino Swift.
- No se detallan los idiomas soportados; el modelo base Qwen suele ser multilingue, pero no se confirma en esta ficha.
- El soporte de tool calling y function calling no se documenta explicitamente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del ajuste fino ukisai, cuya licencia no figura en la informacion disponible.
- El repositorio registra 0 descargas y 0 me gusta en el momento de la consulta, por lo que no hay validacion independiente de los resultados declarados.
- La fecha de creacion (diciembre de 2026) y la referencia a un modelo Qwen4 no verificable de forma independiente obligan a tratar las cifras como declaraciones del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lxe/Swift-Qwen4-35B-A3B-q4x
- Modelo base del ajuste fino: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint q4x del modelo base: https://huggingface.co/lxe/Qwen4-35B-A3B-q4x
- Overlay en caliente de Swift: https://huggingface.co/lxe/Swift-Qwen4-35B-A3B-q4x-overlay
- Motor de inferencia q4x: https://github.com/lxe/q4x
