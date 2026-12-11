# DavidOrtegit123/SwiftCoder-1.5B-RLVR

## Resumen

SwiftCoder-1.5B-RLVR es un modelo de generación de código en Swift desarrollado por DavidOrtegit123, construido a partir de Qwen2.5-Coder-1.5B-Instruct mediante un pipeline de tres etapas: fine-tuning supervisado completo en bf16 sobre un corpus verificado por compilador, aprendizaje por refuerzo con GRPO (RLVR) usando el compilador Swift 6.4.3 en el bucle, y una interpolación de pesos tipo Model Soup entre ambos checkpoints.

El modelo resuelve el problema de la baja tasa de compilación y corrección funcional de los modelos generalistas en un lenguaje de nicho como Swift, donde los datos de entrenamiento público son escasos en comparación con Python o JavaScript. Con 1.540 millones de parámetros, consigue mejoras de +14,6 puntos porcentuales en HumanEval-Swift y multiplica por 2,44 el pass@1 en SwiftEval-25 respecto a su base.

Es relevante porque demuestra que un modelo pequeño (1,5B) puede igualar a modelos 2,6 veces mayores como Qwen3-4B en HumanEval-Swift y superar a CodeLlama-7B-Instruct por 29,2 puntos, con licencia Apache 2.0 y un coste de despliegue muy contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, dense) |
| Parametros totales | 1.540 millones (1.5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar y RoPE. El entrenamiento se realizó en cuatro fases. Primero, un dataset híbrido verificado por compilador de 5.367 ejemplos de entrenamiento SFT, 237 de validación y 1.184 problemas de RLVR: aproximadamente el 80% proviene de corpus Swift de código abierto (OpenCoder, Magicoder OSS, Evol-Instruct-Code-80k, mbpp-swift) filtrados por imports exclusivos de Apple, deduplicación HeldOutDedup y verificación con swiftc, mientras que el 20% restante son tareas con tests unitarios ejecutadas en Docker swift:6.4 (303 tareas de contexto, protocolos, genéricos, Codable, property wrappers y concurrencia; 491 tareas algorítmicas).

Segundo, un SFT completo en bf16 con enmascaramiento de pérdida solo en el asistente, learning rate 1.5e-5 con schedule coseno, batch efectivo de 32 y 3 épocas, seleccionando el checkpoint con mejor pérdida de validación (0.3590 en la época 2). Tercero, GRPO estratificado con el compilador en el bucle: 100 pasos, 5 prompts por paso, G=8 rollouts (4.000 rollouts verificados con swiftc y tests), lr 8e-6, kl_beta 0.02, ppo_epochs 2 y modelo de referencia congelado offloaded a CPU. El muestreo estratificado 40/60 garantiza 2 tareas de contexto y 3 algorítmicas por paso, con función de recompensa escalonada (+1.0 compila y pasa tests, +0.15 solo compila, 0.0 error de compilación, -0.15 código vacío, -0.25 redeclaración de tipos del contexto). Cuarto, un Model Soup con interpolación lineal de pesos en float32 convertida a bf16: 0.70 × SFT + 0.30 × GRPO, seleccionado tras un barrido de α ∈ {0.20, 0.30, 0.35, 0.50}.

## Capacidades

- Generación de código Swift idiomático, incluyendo protocolos, genéricos, enums, Codable, property wrappers y concurrencia.
- Razonamiento de código con contexto parcial: resolución de tareas donde se proporciona código preexistente y se pide completarlo sin redeclarar tipos.
- Generación de tests unitarios y reparación automática de errores de compilación en una o varias líneas.
- Generación de texto general heredada del modelo base Qwen2.5-Coder.
- Soporte multilingüe limitado: la model card declara únicamente inglés, aunque al derivar de Qwen2.5-Coder conserva cierta competencia en otros lenguajes naturales no garantizada.
- No se documenta soporte explícito de tool calling ni de function calling en la información proporcionada.
- No se documenta modo de razonamiento extendido (thinking mode), visión ni audio.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible) y con la librería transformers.

## Casos de uso

- Autocompletado de código Swift en IDE: el modelo puede integrarse en extensiones de Xcode o VS Code para sugerir completaciones de funciones, protocolos y tipos, aprovechando su entrenamiento específico en contexto parcial y su alta tasa de compilación (82,3% en HumanEval-Swift) para reducir errores de sintaxis en el editor.
- Generación de tests unitarios en Swift: dado un fragmento de código existente, el modelo produce tests XCTest plausibles, útil en pipelines de CI para aumentar cobertura sin escribir tests manualmente.
- Migración de código a Swift: conversión de fragmentos de otros lenguajes a Swift con verificación posterior por compilador, adecuado por su familiaridad con APIs de Apple y patrones idiomáticos.
- Asistente de reparación de errores de compilación: el modelo se entrenó con auto-reparación de errores de compilador y aserciones, por lo que puede recibir un mensaje de error de swiftc y proponer una corrección concreta.
- Generación de código para aplicaciones iOS y macOS: tareas de Codable, property wrappers y concurrencia estructurada (async/await, actores) están representadas explícitamente en el dataset de entrenamiento.
- Servicio de generación de código de bajo coste: con 1,5B parámetros puede desplegarse en una sola GPU consumer o incluso en CPU con cuantización, lo que permite ofrecer generación de código Swift como API interna a un coste muy inferior al de modelos de 7B o superiores.
- Filtrado y evaluación de candidatos en pipelines de síntesis de datos: el modelo puede generar múltiples soluciones Swift y usarse como generador barato dentro de un bucle de RLVR o de destilación, filtrando por compilación con swiftc.

