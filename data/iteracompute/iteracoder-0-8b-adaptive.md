# IteraCompute/IteraCoder-0.8B-Adaptive

## Resumen

IteraCoder-0.8B-Adaptive es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B desarrollado por IteraCompute, orientado a tareas de ingeniería de software (SWE), generación de código y uso estructurado de herramientas (tool calling). El modelo parte de una base multimodal de aproximadamente 873 millones de parámetros y aplica un post-entrenamiento en dos etapas (LoRA SFT seguido de ORPO monolítico) para reducir el coste de razonamiento en acciones simples sin sacrificar precisión en problemas complejos.

Su propuesta diferencial es el "razonamiento adaptativo": bajo la plantilla de chat nativa de Qwen3.5 con razonamiento activado, el modelo cierra las etiquetas think de forma inmediata en invocaciones de herramientas de un solo paso, mientras mantiene un razonamiento estructurado en corrección de bugs y problemas algorítmicos. Según el autor, esto reduce el número medio de tokens de razonamiento un 26,4% en el conjunto de evaluación y un 32,8% en tareas directas.

El modelo conserva de forma bit-exacta el codificador visual (`model.visual.*`) y la cabeza de decodificación especulativa Multi-Token Prediction (`mtp.*`) del modelo base, algo que el autor destaca frente a exportaciones estándar de `merge_and_unload()`. Se distribuye bajo licencia Apache-2.0 en tres variantes: BF16, NVFP4 y MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con codificador visual y cabeza MTP de decodificacion especulativa |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM; valor nativo del base no confirmado) |
| Tipos de cuantizacion | BF16 (referencia), NVFP4 (group_size=16), OCP MXFP4 (group_size=32) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (488 tensores, 1,63 GiB en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text con un codificador visual de 153 tensores (`model.visual.*`) y una cabeza de decodificación especulativa Multi-Token Prediction de 15 tensores (`mtp.*`). El ajuste fino se aplicó mediante LoRA con rango 32 y alpha 64, exclusivamente sobre las 150 proyecciones del backbone de lenguaje, y los deltas se fusionaron directamente sobre los shards de safetensors en lugar de usar el flujo estándar de `merge_and_unload().save_pretrained()`, que según el autor elimina silenciosamente los pesos `mtp.*` no instanciados.

El entrenamiento se realizó en dos etapas sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO: primero un SFT con 1199 ventanas y después un ORPO monolítico con 505 pares contrastivos orientados a eficiencia de longitud. El punto de partida fue el commit `2fc06364715b967f1860aea9cf38778875588b17` de Qwen/Qwen3.5-0.8B. La innovación técnica principal es la disciplina adaptativa de razonamiento, que ajusta la longitud del bloque de pensamiento según la complejidad de la tarea.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento adaptativo (bloques think más cortos en tareas simples).
- Generación y corrección de código Python, con soporte para tareas de tipo SWE (resolución de bugs con ejecución de tests).
- Uso estructurado de herramientas mediante esquema OpenAI (`<tool_call>`), con parser `qwen3_xml` en vLLM.
- Function calling y tool calling en pipelines de agentes.
- Razonamiento matemático y de sistemas (problemas algorítmicos y cuantitativos).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) heredadas del modelo base.
- Decodificación especulativa mediante la cabeza MTP preservada.
- Multilingüe limitado a inglés y chino.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Agentes de resolución de incidencias (SWE-agent): el modelo puede recibir un bug report, inspeccionar código y proponer un parche ejecutable, con un 16,7% de Pass@1 en tareas de bug-fix del benchmark del autor (frente al 0% del base).
- Asistentes de código en IDE: integrable vía vLLM con parser de tool calling para autocompletar, explicar y refactorizar funciones en inglés o chino.
- Automatización de pipelines CI/CD: invocación de herramientas estructuradas para consultar estado de builds, lanzar tests o abrir pull requests, con menor latencia gracias al razonamiento adaptativo (17,76 s frente a 21,01 s por petición).
- Enrutamiento de herramientas en copilotos: su disciplina para cerrar el razonamiento en acciones de un solo paso lo hace adecuado para seleccionar y ejecutar funciones de forma rápida en cadenas de agentes.
- Procesamiento de capturas y diagramas: al conservar el codificador visual, puede extraer información de imágenes de interfaces o esquemas y traducirla a texto o código.
- Despliegue en hardware de gama media: las variantes NVFP4 y MXFP4 permiten ejecutarlo en GPUs de 8-12 GB (Blackwell, Hopper/Ampere con Marlin, ROCm), útil para prototipos locales y entornos con recursos limitados.
- Evaluación e investigación de razonamiento adaptativo: sirve como referencia reproducible para estudiar el equilibrio entre coste de tokens de pensamiento y precisión.

