# DavidOrtegit123/SwiftCoder-0.5B-RLVR

## Resumen

SwiftCoder-0.5B-RLVR es un modelo de generación de código Swift de 494 millones de parámetros (0,5B) desarrollado por DavidOrtegit123 a partir de Qwen2.5-Coder-0.5B-Instruct. El modelo se ha afinado mediante una combinación de SFT con verificación por compilador (80/20 híbrido), GRPO con el compilador Swift 6.4.3 en el bucle (RLVR, Reinforcement Learning with Verifiable Rewards) y un Model Soup que mezcla los pesos del SFT v3 (0,65) y del GRPO v3 (0,35). El resultado es un modelo compacto especializado en la generación de funciones Swift correctas sintácticamente y compilables.

La propuesta central es demostrar que un modelo sub-1B, entrenado con señales de recompensa verificables por compilador, puede superar en tareas de código Swift a modelos entre 3 y 3,4 veces más grandes (Qwen2.5-Coder-1.5B-Instruct y Qwen3-1.7B) en pass@1 y tasa de compilación sobre dos benchmarks retenidos: MacPaw SwiftEval-25 y MultiPL-E humaneval-swift. Emplea arquitectura transformer Qwen2 con 494 millones de parámetros, contexto heredado del modelo base y licencia Apache 2.0.

El modelo es relevante para quienes necesitan generación de código Swift en local con requisitos de hardware mínimos (955 MB en bf16, 276 MB en MLX 4-bit) y latencias superiores a 150 tokens por segundo en Apple Silicon. Está orientado a un único idioma de programación (Swift) y un único idioma natural de interacción (inglés).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de Qwen2.5-Coder-0.5B-Instruct) |
| Parámetros totales | 494.032.768 (0,5B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | bf16 (nativo), MLX 8-bit (8,5 bpw), MLX 4-bit (4,5 bpw) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); MLX para cuantizaciones |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parámetros. Sobre esa base se aplica un pipeline de tres fases. Primero, un SFT con un dataset híbrido 80/20 verificado por compilador: aproximadamente el 80% proviene de corpus Swift de código abierto filtrados y verificados con `swiftc -typecheck` (OpenCoder sft-stage1 y sft-stage2, Magicoder OSS-Instruct-75K, Magicoder Evol-Instruct-110K, Evol-Instruct-Code-80k), con eliminación de frameworks exclusivos de Apple y un proceso de context splitting determinista que separa declaraciones previas (protocol, enum, typealias) de la implementación objetivo para reducir errores de redeclaración. El 20% restante son 794 tareas Swift verificadas con tests unitarios ejecutados en Docker `swift:6.4`. El conjunto final de SFT v3 contiene 5.367 ejemplos de entrenamiento, 237 de validación y 1.184 problemas de RLVR.

La segunda fase es GRPO (Group Relative Policy Optimization) con el compilador Swift 6.4.3 en el bucle como recompensa verificable (RLVR), ejecutado durante 100 pasos con una proporción 40/60 de RLVR. La tercera fase es un Model Soup en el mismo basin que combina los pesos del SFT v3 y del GRPO v3 con un coeficiente alfa de 0,35 (0,65 × SFT v3 + 0,35 × GRPO v3). Todo el entrenamiento aplicó deduplicación n-gram, Jaccard y de identificadores contra cada prompt retenido. La evaluación se realizó en sandboxes Swift 6.4.3 desechables con `--network none` y flags `-swift-version 5 -Onone`.

## Capacidades

- Generación de código Swift: funciones, protocolos, genéricos, enums (incluidos `indirect enum`), conformidad con `Codable` y código compatible con Swift 6.4.
- Razonamiento orientado a corrección sintáctica y compilabilidad, reforzado mediante recompensa de compilador (RLVR).
- Generación de texto conversacional en inglés (heredado del modelo base Instruct).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés como idioma natural; el código generado es exclusivamente Swift.
- Capacidades especiales: no dispone de modo thinking, visión ni audio según la información disponible.
- Capacidad de ejecución local en dispositivos Apple (Mac y iPhone modernos) gracias a su tamaño reducido.

