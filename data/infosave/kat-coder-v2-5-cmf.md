# infosave/KAT-Coder-V2.5-CMF

## Resumen

KAT-Coder-V2.5-CMF es una versión podada a nivel de expertos del modelo Kwaipilot/KAT-Coder-V2.5-Dev, publicada por el usuario infosave. Se trata de un modelo MoE especializado en generación de código que conserva la arquitectura original (Qwen3.6-35B-A3B: 40 capas, 30 de ellas con atención lineal GatedDeltaNet, 256 expertos enrutados con top-8 más un experto compartido), pero elimina físicamente los expertos a los que el enrutador nunca recurre durante tareas de programación. El resultado es un único archivo de 12,7 GB en formato CMF, un 35 % más pequeño que el modelo cuantizado completo (19,6 GB).

La motivación es técnica y práctica: el uso de expertos en un MoE es fuertemente condicional a la tarea. Según las mediciones del autor sobre el modelo completo, los conjuntos de expertos top-64 seleccionados para código frente a prosa en lenguaje natural tienen un índice de Jaccard de solo 0,25, lo que indica conjuntos de trabajo casi disjuntos. Podar los expertos no utilizados permite que el modelo quepa íntegramente en memoria en equipos de 24 GB, con una mejora de velocidad de ×1,8 en decodificación en un MacBook M4 de 24 GB y ×3,3 en prefill, a cambio de un aumento del 2,8 % en perplejidad sobre código.

El modelo se distribuye con licencia Apache 2.0 y se ejecuta mediante `cortiq`, un runtime en Rust sin dependencias de PyTorch ni Python, con soporte para CUDA, Vulkan y Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida (GatedDeltaNet lineal + softmax attention), basada en Qwen3.6-35B-A3B |
| Parametros totales | 34,7B (A3B: ~3B activos) |
| Parametros activos | ~3B |
| Longitud de contexto | No disponible (se menciona soporte de contexto largo mediante `--o1 all`) |
| Tipos de cuantizacion | 4-bit tiles (q4t) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivo único, 12,7 GB) |
| Modelo base | Kwaipilot/KAT-Coder-V2.5-Dev |
| Capas | 40 (30 GatedDeltaNet + 10 softmax attention) |
| Expertos | 256 enrutados top-8 + 1 compartido; media de 158 conservados por capa tras poda (3.906 eliminados en total) |
| Libreria | cortiq |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.6-35B-A3B del modelo base: 40 capas, de las cuales 30 emplean atención lineal GatedDeltaNet y 10 usan atención softmax estándar. El bloque MoE contiene 256 expertos enrutados con selección top-8 más un experto compartido, lo que da un total de 34,7B parámetros con aproximadamente 3B activos por token.

El proceso de poda, reproducible con `cortiq` ≥ 0.5.27, consta de dos pasos. Primero se graba el campo de enrutamiento mediante una pasada teacher-forced sobre un corpus representativo de código con `CMF_MOE_STATS=stats.json`, registrando las frecuencias de selección de expertos por capa. Después se ejecuta `cortiq moe-defrag` con cobertura 0.95, que conserva por capa el conjunto mínimo de expertos que alcanza el 95 % de la masa de enrutamiento registrada (media de 158 de 256 por capa), renumera los expertos conservados en un prefijo contiguo, recorta las filas del enrutador y escribe un `.cmf` estándar. En inferencia, el softmax del enrutador renormaliza sobre el conjunto conservado. No hay reentrenamiento: los pesos son idénticos byte a byte a los originales cuantizados.

La calibración se realizó sobre código fuente con predominio de Rust. El autor advierte explícitamente que la calidad fuera de la tarea calibrada se degrada por diseño, ya que la prosa enruta hacia expertos que ya no existen.

## Capacidades

