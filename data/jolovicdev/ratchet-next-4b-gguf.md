# jolovicdev/ratchet-next-4b-GGUF

## Resumen

Ratchet-Next 4B GGUF es la versión cuantizada en formato GGUF de un modelo especializado en predicción de la siguiente edición de código (Next Edit Suggestions) y autocompletado tipo tab en entornos de desarrollo integrado. Lo desarrolla Dušan Jolović (jolovicdev) y se deriva por ajuste fino del modelo base `Qwen/Qwen3.5-4B-Base`, de ahí su arquitectura transformer densa con aproximadamente 4.326 millones de parámetros totales.

El modelo resuelve un problema muy concreto: sugerir ediciones inline coherentes con el contexto del archivo abierto, en lugar de limitarse a completar tokens aislados. Para ello incorpora una cabeza de predicción multi-token (MTP) de una capa entrenada conjuntamente, embebida dentro del propio archivo GGUF, lo que habilita decodificación especulativa nativa en `llama.cpp` sin necesidad de descargar un modelo borrador separado.

Su relevancia actual radica en que ofrece una alternativa ligera (2,62 GB en Q4_K_M) que cabe en GPU de consumo de 4 a 8 GB de VRAM, con velocidades de decodificación medidas de hasta 273 tok/s en una RTX 5070 Ti usando decodificación especulativa MTP. Soporta Python, TypeScript, Go, Rust y Java, y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en herramientas de desarrollo comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B-Base) con cabeza MTP de 1 capa embebida |
| Parámetros totales | 4.326.350.848 (4,3 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens en la configuración de referencia (parámetro `-c 8192`); no se documenta un máximo oficial distinto |
| Tipos de cuantización | Q4_K_M y Q8_0 (disponibles en el repo) |
| Idiomas soportados | Inglés (`en`) y código (Python, TypeScript, Go, Rust, Java) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file, con cabeza MTP embebida) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4,3 B de parámetros obtenido por ajuste fino supervisado del modelo base Qwen3.5-4B-Base. La innovación principal es la incorporación de una cabeza de Multi-Token Prediction (MTP) de una sola capa, entrenada de forma conjunta con el modelo principal y embebida directamente en el archivo GGUF. Esta cabeza actúa como borrador interno para decodificación especulativa nativa (`draft-mtp`) en `llama.cpp` a partir de la build `b13002`, eliminando la necesidad de un modelo borrador externo.

El ajuste está orientado a tareas de edición de código: predicción de la siguiente edición, sugerencias inline y autocompletado tipo tab, con un formato de salida basado en diff anclado (anchored-diff). No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset; el autor indica explícitamente que el conjunto de datos de entrenamiento es privado y no se ha publicado. No se documenta el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Predicción de la siguiente edición de código (Next Edit Suggestions) en archivos abiertos, con salida en formato de diff anclado.
- Autocompletado inline tipo tab en editores e IDE.
- Edición de código inline guiada por contexto del archivo.
- Soporte de cinco lenguajes: Python, TypeScript, Go, Rust y Java.
- Decodificación especulativa nativa mediante la cabeza MTP embebida (`--spec-type draft-mtp`).
- Generación de texto conversacional (pipeline `text-generation`).
- Compatible con endpoints (`endpoints_compatible` según los tags del repo).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en IDE: integrado en un servidor `llama-server` local, el modelo sugiere la siguiente edición mientras el desarrollador escribe, con latencias medidas de 233 ms p50 en caliente (movimiento de cursor) gracias a la decodificación MTP.
- Predicción de siguiente edición en refactorizaciones: dado el contexto de un archivo, propone diffs anclados coherentes con cambios previos, útil en asistentes tipo Copilot o Cursor.
- Servicio local en estaciones de trabajo de desarrollador: con 2,62 GB en Q4_K_M cabe en GPU de consumo de 4 a 8 GB, permitiendo inferencia sin conexión y sin coste por token.
- Edición inline en pipelines de CI: el modelo puede validar y proponer parches automáticos sobre repositorios, con una tasa medida de validez de parche crítico del 98,9 %.
- Asistencia en múltiples lenguajes dentro de un mismo repositorio: al cubrir Python, TypeScript, Go, Rust y Java, sirve para equipos poliglotas con un único modelo.
- Prototipado de herramientas de desarrollo: al ser Apache 2.0 y formato GGUF, se puede embeber en plugins de editor o extensiones de VS Code sin restricciones de licencia comercial.
- Evaluación comparativa de técnicas de decodificación especulativa: la cabeza MTP embebida permite medir el impacto de `draft-mtp` frente a decodificación plana en el mismo archivo.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5070 Ti con `llama.cpp b13002`, sobre 30 prompts de test reservados (`-ngl 99 -c 8192 -fa on`), comparando con `zed-industries/zeta-2.1` (Q4_K_M) en el mismo marco de tarea:

