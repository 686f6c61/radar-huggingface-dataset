# IteraCompute/IteraCoder-4B-Adaptive

## Resumen

IteraCoder-4B-Adaptive es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B desarrollado por IteraCompute, orientado a tareas de ingeniería de software (SWE), generación de código y uso estructurado de herramientas (tool calling). El modelo parte de la arquitectura multimodal de Qwen3.5, con un backbone de lenguaje de aproximadamente 4.660 millones de parámetros y un codificador visual ViT de 24 bloques, y añade un entrenamiento en dos fases (LoRA SFT seguido de ORPO monolítico) sobre un dataset propio de ventanas de agente y pares contrastivos.

Su propuesta diferencial es el razonamiento adaptativo: bajo la plantilla de chat de Qwen3.5 con razonamiento activado por defecto, el modelo cierra el bloque de razonamiento de forma temprana en invocaciones de herramienta de un solo paso (reduciendo un 32,6 % los tokens de razonamiento en tareas de la categoría rápida) mientras mantiene razonamiento denso en correcciones de bugs con múltiples restricciones y problemas algorítmicos. Según la model card, esto eleva la precisión Pass@1 global del 41,7 % al 52,8 % en su benchmark interno de 36 tareas.

Es relevante ahora porque combina tres elementos poco habituales en un modelo de 4B: preservación bit a bit de las capas de visión y de decodificación especulativa MTP tras el merge de LoRA, licencia Apache-2.0 para uso comercial, y variantes cuantizadas a 4 bits (NVFP4 y MXFP4) verificadas. Está pensado para despliegues de agentes de código en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje Qwen3.5 + ViT de 24 bloques para visión + capas MTP de decodificación especulativa) |
| Parámetros totales | 4.659.865.088 (4,66 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (8,68 GiB), NVFP4 4-bit (3,91 GiB), OCP MXFP4 4-bit (3,80 GiB) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (738 tensores en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B: un transformer multimodal con un codificador visual de 24 bloques (297 tensores `model.visual.*`) y capas de decodificación especulativa multi-token prediction (15 tensores `mtp.*`). Sobre esta base, IteraCompute aplicó LoRA con rango 32 y alpha 64 estrictamente sobre las 200 proyecciones lineales del backbone de lenguaje, fusionando los deltas directamente sobre los shards de safetensors en lugar de usar el export estándar de `transformers` (`merge_and_unload().save_pretrained()`), que según la model card elimina silenciosamente las capas MTP no instanciadas. El resultado preserva bit a bit los 297 tensores de visión y los 15 tensores MTP (738 tensores totales, 8,68 GiB).

El entrenamiento fue en dos etapas: SFT con LoRA sobre 1.199 ventanas de agente, seguido de ORPO monolítico sobre 505 pares contrastivos orientados a eficiencia de longitud. El dataset es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO y se partió del commit fijado 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a de Qwen/Qwen3.5-4B. La innovación principal es el control adaptativo de las etiquetas think: el modelo aprende a cerrar el razonamiento de forma temprana en tareas simples y a mantenerlo en tareas complejas.

## Capacidades

- Generación de texto y razonamiento adaptativo con etiquetas think: razonamiento breve en tareas simples y denso en tareas complejas.
- Generación y corrección de código, incluida resolución de bugs de SWE con múltiples restricciones.
- Razonamiento matemático algorítmico y de sistemas.
- Tool calling y function calling con esquema OpenAI (`<tool_call>`), con precisión del 100 % en las 12 tareas de tool-use del benchmark interno.
- Capacidades de agente multi-paso y ejecución de código en subproceso (tareas de test unitario).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text, ViT de 24 bloques preservado).
- Decodificación especulativa MTP preservada para acelerar la inferencia.
- Multilingüe limitado a inglés y chino.

## Casos de uso

- Agente de corrección de bugs en CI/CD: el modelo puede recibir un fallo de test, razonar sobre el código y proponer un parche ejecutable; su Pass@1 en tareas de bug-fix ejecutables se duplica respecto a la base (8,3 % a 16,7 %), lo que lo hace útil como primer filtro automático en pipelines.
- Automatización de tool calling en asistentes de desarrollo: con un 100 % de precisión en invocaciones estructuradas de esquema OpenAI, encaja en orquestadores que necesitan llamadas fiables a funciones sin reintentos.
- Asistente de código en IDE con latencia baja: el cierre temprano de las etiquetas think en tareas de un solo paso reduce el coste de tokens y acelera la respuesta en autocompletado y consultas simples.
- Razonamiento sobre diagramas y capturas: al conservar el codificador visual, puede responder preguntas sobre imágenes de arquitectura, errores en pantalla o diagramas de flujo junto a código.
- Despliegue en hardware de consumo: las variantes NVFP4 (3,91 GiB) y MXFP4 (3,80 GiB) permiten ejecutarlo en GPUs con 8 GB o menos de VRAM para prototipos y agentes locales.
- Evaluación de problemas algorítmicos y de sistemas: su mejora de 2,5× en matemáticas algorítmicas lo hace adecuado para tutores o generadores de soluciones verificables.
- Servicio de agente con decodificación especulativa: las capas MTP preservadas permiten acelerar la generación en servidores compatibles con decodificación especulativa.

## Benchmarks y rendimiento

Resultados del benchmark interno IteraCoder-36-Deterministic-Eval-v1 (36 tareas retenidas, `do_sample=False`, `max_new_tokens=512`, razonamiento activado por defecto):

| Métrica | Qwen3.5-4B (base) | IteraCoder-4B-Adaptive | Cambio |
|---|---:|---:|---:|
| Pass@1 global (36 tareas) | 41,7 % | 52,8 % | +11,1 pp |
| Tool-use estructurado (12 tareas) | 100,0 % | 100,0 % | mantenido |
| Python y bug-fix SWE ejecutable (12 tareas) | 8,3 % | 16,7 % | +8,3 pp (2,0×) |
| Matemáticas de sistemas y algorítmicas (12 tareas) | 16,7 % | 41,7 % | +25,0 pp (2,5×) |
| Tareas de categoría rápida (14 tareas) | 57,1 % | 85,7 % | +28,6 pp |

La model card indica además una reducción del 32,6 % en tokens de razonamiento en tareas de la categoría rápida. No se han publicado resultados en benchmarks estándar externos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 9,3 GB de pesos más overhead de activaciones y KV cache; NVFP4 unos 4,2 GB; MXFP4 unos 4,1 GB.
- GPU recomendadas: A100 o H100 para BF16 con contexto amplio y decodificación especulativa; RTX 4090 o L40S para BF16 en un solo dispositivo; RTX 3090/4080 para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB (BF16 ajustado o 4-bit) y en GPUs de 8 GB con variantes NVFP4/MXFP4.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según tags; vLLM, llama.cpp, Ollama y TGI no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP preservada puede reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 interno (36 tareas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| IteraCoder-4B-Adaptive | 4,66 B | no disponible | 52,8 % | Apache-2.0 | Hugging Face (BF16, NVFP4, MXFP4) |
| Qwen3.5-4B (base) | 4,66 B | no disponible | 41,7 % | Apache-2.0 | Hugging Face |
| Otras alternativas de 4B para código | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar directamente con el modelo base. No se dispone de datos de benchmarks ni especificaciones de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- La longitud de contexto no se especifica en la información disponible; no se debe asumir la del modelo base sin verificar.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en razonamiento matemático complejo y correcciones de código de gran alcance.
- Los benchmarks son internos (36 tareas) y generados por el propio autor; no son directamente comparables con evaluaciones estándar de la industria.
- La preservación bit a bit de visión y MTP depende de usar los pesos publicados; un re-export con `transformers` estándar puede eliminar las capas MTP.
- Sesgos conocidos: no se documentan en la información disponible; al entrenar sobre datos de código y agente, puede heredar sesgos de ese dominio.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los datos de entrenamiento.
- El ajuste está orientado a agentes y código; su rendimiento en conversación general puede degradarse respecto a la base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-NVFP4
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-MXFP4
- Colección de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio de entrenamiento y evaluación: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- Asistente de escritorio IteraBot: https://iteracompute.com/harness/
