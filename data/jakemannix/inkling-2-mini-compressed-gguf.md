# jakemannix/Inkling-2-Mini-Compressed-GGUF

## Resumen

Inkling-2-Mini Compressed GGUF es una colección de builds GGUF comprimidos del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo Mixture-of-Experts (MoE) con 23.352.476.160 parámetros totales. El trabajo lo publica el usuario jakemannix en Hugging Face bajo licencia Apache 2.0, y su objetivo es reducir el modelo original (que en Q8_0 ocupa 25,9 GiB) hasta 7,74 GiB para que pueda ejecutarse en GPUs de 12-16 GB y en Macs de Apple Silicon con 16 GB de memoria unificada.

La compresión combina tres técnicas: poda de anchura de los expertos MoE (de 1152 a 1024 neuronas por experto, un 11% menos), cuantización de los expertos a Q2_K o Q3_K con matrices de importancia de contexto largo, y un reajuste fino posterior de las capas de atención y los pesos de control F32 manteniendo los expertos cuantizados congelados byte a byte. El resultado son dos variantes (Q2_K-v2 y Q3_K-v2) que, según el autor, conservan buena parte de la capacidad de resolución de bugs y de tool calling del modelo original a una fracción del espacio.

Es relevante ahora porque demuestra que es posible llevar un MoE de 23B a hardware de consumo con pérdidas controladas y sin depender de kernels propietarios: los ficheros son GGUF v3 estándar que funcionan en llama.cpp reciente. La model card incluye además evaluaciones propias en tareas reales de reparación de bugs (SWE-bench reducido), HumanEval+, MBPP+, xLAM y AgentBench, lo que permite juzgar el compromiso calidad/tamaño con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 24 capas, 128 expertos por capa (según model card) |
| Parametros totales | 23.352.476.160 |
| Parametros activos | no disponible |
| Longitud de contexto | 16K en los ejemplos de ejecución; pruebas realizadas hasta 164K con llama-server (`-c 16384`, `-n 24576`) |
| Tipos de cuantizacion | Expertos Q2_K o Q3_K; atención Q4_K/Q6_K; normas y routers en F32; GPTQ rounding congelado en Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (llama.cpp estándar); también disponible el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 23,35B parámetros con 24 capas y 128 expertos por capa. La versión comprimida no reentrena desde cero: parte de los pesos de thinkingmachines/Inkling-2-Mini y aplica un pipeline de tres fases. Primero, poda de anchura por experto, eliminando el 11% de neuronas menos importantes (1152 a 1024), manteniendo intactas las 24 capas y los 128 expertos. Después, destilación ligera de los expertos podados contra el profesor original y cuantización con una importance matrix de contexto largo (8K), más redondeo GPTQ congelado en la variante Q2_K. Por último, en la revisión v2, se congelan los 48 tensores de expertos cuantizados y se reajustan solo las proyecciones de atención y los routers/normas F32 sobre trazas mixtas de código, tool use y razonamiento de alta effort a 4K, con una penalización breve sobre repeticiones literales de 3 o más veces dentro de bloques de pensamiento.

La innovación principal es el enfoque de "frozen-expert retuning": en lugar de recuantizar o reentrenar todo el MoE, se acepta la pérdida de los expertos a 2-3 bits y se recupera el equilibrio de contexto largo y la supresión de bucles de razonamiento ajustando únicamente las capas de atención y los pesos de control. La model card menciona además soporte de decodificación especulativa mediante un drafter `mtp.safetensors` reutilizado por el runtime erisinky (DSpark), y kernels Metal nativos para Q2_K/Q3_K con caché KV4 dispersa de 256K en Apple Silicon. Los datos exactos de preentrenamiento del modelo base no se detallan en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y parámetro de effort ajustable.
- Generación de código en varios lenguajes: la model card evalúa tareas en Rust (tokio), C (redis), Go (prometheus) y Python (sympy).
- Reparación de bugs en repositorios reales mediante parches verificados con suites de test oficiales en Docker.
- Tool calling y function calling: evaluado con xLAM (85-90% exact match, 95-97,5% JSON válido) y AgentBench multi-turno (11/12 y 12/12).
- Razonamiento multi-paso y uso de agentes con contexto largo (probado hasta 164K en llama-server).
- Capacidades multilingües: no disponible en la información proporcionada.
- No se mencionan capacidades de visión, audio ni multimodalidad en la model card.

