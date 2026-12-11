# IteraCompute/IteraCoder-9B-Adaptive

## Resumen

IteraCoder-9B-Adaptive es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B desarrollado por IteraCompute, orientado a tareas de ingeniería de software (SWE), generación de código y uso estructurado de herramientas (tool calling) con razonamiento adaptativo. El modelo parte de los pesos del Qwen3.5-9B de Alibaba (licencia Apache-2.0) y se entrena mediante una etapa de SFT con LoRA seguida de una etapa de ORPO monolítico, sobre un dataset propio de 1199 ventanas de SFT y 505 pares contrastivos ORPO.

La propuesta central es la disciplina adaptativa de las etiquetas think: el modelo cierra el bloque de razonamiento de forma temprana en invocaciones de herramientas de un solo paso, mientras mantiene razonamiento estructurado en tareas de depuración SWE con múltiples restricciones. Según la model card, esto reduce el número medio de tokens de razonamiento en un 7,0 % global (8,7 % en tareas de la categoría rápida), aunque el benchmark propio del autor muestra una caída de 8,3 puntos porcentuales en precisión global respecto al modelo base.

El modelo conserva íntegramente el codificador visual (333 tensores `model.visual.*`) y la cabeza de decodificación especulativa Multi-Token Prediction (15 tensores `mtp.*`), algo que, según el autor, se pierde habitualmente en exportaciones estándar con `merge_and_unload().save_pretrained()`. El checkpoint BF16 ocupa 17,98 GiB y contiene 775 tensores. Se distribuye también en variantes NVFP4 y MXFP4 para despliegue en hardware Blackwell.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B), con codificador visual y cabeza MTP de decodificación especulativa |
| Parámetros totales | 9.653.104.368 (~9,65 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (referencia), NVFP4 (group_size=16), OCP MXFP4 (group_size=32); LoRA r=32, alpha=64 durante entrenamiento |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (775 tensores, 17,98 GiB en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B: un transformer multimodal con codificador visual (`model.visual.*`, 333 tensores) y una cabeza de predicción multi-token (`mtp.*`, 15 tensores) que habilita decodificación especulativa. El ajuste fino se aplica exclusivamente sobre las 200 proyecciones del backbone lingüístico mediante LoRA con rango 32 y alpha 64, y los deltas se fusionan directamente sobre los shards de safetensors en bruto para no eliminar los pesos no instanciados del codificador visual ni de la cabeza MTP.

El entrenamiento es de dos etapas: primero SFT con LoRA sobre 1199 ventanas del dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, y después una etapa ORPO monolítica con 505 pares contrastivos orientados a eficiencia de longitud. El punto de partida es el commit fijado `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen/Qwen3.5-9B. La innovación declarada es la disciplina adaptativa de las etiquetas think: el modelo aprende a cerrar el razonamiento antes en tareas simples y a mantenerlo en tareas complejas de SWE y algoritmia.

## Capacidades

- Generación de código y resolución de bugs en tareas de ingeniería de software (SWE).
- Razonamiento adaptativo con etiquetas think: cierre temprano en acciones rápidas y razonamiento extendido en problemas con múltiples restricciones.
- Uso estructurado de herramientas mediante esquema OpenAI `<tool_call>` (tool calling / function calling).
- Capacidades de agente multi-paso para flujos de depuración y ejecución de subprocesos.
- Comprensión multimodal de imagen y texto (pipeline image-text-to-text, codificador visual preservado).
- Decodificación especulativa mediante la cabeza MTP conservada.
- Capacidades multilingües limitadas a inglés y chino.
- Razonamiento cuantitativo y algorítmico (con rendimiento medido bajo en el benchmark del autor).

## Casos de uso

- Depuración automatizada de código en pipelines de CI: el modelo puede recibir un fallo de test y un fragmento de código, razonar de forma extendida y proponer un parche; su entrenamiento específico en tareas SWE con ejecución de subprocesos lo hace adecuado para este escenario.
- Agentes de invocación de herramientas: gracias a su precisión del 100 % en tool calling estructurado según el benchmark del autor, encaja en orquestadores que requieren llamadas a funciones con esquema OpenAI sin errores de formato.
- Asistentes de programación con latencia controlada: la reducción del 8,7 % en tokens de razonamiento en tareas rápidas disminuye el coste por invocación en acciones simples de un solo paso.
- Análisis de capturas o diagramas junto a código: al conservar el codificador visual, puede procesar imágenes (por ejemplo, capturas de error o diagramas de arquitectura) junto a texto para tareas de diagnóstico.
- Despliegue en hardware Blackwell con cuantización de 4 bits: las variantes NVFP4 y MXFP4 permiten servir el modelo en GPUs de consumo de la serie RTX 50 con menor huella de memoria.
- Fine-tuning posterior: al preservar todos los tensores en BF16 y mantener la licencia Apache-2.0, sirve como base para ajustes adicionales propios sin restricciones de uso comercial.
- Servicio de inferencia con decodificación especulativa: la cabeza MTP intacta permite acelerar la generación en motores que la soportan.

## Benchmarks y rendimiento

Resultados del benchmark propio del autor (`IteraCoder-36-Deterministic-Eval-v1`, 36 tareas retenidas, `do_sample=False`, `max_new_tokens=512`):

| Métrica | Qwen3.5-9B (base) | IteraCoder-9B-Adaptive | Cambio |
|---|---:|---:|---:|
| Precisión global Pass@1 (36 tareas) | 55,6 % | 47,2 % | -8,3 pp |
| Precisión en tool calling estructurado (12 tareas) | 100,0 % | 100,0 % | +0,0 pp |
| Pass@1 en Python ejecutable y corrección de bugs SWE (12 tareas) | 58,3 % | 41,7 % | -16,7 pp |
| Precisión en matemáticas de sistemas y algoritmia (12 tareas) | 8,3 % | 0,0 % | -8,3 pp |
| Media de tokens think (todas las tareas) | 453,4 | 485,3 | -7,0 % |
| Media de tokens think (categoría rápida) | 378,3 | 411,0 | -8,7 % |
| Media de tokens think (categoría profunda SWE/algoritmia) | 501,2 | 532,6 | presupuesto quirúrgico |
| Latencia media por petición | 39,04 s | 39,07 s | 1,00× |

Nota: la columna de cambio en tokens think aparece con signo negativo en la model card pese a que los valores absolutos aumentan; se reproduce tal cual la información del autor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GiB solo para pesos, más overhead de contexto y activaciones; se recomienda al menos 24 GiB para inferencia cómoda.
- Variantes de 4 bits (NVFP4, MXFP4): reducen la huella de los lineales del backbone lingüístico, manteniendo en BF16 visión, puertas DeltaNet y MTP; adecuadas para GPUs Blackwell.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, B200) para las variantes FP4; A100 o H100 para BF16 en producción.
- GPU de consumo: el BF16 completo no cabe en GPUs de 16 GiB sin cuantización; las variantes FP4 están pensadas para RTX 50-series.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; motores que soporten decodificación especulativa MTP para aprovechar la cabeza preservada.
- Latencia y throughput: latencia media medida de 39,07 s por petición en el benchmark del autor (36 tareas, 512 tokens nuevos); no se proporcionan cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IteraCoder-9B-Adaptive | ~9,65 B | no disponible | Apache-2.0 | Fine-tune SWE con razonamiento adaptativo y tool calling |
| Qwen/Qwen3.5-9B (base) | ~9,65 B | no disponible | Apache-2.0 | Modelo base; mayor precisión global en el benchmark del autor (55,6 % vs 47,2 %) |
| Alternativas de código de ~7-9 B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El benchmark propio del autor muestra una caída de 8,3 puntos porcentuales en precisión global respecto al modelo base, incluyendo -16,7 pp en corrección de bugs SWE y 0 % en matemáticas de sistemas y algoritmia.
- La reducción de tokens think declarada del 7,0 % no se refleja en los valores absolutos publicados, que aumentan; conviene validar la métrica de forma independiente.
- El modelo solo declara soporte de inglés y chino; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas algorítmicas donde el benchmark muestra 0 % de acierto.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B.
- La ventana de contexto no se documenta en la información disponible; no se puede garantizar el comportamiento en contextos largos.
- El checkpoint tiene 0 descargas y 0 likes, por lo que carece de validación comunitaria independiente.
- El repositorio de GitHub enlazado en la model card hace referencia a `iteracoder-4b-adaptive`, no a la variante de 9B, lo que puede indicar documentación desalineada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio GitHub (código de entrenamiento y evaluación): https://github.com/IteraCompute/iteracoder-4b-adaptive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio del autor: https://iteracompute.com/
