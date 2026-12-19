# nbKPS/Vellum-v3-GGUF

## Resumen

Vellum v3 es un ajuste fino (post-entrenamiento) derivado de `thinkingmachines/Inkling-2-Mini`, publicado por Kith Precision Services (`nbKPS`) en formato GGUF. Se trata de un modelo de arquitectura MoE con un mecanismo recurrente de bucle ("inkling2_loop", 24 capas por 3 pasadas) y 26.976.354.816 parámetros totales en pesos completos segun los metadatos del Hub. El modelo está orientado a tareas de programación, razonamiento y uso agéntico con llamadas a herramientas nativas.

El ajuste se realizó de forma nativa sobre Apple Silicon Metal mediante la herramienta open source Kith Incubator, partiendo de `Vellum-v1` y utilizando selección on-policy de turnos completos y destilación on-policy (OPD) desde `Inkwell v2`. Los pesos de los expertos permanecen idénticos byte a byte tras la fusión en F32, de modo que no se requieren cambios de kernel ni de ABI en los backends soportados.

Su relevancia actual radica en que ofrece un paquete GGUF de 10,1 GiB (IQ2_M) y 14,0 GiB (MXFP4) con licencia Apache 2.0, pensado para servirse con el motor Annul (decodificación especulativa sin modelo borrador, KV en 4 bits TQ4 y contexto de hasta 1M tokens) en GPUs de consumo como la RTX 3090 o en sistemas con memoria unificada como Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente (24 capas × 3 pasadas, "inkling2_loop") |
| Parametros totales | 26.976.354.816 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens en el servidor Annul (configuración de referencia) |
| Tipos de cuantizacion | MXFP4 (14,0 GiB) e IQ2_M (10,1 GiB); KV cache TQ4 (4 bits) en Annul |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

La arquitectura es un MoE con bucle recurrente: 24 capas ejecutadas en 3 pasadas (`inkling2_loop`). El ajuste introduce controladores de bucle nativos en los bloques `blk.{6..17}` (`loop_{msg_query,q/k/v/ffn_ctrl_{forget,gain}}`, escala 0,6) y LoRA en la salida de atención de los bloques `blk.{14..23}` (`r=16, α=32`, escala 1,0). Todos los tensores modificados (118 en total) se fusionaron en F32 exacto, manteniendo los tensores de expertos sin cambios (MXFP4 o IQ2_M).

El entrenamiento parte de `Vellum-v1` y aplica dos técnicas: selección on-policy de turnos completos ("quiet-clarity") con 207 turnos de entrenamiento y 23 de validación en dominios de agentic, coding, reasoning y swe, con `tool_calls` nativas y 0 IDs sellados; y OPD exacto con recorte a cero (`adv_t = max(lp_Inkwell_v2 - lp_Vellum, 0)`) usando `Inkwell v2` (902/904) como referencia. No se mencionan datos sobre número de tokens de entrenamiento ni composición del dataset más allá de estos recuentos de turnos.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no confirmados en la ficha).
- Razonamiento multi-paso con trazas de razonamiento explícitas (p50/p95 de 295/945 caracteres según el autor).
- Programación y tareas de ingeniería de software (categorías `coding` y `swe` en la evaluación del autor).
- Matemáticas y ciencia (171/171 y 150/150 en el conjunto de evaluación del autor).
- Uso agéntico con llamadas a herramientas nativas (`tool_calls`).
- Modo de esfuerzo configurable (`EFFORT=low` en las pruebas reportadas).
- Decodificación especulativa sin modelo borrador (SoloSpec) mediante el servidor Annul.
- Reutilización de prompt (`--ink-prompt-reuse`) para conversaciones multi-turno con contexto largo.

## Casos de uso

- Asistente de programación en producción: el modelo soporta `tool_calls` nativas y categorías de coding/SWE, por lo que puede integrarse en pipelines que ejecuten herramientas (lectura de ficheros, tests, parches) y encadenar pasos agénticos.
- Atención al cliente multi-turno: con contexto de hasta 1M tokens en Annul y reutilización de prompt, puede mantener conversaciones largas con historial extenso sin recomputar el prefijo.
- Automatización de tareas de razonamiento y matemáticas: los resultados reportados del autor (171/171 en matemáticas, 150/150 en ciencia) lo hacen adecuado para pipelines de verificación y resolución de problemas estructurados.
- Despliegue en estación de trabajo con GPU de consumo: el paquete IQ2_M (10,1 GiB) cabe en una RTX 3090 de 24 GB con KV TQ4, permitiendo servir hasta 8 slots concurrentes según las mediciones del autor.
- Servicio en hardware con memoria unificada: en Strix Halo (128 GB) el autor reporta 28 slots concurrentes con 283,1 tok/s agregados, útil para servir a varios usuarios en un único equipo.
- Evaluación y experimentación en entornos Apple Silicon: el ajuste se entrenó en Metal y el modelo se sirve con Annul en `arm64`, lo que facilita prototipado local en Mac.
- Procesamiento de documentos largos con recuperación de aguja: el autor reporta PASS exacto en recuperación de aguja con 30,5k tokens de contexto, útil para extracción sobre documentos extensos.