## Casos de uso

- Reparación automática de bugs en producción: el modelo resuelve entre 8 y 9 de 12 tareas reales de parcheo en repos Rust, C, Go y Python con tests oficiales, por lo que puede integrarse en un pipeline que reciba un issue, genere un parche y lo valide contra la suite de tests antes de abrir un pull request.
- Asistente de código en portátiles Apple Silicon: con 7,74 GiB y ~64 tok/s de decodificación en un M4 Max vía erisinky, es viable como copiloto local sin conexión en un Mac de 16 GB, cubriendo autocompletado, explicación de código y refactorizaciones pequeñas.
- Agente de tool calling en entornos con recursos limitados: el 85-90% de exact match en xLAM y el 95-97,5% de JSON válido permiten usarlo como planificador de llamadas a APIs en un servidor con una RTX 4090 o una GPU de 12-16 GB, sin necesidad de un modelo mayor.
- Automatización de tareas multi-turno: los 11/12 y 12/12 de AgentBench indican que puede sostener conversaciones con herramientas encadenadas, útil para asistentes de operaciones que consultan bases de datos, ejecutan comandos y verifican resultados.
- Análisis de repositorios con contexto largo: la ventana de 16K (y pruebas hasta 164K) permite pasar ficheros completos o varios módulos a la vez para tareas de revisión, resumen o detección de regresiones.
- Prototipado y experimentación en investigación: al ser GGUF estándar con licencia Apache 2.0, sirve para comparar estrategias de cuantización y poda MoE en hardware de consumo, así como para reproducir los experimentos de la model card con llama.cpp o erisinky.
- Despliegue en estaciones de trabajo con 16 GB: la variante Q3_K-v2 (9,80 GiB) ofrece cero bucles en las 12 tareas SWE-bench y 2/28 en el test de estrés de repetición, adecuada para entornos donde la estabilidad importa más que el tamaño mínimo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. SWE-bench se evaluó sobre 12 tareas reales de reparación de bugs con effort=0.9, temp=1.0, `-n 24576` y límite de 1800 s por tarea, sin loop-breaker en tiempo de ejecución. Con n=12 hay una varianza esperada de 1-2 tareas entre ejecuciones.

| Modelo | Tamano | Backend / modo | SWE-bench (12) | Bucles `-n 24576` | Test de bucles (28) |
|---|---:|---|---:|---:|---:|
| Inkling-2-Mini-Q8_0 | 25,9 GiB | llama-server | 8/12 | 0/12 | — |
| Inkling-2-Mini-Q4_K_M | 16,3 GiB | erisinky base / `--fast` | 8/12 · 9/12 | 0/12 | 12/28 |
| unsloth UD-Q2_K_XL | 8,5 GiB | llama-server | 6/12 | 0/12 | 15/28 |
| FF1024-Q2_K (v1) | 7,74 GiB | erisinky base / `--fast` | 6/12 · 7/12 | 1/12 · 2/12 | 15/28 |
| FF1024-Q2_K-v2 | 7,74 GiB | erisinky base + DSpark | 9/12 | 1/12 | 4/28 |
| FF1024-Q3_K-v2 | 9,80 GiB | erisinky base + DSpark | 8/12 | 0/12 | 2/28 |

Comprobaciones rápidas de código y tool use (effort=low, llama-server):

| Modelo | HumanEval+ | MBPP+ | xLAM exact | JSON válido | AgentBench multi-turno |
|---|---:|---:|---:|---:|---:|
| FF1024-Q2_K-v2 | 32/32 | 25/32 | 85% | 95% | 11/12 |
| FF1024-Q3_K-v2 | 30/32 | 24/32 | 90% | 97,5% | 12/12 (0 errores de herramienta) |