## Benchmarks y rendimiento

Evaluación zero-shot en sandboxes Swift 6.4.3 con `--network none`, flags `-swift-version 5 -Onone`.

| Modelo / etapa | Parametros | SwiftEval-25 pass@1 | SwiftEval-25 pass@5 | SwiftEval-25 compile | HumanEval-Swift pass@1 | HumanEval-Swift compile |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | 7.2% | — | 7.2% | 40.5% | 69.6% |
| + SFT completo bf16 | 1.5B | 17.6% | 28.0% | 28.8% | 48.7% | 82.3% |
| + GRPO estratificado 40/60 | 1.5B | 17.6% | 32.0% | 29.6% | 50.0% | 80.4% |
| + Soup α=0.20 | 1.5B | 17.6% | 28.0% | 27.2% | 51.9% | 81.0% |
| **+ Soup α=0.30 (este repo)** | **1.5B** | **17.6%** | 20.0% | **29.6%** | **55.1%** | **82.3%** |
| + Soup α=0.35 | 1.5B | 17.6% | 28.0% | 31.2% | 54.4% | 82.9% |
| + Soup α=0.50 | 1.5B | 16.0% | 20.0% | 30.4% | 51.9% | 77.2% |
| SwiftCoder-0.5B-RLVR (hermano) | 0.5B | 15.2% | 32.0% | 31.2% | 41.8% | 75.9% |
| Qwen3-1.7B (thinking off) | 1.7B | 11.2% | — | 15.2% | 40.5% | 67.7% |
| CodeLlama-7b-Instruct-hf | 7B | 17.6% | 24.0% | 24.8% | 25.9% | 60.1% |
| Qwen3-4B (thinking off) | 4B | 20.0% | 24.0% | 24.0% | 55.1% | 79.8% |
| Qwen2.5-Coder-3B-Instruct | 3B | 22.4% | 32.0% | 27.2% | 62.7% | 81.0% |
| Qwen2.5-Coder-7B-Instruct | 7B | 35.2% | 52.0% | 40.0% | 74.1% | 93.0% |

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 5-7 GB para contexto moderado.
- Cuantizado a 8 bits: alrededor de 1,6 GB de pesos; a 4 bits: alrededor de 1 GB, aunque la model card no publica versiones GGUF ni cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para inferencia en bf16; A100 o H100 no son necesarias para un modelo de este tamaño.
- Cabe holgadamente en GPU consumer: sí, incluso en GPUs de gama media y en placas integradas con suficiente memoria unificada.
- Opciones de despliegue: transformers (formato nativo), vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF a partir de los pesos safetensors. El tag endpoints_compatible indica compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval-Swift pass@1 | SwiftEval-25 pass@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| SwiftCoder-1.5B-RLVR | 1.5B | no disponible | 55.1% | 17.6% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible | 40.5% | 7.2% | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4B | no disponible | 55.1% | 20.0% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | no disponible | 62.7% | 22.4% | Apache 2.0 | Hugging Face |
| CodeLlama-7b-Instruct | 7B | no disponible | 25.9% | 17.6% | Llama 2 custom | Hugging Face |

SwiftCoder-1.5B-RLVR iguala a Qwen3-4B en HumanEval-Swift con 2,6 veces menos parámetros y supera su tasa de compilación (82,3% frente a 79,8%). Frente a Qwen2.5-Coder-3B-Instruct queda por debajo en pass@1 (55,1% frente a 62,7%) pero por encima en compilación en ambos benchmarks. La ventaja sobre CodeLlama-7b-Instruct es de 29,2 puntos en HumanEval-Swift con 4,6 veces menos parámetros.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está optimizado para Swift y su uso en otros lenguajes de programación puede degradar respecto al modelo base.
- Idioma natural limitado al inglés según la model card; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación de APIs: puede generar llamadas a frameworks de Apple con firmas incorrectas o inexistentes, especialmente en APIs poco representadas en el corpus.
- Sesgos heredados del corpus de código abierto (OpenCoder, Magicoder, Evol-Instruct) y del modelo base Qwen2.5-Coder, no auditados de forma independiente.
- Tamaño reducido: en tareas algorítmicas complejas o de razonamiento multi-paso queda por debajo de modelos de 3B y 7B (SwiftEval-25 17,6% frente a 22,4% y 35,2%).
- Pass@5 en SwiftEval-25 con la configuración α=0.30 es solo del 20,0%, inferior al 32,0% del checkpoint GRPO puro y al 28,0% del SFT; la elección de α=0.30 prioriza pass@1 y compilación a costa de diversidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación externa de la comunidad.
- No se han publicado cuantizaciones oficiales ni versiones GGUF; el despliegue eficiente en CPU requiere generarlas a partir de los pesos safetensors.
- La evaluación se realizó con `-swift-version 5 -Onone`; el comportamiento con optimizaciones activas o versiones futuras de Swift no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidOrtegit123/SwiftCoder-1.5B-RLVR
- Modelo hermano de 0,5B: https://huggingface.co/DavidOrtegit123/SwiftCoder-0.5B-RLVR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