## Casos de uso

- Autocompletado de código Swift en el IDE: el modelo puede generar implementaciones de funciones y tipos a partir de contexto previo (protocolos, enums, typealias) gracias al entrenamiento con context splitting, lo que encaja en editores y asistentes integrados en Xcode.
- Generación de tests unitarios Swift: puede producir código de prueba compilable que se ejecute en contenedores `swift:6.4`, útil para pipelines de CI en proyectos iOS/macOS.
- Asistencia en migraciones y refactors de Swift: al estar entrenado con código Swift 6.4 verificado, puede proponer implementaciones conformes con `Codable`, genéricos y protocolos en tareas de modernización de bases de código.
- Inferencia local en dispositivos Apple: con 276 MB en MLX 4-bit y más de 150 tok/s en Apple Silicon, es viable para asistentes de código offline en Mac o iPhone sin conexión a la nube.
- Prototipado rápido de fragmentos Swift en entornos con recursos limitados: al caber en cualquier GPU de consumo y en CPU, sirve para entornos de desarrollo con hardware modesto o contenedores sin GPU.
- Generación de código en pipelines de bajo coste: su tamaño permite desplegarlo en servicios de inferencia con requisitos mínimos de VRAM, sirviendo como primer filtro de generación antes de escalar a modelos mayores.
- Educación y experimentación con RLVR: el modelo y su pipeline documentado (SFT verificado + GRPO con compilador + Model Soup) sirven como referencia reproducible para investigar recompensas verificables en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados zero-shot en sandboxes Swift 6.4.3 (`-swift-version 5 -Onone`).

| Modelo / etapa | Parámetros | SwiftEval-25 pass@1 | SwiftEval-25 pass@5 | SwiftEval-25 compile | HumanEval-Swift pass@1 | HumanEval-Swift compile |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | 8,0% | — | 12,8% | 25,3% | 50,0% |
| + SFT v3 (5.367 híbrido 80/20) | 0,5B | 12,0% | 28,0% | 23,2% | 39,9% | 74,7% |
| + GRPO v3 (100 pasos, 40/60 RLVR) | 0,5B | 11,2% | 16,0% | 28,0% | 41,1% | 79,7% |
| **+ Soup (SFT v3, GRPO v3, α=0,35) (este modelo)** | **0,5B** | **15,2%** | **32,0%** | **31,2%** | **41,8%** | **75,9%** |
| Qwen2.5-Coder-1.5B-Instruct (referencia) | 1,5B (3×) | 7,2% | — | 7,2% | 40,5% | 69,6% |
| Qwen3-1.7B off (referencia) | 1,7B (3,4×) | 11,2% | — | 15,2% | 40,5% | 67,7% |
| CodeLlama-7b-Instruct-hf (referencia) | 7B (14×) | 17,6% | 24,0% | 24,8% | 25,9% | 60,1% |
| Qwen3-4B off (referencia) | 4B (8×) | 20,0% | 24,0% | 24,0% | 55,1% | 79,8% |
| Qwen2.5-Coder-3B-Instruct (referencia) | 3B (6×) | 22,4% | 32,0% | 27,2% | 62,7% | 81,0% |
| Qwen2.5-Coder-7B-Instruct (referencia) | 7B (14×) | 35,2% | 52,0% | 40,0% | 74,1% | 93,0% |
| SwiftCoder-1.5B-RLVR (modelo hermano) | 1,5B | 17,6% | 20,0% | 29,6% | 55,1% | 82,3% |

Sensibilidad a cuantización (MLX en Apple Silicon, verificado con Docker `swift:6.4`):

