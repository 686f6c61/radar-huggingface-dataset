# flintglass/PrismRust-4B-GGUF

## Resumen

PrismRust-4B-GGUF es la cuantización Q4_K_M en formato GGUF del modelo PrismRust-4B, un ajuste fino con LoRA (PEFT) sobre Qwen/Qwen3.5-4B especializado en programación de sistemas en Rust. Lo desarrolla el usuario flintglass y está pensado para ejecución local mediante llama.cpp, Ollama y LM Studio, con un único archivo de 2,74 GB.

El modelo aborda un nicho concreto: la generación de código Rust que compile y pase las comprobaciones del borrow checker de rustc, un dominio donde los modelos generalistas de tamaño pequeño rinden muy mal. Según la model card, el ajuste eleva el Pass@1 en un conjunto de evaluación propio (n=500) del 1,80 % del modelo base al 20,80 %, con una reducción del 40,9 % en tokens generados.

Es relevante porque demuestra que un ajuste fino dirigido sobre un modelo de 4B parámetros puede superar ampliamente a su base en una tarea vertical, manteniendo un coste de inferencia apto para GPU de consumo. La información disponible no detalla la longitud de contexto nativa del modelo base ni los tipos de cuantización publicados más allá del Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2,74 GB, PrismRust-4B-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante un adaptador PEFT LoRA, posteriormente fusionado en un checkpoint BF16 antes de la cuantización a Q4_K_M. El entrenamiento utiliza el dataset flintglass/PrismRust-Hard-Corpus, orientado a tareas de programación en Rust; la model card no especifica el número de tokens ni la composición detallada del corpus.

La innovación principal es el enfoque de evaluación y ajuste orientado a código compilable: las métricas se miden ejecutando rustc 1.84.0 sobre las generaciones, incluyendo compilación sin warnings con `-D warnings` y ejecución de tests visibles y ocultos. No se documentan en la información disponible técnicas como RLHF, DPO, decodificación especulativa o atención lineal.

## Capacidades

- Generación de código Rust, con especial énfasis en código que compila y supera el borrow checker.
- Generación de librerías Rust sin warnings bajo `-D warnings`.
- Generación de tests y código verificable mediante ejecución con rustc.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Ejecución local con llama.cpp, Ollama y LM Studio.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documentan tool calling, function calling, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Asistencia a desarrolladores Rust en local: el modelo puede generar funciones, structs y módulos Rust en una máquina sin GPU dedicada gracias al archivo Q4_K_M de 2,74 GB, integrándose en editores mediante llama.cpp u Ollama.
- Generación de librerías Rust sin warnings: la métrica de compilación con `-D warnings` (40 % en el conjunto de evaluación) lo hace adecuado como primer borrador en proyectos con políticas estrictas de CI.
- Automatización de tests unitarios: puede generar tests visibles y ocultos para funciones existentes, útil en pipelines de CI/CD que ejecutan `cargo test` sobre el código propuesto.
- Prototipado de código de sistemas de bajo nivel: para tareas de manipulación de memoria, concurrencia y tipos, donde el modelo base Qwen3.5-4B fallaba casi por completo (1,80 % frente a 20,80 %).
- Evaluación comparativa de ajustes finos: sirve como referencia reproducible para medir el efecto de un LoRA vertical sobre un modelo de 4B con una métrica ejecutable (rustc).
- Despliegue embebido en entornos con recursos limitados: el tamaño reducido del GGUF permite servirlo en portátiles o contenedores con 4-8 GB de RAM/VRAM para tareas de autocompletado de código Rust.
- Educación y práctica de Rust: como asistente local que explica y corrige errores de préstamos y lifetimes, aunque con las advertencias de fiabilidad de la sección de limitaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el checkpoint BF16 fusionado antes de la cuantización, con rustc 1.84.0 y n=500:

| Modelo | Pass@1 Rust (n=500) | Libreria sin warnings (-D warnings) | Tests visibles | Tests ocultos | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismRust-4B (ajustado) | 20,80 % (+19,00 pts) | 40,0 % | 28,6 % | 20,8 % | 750,8 (-40,9 %) |
| Qwen/Qwen3.5-4B (base) | 1,80 % | 3,0 % | 2,2 % | 1,8 % | 1269,6 |
| Gemma-4-31B-IT (zero-shot) | 59,20 % | 78,2 % | 71,2 % | 59,2 % | 1093 |
| GPT-OSS-120B (zero-shot) | 53,20 % | 70,2 % | 64,8 % | 53,2 % | 1971 |
| Qwen3.8-27B (zero-shot) | 31,60 % | 45,6 % | 38,6 % | 31,6 % | 1488 |
| Qwen3.6-35B-A3B (zero-shot) | 30,00 % | 51,0 % | 42,0 % | 30,0 % | 1406 |
| DeepSeek-V3.2 (zero-shot) | 5,00 % | 9,4 % | 7,0 % | 5,0 % | 1970 |

Nota de la model card: las puntuaciones se midieron en BF16 antes de la cuantización; Q4_K_M suele retener en torno al 98-99 % de la precisión BF16 reduciendo la huella de memoria aproximadamente un 70 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3-4 GB para el archivo Q4_K_M de 2,74 GB más el contexto (con `-c 8192` el consumo crece de forma apreciable).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, gama RTX xx50/xx60 y superiores); también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama y LM Studio; el Hub marca `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Comando de ejemplo de la model card: `llama-cli -hf flintglass/PrismRust-4B-GGUF:PrismRust-4B-Q4_K_M.gguf -c 8192 --temp 0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Rust (n=500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismRust-4B-GGUF | 4,2 B | no disponible | 20,8 % (BF16) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | 1,8 % | no disponible en esta ficha | Hugging Face |
| Qwen3.6-35B-A3B | 35 B (A3B, MoE) | no disponible | 30,0 % | no disponible en esta ficha | Hugging Face |
| Qwen3.8-27B | 27 B | no disponible | 31,6 % | no disponible en esta ficha | Hugging Face |

La comparativa muestra que PrismRust-4B supera ampliamente a su modelo base en la tarea Rust con un coste de parámetros muy inferior al de los modelos frontera evaluados, aunque queda por debajo de estos en Pass@1 absoluto. Los datos de licencia y contexto de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado solo en inglés y en un corpus específico de Rust, puede tener sesgos hacia patrones de ese dataset.
- Riesgo de alucinación: el Pass@1 del 20,8 % implica que la mayoría de las generaciones no compilan o no pasan los tests; no debe usarse sin verificación con rustc.
- Limitaciones de contexto e idioma: solo inglés declarado; la longitud de contexto nativa no está documentada (el ejemplo usa 8192).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B, no detalladas aquí.
- Caveats para producción: las métricas se midieron en BF16 antes de la cuantización; el rendimiento real en Q4_K_M puede ser ligeramente inferior. El modelo está especializado en Rust, por lo que su rendimiento en otras tareas o lenguajes no está evaluado.
- El repositorio tiene muy poca tracción (16 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismRust-4B-GGUF
- Modelo base ajustado (LoRA): https://huggingface.co/flintglass/PrismRust-4B
- Dataset: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
