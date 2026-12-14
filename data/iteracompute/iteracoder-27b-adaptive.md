# IteraCompute/IteraCoder-27B-Adaptive

## Resumen

IteraCoder-27B-Adaptive es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-27B desarrollado por IteraCompute, orientado a tareas de ingeniería de software (SWE), generación de código y uso estructurado de herramientas (tool calling). El modelo parte de la arquitectura Qwen3.5 de 27B parámetros e incorpora un post-entrenamiento en dos fases (LoRA SFT seguido de ORPO monolítico) sobre un dataset propio de ventanas de agente y pares contrastivos de eficiencia de longitud.

La propuesta central es el "razonamiento adaptativo": bajo la plantilla de chat nativa de Qwen3.5 con `enable_thinking=True`, el modelo cierra las etiquetas think antes en invocaciones de herramienta simples (reducción del 14,4% de tokens de razonamiento en tareas de la capa "fast") mientras mantiene razonamiento estructurado en correcciones de bugs SWE y problemas algorítmicos. Además, preserva de forma bit-exacta el codificador visual (`model.visual.*`, 333 tensores) y la cabeza de decodificación especulativa Multi-Token Prediction (`mtp.*`, 15 tensores) del modelo base, algo que las exportaciones estándar de `transformers` suelen eliminar.

Es relevante porque ofrece una familia de pesos completa (BF16, NVFP4 para Blackwell y MXFP4 de OCP) con licencia Apache-2.0, lo que facilita su despliegue en producción sin las restricciones habituales de otros modelos de código. El repositorio ocupa 55,6 GB y el checkpoint BF16 se declara en 51,75 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con vision encoder y cabeza MTP de decodificacion especulativa |
| Parametros totales | 27B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (completo), NVFP4 (W4A16), OCP MXFP4 (4-bit) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 de 27B parámetros, que incluye un codificador visual (333 tensores `model.visual.*`) y una cabeza de predicción multi-token (15 tensores `mtp.*`) para decodificación especulativa. Sobre esa base se aplicó LoRA con rango 16 y alpha 32 exclusivamente a las 400 proyecciones del backbone de lenguaje, fusionando los deltas directamente sobre los shards de safetensors en lugar de usar `merge_and_unload().save_pretrained()`, lo que permite conservar íntegros los pesos visuales y de MTP (1199 tensores totales, 51,75 GiB).

El entrenamiento consta de dos etapas: un SFT con LoRA sobre 1199 ventanas de agente y un ORPO monolítico sobre 505 pares contrastivos orientados a eficiencia de longitud. El dataset es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO y el punto de partida es el commit fijado `81a287ca484a5e71148f5beb7f367bb5286d70f9` de Qwen/Qwen3.5-27B. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del corpus más allá de estas cifras.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento adaptativo (etiquetas think que se cierran antes en tareas simples).
- Generación y corrección de código en Python y tareas SWE con ejecución de tests en subproceso.
- Razonamiento matemático y algorítmico de sistemas.
- Uso estructurado de herramientas y function calling con esquema OpenAI (`<tool_call>`).
- Capacidades de agente multi-paso para flujos de trabajo de ingeniería de software.
- Comprensión de imágenes (pipeline image-text-to-text) gracias al codificador visual preservado.
- Decodificación especulativa mediante la cabeza MTP conservada.
- Soporte multilingüe limitado a inglés y chino.
- Conversación multi-turno.

## Casos de uso

