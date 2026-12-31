# brishen/iron-vigor-mini-npu2

## Resumen

VIGOR-mini es un modelo multimodal denso de 4.000 millones de parametros construido sobre Qwen3.5-4B, orientado a seguridad de contenido visual y chat multimodal, desarrollado originalmente por prithivMLmods. La ficha que nos ocupa, `brishen/iron-vigor-mini-npu2`, es un export del proyecto IRON (AMD) compilado especificamente para las NPU2 de AMD Ryzen AI (Strix Point, Strix Halo, Krackan), con los kernels XDNA (`.xclbin` + flujos de instrucciones) y los pesos empaquetados que reproduce el runtime en Rust `taconite-qwen35`.

Lo relevante de este export es que ejecuta el modelo completo sobre la NPU del SoC: la torre de vision (24 bloques) en `w8` y el modelo de texto en `bfp4s16` (4,5 bits por peso), con el host encargandose de tokenizador, embeddings, normas, la recurrencia de Gated DeltaNet, M-RoPE y la atencion GQA. En un Ryzen AI 9 HX 370 alcanza unos 14-15,4 tokens/s en decodificacion y ~0,47 s por imagen de 1 megapixel, lo que convierte a esta variante en una opcion practica para guardrails de contenido multimodal y chat visual en local sobre hardware AMD sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 32 capas (24 Gated DeltaNet + 8 atencion softmax con GQA) y torre de vision de 24 bloques; dimension del modelo D = 2560 |
| Parametros totales | ~4B (modelo base denso Qwen3.5-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta `--max-ctx` (por defecto 8192); prompt maximo de 2048 tokens (imagen incluida) |
| Tipos de cuantizacion | Texto en `bfp4s16` (~4,5 bits por peso, con variante previa `bfp6s16` a 6,5 bits); vision en int8 por canal de salida en bloques bfp16; activaciones en bfp16 hi + lo (~16 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete IRON para NPU2 (`.xclbin` + flujos de instrucciones); requiere runtime `taconite-qwen35` >= 0.1.6 en Rust |
| Tamano del repo | 11,5 GB |
| Base model | prithivMLmods/VIGOR-mini (finetune) |
| Hardware objetivo | NPU2 / AIE2P (AMD Ryzen AI Strix Point, Strix Halo, Krackan); incompatible con NPU1 (Phoenix, Hawk Point) |

## Arquitectura y entrenamiento

VIGOR-mini parte de Qwen3.5-4B, un modelo denso de 32 capas con D = 2560 donde 24 capas usan Gated DeltaNet y 8 usan atencion softmax con query grouping (GQA). Sobre ese tronco se anade una torre de vision de 24 bloques para entrada imagen-texto, lo que lo convierte en un modelo `image-text-to-text`. El export IRON no modifica la arquitectura: reempaqueta los pesos para su ejecucion en la NPU y compila los kernels subyacentes.

En el runtime, las proyecciones matriciales corren en la NPU como `flm.GEMM` (prefill, sobre fragmentos de 256 filas), `GEMVbfp16` (decodificacion, dos nucleos por columna) y GEMM para la torre de vision, usando tres de los 16 contextos hardware de la NPU. El host se encarga del tokenizador, embedding, normalizaciones, la convolucion causal y recurrencia de Gated DeltaNet, M-RoPE parcial, atencion GQA y muestreo greedy. Los pesos de texto se almacenan una sola vez y se comparten entre prefill y decode; el embedding de entrada se decodifica del LM head atado. El checkpoint original dispone de una cabeza de prediccion multi-token que este export no utiliza. No se dispone de informacion sobre el dataset de entrenamiento, su tamano o la fase de alignment (RLHF/DPO) empleada para producir el modelo base.

## Capacidades

- Chat multimodal: acepta una o varias imagenes (`--image` repetible) junto con texto y mantiene conversaciones multi-turno con cache de estado de prefijo y de vision.
- Guardrail de contenido: el modelo base esta especializado en clasificar y analizar imagenes con salidas estructuradas (por ejemplo, JSON) para politica de seguridad de contenido.
- Razonamiento opcional: modo `--thinking` que razona en etiquetas think antes de responder, con tope de tokens configurable (`--max-new`).
- Generacion de texto y comprension visual: descripcion, analisis y clasificacion de imagenes.
- Cache de prefijo y de imagen: en prompts de seguimiento sobre la misma imagen, tanto el prefijo como los tokens visuales se reutilizan.
- Inferencia determinista con muestreo greedy.
- Compatibilidad de tokenizador y plantilla de chat con Hugging Face (mismos IDs de tokens) y preprocesado de imagen identico bit a bit a la referencia de torchvision.
- Capacidad de ejecucion en biblioteca dentro de un programa Rust (`Qwen35::load`, `chat` con callback de streaming).

## Casos de uso

- Moderacion de contenido visual en produccion: clasificar imagenes de usuario con salida JSON (politicas de seguridad, categorias de riesgo) ejecutando en la NPU local sin enviar imagenes a la nube, gracias al modelo base VIGOR orientado a guardrail.
- Aplicaciones de escritorio con privacidad reforzada: un editor, visor de imagenes o cliente de correo que analiza capturas y adjuntos en el propio portatil AMD Ryzen AI, con el estado de la imagen cacheado entre preguntas.
- Asistente de escritorio multimodal en Linux: chat con imagenes sobre hardware portatil sin GPU, con 8192 tokens de contexto y ~15 tokens/s percibidos como interactivos.
- Auditoria de contenido en pipelines offline: procesar lotes de imagenes en un servidor con Ryzen AI (Strix Halo) que absorba ~0,47 s/imagen de 1 megapixel y emita clasificaciones por lotes.
- Copiloto de accesibilidad: describir imagenes para usuarios con discapacidad visual en un dispositivo de bajo coste, con prompts cortos y modo thinking opcional para descripciones razonadas.
- Demostracion/investigacion de despliegue en NPU: validacion de la pila IRON + `taconite-qwen35` con `qwen35 check` para verificar reproduccion de logits frente a transformers float32 antes de integrar en produccion.
- Generacion aumentada por imagen en documentacion: extraer informacion de diagramas y capturas (por ejemplo, en soporte tecnico) con salida estructurada o conversacional multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor reporta evaluaciones de fidelidad numerica del export frente a transformers float32 en ROCm iGPU, con teacher-forcing del siguiente token:

| Prompt | Tokens de prompt | Pasos | Top-1 coincidente | Discrepancias | Max \|dlogit\| (top 16) |
|---|---|---|---|---|---|
| "Explain in three sentences why the sky is blue." | 34 | 90 | 85/90 | 5 (todas con margen <= 0,45 en la referencia) | 3,58 |
| Foto de cocina + "Analyze and classify this image." (guardrail JSON) | 763 | 132 | 125/132 | 7 (6 <= 0,45; 1 a 0,67) | 3,27 |

Ninguna discrepancia se da cuando la separacion entre top-1 y top-2 en float32 es de 1,0 o superior; la salida de la torre de vision tiene coseno 0,9986 frente a float32.

## Requisitos de hardware

- NPU2 de AMD Ryzen AI (Strix Point, Strix Halo, Krackan) en Linux con driver `amdxdna` y firmware (`/dev/accel/accel0`); no funciona en NPU1 (Phoenix, Hawk Point).
- Límite de memoria bloqueada sin tope (`ulimit -l unlimited`); los pesos residen en ~2,9 GB de buffers visibles por la NPU.
- XRT obligatorio salvo que el runtime se compile con `--features direct` (acceso directo a los ioctls del driver).
- Uso de 3 de los 16 slots de contexto hardware de la NPU; si otros procesos retienen el resto, el runtime conmuta contextos (visible con `--timing`).
- No requiere GPU dedicada; esta disenado para el silicio NPU del SoC. No se dispone de estimaciones para GPU de NVIDIA/AMD.
- Tamanos reportados: ~3,9 GB de bundle, ~2,36 GB de pesos `bfp4s16` leidos por cada token generado (cuello de botella en decodificacion).
- Rendimiento en Ryzen AI 9 HX 370: preparacion ~1,2 s; prefill 0,45 s (34 tokens) y 1,90 s (763 tokens); ~0,37 s en prompts de seguimiento con misma imagen en cache; 65-73 ms por token generado (~14-15,4 tokens/s); vision ~0,47 s por imagen de ~1M pixeles (1040 patches).
- Despliegue: runtime Rust `taconite-qwen35` (crate en crates.io), descarga via `hf download` o `scripts/hf_models.py` del repositorio IRON. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- Requiere `taconite-qwen35` >= 0.1.6 (pesos `bfp4s16`, GEMVs de decode con K-acumulacion y tails runtime, SwiGLU sin padding, AVX-512F Zen 5 y cache de estado de vision/prefijo). La version previa 0.1.4 usaba `bfp6s16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| brishen/iron-vigor-mini-npu2 | ~4B densos | 8192 (prompt 2048) | imagen-texto | Apache-2.0 | NPU2 AMD Ryzen AI (runtime Rust `taconite-qwen35`) |
| prithivMLmods/VIGOR-mini | ~4B densos | No disponible | imagen-texto | Apache-2.0 | Hugging Face transformers / GPU convencional |
| Qwen/Qwen3.5-4B | ~4B densos | No disponible | texto | No disponible | Multiples runtimes |
| Alternativas de guardrail multimodal de ~4B | No disponible | No disponible | imagen-texto | No disponible | No disponible |

No se dispone de datos de referencia para otros guardrails visuales de tamano comparable ni de sus benchmarks, por lo que no se realizan comparaciones de rendimiento.

## Limitaciones y advertencias

- Muestreo greedy exclusivamente; no hay decodificacion especulativa ni muestreo estocastico en este export.
- Prompt maximo de 2048 tokens incluyendo tokens de imagen; el contexto total es hasta `--max-ctx` (8192 por defecto).
- Imagenes limitadas a ~1M pixeles (4096 patches, 1024 tokens de imagen); sin soporte de video.
- La cabeza de prediccion multi-token del checkpoint original no se usa.
- Portabilidad limitada: solo NPU2 (Strix Point, Strix Halo, Krackan); no carga en NPU1 ni, presumiblemente, en GPU sin reempaquetado.
- Restricciones operativas del entorno: driver `amdxdna` y firmware, `ulimit -l unlimited` y, por defecto, XRT; 3 slots de contexto NPU ocupados pueden competir con otros procesos.
- Dependencia de una version concreta del runtime (`taconite-qwen35` >= 0.1.6); bundles antiguos con `bfp6s16` no son intercambiables.
- Alucinaciones: como todo modelo generativo, puede producir contenido incorrecto; en tareas de moderacion conviene validar la salida estructurada y no confiar en la etiqueta sin control posterior.
- Licencia Apache-2.0 permite uso comercial con atribucion; se recomienda revisar la licencia del modelo base (`prithivMLmods/VIGOR-mini`, Apache-2.0) y de Qwen3.5-4B para el uso en produccion.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue concreto fuera del ingles.
- La ficha no documenta sesgos especificos ni evaluaciones de seguridad del finetune.

## Enlaces

- Hugging Face: https://huggingface.co/brishen/iron-vigor-mini-npu2
- Modelo base: https://huggingface.co/prithivMLmods/VIGOR-mini
- Proyecto IRON (AMD): https://github.com/amd/IRON
- Runtime `taconite-qwen35` (crates.io): https://crates.io/crates/taconite-qwen35
- Documentacion del runtime: https://docs.rs/taconite-qwen35
- Modelo tronco: https://huggingface.co/Qwen/Qwen3.5-4B
