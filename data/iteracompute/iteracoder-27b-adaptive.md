# IteraCompute/IteraCoder-27B-Adaptive

## Resumen

IteraCoder-27B-Adaptive es un fine-tune de Qwen/Qwen3.5-27B desarrollado por IteraCompute, orientado a tareas de ingeniería de software, uso estructurado de herramientas (tool calling) y razonamiento adaptativo. Se distribuye bajo licencia Apache-2.0 y mantiene el pipeline multimodal image-text-to-text del modelo base, con soporte en inglés y chino.

La propuesta diferencial es la disciplina adaptativa en el uso de las etiquetas think: bajo el chat template por defecto con enable_thinking=True, el modelo cierra el bloque de razonamiento rápidamente en invocaciones de herramienta de un solo paso (reducción del 14,4 % de tokens think en tareas de la capa fast) mientras mantiene razonamiento estructurado en correcciones de bugs y problemas algorítmicos. El post-entrenamiento combina LoRA SFT (r=16, alpha=32 sobre 400 proyecciones del backbone de lenguaje) y una etapa posterior de ORPO monolítico, con un dataset propio de 1199 ventanas SFT y 505 pares contrastivos ORPO.

Un punto técnico destacado es la preservación bit-a-bit del codificador visual (333 tensores model.visual.*) y de la cabeza de decodificación especulativa Multi-Token Prediction (15 tensores mtp.*), algo que se pierde en exportaciones estándar de transformers con merge_and_unload().save_pretrained(). El repo completo ocupa 55,6 GB y se publica también en variantes cuantizadas NVFP4 y OCP MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5) con codificador visual y cabeza MTP de decodificación especulativa |
| Parametros totales | 27B (según nomenclatura del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (51,75 GiB), NVFP4 W4A16, OCP MXFP4 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1199 tensores) |
| Modelo base | Qwen/Qwen3.5-27B (commit 81a287ca484a5e71148f5beb7f367bb5286d70f9) |
| Pipeline | image-text-to-text |
| Tamano del repo | 55,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-27B: un transformer multimodal con codificador visual integrado (333 tensores model.visual.*) y una cabeza Multi-Token Prediction (15 tensores mtp.*) que habilita decodificación especulativa. El fine-tune se aplicó exclusivamente sobre el backbone de lenguaje mediante LoRA con rango 16 y alpha 32 en 400 proyecciones, y los deltas se fusionaron directamente sobre los shards safetensors en bruto para evitar la pérdida silenciosa de los pesos mtp.* y visuales que ocurre con merge_and_unload().save_pretrained().

El entrenamiento se realizó en dos etapas sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO: primero una fase SFT con 1199 ventanas y después una fase ORPO monolítica con 505 pares contrastivos orientados a eficiencia de longitud. El objetivo declarado es reducir el overhead de tokens think sin degradar la precisión en tool calling ni en razonamiento algorítmico.

## Capacidades

- Generación de texto y razonamiento con modo think activable mediante el chat template (enable_thinking=True).
- Razonamiento adaptativo: cierre temprano del bloque think en acciones de un solo paso y razonamiento extendido en tareas complejas.
- Generación y corrección de código, incluyendo tareas de tipo SWE (bug fixing con ejecución de tests en subproceso).
- Tool calling y function calling con esquema OpenAI (etiquetas tool_call).
- Uso como agente en flujos multi-paso con invocación estructurada de herramientas.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Decodificación especulativa mediante la cabeza MTP preservada.
- Soporte multilingüe limitado a inglés y chino.

## Casos de uso

- Agentes de código en producción: el modelo puede integrarse en pipelines de CI/CD para corregir bugs a partir de trazas de error y ejecutar tests unitarios, gracias a su entrenamiento específico en tareas SWE con ejecución en subproceso.
- Asistentes de IDE con tool calling: al cerrar el bloque think en invocaciones simples, reduce la latencia percibida en acciones rápidas como abrir ficheros, ejecutar comandos o consultar documentación.
- Automatización de revisión de código: con soporte de function calling y esquema OpenAI, puede conectarse a APIs de repositorios para proponer parches y validarlos contra la suite de tests.
- Razonamiento matemático y de sistemas: la mejora de +8,3 pp en la categoría de matemáticas algorítmicas y de sistemas lo hace adecuado para tareas cuantitativas que requieren pasos intermedios verificables.
- Análisis multimodal de capturas y diagramas: al conservar el codificador visual, puede procesar imágenes junto a texto, por ejemplo capturas de error o diagramas de arquitectura en flujos de depuración.
- Despliegue en infraestructura con GPUs Blackwell: las variantes NVFP4 y MXFP4 permiten servir el modelo en 4 bits con menor huella de memoria, útil en entornos con VRAM limitada.
- Evaluación comparativa de eficiencia de razonamiento: el dataset y los scripts de evaluación publicados permiten reproducir el benchmark de 36 tareas para medir el impacto del razonamiento adaptativo.

