# IteraCompute/IteraCoder-2B-Adaptive

## Resumen
IteraCoder-2B-Adaptive es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-2B, desarrollado por IteraCompute. Está orientado a tareas de ingeniería de software (SWE), generación de código y uso estructurado de herramientas (tool calling / function calling), con un enfoque particular en el razonamiento adaptativo: el modelo decide cuánto "pensar" según la dificultad de la tarea, cerrando el bloque de razonamiento de forma inmediata en invocaciones de herramienta simples y manteniendo un razonamiento estructurado en correcciones de bugs y problemas algorítmicos.

El modelo conserva íntegras las capacidades multimodales del base (codificador de visión) y la cabeza de decodificación especulativa Multi-Token Prediction (MTP), algo que según el autor se pierde en exportaciones estándar de `transformers` que descartan los pesos `mtp.*` no instanciados. Con 2.274.069.824 parámetros y un tamaño de repositorio de 4,6 GB, se distribuye en BF16 y en dos variantes cuantizadas a 4 bits (NVFP4 y MXFP4), todas bajo licencia Apache-2.0.

Es relevante para quienes buscan un modelo pequeño (2B) desplegable en GPUs de consumo, con soporte de tool calling compatible con la API de OpenAI vía vLLM y con preservación de visión y decodificación especulativa. No obstante, los benchmarks publicados por el propio autor muestran una caída de rendimiento global respecto al base, lo que conviene tener en cuenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5, con codificador de visión y cabeza MTP); detalles internos completos no disponibles |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según ejemplo de despliegue vLLM con `--max-model-len 32768`) |
| Tipos de cuantización | BF16 (referencia), NVFP4 (group_size=16), OCP MXFP4 (group_size=32) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (632 tensores, 4,24 GiB en BF16) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B (commit fijado `15852e8c16360a2fea060d615a32b45270f8a8fc`) y aplica un ajuste fino en dos etapas: primero un LoRA SFT y después un ORPO monolítico (optimización de preferencias que combina preferencia y ajuste supervisado). El LoRA tiene rango `r=32` y `alpha=64`, y se aplica exclusivamente a 150 proyecciones del backbone de lenguaje; los deltas se fusionan directamente sobre los shards de safetensors en lugar de usar `merge_and_unload().save_pretrained()`, lo que permite preservar bit a bit los 297 tensores `model.visual.*` (visión) y los 15 tensores `mtp.*` (decodificación especulativa). En total, 632 tensores y 4,24 GiB.

El entrenamiento usó el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, compuesto por 1199 ventanas SFT y 505 pares ORPO contrastivos orientados a eficiencia de longitud (reducir el coste en tokens de razonamiento). La innovación principal es la "disciplina adaptativa" del bloque de razonamiento: bajo la plantilla de chat por defecto de Qwen3.5 (`enable_thinking=True`), el modelo cierra las etiquetas think de inmediato en acciones de un solo paso y mantiene razonamiento quirúrgico en tareas SWE y algorítmicas de múltiples restricciones. No se especifican el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de esas cifras.

## Capacidades
- Generación de texto y razonamiento adaptativo: ajusta la longitud del bloque de razonamiento según la dificultad de la tarea.
- Generación de código y corrección de bugs (SWE): orientado a parches y tareas de unit-test ejecutables.
- Razonamiento matemático y de sistemas algorítmicos.
- Tool calling / function calling estructurado con esquema OpenAI (`<tool_call>`), parser `qwen3_xml` en vLLM.
- Capacidades multimodales de visión heredadas del base (pipeline image-text-to-text, codificador visual intacto).
- Decodificación especulativa Multi-Token Prediction (MTP) preservada para acelerar la inferencia.
- Soporte multilingüe limitado a inglés y chino.
- Compatible con endpoints (tag `endpoints_compatible`) y con `transformers` mediante `AutoModelForImageTextToText`.

