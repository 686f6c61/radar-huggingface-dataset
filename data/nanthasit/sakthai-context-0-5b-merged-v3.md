# Nanthasit/sakthai-context-0.5b-merged-v3

## Resumen

SakThai Context 0.5B Merged (v3) es un ajuste fino del modelo Qwen2.5-0.5B-Instruct, desarrollado por el autor independiente Nanthasit (conocido como Beer) como parte de la familia SakThai. El modelo está especializado en generación de texto conversacional con soporte de tool calling y function calling, con especial énfasis en el idioma tailandés, manteniendo también capacidades en inglés. El modelo se distribuye como pesos completos ya fusionados (merged), sin necesidad de cargar adaptadores LoRA en tiempo de inferencia.

Con aproximadamente 494 millones de parámetros, este modelo está diseñado para despliegues en entornos con recursos muy limitados, como microservicios de baja latencia, robótica en el borde, bucles de agentes locales o instancias serverless con CPU o GPU de gama baja. Fue entrenado mediante QLoRA en 4 bits con rsLoRA sobre el dataset Nanthasit/sakthai-combined-v12, que contiene 7.437 ejemplos de diálogos multi-turno de function calling.

Es relevante señalar que la propia model card marca este release como obsoleto y desaconseja su uso en producción: en benchmarks verificados de diciembre de 2026, este modelo obtuvo solo un 0,3% de acierto estricto en sakthai-bench-v2. El autor recomienda migrar a versiones posteriores de la familia (v4, v8 o modelos de 1.5B y 3B) para aplicaciones reales de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder-only, 24 capas, 14 cabezas de atención, dimensión oculta 896) |
| Parametros totales | 494.032.768 (~490 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32k (entrenado con secuencias densas multi-turno de 512 tokens) |
| Tipos de cuantizacion | No disponible en la model card; compatible con GGUF, ONNX y cuantizaciones estándar de llama.cpp |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (model.safetensors, ~988 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con 24 capas, 14 cabezas de atención y una dimensión oculta de 896. Sobre esta base se aplicó un ajuste fino supervisado (SFT) mediante QLoRA en 4 bits con NF4 y rsLoRA (r=16, α=32) en todas las capas lineales, cuyos pesos se fusionaron posteriormente en el modelo base para eliminar la sobrecarga de adaptadores en inferencia.

El entrenamiento utilizó el dataset Nanthasit/sakthai-combined-v12, compuesto por 7.437 diálogos multi-turno de function calling, con secuencias densas de 512 tokens. La model card reporta una pérdida de validación de 0,0930 y una precisión media de token del 97,53%. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto conversacional en tailandés e inglés con formato ChatML.
- Soporte de tool calling y function calling estructurado, incluyendo definiciones complejas de herramientas y múltiples declaraciones de funciones.
- Conversaciones multi-turno con contexto de hasta 32k tokens (aunque entrenado con secuencias de 512).
- Capacidad de agente y razonamiento multi-paso en bucles locales de herramientas.
- Prompts de sistema bilingües tailandés/inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Agentes locales en el borde: el modelo cabe en menos de 1 GB de VRAM y puede ejecutar bucles de agente con tool calling en dispositivos con recursos limitados, como Raspberry Pi o GPUs integradas, gestionando conversaciones multi-turno con contexto de hasta 32k tokens.
- Microservicios de atención al cliente en tailandés: puede gestionar conversaciones multi-turno bilingües con llamadas a funciones para consultar bases de datos o APIs internas, aprovechando su entrenamiento específico en function calling en tailandés.
- Enrutamiento de intenciones y selección de herramientas: en pipelines de agentes, el modelo puede decidir qué función invocar a partir de definiciones estructuradas, aunque su fiabilidad en producción está muy limitada según los benchmarks del propio autor.
- Prototipado rápido de asistentes conversacionales: por su tamaño reducido y licencia Apache 2.0, es adecuado para experimentación y pruebas de concepto en entornos de desarrollo sin GPU dedicada.
- Inferencia en CPU para instancias serverless: con pesos de ~988 MB en safetensors y compatibilidad con ONNX y llama.cpp, puede desplegarse en contenedores serverless de bajo coste para tareas de clasificación o generación breve.
- Educación e investigación sobre fine-tuning: sirve como ejemplo reproducible de un pipeline QLoRA + rsLoRA fusionado sobre Qwen2.5-0.5B, útil para estudiar técnicas de ajuste eficiente en modelos pequeños.

## Benchmarks y rendimiento

La model card reporta los siguientes datos de entrenamiento y evaluación del propio autor:

| Metrica | Valor |
|---|---|
| Pérdida de validación | 0,0930 |
| Precisión media de token | 97,53% |
| sakthai-bench-v2 (estricto, BF16, dic 2026) | 0,3% |

El autor indica que este release ha sido superado por versiones posteriores de la familia SakThai. A modo de referencia, la model card cita los siguientes resultados de modelos más recientes de la misma familia:

| Modelo | BFCL v3 AST | bench-v2 selección |
|---|---|---|
| sakthai-context-3b-merged-v6 | 77,3% | 89,4% |
| sakthai-context-1.5b-tools-sft-v7 | 65,6% | 90,6% |
| sakthai-context-0.5b-merged-v8 | 47,6% | 84,4% |
| sakthai-context-0.5b-merged-v3 (este modelo) | No disponible | 0,3% (estricto) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 (~988 MB de pesos); aproximadamente 0,5 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en GPUs integradas y CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: vLLM, TGI (Text Generation Inference), Ollama, llama.cpp (GGUF), ONNX y runtimes móviles/edge.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v3 (este) | ~490M | 32k | 0,3% bench-v2 estricto | Apache 2.0 | Hugging Face |
| sakthai-context-0.5b-merged-v8 | ~490M | No disponible | 47,6% BFCL v3 AST / 84,4% bench-v2 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | ~490M | 32k | No disponible | Apache 2.0 | Hugging Face |
| sakthai-context-1.5b-tools-sft-v7 | ~1.5B | No disponible | 65,6% BFCL v3 AST | Apache 2.0 | Hugging Face (adaptador LoRA) |

La comparativa directa con el modelo base Qwen2.5-0.5B-Instruct no está documentada en la información disponible. Las versiones posteriores de la propia familia SakThai muestran una mejora sustancial en tool calling respecto a este release.

## Limitaciones y advertencias

- Modelo marcado como obsoleto (deprecated) por el propio autor: no se recomienda su uso en producción para tool calling.
- Rendimiento muy bajo en benchmarks verificados: 0,3% estricto en sakthai-bench-v2, lo que indica que el ajuste fino no generaliza de forma fiable.
- Riesgo elevado de alucinación en llamadas a funciones y argumentos estructurados, dado el bajo rendimiento medido.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de idioma: solo tailandés e inglés; el rendimiento en otros idiomas no está evaluado.
- Aunque el contexto nominal es de 32k, el entrenamiento se realizó con secuencias de 512 tokens, por lo que el rendimiento en contextos largos puede degradarse.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.
- Caveat para producción: el autor recomienda explícitamente migrar a sakthai-context-0.5b-merged-v8, sakthai-context-1.5b-tools-sft-v7 o sakthai-context-3b-merged-v6 según el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Adaptador LoRA v3: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Versión recomendada 0.5B v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Versión recomendada 1.5B v7: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Versión recomendada 3B v6: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset cycle-suite-v1: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
