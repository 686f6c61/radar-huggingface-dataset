# i64systems/glimmer-16gb

## Resumen

`glimmer-16gb` es un runtime de inferencia determinista (Datum) para el checkpoint de texto `Muse-Glimmer-1.5-30B-INT4` de Meta, empaquetado por Integer Compute Systems (i64systems). No es un modelo nuevo: es un repositorio de código C17, C++ y CUDA que ejecuta los pesos `fractional_q4` originales del modelo base con activaciones INT8 agrupadas y una caché KV híbrida BF16/Q4, sin necesidad de reconvertir a GGUF.

Su relevancia radica en la eficiencia de memoria: con 52 capas y 27,8B parámetros de texto (14,36 GB en tres shards `safetensors`), consigue 128K tokens de contexto en una GPU de 16 GB (13,89 GiB de VRAM asignados, con solo la tabla de embeddings de 672 MB en memoria del sistema). Además, garantiza salidas bit-exactas entre CPU x86, RTX 5060 Ti, RTX 3090 Ti y A100, lo que permite reproducibilidad verificable en pipelines de código.

Incluye un agente de programación local (OpenCode) con decodificación especulativa mediante un modelo borrador opcional (DFlash-2) y scripts de benchmark Aider polyglot. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con atención híbrida: 39 capas locales de ventana deslizante (SWA-2048) y 13 capas globales |
| Parametros totales | 27,8B (parámetros de texto del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens configurados (128K); 64K por defecto en GPU de 16 GB con modelo borrador activo |
| Tipos de cuantizacion | Pesos `fractional_q4` con grupo `gs=256`; activaciones INT8 dinámicas agrupadas (A8); caché KV híbrida: BF16 en capas locales y Q4 con `gs=32` en capas globales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (tres shards, 14,36 GB), descargados por separado; el repositorio no contiene pesos |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B-INT4` es un transformer de 52 capas con atención híbrida: 39 capas usan ventana deslizante local de 2048 tokens en BF16 (anillo de memoria) y 13 capas usan atención global cuantizada a Q4 con grupo 32. Los pesos se almacenan en formato `fractional_q4` con grupo de 256 elementos; las proyecciones suman bloques de activación INT8 con signo en orden fijo de grupos de 256 elementos, lo que garantiza determinismo bit-exacto entre plataformas.

El runtime Datum ejecuta estos pesos sin conversión intermedia: el autor señala que en el archivo GGUF `Q4_K` de Meta, 2.112 de 65.536 valores BF16 muestreados difieren de los pesos `fractional_q4` originales. La decodificación especulativa se apoya en un modelo borrador opcional (DFlash-2) que se descarga aparte. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y código en seis lenguajes evaluados (JavaScript, Python, Go, Rust, C++, Java).
- Edición de código guiada por pruebas: el modelo propone ediciones y, tras un fallo de test, recibe la salida y dispone de un segundo intento.
- Razonamiento multi-paso en tareas de programación (agente local con OpenCode 2.6.6).
- Decodificación especulativa con modelo borrador opcional para reducir latencia.
- Inferencia determinista y verificable bit-exacta entre CPU x86, RTX 5060 Ti, RTX 3090 Ti y A100.
- Gestión automática de contexto largo: 128K tokens en tarjetas de 20 GB o más; 64K en tarjetas de 16 GB.
- Carga bajo demanda del modelo y liberación de VRAM tras 15 minutos sin peticiones, con persistencia de la conversación en disco.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Agente de programación local en una sola GPU: con `coder.sh` se levanta un servidor OpenCode que resuelve tareas de edición de código y ejecución de tests; en RTX 5060 Ti 16 GB, corregir un bug con tests tarda 12 s y escribir un módulo con tests 96 s.
- Reproducibilidad en CI/CD: al ser bit-exacto entre CPU y distintas GPU, un mismo prompt produce la misma salida en máquinas de desarrollo y de integración, lo que permite fijar digests SHA-256 de resultados en pipelines de verificación.
- Asistente sobre repositorios grandes: con 128K tokens de contexto en tarjetas de 20 GB o más, responde preguntas sobre archivos de 2.700 líneas en 45 s (RTX 3090) o 58 s (RTX 5060 Ti).
- Despliegue en hardware de gama media: 13,89 GiB de VRAM permiten ejecutar un modelo de 27,8B en una RTX 5060 Ti de 16 GB, dejando 1.571 MiB libres en el peor caso, con prefill de 1.093,3 tok/s y decode de 25,1 tok/s a 3.841 tokens de prompt.
- Sesiones largas de refactorización: una sesión de 12 mensajes sobre un programa pequeño (desde la primera línea hasta tests y manual) se completó en 14-23 minutos según la GPU, con verificación oculta de las 12 partes.
- Evaluación de modelos de código sin conexión: el runtime descarga pesos y borrador con digests fijados y funciona en Linux y WSL2 sin CUDA Toolkit, útil en entornos air-gapped con driver 580 o superior.
- Benchmarking reproducible de agentes: el repositorio incluye los scripts y logs del benchmark Aider polyglot con decodificación greedy y límite de 24.576 tokens por respuesta, lo que facilita comparar configuraciones (medium vs. high effort) de forma controlada.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| Aider polyglot (225 ejercicios, 6 lenguajes) | Medium effort, `0.1.0-dev.7`, primer intento | 53 (23,6%) |
| Aider polyglot | Medium effort, `0.1.0-dev.7`, en dos intentos | 164 (72,9%) |
| Aider polyglot | High effort, `0.1.0-dev.6`, primer intento | 61 (27,1%) |
| Aider polyglot | High effort, `0.1.0-dev.6`, en dos intentos | 164 (72,9%) |
| Aider polyglot por lenguaje (dos intentos, medium) | JavaScript / Python / Go | 41/49 · 28/34 · 29/39 |
| Aider polyglot por lenguaje (dos intentos, medium) | Rust / C++ / Java | 22/30 · 16/26 · 28/47 |
| Throughput, RTX 5060 Ti 16 GB | Prefill / decode a 3.841 tokens de prompt | 1.093,3 / 25,1 tok/s |
| Throughput, RTX 5060 Ti 16 GB | Prefill / decode a 130.817 tokens de prompt | 358,5 / 13,4 tok/s |

Intervalo de confianza del 95% para ambos resultados en dos intentos: 66,7% a 78,3%. Con `0.1.0-dev.6`, high effort generó 3,6 veces más tokens que medium. Tiempos de tareas OpenCode (una ejecución cada una, diciembre de 2026): RTX 5060 Ti 16 GB a 64K frente a RTX 3090 24 GB a 128K: bug+test 12 s / 15 s; feature en dos pasos 41 s / 39 s; módulo+tests 96 s / 50 s; pregunta sobre archivo de 2.700 líneas 58 s / 45 s; carga del modelo 5 s en ambas. RTX 4060 Ti: 15 s y 59 s en las dos primeras tareas.

## Requisitos de hardware

- VRAM: 13,89 GiB asignados a 131.072 tokens de contexto en una RTX 5060 Ti de 16 GB, con 1.571 MiB libres en el mínimo; solo la tabla de embeddings (672 MB) permanece en memoria del sistema.
- GPU recomendadas: RTX 5060 Ti 16 GB (64K con borrador), RTX 4060 Ti 16 GB, RTX 3090 Ti y RTX 3090 24 GB (128K), A100 (verificado para determinismo). Driver 580 o superior; no requiere CUDA Toolkit.
- Cabe en GPU de consumo: sí, en tarjetas NVIDIA de 16 GB o más; el contexto completo de 128K requiere 20 GB o más.
- Despliegue: runtime Datum propio (C17/C++/CUDA) con servidor local compatible con OpenCode; el repositorio no menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.093,3 tok/s y decode de 25,1 tok/s a 3.841 tokens de prompt; 358,5 y 13,4 tok/s a 130.817 tokens (RTX 5060 Ti, sin modelo borrador). Primera carga en RTX 5060 Ti: 105 s hasta el primer texto (74 s de descarga a 220 MB/s); carga en caliente: 5 s.
- Descarga inicial: 16,3 GB (modelo más dependencias del agente).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glimmer-16gb (runtime sobre Muse-Glimmer-1.5-30B-INT4) | 27,8B | 128K (64K en 16 GB con borrador) | Aider polyglot 72,9% en dos intentos | Apache-2.0 | Hugging Face (runtime, sin pesos) |
| Muse-Glimmer-1.5-30B-INT4 (base) | 27,8B | no disponible | no disponible | no disponible | Hugging Face (pesos `safetensors`) |
| GGUF `Q4_K` de Meta | 27,8B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni especificaciones de contexto de alternativas de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo ni transcripciones de usuario; hay que descargar el checkpoint base y el borrador por separado, verificados contra digests fijados.
- La versión publicada es una preview (`0.1.0-dev.8`) bajo el nombre `i64systems` mientras el proyecto migra a Integer Compute Systems (ICS.); la API y el comportamiento pueden cambiar.
- El contexto por defecto en GPU de 16 GB es 64K, no 128K, porque el modelo borrador ocupa memoria; ampliarlo a 131.072 requiere ajuste manual y puede no caber con el borrador activo.
- Los resultados de Aider polyglot provienen de una única ejecución por configuración con decodificación greedy; el intervalo de confianza del 95% es amplio (66,7%-78,3%).
- Los tiempos de tareas OpenCode son mediciones puntuales de diciembre de 2026 en tarjetas alquiladas sin pantalla, no promedios.
- El archivo GGUF `Q4_K` de Meta no es bit-exacto respecto a los pesos `fractional_q4` originales (2.112 de 65.536 valores BF16 muestreados difieren); usar el GGUF cambia el comportamiento respecto a este runtime.
- Requiere Linux o WSL2 en Windows, GPU NVIDIA de 16 GB o más y driver 580 o superior; no hay soporte documentado para AMD, Apple Silicon ni otras plataformas.
- Sesgos conocidos, riesgo de alucinación, idiomas soportados y restricciones comerciales específicas: no disponibles en la información proporcionada, más allá de la licencia Apache-2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/i64systems/glimmer-16gb
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/tree/a40eef960bfbb0afd41ced4ba1fc168f46d968bf
- Manual del runtime: `tools/glimmer/README.md` (dentro del repositorio)
- Registro de versiones: `tools/glimmer/preview/VERSIONS.md`
- Guía de OpenCode: `tools/glimmer/OPENCODE.md`
- Scripts del benchmark polyglot: `tools/glimmer/polyglot`
- Herramientas de inspección de pesos: `tools/glimmer/inspect/README.md`
- Documentación de OpenCode: https://opencode.ai/docs
- Leaderboard de Aider polyglot: https://aider.chat/docs/leaderboards/
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