Rendimiento de decodificación en Apple Silicon con erisinky: ~64 tok/s para Q2_K-v2 y ~56 tok/s para Q3_K-v2 en un M4 Max. No se publican datos de MMLU, GSM8K ni benchmarks de conocimiento general en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q2_K-v2 ocupa 7,74 GiB en disco y requiere aproximadamente 8,4-11 GiB en total contando caché KV y overhead del runtime, según backend y longitud de contexto. Q3_K-v2 ocupa 9,80 GiB y apunta a 16 GB.
- GPUs objetivo: tarjetas de 12-16 GB (por ejemplo RTX 4070 Ti, RTX 4080, RTX 4090 con margen amplio) y Macs Apple Silicon de 16 GB de memoria unificada.
- En tarjetas de 8 GB no es realista: el propio autor lo desaconseja por el overhead de caché KV y runtime.
- Despliegue: llama.cpp reciente con soporte `inkling2_loop` (probado con build 12774 de llama.cpp 1.1.0) mediante `llama-server -m <gguf> --jinja -c 16384 -ngl 99`; erisinky (rama `feat/m1-m4-and-compressed-models`) para kernels Metal nativos, caché KV4 dispersa de 256K y decodificación especulativa DSpark. Ollama en versiones antiguas sin `inkling2_loop` no puede cargar el modelo.
- Throughput: ~64 tok/s (Q2_K-v2) y ~56 tok/s (Q3_K-v2) en M4 Max con erisinky. No se publican latencias para GPU NVIDIA en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | SWE-bench (12) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Inkling-2-Mini-FF1024-Q2_K-v2 | 23,35B (MoE) | 7,74 GiB | 16K+ (probado hasta 164K) | 9/12 | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini-FF1024-Q3_K-v2 | 23,35B (MoE) | 9,80 GiB | 16K+ | 8/12 | Apache 2.0 | GGUF en HF |
| unsloth UD-Q2_K_XL (mismo base) | 23,35B (MoE) | 8,5 GiB | no disponible | 6/12 | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini-Q4_K_M (base) | 23,35B (MoE) | 16,3 GiB | no disponible | 8/12 · 9/12 | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini-Q8_0 (base) | 23,35B (MoE) | 25,9 GiB | no disponible | 8/12 | Apache 2.0 | GGUF en HF |

La comparativa se limita a variantes del mismo modelo base porque la información disponible no incluye otros modelos de la misma categoría. Frente al Q8_0 original, la variante Q2_K-v2 iguala o supera el número de tareas resueltas (9/12 frente a 8/12) con un tercio del tamaño, aunque con más bucles en el test de estrés (4/28 frente a no medido en Q8_0). Frente al Q4_K_M, el Q2_K-v2 resuelve una tarea más en la mejor ejecución y ocupa la mitad de espacio.

## Limitaciones y advertencias

- La poda del 11% de anchura por experto y la cuantización a 2-3 bits introducen pérdida de calidad respecto al modelo original; el autor la compensa parcialmente con destilación y retuning, pero no la elimina.
- Riesgo de bucles de repetición en razonamiento: Q2_K-v2 registró 1 bucle en 12 tareas a 164K de contexto en un caso difícil de Go, y 4/28 en el test de estrés; Q3_K-v2 bajó a 0/12 y 2/28, pero no es inmune.
- El modelo v2 explora más en tareas multi-turno difíciles con thinking sin restricciones (effort=0.9), lo que alarga la latencia; el autor recomienda `--fast` en erisinky para recortar el pensamiento (2-3 veces más rápido en pruebas puntuales).
- Las cachés KV precalculadas `.ikv` de la versión v1 no son compatibles con v2: hay que regenerarlas porque cambian los pesos de atención.
- Ollama en versiones sin soporte `inkling2_loop` no puede cargar el modelo; es necesario llama.cpp reciente o erisinky.
- Con 8 GB de VRAM no es viable en la práctica por el overhead de caché KV y runtime.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos del modelo base en la documentación proporcionada.
- Los benchmarks son autoinformados por el autor, con n=12 en SWE-bench y varianza esperada de 1-2 tareas; deben tomarse como orientativos, no como resultados oficiales del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini por si añade restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakemannix/Inkling-2-Mini-Compressed-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime erisinky para Apple Silicon: https://github.com/jakemannix/erisinky (rama `feat/m1-m4-and-compressed-models`)
- llama.cpp: no se proporciona URL en la información disponible.