## Casos de uso
- Agentes de codificación en pipelines de CI/CD: el modelo puede invocar herramientas y generar parches de código; su soporte de tool calling con esquema OpenAI facilita integrarlo en flujos automatizados de revisión y corrección.
- Corrección de bugs en repositorios pequeños: gracias a su razonamiento adaptativo, concentra el bloque de razonamiento en tareas SWE con múltiples restricciones, aunque los benchmarks muestran un Pass@1 de 0,0 % en las 12 tareas de bug-fix evaluadas, por lo que requiere supervisión.
- Asistentes de desarrollo con contexto largo: su ventana de 32.768 tokens permite manejar archivos y conversaciones multi-turno extensas.
- Automatización de llamadas a funciones en backends: con vLLM y `--enable-auto-tool-choice`, puede servir como motor de function calling en servidores compatibles con la API de OpenAI.
- Procesamiento de capturas o diagramas junto a código: al conservar el codificador de visión, puede recibir imágenes (por ejemplo, capturas de error o diagramas) y combinarlas con texto.
- Prototipado en hardware de consumo: las variantes NVFP4 y MXFP4 permiten desplegarlo en GPUs de 8-12 GB, útil para entornos de desarrollo locales.
- Evaluación de eficiencia de razonamiento: útil como referencia para estudiar la reducción de tokens de razonamiento en tareas de un solo paso.

## Benchmarks y rendimiento
Evaluación determinista (`do_sample=False`, `max_new_tokens=768`, `enable_thinking=True`) sobre 36 tareas held-out (`IteraCoder-36-Deterministic-Eval-v1`): 12 de tool calling con esquema OpenAI, 12 de Python/SWE con unit tests ejecutados en subproceso y 12 de matemáticas de sistemas/algoritmos.

| Métrica | Qwen/Qwen3.5-2B (base) | IteraCoder-2B-Adaptive | Cambio |
|---|---:|---:|---:|
| Pass@1 / precisión global (36 tareas) | 36,1 % | 30,6 % | -5,5 pp |
| Precisión tool calling estructurado (12 tareas) | 91,7 % | 91,7 % | +0,0 pp |
| Pass@1 Python/SWE bug-fix (12 tareas) | 16,7 % | 0,0 % | -16,7 pp |
| Precisión matemáticas de sistemas/algoritmos (12 tareas) | 0,0 % | 0,0 % | +0,0 pp |
| Media de tokens think (todas las tareas) | 368,0 | 377,4 | -2,6 % |
| Media de tokens think (tier `fast` directo) | 289,5 | 325,9 | -12,6 % |
| Media de tokens think (tier `deep` SWE/algo) | 417,9 | 410,2 | presupuesto quirúrgico |
| Latencia media de una petición | 21,02 s | 21,80 s | 0,96× |

## Requisitos de hardware
- VRAM estimada en BF16: alrededor de 4,5-5 GB para pesos, más overhead de activaciones y KV cache; se recomienda 16-24 GB para margen.
- VRAM estimada en NVFP4/MXFP4: aproximadamente 1,5-2 GB para pesos; el autor indica 8-12 GB para las variantes cuantizadas.
- GPU recomendadas: BF16 en A100, H100, RTX 4090 o superiores; NVFP4 en NVIDIA Blackwell (RTX 50-series, B200); MXFP4 en Blackwell (W4A4), Hopper/Ampere con Marlin y AMD ROCm.
- Cabe en GPU de consumo: sí, especialmente las variantes de 4 bits en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM (con `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3`, `--max-model-len 32768`), `transformers` (`AutoModelForImageTextToText`, `dtype=torch.bfloat16`, `device_map="auto"`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia: 21,80 s de media por petición en la evaluación del autor (frente a 21,02 s del base). No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| IteraCoder-2B-Adaptive | 2,27B | 32.768 | Apache-2.0 | HF (BF16, NVFP4, MXFP4) | Fine-tune de Qwen3.5-2B; preserva visión y MTP |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache-2.0 | HF | Base del fine-tune; mejor Pass@1 global en la eval del autor (36,1 % vs 30,6 %) |
| Otras alternativas de 2B para código | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias
- El Pass@1 global cae 5,5 puntos porcentuales respecto al base y el Pass@1 en bug-fix SWE baja a 0,0 % en las 12 tareas evaluadas: no es fiable para corrección automática de código sin supervisión.
- La precisión en matemáticas de sistemas/algoritmos es 0,0 % tanto en el base como en el fine-tune.
- La reducción de tokens think es modesta en global (-2,6 %) y la latencia empeora ligeramente (0,96×).
- Solo soporta inglés y chino; no hay soporte declarado de castellano.
- Riesgo de alucinación inherente a modelos de 2B; no se documentan mitigaciones específicas.
- No se detallan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento deben verificarse por separado.
- Los benchmarks son del propio autor, con 36 tareas y sin comparación con terceros; deben interpretarse con cautela.
- El modelo se creó en diciembre de 2026 y tiene 0 descargas y 0 likes: no hay validación de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Repositorio de código de entrenamiento y evaluación: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Sitio del autor: https://iteracompute.com/
