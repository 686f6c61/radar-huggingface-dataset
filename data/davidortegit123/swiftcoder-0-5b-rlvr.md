# DavidOrtegit123/SwiftCoder-0.5B-RLVR

## Resumen

SwiftCoder-0.5B-RLVR es un modelo de generacion de codigo en Swift de 494 millones de parametros (etiquetado como 0.5B), desarrollado por DavidOrtegit123 como un fine-tuning de Qwen/Qwen2.5-Coder-0.5B-Instruct. El modelo se entrena en tres fases: un SFT hibrido 80/20 con datos verificados por compilador, un proceso de GRPO (RLVR) con el compilador Swift 6.4.3 en el bucle de recompensa, y un Model Soup que combina los pesos del SFT v3 (0.65) y del GRPO v3 (0.35) con alpha=0.35.

El objetivo es especializar un modelo sub-1B en generacion de codigo Swift, un nicho con pocos modelos dedicados y donde los modelos generalistas pequenos rinden mal. La propuesta es relevante porque demuestra que un modelo de menos de 1 GB en bf16 puede alcanzar tasas de compilacion y de acierto competitivas con modelos 3 a 14 veces mas grandes en tareas de Swift, y porque el pipeline de RLVR con compilador en el bucle es replicable para otros lenguajes.

El modelo se distribuye bajo licencia Apache 2.0, soporta unicamente ingles como idioma declarado y esta orientado a generacion de codigo conversacional y zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning de Qwen2.5-Coder-0.5B-Instruct |
| Parametros totales | 494.032.768 (0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-Coder-0.5B-Instruct) |
| Tipos de cuantizacion | bf16 (referencia), MLX 8-bit, MLX 4-bit |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); cuantizaciones MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494 millones de parametros. El entrenamiento se estructura en tres etapas documentadas: primero un SFT hibrido 80/20 sobre 5.367 ejemplos verificados por compilador (SFT v3), tras versiones previas con 1.068 y 1.975 ejemplos verificados; despues un GRPO (Group Relative Policy Optimization) de 100 pasos con una proporcion 40/60 de RLVR, donde el compilador Swift 6.4.3 actua como verificador en el bucle de recompensa; y finalmente un Model Soup en el mismo basin que combina los pesos del SFT v3 (peso 0.65) y del GRPO v3 (peso 0.35) con alpha=0.35.

La innovacion principal es el uso de RLVR (Reinforcement Learning with Verifiable Rewards) con un compilador real como recompensa, lo que penaliza la generacion de codigo que no compila y favorece soluciones correctas sintacticamente. El autor documenta una auditoria de solapamiento con HumanEval-Swift que detecto 38 de 158 tareas con coincidencias directas en los datos de entrenamiento v3 (84 contando variantes modificadas), por lo que las cifras de benchmark deben interpretarse como mediciones historicas sobre conjuntos publicos y no como ganancias en tareas no vistas.

## Capacidades

- Generacion de codigo en Swift, con enfasis en funciones y soluciones a problemas tipo HumanEval-Swift y SwiftEval-25.
- Generacion de texto conversacional y respuesta a instrucciones en ingles (fine-tuning sobre un modelo Instruct).
- Razonamiento de codigo en un solo paso (zero-shot), sin ejemplos en contexto segun el protocolo de evaluacion del autor.
- Capacidad de producir codigo que compila con Swift 6.4.3 en modo `-swift-version 5 -Onone` (tasa de compilacion del 75.9% en HumanEval-Swift y 31.2% en SwiftEval-25).
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: limitadas al ingles como idioma declarado; el codigo generado es Swift.
- Modo thinking: no disponible.

## Casos de uso