| Formato | Tamaño en disco | SwiftEval-25 pass@1 | SwiftEval-25 compile | HumanEval-Swift pass@1 | HumanEval-Swift compile |
|---|---:|---:|---:|---:|---:|
| bf16 | 955 MB | 15,2% | 31,2% | 41,8% | 75,9% |
| MLX 8-bit (8,5 bpw) | 523 MB | 8,8% | 22,4% | 40,5% | 77,2% |
| MLX 4-bit (4,5 bpw) | 276 MB | 7,2% | 19,2% | 33,5% | 70,3% |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en bf16 (955 MB de pesos), aproximadamente 523 MB en MLX 8-bit y 276 MB en MLX 4-bit.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de memoria; funciona también en CPU. No requiere A100 ni H100.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y en cualquier Apple Silicon (Mac e iPhone modernos).
- Opciones de despliegue: transformers (safetensors), MLX en Apple Silicon, text-generation-inference (tag `text-generation-inference` en el repo) y endpoints compatibles (tag `endpoints_compatible`). Para llama.cpp, Ollama o vLLM no se especifica soporte en la información disponible.
- Latencia y throughput: aproximadamente 150 o más tokens por segundo en Apple Silicon según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | SwiftEval-25 pass@1 | HumanEval-Swift pass@1 | HumanEval-Swift compile | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| SwiftCoder-0.5B-RLVR | 0,5B | 15,2% | 41,8% | 75,9% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 7,2% | 40,5% | 69,6% | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | 11,2% | 40,5% | 67,7% | Apache 2.0 | Hugging Face |
| SwiftCoder-1.5B-RLVR (hermano) | 1,5B | 17,6% | 55,1% | 82,3% | Apache 2.0 | Hugging Face |

Frente a los modelos de propósito general de mayor tamaño, SwiftCoder-0.5B-RLVR supera a Qwen2.5-Coder-1.5B-Instruct y Qwen3-1.7B en todas las métricas Swift evaluadas, y queda por debajo de su modelo hermano de 1,5B en HumanEval-Swift (55,1% frente a 41,8%) aunque lo supera ligeramente en SwiftEval-25 compile (31,2% frente a 29,6%).

## Limitaciones y advertencias

- Especialización estrecha: solo genera código Swift y solo comprende instrucciones en inglés; no es un modelo de propósito general.
- Riesgo de alucinación: como todo modelo generativo, puede producir APIs inexistentes o código que no compile; la tasa de compilación en SwiftEval-25 es del 31,2%, por lo que una mayoría de generaciones no compila sin corrección.
- Precisión limitada por tamaño: en pass@1 sobre SwiftEval-25 alcanza el 15,2%, insuficiente para generación autónoma sin verificación humana o de compilador.
- Sensibilidad a cuantización: en MLX 4-bit el rendimiento cae notablemente (7,2% en SwiftEval-25 frente a 15,2% en bf16); se recomienda bf16 o 8-bit para mantener calidad.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen2.5-Coder hereda los sesgos del corpus original.
- Limitaciones de contexto: la longitud de contexto no está documentada en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-0.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es individual; conviene validar los resultados de forma independiente antes de usarlo en producción.
- Datos de benchmarks: todos los resultados proceden del autor del modelo y no se han replicado de forma independiente según la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DavidOrtegit123/SwiftCoder-0.5B-RLVR
- Modelo hermano SwiftCoder-1.5B-RLVR: https://huggingface.co/DavidOrtegit123/SwiftCoder-1.5B-RLVR
- Modelo base Qwen2.5-Coder-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Dataset OpenCoder sft-stage1: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage1
- Dataset OpenCoder sft-stage2: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
- Dataset Magicoder OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset Magicoder Evol-Instruct-110K: https://huggingface.co/datasets/ise-uiuc/Magicoder-Evol-Instruct-110K
- Dataset Evol-Instruct-Code-80k-v1: https://huggingface.co/datasets/nickrosh/Evol-Instruct-Code-80k-v1
- Dataset MultiPL-E (mbpp-swift): https://huggingface.co/datasets/nuprl/MultiPL-E
