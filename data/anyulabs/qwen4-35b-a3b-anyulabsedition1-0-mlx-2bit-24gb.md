# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB es una cuantizacion de 2 bits del modelo Qwen4-35B-A3B en su variante post-entrenada por AnyuLabs, empaquetada especificamente para sistemas Apple Silicon con 24 GB de memoria unificada. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen y adaptado por AnyuLabs para un perfil bilingue ingles-chino. Esta version emplea la tecnica MLX-KLC (Kernel-Layer Compression con asignacion de bits por sensibilidad) para comprimir el modelo hasta 21,59 GiB en disco con 3,33 bits por peso, preservando en 8 bits las capas criticas (control, atencion, routing y frontera) y comprimiendo a 2 bits los expertos MoE enrutados y las capas PLE.

La relevancia de esta ficha reside en que demuestra que un modelo MoE de 35B puede ejecutarse en un portatil Apple de 24 GB de memoria unificada sin colapso de calidad, algo que la cuantizacion uniforme a 2 bits no consigue (0/30 en la suite de evaluacion del autor frente a 21/30 con la asignacion por sensibilidad). El modelo esta pensado para generacion de texto en local, con soporte de modo thinking y non-thinking, y se distribuye bajo licencia Apache 2.0 sin restricciones comerciales adicionales.

El contexto maximo no se especifica en la informacion disponible; el autor reporta mediciones de memoria a 18.300 tokens de contexto, lo que sugiere una ventana de al menos esa longitud, pero no confirma el limite oficial. La fecha de creacion del repositorio es el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), arquitectura `qwen4_moe` |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (medido a 18.300 tokens; limite oficial no confirmado) |
| Tipos de cuantizacion | MLX 2 bits con asignacion por sensibilidad (3,33 bpw efectivos); capas criticas en 8 bits, expertos MoE y PLE en 2 bits |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors para `mlx-lm`) |
| Tamano en disco | 21,59 GiB |
| Memoria unificada pico | 23,41 GiB a 256 tokens; 23,93 GiB a 18.300 tokens |
| Libreria | `mlx-lm` (requiere version con soporte de `qwen4_moe`) |
| Hardware objetivo | Apple GPU Family 9 / 10 (Metal / MLX) |
| Modo thinking | Si (configurable via `enable_thinking`) |
| Vision | No en esta version (usar BF16 Master o GGUF con mmproj) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos, lo que implica un enrutamiento disperso que activa solo una fraccion de los expertos por token. La variante AnyuLabsEdition1.0 incorpora un post-entrenamiento bilingue (ingles y chino) realizado por AnyuLabs sobre el modelo original Qwen4-35B-A3B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica principal de esta publicacion es el esquema de cuantizacion MLX-KLC, que asigna precision de forma diferenciada: las capas de control, atencion, routing y frontera se mantienen en 8 bits, mientras que los expertos MoE enrutados y las capas PLE se comprimen a 2 bits. El autor reporta que la cuantizacion uniforme a 2 bits (19,47 GiB, 3,01 bpw) colapsa a 0/30 en su suite de evaluacion, mientras que la asignacion por sensibilidad con +2,12 GiB adicionales (+0,33 bpw) alcanza 21/30. El modelo soporta modo thinking y non-thinking con parametros de muestreo diferenciados.

## Capacidades

- Generacion de texto en ingles y chino con calidad preservada a 2 bits mediante asignacion por sensibilidad.
- Razonamiento en modo thinking (etiquetas think) y modo non-thinking, con parametros de muestreo recomendados distintos para cada uno.
- Generacion de codigo: 5/10 en la suite de evaluacion del autor (categoria Code).
- Matematicas: 6/8 en la suite de evaluacion del autor (categoria Math).
- Recuperacion de informacion en contexto largo: 6/6 a 18K tokens en la suite del autor.
- Generacion de JSON estructurado: 4/6 en la suite del autor.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el modo thinking sugiere capacidad de razonamiento extendido.
- Capacidades multilingues limitadas a ingles y chino.
- Vision: no soportada en esta version MLX (requiere BF16 Master o GGUF con mmproj).
- Servidor compatible con API OpenAI via `mlx_lm.server`.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede generar y explicar codigo (5/10 en la suite Code del autor) ejecutandose en un portatil Apple de 24 GB, sin necesidad de GPU dedicada ni conexion a la nube, usando `mlx_lm.generate` o el servidor OpenAI-compatible.
- Razonamiento matematico asistido: con 6/8 en la categoria Math de la suite del autor, es adecuado para resolver problemas paso a paso en modo thinking, util en entornos educativos o de analisis donde no se puede enviar datos a servicios externos.
- Recuperacion sobre documentos largos: los 6/6 en retrieval a 18K tokens lo hacen viable para responder preguntas sobre contratos, informes o documentacion tecnica de hasta ~18.000 tokens, manteniendose por debajo de 24 GiB de memoria.
- Generacion de JSON estructurado para pipelines: con 4/6 en la categoria JSON, puede usarse para extraer datos estructurados de texto libre en flujos de automatizacion locales, aunque requiere validacion posterior por la tasa de fallo observada.
- Prototipado de aplicaciones bilingues ingles-chino: el post-entrenamiento bilingue de AnyuLabs permite construir asistentes o traductores para estos dos idiomas en hardware Apple, sin coste de API.
- Servidor local compatible con OpenAI: mediante `mlx_lm.server` se puede exponer el modelo en el puerto 8080 y conectarlo a clientes que usen la API de OpenAI, facilitando la integracion en herramientas existentes para pruebas y desarrollo.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden reproducir el esquema MLX-KLC y comparar la degradacion entre cuantizacion uniforme (0/30) y por sensibilidad (21/30) en la suite de 30 items del autor.