## Benchmarks y rendimiento

Evaluación determinista (do_sample=False, max_new_tokens=512, enable_thinking=True) sobre 36 tareas held-out del benchmark IteraCoder-36-Deterministic-Eval-v1, disjuntas del conjunto de entrenamiento:

| Metrica | Qwen/Qwen3.5-27B (base) | IteraCoder-27B-Adaptive | Cambio |
|---|---:|---:|---:|
| Pass@1 / Accuracy global (36 tareas) | 66,7 % | 66,7 % | +0,0 pp |
| Tool-use estructurado (12 tareas) | 100,0 % | 100,0 % | +0,0 pp |
| Python y SWE bug-fix ejecutable (12 tareas) | 50,0 % | 41,7 % | -8,3 pp |
| Matemáticas de sistemas y algorítmicas (12 tareas) | 50,0 % | 58,3 % | +8,3 pp |
| Media de tokens think (todas las tareas) | 375,0 | 361,6 | -3,6 % |
| Media de tokens think (capa fast) | 203,6 | 233,0 | -14,4 % |
| Media de tokens think (capa deep SWE/algo) | 484,1 | 443,4 | presupuesto quirúrgico |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 52 GiB de pesos (51,75 GiB según el autor), por lo que requiere GPUs de 80 GB o reparto multi-GPU para inferencia completa.
- Variantes cuantizadas NVFP4 y MXFP4: reducen la huella a 4 bits, permitiendo despliegue en GPUs Blackwell (NVFP4) o en hardware compatible con OCP MXFP4.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o B200 para BF16; GPUs Blackwell para NVFP4.
- No cabe en GPUs de consumo (RTX 4090 con 24 GB) en BF16 ni en cuantizaciones de 4 bits sin offloading agresivo.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-Adaptive | 27B | no disponible | Apache-2.0 | SWE, tool-use, razonamiento adaptativo, multimodal | Hugging Face (BF16, NVFP4, MXFP4) |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | Apache-2.0 | Modelo general multimodal | Hugging Face |
| IteraCoder-27B-Adaptive-NVFP4 | 27B | no disponible | Apache-2.0 | Variante cuantizada NVFP4 | Hugging Face |
| IteraCoder-27B-Adaptive-MXFP4 | 27B | no disponible | Apache-2.0 | Variante cuantizada OCP MXFP4 | Hugging Face |

No se han publicado en la información disponible comparativas frente a modelos de otros proveedores de la misma categoría.

## Limitaciones y advertencias

- El benchmark propio muestra una caída de -8,3 pp en tareas de bug-fix SWE ejecutable respecto al modelo base, por lo que el fine-tune no es uniformemente mejor.
- El benchmark de 36 tareas es reducido y propiedad del autor; los resultados no son directamente comparables con benchmarks estándar como MMLU o HumanEval, que no se reportan.
- Soporte lingüístico limitado a inglés y chino; no se garantiza calidad en castellano.
- El modo think activado por defecto puede incrementar la latencia en tareas simples si no se gestiona el presupuesto de razonamiento.
- La cuantización a 4 bits (NVFP4/MXFP4) puede degradar la precisión en tareas de código y razonamiento numérico.
- Licencia Apache-2.0 permite uso comercial con atribución, pero el modelo base Qwen3.5-27B impone sus propios términos que deben revisarse.
- Riesgo de alucinación en tool calling y generación de código no validado por ejecución.
- El recuento de parámetros de 27B no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- El repo no documenta la longitud de contexto efectiva tras el fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio de código de entrenamiento y evaluación: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