## Benchmarks y rendimiento

Resultados reportados por el creador (no verificados de forma independiente) en el tablero `full-904-v6` con `EFFORT=low`, `TEMP=0.85`, `TOP_P=1`, `TOP_K=0`, `MIN_P=0.05`:

| Categoría | Resultado |
|---|---|
| Tablero completo (904) | 898/904 (99,34%) |
| Vistas no vistas (697) | 692/697 (99,28%) |
| Math | 171/171 (100,0%) |
| Science | 150/150 (100,0%) |
| Coding | 149/150 (99,3%) |
| SWE | 149/150 (99,3%) |
| Reasoning | 148/150 (98,7%) |
| Agentic | 131/133 (98,5%) |
| Tier hard | 60/60 (100,0%) |
| Formato | 738/738 (100,0%) |
| Tasa de turnos sanos | 0,9956 |

A/B emparejado de 152 jugadas no vistas en Apple Silicon Catalyst-Metal frente a `Vellum-v1`: 152/152 (100,0%) frente a 151/152 (99,3%), con -11,2% de razonamiento medio y -33% de desajustes `final≠reasoning`.

Rendimiento medido por el autor con Annul (`main @ dd5985f`, IQ2_M, KV TQ4, contexto 1M, 0 spills):

| Plataforma | Prefill en frío | Decodificación |
|---|---|---|
| RTX 3090 (24 GB, sm_86, 8 lanes) | 30k en 7,40 s (3.929 tok/s) | C=1: 72,9–80,3 tok/s; C=4: 133,3 agg tok/s; C=8: 247,2 agg tok/s |
| Strix Halo (128 GB, gfx1151, 28 lanes) | 32,9k en 10,70 s (3.075 tok/s) | C=1: 44,4 tok/s; C=8: 148,2 agg; C=16: 220,2 agg; C=28: 283,1 agg tok/s |

## Requisitos de hardware

- VRAM estimada: 14,0 GiB para el paquete MXFP4 y 10,1 GiB para IQ2_M, más overhead de KV cache (TQ4 en Annul permite contexto de hasta 1M tokens).
- GPU recomendadas según el autor: NVIDIA RTX 3090 (24 GB, sm_86), AMD Ryzen AI Max+ 395 / Strix Halo (128 GB de memoria unificada) y Apple Silicon (Catalyst-Metal arm64).
- Cabe en GPU de consumo: sí, en RTX 3090 con el paquete IQ2_M y KV TQ4 (8 slots concurrentes reportados).
- Opciones de despliegue: motor Annul (Apache 2.0, builds CUDA, AQL y Metal) con decodificación especulativa SoloSpec; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks; el autor reporta 72,9–80,3 tok/s en solitario en RTX 3090 y 44,4 tok/s en Strix Halo con C=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vellum v3 (este) | 26,98B totales (MoE) | Hasta 1M en Annul | 898/904 en tablero del autor | Apache 2.0 | GGUF en HF |
| Vellum-v1 | no disponible | no disponible | 151/152 en A/B del autor | no disponible | no disponible |
| Inkwell v2 | no disponible | no disponible | 902/904 (referencia OPD) | no disponible | no disponible |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | HF (thinkingmachines) |

No se dispone de datos comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son reportados por el creador y no se han verificado de forma independiente; el tablero "full-904-v6" es un conjunto de evaluación propio.
- No es un modelo oficial de Thinking Machines Lab: es un derivado independiente de Kith Precision Services y no está respaldado por el autor original.
- Idiomas soportados no disponibles; la evaluación y los ejemplos están en inglés, por lo que el rendimiento en castellano no está confirmado.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (`Inkling-2-Mini`) puede tener condiciones propias que conviene revisar.
- El despliegue de referencia depende del motor Annul y de ficheros específicos por plataforma (`vellum_sm86.cubin`, `vellum_gfx1151.hsaco`); no se documenta compatibilidad con otros motores de inferencia.
- El contexto de 1M tokens está asociado a la configuración de Annul con KV TQ4; no está claro el contexto nativo del modelo base.
- Los parámetros activos del MoE no están disponibles, lo que dificulta estimar el coste computacional real por token.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Vellum-v3-GGUF
- Repositorio Kith Incubator: https://github.com/Kith-Precision-Services
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Ficha en OnPremModels: https://onpremmodels.com/u/nbkps
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