## Benchmarks y rendimiento

| Metrica | Uniforme 2-bit | MLX-KLC 2-bit (esta version) |
|---|---|---|
| Tamano en disco | 19,47 GiB | 21,59 GiB |
| Bits por peso (bpw) | 3,01 | 3,33 |
| Suite Hard 30 items (total) | 0/30 (0,0%) | 21/30 (70,0%) |
| Code | no disponible | 5/10 |
| Math | no disponible | 6/8 |
| Retrieval 18K | no disponible | 6/6 |
| JSON | no disponible | 4/6 |
| Velocidad de decodificacion | no disponible | 59,06 tok/s |
| Velocidad de prefill | no disponible | 457,71 tok/s |
| Memoria pico a 256 tokens | no disponible | 23,41 GiB |
| Memoria pico a 18,3K contexto | no disponible | 23,93 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores provienen de la suite interna de 30 items del autor y no son directamente comparables con benchmarks publicos.

## Requisitos de hardware

- Memoria unificada: minimo 24 GB (pico medido de 23,93 GiB a 18,3K tokens de contexto).
- Hardware objetivo: Apple GPU Family 9 / 10 con Metal y MLX (chips Apple Silicon de gama alta con 24 GB o mas de memoria unificada).
- No cabe en GPUs consumer NVIDIA de 24 GB como la RTX 4090 mediante este formato MLX; para esas GPUs habria que usar las variantes GGUF o NVFP4 del mismo autor.
- No cabe en GPUs con menos de 24 GB de VRAM/memoria unificada.
- Despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI). Requiere una version de `mlx-lm` con soporte de la arquitectura `qwen4_moe`.
- Throughput medido por el autor: 59,06 tok/s de decodificacion y 457,71 tok/s de prefill.
- No se dispone de datos de latencia para otras configuraciones de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB | 35B totales / 3B activos | no disponible (medido a 18,3K) | MLX 2-bit KLC | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16 Master) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 35B totales / 3B activos | no disponible | GGUF (multiples) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit | 35B totales / 3B activos | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit | 35B totales / 3B activos | no disponible | MLX 3-bit | Apache 2.0 | Hugging Face |

Las alternativas directas son las otras variantes de cuantizacion del mismo modelo base publicadas por AnyuLabs. No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits, incluso con asignacion por sensibilidad, degrada el rendimiento: 21/30 en la suite del autor implica un 30% de fallos en tareas duras, con especial incidencia en Code (5/10) y JSON (4/6).
- La cuantizacion uniforme a 2 bits colapsa completamente (0/30), lo que subraya la fragilidad del modelo ante compresiones agresivas; no se recomienda bajar de 3,33 bpw con este esquema.
- Solo soporta ingles y chino; no hay soporte multilingue mas alla de estos dos idiomas.
- No soporta vision en esta version MLX; para entrada multimodal hay que usar el BF16 Master o el GGUF con mmproj.
- El limite oficial de contexto no esta documentado; las mediciones llegan a 18,3K tokens, pero no se confirma que sea el maximo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo post-entrenado y cuantizado, se recomienda validacion en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Requiere hardware Apple Silicon con al menos 24 GB de memoria unificada; no es desplegable en GPUs NVIDIA sin usar otras variantes del mismo autor.
- Requiere una version de `mlx-lm` con soporte de `qwen4_moe`; versiones antiguas no cargaran el modelo.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria independiente.
- Licencia Apache 2.0 sin restricciones comerciales adicionales, pero el modelo base subyacente (Qwen4-35B-A3B) debe verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
- Modelo base (BF16 Master): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Variante GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Variante NVFP4: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- Variante MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