- Autocompletado y generacion de funciones Swift en editores: el modelo cabe en menos de 1 GB en bf16 y puede ejecutarse localmente en Apple Silicon a ~150+ tokens/s, lo que permite integrarlo en plugins de IDE para sugerencias de codigo Swift con baja latencia.
- Generacion de tests unitarios en Swift: dado un fragmento de codigo, el modelo puede proponer pruebas XCTest que compilen, aprovechando la tasa de compilacion del 75.9% en HumanEval-Swift.
- Asistente de refactorizacion en proyectos Swift pequenos: el modelo responde a instrucciones en ingles sobre cambios de codigo y puede usarse en un flujo conversacional de un solo turno para reescribir funciones.
- Prototipado rapido de utilidades Swift en entornos con recursos limitados: al ocupar 276 MB en MLX 4-bit, es viable en dispositivos con poca memoria (iPhone moderno, Mac con 8 GB) para generar scripts y utilidades de linea de comandos.
- Pipeline de evaluacion y benchmarking de RLVR: el modelo sirve como referencia reproducible para investigar GRPO con compilador en el bucle en lenguajes con verificador determinista, comparando checkpoints intermedios (SFT v1/v2/v3, GRPO v2/v3, Soup).
- Generacion de codigo en entornos air-gapped o sin red: el modelo puede desplegarse con transformers o llama.cpp en local sin dependencias externas, util para entornos con restricciones de conectividad donde se necesita asistencia de codigo Swift.
- Fine-tuning adicional como base para tareas Swift especificas: al ser un checkpoint de 0.5B con licencia Apache 2.0, es una base barata para ajustes con LoRA en dominios concretos (por ejemplo, SwiftUI o Vapor) sin requerir GPUs de gran memoria.

## Benchmarks y rendimiento

Los resultados son mediciones historicas full-set con Swift 6.4.3 en Google Colab (runner Linux-local) y con el caveat de solapamiento con HumanEval-Swift descrito por el autor. Las diferencias entre parentesis son respecto al modelo base y no estiman mejora en tareas no vistas.

| Modelo / Etapa | Parametros | SwiftEval-25 pass@1 | SwiftEval-25 pass@5 | SwiftEval-25 compile | HumanEval-Swift pass@1 | HumanEval-Swift compile |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-0.8B (baseline, off) | 0.8B | 0.0% | — | 4.0% | 9.5% | 38.6% |
| Qwen/Qwen3-0.6B (baseline, off) | 0.6B | 0.0% | — | 7.2% | 13.9% | 40.5% |
| Qwen/Qwen3-0.6B (baseline, on) | 0.6B | 3.2% | — | 5.6% | 13.9% | 22.1% |
| Qwen/Qwen2.5-Coder-0.5B-Instruct (base) | 0.5B | 8.0% | — | 12.8% | 25.3% | 50.0% |
| + SFT v1 (1.068 verificados) | 0.5B | 8.0% | 8.0% | 13.6% | 30.4% (+5.1) | 63.9% (+13.9) |
| + SFT v2 (1.975 verificados, context-split) | 0.5B | 12.0% | 16.0% | 16.0% | 33.5% (+8.2) | 65.2% (+15.2) |
| + GRPO v2 (RL desbalanceado) | 0.5B | 6.4% | 8.0% | 18.4% | 39.2% (+13.9) | 73.4% (+23.4) |
| + SFT v3 (5.367 80/20 hibrido) | 0.5B | 12.0% | 28.0% | 23.2% | 39.9% (+14.6) | 74.7% (+24.7) |
| + GRPO v3 (100 pasos, 40/60 RLVR) | 0.5B | 11.2% | 16.0% | 28.0% | 41.1% (+15.8) | 79.7% (+29.7) |
| + Soup(SFT v3, GRPO v3, alpha=0.35) (este modelo) | 0.5B | 15.2% (+7.2) | 32.0% (8/25) | 31.2% (+18.4) | 41.8% (+16.5) | 75.9% (+25.9) |
| Ref: Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B (3x) | 7.2% | — | 7.2% | 40.5% | 69.6% |
| Ref: Qwen/Qwen3-1.7B (off) | 1.7B (3.4x) | 11.2% | — | 15.2% | 40.5% | 67.7% |
| Ref: codellama/CodeLlama-7b-Instruct-hf | 7B (14x) | 17.6% | 24.0% | 24.8% | 25.9% | 60.1% |
| Ref: Qwen/Qwen3-4B (off) | 4B (8x) | 20.0% | 24.0% | 24.0% | 55.1% | 79.7% |
| Ref: Qwen/Qwen2.5-Coder-3B-Instruct | 3B (6x) | 22.4% | 32.0% | 27.2% | 62.7% | 81.0% |
| Ref: Qwen/Qwen2.5-Coder-7B-Instruct | 7B (14x) | 35.2% | 52.0% | 40.0% | 74.1% | 93.0% |
| Hermana: SwiftCoder-1.5B-RLVR | 1.5B | 17.6% | 20.0% | 29.6% | 55.1% | 82.3% |