| Configuración | Tamaño | Decode p50 (tok/s) | Cold Wall mean / p50 / p90 (ms) | Warm Cursor-Move mean / p50 / p90 (ms) |
|---|---:|---:|---|---|
| Zeta 2.1 (8B Q4_K_M, plain) | 4,72 GB | 135,4 | 1220 / 546 / 3567 | N/A |
| Zeta 2.1 (8B Q4_K_M, `ngram-simple`) | 4,72 GB | 135,9 | 579 / 515 / 987 | N/A |
| Ratchet-Next 4B (Q4_K_M, plain) | 2,62 GB | 196,5 | 572 / 430 / 1073 | 348 / 313 / 974 |
| Ratchet-Next 4B (Q4_K_M + `draft-mtp`) | 2,62 GB | 273,0 (278,1 en caliente) | 529 / 449 / 848 | 281 / 233 / 726 (TTFT 99 ms) |

Métricas de calidad de edición (evaluación BF16 sobre 1512 filas de test reservadas, 38 repos no vistos):

| Métrica | Ratchet-Next 4B | Zeta 2.1 |
|---|---:|---:|
| Exact edit match rate | 18,8 % | No disponible en la información |
| Single-file line-diff F1 | 45,6 % | No disponible en la información |
| Python AST clean rate | 91,6 % | No disponible en la información |
| Critical patch validity | 98,9 % | 100,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4 a 8 GB con Q4_K_M (2,62 GB de pesos más overhead de contexto); 8 a 16 GB o más con Q8_0 (4,61 GB).
- GPU recomendadas: RTX 5070 Ti (medida por el autor), RTX 4090, A100, H100; cualquier GPU con al menos 4 GB de VRAM para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 4 a 8 GB con Q4_K_M (por ejemplo, RTX 3060, RTX 4060, RTX 4070).
- Opciones de despliegue: `llama.cpp` build `b13002` o superior mediante `llama-server`; compatible con el ecosistema GGUF (Ollama, llama-cpp-python) siempre que se soporte `draft-mtp`.
- Latencia y throughput medidos: 273 tok/s de decodificación p50 con `draft-mtp` en RTX 5070 Ti; TTFT de 99 ms en caliente; latencia de movimiento de cursor p50 de 233 ms.
- Comando de referencia: `llama-server -m ratchet-next-4b-mtp-Q4_K_M.gguf -ngl 99 -c 8192 -np 1 -cms 128 -fa on --spec-type draft-mtp --spec-draft-n-max 3`.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño Q4_K_M | Contexto | Decode p50 | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Ratchet-Next 4B (Q4_K_M + MTP) | 4,3 B | 2,62 GB | 8192 | 273,0 tok/s | Apache 2.0 | Hugging Face (GGUF) |
| Zeta 2.1 | 8 B | 4,72 GB | No disponible | 135,9 tok/s | No disponible en la información | Hugging Face |
| Qwen3.5-4B-Base | 4 B | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos publicados por el autor. No se dispone de información sobre otros modelos especializados en next-edit prediction con los que contrastar parámetros y contexto.

## Limitaciones y advertencias

- Tasa de coincidencia exacta de edición del 18,8 %, lo que implica que la mayoría de sugerencias no coinciden literalmente con la edición de referencia; útil como asistencia, no como automatización ciega.
- F1 de diff de línea en archivo único del 45,6 %, con margen claro de mejora frente a alternativas.
- Tasa de validez de parche crítico del 98,9 %, inferior al 100,0 % de Zeta 2.1; requiere validación humana o automática en producción.
- Tasa de AST limpio en Python del 91,6 %, con riesgo de generar código sintácticamente incorrecto en un porcentaje no despreciable de casos.
- El dataset de entrenamiento es privado y no se ha publicado, lo que dificulta auditar sesgos y composición.
- Idiomas limitados a inglés y código; no se documenta soporte multilingüe natural.
- Ventana de contexto de referencia de 8192 tokens; no se documenta un máximo oficial superior.
- La decodificación especulativa MTP requiere `llama.cpp` build `b13002` o superior; versiones anteriores no aprovechan la cabeza embebida.
- Riesgo de alucinación en sugerencias de código fuera de los cinco lenguajes soportados.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución a Dušan Jolović y al upstream Qwen (ver NOTICE.md).

## Enlaces

- Repositorio GGUF: https://huggingface.co/jolovicdev/ratchet-next-4b-GGUF
- Modelo base (BF16): https://huggingface.co/jolovicdev/ratchet-next-4b
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/jolovicdev/ratchet-next-4b-GGUF/blob/main/LICENSE
- Atribución upstream: https://huggingface.co/jolovicdev/ratchet-next-4b-GGUF/blob/main/NOTICE.md
- Modelo de comparación Zeta 2.1: https://huggingface.co/zed-industries/zeta-2.1
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
