# kingjones777/DaisyRose-27B-SuperRoc-GGUF

## Resumen

DaisyRose-27B-SuperRoc-GGUF es una cuantización en formato GGUF con precisión ROCm-FP4 del modelo base RadixArk/DaisyRose-27B, publicada por el usuario kingjones777. El artefacto está específicamente optimizado para ejecutarse con Super Roc, un motor de inferencia local orientado a la plataforma Strix Halo de AMD (Ryzen AI Max+ 395, arquitectura gfx1151). No se trata de un modelo nuevo, sino de un empaquetado de pesos con un formato de cuantización adaptado al hardware ROCm de AMD.

La relevancia de esta publicación radica en que demuestra que un modelo de 27.000 millones de parámetros puede ejecutarse íntegramente en un chip de memoria unificada de 128 GB con velocidades de generación de decenas de tokens por segundo, manteniendo un bloque MTP (multi-token prediction) para decodificación especulativa. El repositorio ocupa 15,3 GB y contiene un único archivo GGUF.

La información disponible sobre el modelo base es escasa: no se detallan arquitectura interna, datos de entrenamiento ni benchmarks estándar. Los únicos datos de rendimiento publicados son mediciones de velocidad de inferencia en el hardware objetivo y una medición de perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RadixArk/DaisyRose-27B; el GGUF conserva el bloque MTP para decodificación especulativa) |
| Parametros totales | 27B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (según el comando de ejemplo de Super Roc) |
| Tipos de cuantizacion | ROCm-FP4, variante Q4_0 con calibración imatrix (archivo DaisyRose-27B-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (15,31 GB, un único archivo) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base RadixArk/DaisyRose-27B: no se especifica si es un transformer denso, MoE o híbrido, ni el número de capas, cabezas de atención o dimensión de embeddings. El único detalle técnico inferible es la presencia de un bloque MTP (multi-token prediction) que el GGUF conserva y que Super Roc utiliza como drafter para decodificación especulativa con profundidad 4 (`--speculative mtp -d 4`).

Tampoco se documentan los datos de entrenamiento del modelo base: número de tokens, composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. La cuantización ROCm-FP4 fue generada por el autor del repositorio con calibración imatrix, presumiblemente sobre un corpus no especificado. La perplejidad medida en un documento técnico en inglés de 11.000 tokens (contexto 4096) es de 5,31, frente a 5,24 de un Q4_K_M estándar del mismo modelo, lo que indica una degradación mínima por la cuantización FP4.

## Capacidades

- Generación de texto conversacional (el tag `conversational` aparece en los metadatos).
- Modo de razonamiento ("thinking") controlable por petición mediante `chat_template_kwargs.enable_thinking`; el comando de ejemplo lo desactiva por defecto.
- Soporte de tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo automático.
- Decodificación especulativa mediante el bloque MTP incluido en los pesos.
- Caché de prompt: en la segunda vuelta de una conversación se reutilizaron 6.961 de 6.986 tokens del prompt.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el modelo cabe en los 128 GB de memoria unificada y ofrece 24,81 tok/s de generación con 1K de prompt, suficiente para uso interactivo sin conexión a la nube.
- Procesamiento de documentos largos: con 131.072 tokens de contexto cargados y una caché de prompt que reutiliza casi todo el prefijo entre turnos, es adecuado para resumir o consultar manuales y bases de código extensas en local.
- Generación de código en un flujo de desarrollo: el autor reporta 40,5 tok/s en dos prompts de código, una velocidad viable para autocompletado y generación de funciones en un IDE local.
- Agentes con tool calling: la tasa de 7/8 en llamadas a herramientas permite construir agentes que consulten APIs o ejecuten funciones, aunque con un margen de fallo no despreciable que conviene manejar con reintentos.
- Razonamiento con modo thinking activable: para tareas que requieren cadena de pensamiento (matemáticas, depuración), se puede activar `enable_thinking` por petición sin cambiar el modelo.
- Despliegue de bajo coste en hardware AMD de escritorio: la build preview para RDNA 3, RDNA 3.5 y RDNA 4 permite probar el modelo en GPUs discretas AMD, con capas en memoria del sistema si la VRAM es insuficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de inferencia en Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0, una petición a la vez, medidos el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 18 s |
| Prompt tok/s (p1k) | 574,8 |
| Prompt tok/s (p8k) | 607,1 |
| Generacion tok/s (p1k) | 24,81 |
| Generacion tok/s (p8k) | 48,15 |
| Generacion de codigo tok/s | 40,5 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 6.961 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | mtp |
| Perplejidad (doc. tecnico 11K tokens, ctx 4096) | 5,31 (Q4_K_M estandar: 5,24) |

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF pesa 15,31 GB; se necesita al menos esa cantidad de memoria accesible más el espacio para la caché KV de 131.072 tokens, que no está cuantificada en la información disponible.
- Hardware objetivo: Ryzen AI Max+ 395 con 128 GB de memoria unificada (gfx1151, Strix Halo), donde el autor midió los rendimientos de la tabla anterior.
- Otras GPUs AMD: build preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas se mantienen en memoria del sistema a menor velocidad.
- GPU NVIDIA: no disponible (el formato es ROCm-FP4 y no se documenta compatibilidad con CUDA).
- Despliegue: Super Roc (motor propio, con servidor HTTP compatible con endpoints), integración con Lemonade mediante `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`. Otros motores como llama.cpp, vLLM, Ollama o TGI no están documentados para este archivo.
- Latencia y throughput: ver tabla de benchmarks; con caché de prompt, el segundo turno procesa solo 25 tokens nuevos sobre 6.986.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única comparación documentada es interna: frente a un Q4_K_M estándar del mismo DaisyRose-27B, la perplejidad es 5,31 frente a 5,24, y no se publican velocidades del Q4_K_M en el mismo hardware.

| Modelo | Parametros | Contexto | Perplejidad (doc. 11K) | Licencia | Formato |
|---|---|---|---|---|---|
| DaisyRose-27B-SuperRoc-GGUF (este) | 27B | 131.072 | 5,31 | Apache 2.0 | GGUF ROCm-FP4 |
| DaisyRose-27B Q4_K_M | 27B | no disponible | 5,24 | Apache 2.0 (base) | GGUF |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento de parámetros (27B) no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él más allá del tamaño real del archivo (15,31 GB).
- La información sobre el modelo base es muy escasa: no hay datos de arquitectura, entrenamiento, idiomas ni benchmarks estándar, lo que dificulta evaluar su calidad frente a alternativas.
- La cuantización FP4 introduce una degradación medible aunque pequeña de perplejidad (5,31 frente a 5,24 en Q4_K_M).
- El soporte de tool calling es imperfecto (7/8): en producción conviene implementar validación y reintentos.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo con Super Roc; en otras GPUs AMD no hay datos y el rendimiento puede degradarse si parte del modelo queda en memoria del sistema.
- El formato ROCm-FP4 está ligado al ecosistema ROCm/Super Roc; no se documenta su uso en motores CUDA ni en llama.cpp estándar.
- Licencia Apache 2.0 en el repositorio, pero se desconoce si el modelo base impone restricciones adicionales no reflejadas en la model card.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/DaisyRose-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Build preview para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos y trabajo previo en llama.cpp): https://github.com/charlie12345/ROCmFPX