Sensibilidad a cuantizacion (MLX, Apple Silicon, Docker swift:6.4, Swift 6.4.2, sin red):

| Formato | Tamano en disco | SwiftEval-25 pass@1 | SwiftEval-25 compile | HumanEval-Swift pass@1 | HumanEval-Swift compile |
|---|---:|---:|---:|---:|---:|
| bf16 (este repo) | 955 MB | 15.2% (32.0% pass@5) | 31.2% | 41.8% | 75.9% |
| MLX 8-bit | 523 MB | no disponible | no disponible | no disponible | no disponible |
| MLX 4-bit | 276 MB | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en bf16 (955 MB en disco), aproximadamente 523 MB en MLX 8-bit y 276 MB en MLX 4-bit.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; el modelo cabe en GPUs integradas y en Apple Silicon (serie M) con margen amplio.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), llama.cpp/GGUF (no confirmado en la model card), Ollama (no confirmado), MLX en Apple Silicon.
- Latencia y throughput estimados: ~150+ tokens/s en Apple Silicon segun la model card; el resto de configuraciones no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SwiftEval-25 pass@1 | HumanEval-Swift pass@1 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| SwiftCoder-0.5B-RLVR (este) | 0.5B | no disponible | 15.2% | 41.8% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0.5B | no disponible | 8.0% | 25.3% | Apache 2.0 | Hugging Face |
| SwiftCoder-1.5B-RLVR (hermana) | 1.5B | no disponible | 17.6% | 55.1% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible | 7.2% | 40.5% | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (off) | 1.7B | no disponible | 11.2% | 40.5% | Apache 2.0 | Hugging Face |
| CodeLlama-7b-Instruct-hf | 7B | no disponible | 17.6% | 25.9% | Llama 2 custom | Hugging Face |

## Limitaciones y advertencias

- Solapamiento con benchmarks: la auditoria del autor detecto 38 de 158 tareas de HumanEval-Swift con coincidencias directas en los datos de entrenamiento v3 (84 contando variantes modificadas). Las cifras de HumanEval-Swift y SwiftEval-25 no deben interpretarse como rendimiento en tareas no vistas.
- El checkpoint bf16 paso 66 de 158 tareas (41.8%) en HumanEval-Swift; el autor indica que faltan resultados por tarea en bf16 para reportar rendimiento filtrado o una mejora emparejada frente al modelo base.
- Riesgo de alucinacion en APIs de Swift y librerias: al ser un modelo de 0.5B, la generacion de codigo que compila no garantiza correccion semantica ni uso correcto de APIs; la tasa de compilacion del 75.9% en HumanEval-Swift deja un 24.1% de codigo que no compila.
- Idioma: solo ingles declarado; no hay soporte documentado de otros idiomas naturales.
- Contexto: la longitud de contexto no esta documentada en la model card; se hereda del modelo base y no se ha verificado en el fine-tuning.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-Coder-0.5B-Instruct tiene su propia licencia Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Uso en produccion: el autor advierte explicitamente que las tablas son mediciones historicas y no afirman superioridad sobre modelos mas grandes ni ganancias independientes en held-out.
- Desbalance en RL: la etapa GRPO v2 con RL desbalanceado degradó SwiftEval-25 pass@1 de 12.0% a 6.4%, lo que muestra sensibilidad del pipeline a la configuracion de RL.
- El modelo esta orientado a Swift; su utilidad en otros lenguajes no esta evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/DavidOrtegit123/SwiftCoder-0.5B-RLVR
- Modelo hermano SwiftCoder-1.5B-RLVR: https://huggingface.co/DavidOrtegit123/SwiftCoder-1.5B-RLVR
- Modelo base Qwen2.5-Coder-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Benchmarks referenciados en la model card: MacPaw SwiftEval-25 y MultiPL-E `humaneval-swift` (enlaces no disponibles en la informacion proporcionada)
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
