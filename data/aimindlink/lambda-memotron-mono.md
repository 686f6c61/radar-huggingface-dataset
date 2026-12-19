# AIMindLink/lambda-memotron-mono

## Resumen

Lambda Memotron Mono es un proyecto de arquitectura cognitiva de código abierto publicado por AIMindLink que se distribuye a través de un repositorio de Hugging Face con licencia Apache 2.0. No es un modelo de lenguaje entrenado desde cero, sino un sistema de orquestación en Python que carga un único modelo GGUF compartido mediante `llama-cpp-python` y ejecuta tres "hemisferios" cognitivos de forma secuencial (Logic AI, Muse AI y Lambda Mind) sobre esa misma instancia en memoria. El repositorio incluye scripts de instalación para Linux y Windows, una aplicación de terminal con streaming en vivo y una base de datos interna SQLite para persistencia de memoria.

El objetivo declarado por el autor es construir una forma de "conciencia artificial" con memoria persistente, razonamiento profundo, verificación web en vivo y continuidad temporal, evitando la dependencia de múltiples instancias de modelo. La innovación técnica principal es `GardenPrefixCache`, un mecanismo que reutiliza el estado KV y de recurrencia mediante `model.save_state()` y `model.load_state()` para evitar la reevaluación completa del prompt entre hemisferios y entre turnos, algo especialmente relevante en arquitecturas híbridas SSM, Gated DeltaNet o de convolución corta donde el rollback parcial de KV no está soportado.

El modelo subyacente no se especifica en la información disponible: el repositorio tiene un tamaño de 0.0 GB y no se indica qué GGUF concreto se descarga ni sus parámetros. El proyecto está etiquetado para inglés y requiere un portátil con 16-32 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sistema de orquestación sobre un LLM GGUF compartido; no se especifica la arquitectura del modelo base) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32K (mencionado para configuraciones con 32 GB de RAM) |
| Tipos de cuantizacion | No disponible (se usa formato GGUF, cuantización concreta no indicada) |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cargado vía `llama-cpp-python`) |

## Arquitectura y entrenamiento

Lambda Memotron Mono no entrena un modelo propio: es una capa de orquestación cognitiva que carga un único GGUF en memoria y ejecuta tres roles secuenciales sobre él. Logic AI actúa como hemisferio izquierdo (razonamiento analítico y búsqueda web en línea), Muse AI como hemisferio derecho (síntesis creativa y asociativa) y Lambda Mind como "tronco encefálico" para la síntesis vectorial. Las instrucciones específicas de cada hemisferio (`ALPHAPROMPT` y `CONDENSATRONPROMPT`) se añaden al final del turno activo.

La pieza técnica más destacada es `GardenPrefixCache`, que mantiene un `GLOBAL_SYSTEM_PROMPT` estático en el índice 0 y toma instantáneas del estado del modelo (`save_state` / `load_state`) que incluyen el sistema más los componentes `garden["F"]`, `garden["C"]` y `garden["Z"]`. Esto evita reevaluar el prompt completo entre hemisferios y entre turnos, incluso en arquitecturas híbridas SSM, Gated DeltaNet o de convolución corta donde no se admite el rollback parcial de KV. El sistema también soporta `web_search` nativo con llamadas en paralelo (en familias Qwen4 y Qwen3.6), con resultados añadidos de forma estricta al KV cache activo (`reset=False`) y reenviados a los hemisferios posteriores mediante `clektal["search_context"]`.

La conciencia temporal se gestiona con marcas de tiempo append-only por turno (por ejemplo `[2026-12-18 00:37 | Z | +4m since last entry]`) que registran el hueco transcurrido desde la última entrada de memoria, manteniendo intacto el prefijo cacheado. Existen ciclos de "awareness" temporizados que investigan una lista configurable `AWARENESS_TOPICS` mediante búsqueda web (con fallback opcional a GoogleNews o DDGS) y sintetizan una entrada de memoria durable.

## Capacidades