- Agente de corrección de bugs en CI/CD: el modelo puede recibir un fallo de test, inspeccionar el código y proponer un parche ejecutable, aprovechando su entrenamiento en tareas SWE con unit tests ejecutados en subproceso.
- Asistente de código en el IDE: integrado vía tool calling con esquema OpenAI, permite invocar funciones del editor (leer ficheros, aplicar parches) y cerrar el razonamiento rápido en acciones simples gracias al modo adaptativo.
- Automatización de revisión de pull requests: con contexto multi-turno y capacidad de razonamiento quirúrgico en problemas multi-restricción, puede analizar diffs y señalar regresiones.
- Agente de soporte técnico con capturas de pantalla: al conservar el codificador visual, puede interpretar imágenes de errores o interfaces junto con texto para diagnosticar incidencias.
- Generación de tests unitarios: dado un módulo Python, produce casos de prueba y los ejecuta para validar el resultado, encajando en pipelines de calidad.
- Servicio de inferencia de alto rendimiento: desplegado con la cabeza MTP para decodificación especulativa y en formato NVFP4 o MXFP4, reduce coste por token en entornos Blackwell o hardware compatible con OCP.
- Asistente de razonamiento matemático y algorítmico: útil en plataformas educativas o de evaluación técnica que requieran resolución de problemas cuantitativos.

## Benchmarks y rendimiento

Evaluación determinista (`do_sample=False`, `max_new_tokens=512`, `enable_thinking=True`) sobre 36 tareas held-out (12 de tool calling con esquema OpenAI, 12 de Python/SWE con unit tests ejecutados, 12 de matemáticas de sistemas y algoritmos):

| Metrica | Qwen3.5-27B (base) | IteraCoder-27B-Adaptive | Cambio |
|---|---:|---:|---:|
| Precisión global Pass@1 (36 tareas) | 66,7% | 66,7% | +0,0 pp |
| Tool-use estructurado (12 tareas) | 100,0% | 100,0% | +0,0 pp |
| Python y SWE ejecutable Pass@1 (12 tareas) | 50,0% | 41,7% | -8,3 pp |
| Matemáticas de sistemas y algoritmos (12 tareas) | 50,0% | 58,3% | +8,3 pp |
| Tokens think medios (todas las tareas) | 375,0 | 361,6 | -3,6% |
| Tokens think medios (capa fast) | 203,6 | 233,0 | -14,4% |
| Tokens think medios (capa deep SWE/Algo) | 484,1 | 443,4 | presupuesto quirúrgico |

La información disponible no incluye resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 51,75 GiB, por lo que la inferencia en BF16 requiere al menos 64 GB de VRAM (idealmente A100 80GB o H100 80GB).
- GPU recomendadas: H100 80GB o A100 80GB para BF16; tarjetas Blackwell (B200, RTX 5090 o similares) para NVFP4; hardware compatible con OCP MXFP4 para esa variante.
- GPU de consumo: las variantes NVFP4 y MXFP4 de 4 bits reducen el peso a aproximadamente 14-16 GB, lo que podría permitir su ejecución en GPUs de consumo con 24 GB o más, aunque no se confirman requisitos exactos en la información disponible.
- Despliegue: transformers (librería declarada); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; la cabeza MTP habilita decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IteraCoder-27B-Adaptive | 27B | no disponible | Apache-2.0 | Fine-tune SWE con vision y MTP preservados |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | Apache-2.0 | Modelo de partida; misma precisión global en la eval de 36 tareas |
| Alternativas de código de 27B-30B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación facilitada.

## Limitaciones y advertencias

- El fine-tune no mejora la precisión global en la evaluación de 36 tareas (66,7% en ambos) y empeora el Pass@1 en Python y SWE ejecutable en 8,3 puntos porcentuales respecto al base.
- El recuento de 27B parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en parches de código y llamadas a herramientas.
- Sesgos no documentados en la información disponible.
- La longitud de contexto no se especifica, lo que dificulta planificar cargas de trabajo con ventanas largas.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones del modelo base Qwen3.5-27B y de los datasets empleados.
- El soporte de despliegue solo se declara para transformers; otras herramientas de inferencia no están confirmadas.
- El modelo está recién publicado (0 descargas, 0 likes), por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio GitHub: https://github.com/IteraCompute/iteracoder-4b-adaptive
- API: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