- Generación de código en múltiples lenguajes (calibrado principalmente con Rust).
- Razonamiento y resolución de problemas de programación.
- Modo chat con plantilla de conversación y tokenizador embebidos en el archivo CMF.
- Ejecución mediante API compatible con OpenAI (`cortiq serve`).
- Soporte de contexto largo mediante `--o1 all`, que convierte las 10 capas de atención softmax en un operador de streaming de memoria constante (KV+state a 4K de contexto: de 238 MB a 83 MB).
- Aceleración por GPU con CUDA, Vulkan, DX12 y Metal (arbitraje Metal/CPU por operación en Apple Silicon).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente de programación en local: el modelo cabe en un equipo de 24 GB y ofrece 149 tok/s en una RTX A5000, lo que permite usarlo como copiloto de código sin conexión a servicios externos.
- Generación de funciones y pruebas unitarias: el modelo responde a prompts directos como la escritura de funciones (por ejemplo, comprobar si un número es primo) con la plantilla de chat embebida.
- Integración en pipelines de desarrollo: mediante `cortiq serve` se expone una API compatible con OpenAI que puede conectarse a herramientas existentes de autocompletado o revisión de código.
- Despliegue en portátiles Apple Silicon: en un MacBook M4 de 24 GB decodifica a 13,7 tok/s y procesa prompts a 20 tok/s, adecuado para uso interactivo en movilidad.
- Servicio de autocompletado con contexto largo: la opción `--o1 all` reduce el consumo de KV a 83 MB en contexto de 4K, lo que facilita mantener sesiones largas de edición de código.
- Evaluación e investigación sobre poda de MoE: el pipeline `moe-defrag` y las estadísticas de enrutamiento permiten reproducir el experimento y estudiar el comportamiento condicional a la tarea de los expertos.
- Inferencia en entornos sin Python ni CUDA: el runtime `cortiq` en Rust permite ejecutar el modelo en sistemas donde no se quiere instalar PyTorch.

## Benchmarks y rendimiento

| Metrica | Modelo completo q4t (19,6 GB) | Este archivo CMF (12,7 GB) |
|---|---|---|
| Perplejidad en código (held-out) | 5,058 | 5,198 (+2,8 %) |
| Decodificación, M4 24 GB | 7,6 tok/s | 13,7 tok/s (×1,8) |
| Prefill, M4 24 GB | 6,1 tok/s | 20,0 tok/s (×3,3) |

Rendimiento en NVIDIA RTX A5000 (24 GB, CUDA, cortiq 0.8.96):

| Modo | Velocidad |
|---|---|
| Decodificación | 148,7–149,5 tok/s |
| Prompt de 4096 tokens | 2450 tok/s (primer token en 1,67 s) |
| Decodificación tras prompt de 4096 tokens | 141,2 tok/s |
| Decodificación con Vulkan | 56,6–57,3 tok/s |
| Prompt de 4096 tokens con Vulkan | 90 tok/s (primer token en 45,6 s) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo ocupa 12,7 GB; cabe en equipos de 24 GB (MacBook M4, RTX A5000, RTX 4090).
- GPU recomendadas: RTX A5000 24 GB (149 tok/s con CUDA), RTX 5090 (la variante de modelo completo alcanza 32,8 tok/s frente a 14,4 tok/s en CPU de 32 núcleos), Apple Silicon con Metal.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más; en equipos con menos memoria no se documenta.
- Opciones de despliegue: `cortiq` (CLI y servidor con API compatible con OpenAI), con backends CUDA (`cargo install cortiq-cli --features cuda`), Vulkan, DX12 y Metal. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 1,67 s para un prompt de 4096 tokens en RTX A5000 con CUDA; 45,6 s con Vulkan en la misma tarjeta. En M4 de 24 GB, 13,7 tok/s de decodificación y 20 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KAT-Coder-V2.5-CMF (este) | 34,7B totales, ~3B activos | No disponible | 149 tok/s en A5000; ppl 5,198 en código | Apache 2.0 | Hugging Face, formato CMF |
| Kwaipilot/KAT-Coder-V2.5-Dev (completo q4t) | 34,7B totales, ~3B activos | No disponible | 7,6 tok/s en M4 24 GB; ppl 5,058 | Apache 2.0 | Hugging Face |
| Kwaipilot/KAT-Coder-V2.5-Dev (original) | 34,7B totales, ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estricta en código: la poda se calibró con código Rust y la calidad en prosa o tareas generales se degrada por diseño, ya que el enrutador dirige esas entradas a expertos eliminados.
- Aumento de perplejidad del 2,8 % en código respecto al modelo completo cuantizado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; aplican los riesgos habituales de los modelos de código.
- Idiomas soportados: no disponibles; la calibración se hizo sobre código, no sobre lenguajes naturales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es Kwaipilot/KAT-Coder-V2.5-Dev y conviene verificar sus términos.
- El modelo requiere el runtime `cortiq`; no hay pesos en safetensors ni GGUF en este repositorio.
- La ventaja de velocidad solo se materializa en equipos donde el modelo completo no cabe en memoria; con RAM abundante la decodificación es similar y la ganancia se limita a los 7 GB de ahorro.
- La poda es irreversible en el archivo distribuido: no se pueden recuperar los expertos eliminados sin volver al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/KAT-Coder-V2.5-CMF
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Repositorio CMF: https://github.com/infosave2007/cmf
- Guía paso a paso de KAT-Coder: https://github.com/infosave2007/cmf/blob/master/docs/KAT_CODER.md
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