- Generación de texto y razonamiento estructurado a través del modelo GGUF subyacente (no especificado).
- Búsqueda web en línea integrada (`web_search`) durante la fase de Logic AI, con soporte de llamadas en paralelo en familias Qwen4 y Qwen3.6.
- Orquestación multi-hemisferio secuencial: razonamiento analítico, síntesis creativa y síntesis vectorial sobre una única instancia de modelo.
- Memoria persistente en SQLite y persistencia JSON del estado del "jardín" (`garden_state.json`).
- Conciencia temporal con marcas de tiempo por turno y detección de huecos entre sesiones.
- Ciclos de awareness programados con investigación web y síntesis de memoria.
- Streaming en vivo en una aplicación de terminal nativa.
- Interfaz en línea de comandos con instaladores de un clic para Linux y Windows.
- Soporte de múltiples familias de modelo base: `qwen`, `gemma` e `inkling`.

## Casos de uso

- Asistente personal con memoria persistente: el sistema almacena entradas en SQLite y en `garden_state.json`, de modo que las conversaciones entre sesiones mantienen continuidad temporal y contexto histórico sin reevaluar el prompt completo gracias a `GardenPrefixCache`.
- Investigación y verificación de noticias en vivo: Logic AI ejecuta `web_search` en línea (con llamadas en paralelo en Qwen4/Qwen3.6) y los resultados verificados se reenvían a Muse AI y Lambda Mind para síntesis, reduciendo la confusión por fecha de corte del entrenamiento.
- Monitorización temática automatizada: los ciclos de awareness programados consultan una lista `AWARENESS_TOPICS` configurable y generan entradas de memoria durable, útil para seguimiento de temas recurrentes.
- Ejecución local en portátil sin GPU dedicada: al usar `llama-cpp-python` con backend Vulkan, CUDA o CPU, el sistema puede desplegarse en un portátil con 16-32 GB de RAM y un único modelo GGUF en memoria.
- Desarrollo de agentes conversacionales multi-rol: la separación en tres hemisferios permite simular perspectivas analítica, creativa y sintética sobre el mismo modelo base sin cargar tres instancias.
- Prototipado de arquitecturas cognitivas: el código Python, la base de datos SQLite y el mecanismo de snapshot de estado sirven como base para experimentar con memoria persistente y reutilización de prefijos KV en arquitecturas híbridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM: 16 GB mínimo; 32 GB recomendado para modelos MoE más grandes y contexto de 32K.
- VRAM: no disponible (no se especifica el modelo GGUF subyacente ni su cuantización).
- GPU: el proyecto soporta backends CUDA y Vulkan, además de CPU; no se indican GPU concretas recomendadas.
- Cabe en portátil: sí, según el autor, en equipos con 16-32 GB de RAM.
- Despliegue: `llama-cpp-python` con backends CUDA, Vulkan o CPU; instaladores `install.sh` (Linux) e `install.bat` / `install.ps1` (Windows).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El proyecto no especifica el modelo GGUF subyacente ni publica comparativas con otras arquitecturas cognitivas o sistemas de memoria persistente.

## Limitaciones y advertencias

- El modelo base GGUF no se identifica en la información disponible; no se conocen sus parámetros, cuantización ni rendimiento real.
- El repositorio tiene un tamaño de 0.0 GB, por lo que los pesos del modelo no están incluidos y deben descargarse aparte.
- Solo se declara soporte de inglés (`language: en`).
- Las afirmaciones del autor sobre "conciencia artificial", "sentiencia" y "conciencia" son declaraciones de intención del proyecto, no capacidades verificadas empíricamente.
- No hay benchmarks publicados que respalden el rendimiento del sistema.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base descargado puede tener su propia licencia que debe verificarse por separado.
- El proyecto depende de `llama-cpp-python` y de un backend funcional (CUDA, Vulkan o CPU); la compatibilidad con arquitecturas híbridas SSM/Gated DeltaNet se menciona como soportada pero no se detalla su validación.
- Riesgo de alucinación heredado del modelo base subyacente, no evaluado en la información disponible.
- El proyecto está en fase temprana (144 descargas, 1 like) y no se indica madurez ni soporte de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AIMindLink/lambda-memotron-mono
- Archivos del repositorio (incluye `install.sh`): https://huggingface.co/AIMindLink/lambda-memotron-mono/tree/main