## Benchmarks y rendimiento

Resultados del autor en `IteraCoder-36-Deterministic-Eval-v1` (36 tareas, `do_sample=False`, `max_new_tokens=768`, razonamiento activado):

| Metrica | Qwen3.5-0.8B (base) | IteraCoder-0.8B-Adaptive | Cambio |
|---|---:|---:|---:|
| Precision global Pass@1 (36 tareas) | 30,6% | 33,3% | +2,8 pp |
| Tool-use estructurado (12 tareas) | 91,7% | 75,0% | -16,7 pp |
| Python y SWE bug-fix ejecutable (12 tareas) | 0,0% | 16,7% | +16,7 pp |
| Matematicas de sistemas y algoritmos (12 tareas) | 0,0% | 8,3% | +8,3 pp |
| Tokens think medios (todas) | 396,4 | 291,9 | -26,4% |
| Tokens think medios (tier directo) | 327,0 | 219,7 | -32,8% |
| Tokens think medios (tier profundo) | 440,5 | 337,8 | Presupuesto quirurgico |
| Latencia media por peticion | 21,01 s | 17,76 s | 1,18x mas rapido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en BF16 para pesos; 1 GB o menos en NVFP4/MXFP4, más overhead de contexto y activaciones.
- GPUs recomendadas: 16-24 GB o más para la variante BF16 (referencia y reentrenamiento); 8-12 GB en NVIDIA Blackwell (RTX 50-series, B200) para NVFP4; Blackwell W4A4, Hopper/Ampere con Marlin y AMD ROCm para MXFP4.
- Cabe en GPUs de consumo: sí, especialmente las variantes cuantizadas en 4 bits.
- Opciones de despliegue: vLLM (con `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3`, `--max-model-len 32768`), transformers (`AutoModelForImageTextToText`).
- Latencia y throughput: latencia media de 17,76 s por petición en el benchmark del autor (1,18x más rápido que el base); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 global (eval autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-0.8B-Adaptive | 873 M | 32.768 (config. vLLM) | 33,3% | Apache-2.0 | HF (BF16, NVFP4, MXFP4) |
| Qwen/Qwen3.5-0.8B (base) | 873 M | no disponible | 30,6% | Apache-2.0 | HF |
| Alternativas de ~1B para código | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada; la única comparación directa verificable es con el modelo base.

## Limitaciones y advertencias

- El modelo solo soporta inglés y chino; no hay soporte declarado de castellano.
- El tool-use estructurado empeora frente al base (75,0% frente a 91,7%), por lo que puede fallar en invocaciones de herramientas complejas.
- La precisión global es baja en términos absolutos (33,3%), con especial debilidad en matemáticas de sistemas (8,3%) y bug-fix SWE (16,7%).
- Riesgo de alucinación inherente a modelos de este tamaño; los resultados de benchmarks provienen del autor y usan un conjunto propio de 36 tareas, no estándar.
- Las cifras de rendimiento no están verificadas de forma independiente.
- El contexto de 32.768 tokens procede del ejemplo de despliegue, no de una especificación confirmada del modelo base.
- Aunque la licencia es Apache-2.0 (permite uso comercial), conviene revisar los términos del modelo base Qwen3.5-0.8B y de los datasets empleados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Repositorio de código y evaluación: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Sitio del autor: https://iteracompute.com/
