# mopdEvaluation/Qwen3.5-2B-GRPO-WebShop

## Resumen

Qwen3.5-2B-GRPO-WebShop es un ajuste fino del modelo base Qwen3.5-2B-Base de Alibaba, publicado por el usuario mopdEvaluation. Se trata de un modelo multimodal de tipo image-text-to-text entrenado con GRPO (Group Relative Policy Optimization) sobre el entorno WebShop, un benchmark de compras web en el que un agente debe navegar por un sitio de comercio electronico simulado para satisfacer peticiones de producto. El modelo conserva la arquitectura del Qwen3.5-2B original y anade un ajuste orientado a tareas de agente web.

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con atencion con compuertas y capas FFN, e incorpora un codificador de vision para el procesamiento conjunto de imagen y texto. Con 2.274.069.824 parametros totales y una longitud de contexto nativa de 262.144 tokens, esta pensado para prototipado, ajuste fino especifico de tareas y desarrollo e investigacion.

El ajuste GRPO-WebShop es relevante porque aplica aprendizaje por refuerzo sobre un agente que interactua con un entorno web, un escenario cada vez mas demandado para automatizacion de tareas. Al estar bajo licencia Apache 2.0 y con pesos en safetensors, es facil de integrar en pipelines de transformers, vLLM o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrida Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar en vLLM/SGLang) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B combina atencion lineal mediante Gated Delta Networks (16 cabezas para V y 16 para QK, dimension 128) con capas de Gated Attention (8 cabezas para Q y 2 para KV, dimension 256, RoPE de 64 dimensiones). La disposicion es de 24 capas con un patron de 6 bloques de (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)). La dimension oculta es 2048, el FFN tiene dimension intermedia 6144 y el embedding de tokens es de 248.320 (con padding, atado a la salida LM). Incluye entrenamiento con MTP (multi-token prediction) en varios pasos.

El modelo base fue preentrenado y postentrenado con fusion temprana de tokens multimodales, lo que le permite paridad con Qwen3 en tareas de razonamiento, codigo, agentes y comprension visual. El ajuste especifico de este repositorio aplica GRPO sobre el entorno WebShop, una tecnica de RL que optimiza la politica del agente comparando grupos de respuestas. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros del ajuste GRPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo instruct (non-thinking) y, presumiblemente, modo thinking (el base lo soporta).
- Comprension de imagen y texto (pipeline image-text-to-text).
- Razonamiento multimodal y respuesta a partir de imagenes.
- Codigo y matematicas (heredado del base Qwen3.5).
- Soporte multilingue amplio (201 idiomas y dialectos segun el base).
- Capacidad de agente para navegacion web y tareas de compra (ajuste GRPO-WebShop).
- Soporte de tool calling / function calling: no confirmado explicitamente para este ajuste, aunque el base Qwen3.5 lo soporta.
- Razonamiento multi-paso y agentes: entrenado especificamente para interaccion con entorno web.
- Modo thinking: no confirmado para este ajuste; el base lo soporta.

## Casos de uso

- Agente de compras automatizado: el ajuste GRPO-WebShop entrena al modelo para navegar un catalogo, buscar productos y satisfacer peticiones de compra, por lo que es adecuado para prototipos de asistentes de comercio electronico.
- Automatizacion de tareas web multi-paso: el modelo puede seguir instrucciones y ejecutar acciones secuenciales en entornos simulados, util para investigacion en agentes.
- Evaluacion de tecnicas de RL: sirve como referencia para comparar GRPO frente a otros metodos de ajuste en entornos de agente.
- Prototipado rapido de asistentes multimodales: al aceptar imagen y texto, permite construir demos que combinen capturas de pantalla con instrucciones.
- Fine-tuning especifico de dominio: su tamano de 2B y licencia Apache 2.0 lo hacen adecuado para ajuste en tareas concretas con recursos limitados.
- Investigacion en vision-lenguaje: util para experimentos de comprension visual y razonamiento multimodal en un modelo pequeno.
- Despliegue en entornos con recursos modestos: 2B parametros permite inferencia en GPU de consumo con cuantizacion.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles corresponden al modelo base Qwen3.5-2B, no al ajuste GRPO-WebShop. Se presentan a continuacion como referencia del base:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69.6 | 40.2 | 55.3 | 29.7 |
| MMLU-Redux | 84.2 | 64.4 | 69.2 | 48.5 |
| C-Eval | 80.2 | 61.0 | 65.2 | 46.4 |

No se han publicado resultados de benchmarks especificos del ajuste GRPO-WebShop en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.6 GB en precision completa (FP16/BF16) para los 2.274.069.824 parametros; en cuantizacion de 8 bits alrededor de 2.3 GB; en 4 bits alrededor de 1.2 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100, H100 para despliegue en produccion con contexto largo; RTX 4090, RTX 3090 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion, y en 16 GB en precision completa.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (segun la model card del base). Compatible con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-2B-GRPO-WebShop | 2.274.069.824 | 262.144 | Apache 2.0 | Agente web multimodal (GRPO) |
| Qwen3.5-2B (base) | 2B | 262.144 | Apache 2.0 | Multimodal general |
| Qwen3-1.7B | 1.7B | no disponible | Apache 2.0 | Texto general |
| Qwen3-4B-2507 | 4B | no disponible | Apache 2.0 | Texto general |

El ajuste GRPO-WebShop se diferencia del base por su especializacion en tareas de agente web, a costa de posible perdida de generalidad. No se dispone de datos de rendimiento comparativo del ajuste frente a alternativas.

## Limitaciones y advertencias

- El ajuste esta especializado en WebShop; su rendimiento en tareas generales puede degradarse respecto al base.
- Riesgo de alucinacion inherente a modelos de 2B parametros, especialmente en razonamiento complejo.
- No se dispone de informacion sobre sesgos especificos del ajuste.
- La model card no detalla el dataset de entrenamiento GRPO ni posibles sesgos introducidos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3.5-2B.
- El modelo esta pensado para prototipado e investigacion, no para produccion critica sin validacion adicional.
- Contexto nativo de 262.144 tokens, pero el rendimiento efectivo en contextos muy largos no esta verificado para este ajuste.
- Capacidades de tool calling y modo thinking no confirmadas explicitamente para este ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-WebShop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
