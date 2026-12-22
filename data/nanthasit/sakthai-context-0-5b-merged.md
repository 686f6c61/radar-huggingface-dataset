# Nanthasit/sakthai-context-0.5b-merged

## Resumen

SakThai Context 0.5B Merged es un checkpoint fusionado (full weights) derivado de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario Nanthasit y afinado especificamente para tool calling y function calling en ingles. Cuenta con 494.032.768 parametros y se distribuye tanto en safetensors (988 MB) como en GGUF Q4_K_M (379 MB), con el objetivo declarado de ejecutarse en hardware de borde como Raspberry Pi, portatiles antiguos o telefonos con aproximadamente 1 GB de RAM.

El modelo forma parte de la familia SakThai (identificada como "House of Sak"), que incluye variantes de 0.5B, 1.5B y 3B. Esta version concreta esta marcada como **deprecada/superada** en su propia model card: el autor recomienda usar sakthai-context-0.5b-merged-v8 (produccion) o sakthai-context-0.5b-tools-sft-v8 (adaptador con fuga cero en ingles). Su interes practico radica en ser un ejemplo de ajuste de tool calling sobre un modelo de 0.5B con despliegue en CPU y cuantizacion incluida, no en su rendimiento actual.

La relevancia actual es limitada por su estado de deprecacion, pero resulta util como referencia tecnica para pipelines de agentes ligeros en entornos sin GPU, y como caso de estudio de evaluacion de seleccion de herramientas en modelos sub-1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 (~494M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de la base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido (379 MB); safetensors FP32/FP16 (988 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 494M de parametros. Sobre esa base se ha realizado un ajuste supervisado orientado a tool calling, con fusion posterior de pesos (merged checkpoint) para obtener un modelo autonomo sin adaptador LoRA. El autor referencia el paper arXiv:2412.15115 (correspondiente a la serie Qwen2.5) como documentacion de la arquitectura base.

Los datos de entrenamiento provienen del dataset Nanthasit/sakthai-combined-v7, y la evaluacion se realiza con Nanthasit/sakthai-bench-v2. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el formato de salida XML estructurado con etiquetas del tipo `<tool>` para invocar herramientas, disenado para ser parseable de forma determinista en entornos de borde con llama.cpp.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat compatible con `apply_chat_template`.
- Tool calling y function calling con salida XML estructurada (etiquetas `<tool>`).
- Seleccion de herramientas con un 91,2% de acierto declarado en sakthai-bench-v2 (metrica "Tool Selection Accuracy").
- Soporte de modo agente basico con invocacion de herramientas en un paso; el rendimiento en llamadas paralelas es bajo (35,77% en la categoria parallel del benchmark).
- Capacidad de rechazar herramientas irrelevantes: 100% en la categoria irrelevance_no_tools del benchmark.
- Ejecucion en CPU mediante llama.cpp y Ollama (importando GGUF local).
- Inferencia en entornos de baja memoria (~1 GB RAM declarado).
- No dispone de vision, audio, modo thinking ni capacidades multimodales.

## Casos de uso

- Asistente de automatizacion en Raspberry Pi: el modelo cabe en ~1 GB de RAM en cuantizacion Q4_K_M, por lo que puede gestionar conversaciones cortas con invocacion de herramientas (por ejemplo, consultar el tiempo o encender un reloj) en un dispositivo sin GPU.
- Enrutador de intenciones en pipelines de agentes: con un 91,2% de acierto en seleccion de herramientas, puede usarse como primera etapa para decidir si una consulta requiere llamar a una API o responder directamente, derivando el resto a un modelo mayor.
- Prototipado rapido de function calling en portatiles antiguos: mediante llama-cli u Ollama local, permite validar esquemas de herramientas y prompts XML sin coste de GPU.
- Filtrado de consultas irrelevantes: la categoria irrelevance_no_tools del benchmark alcanza el 100%, por lo que el modelo es adecuado para descartar peticiones que no deben invocar ninguna herramienta en un sistema de atencion al cliente.
- Demostraciones educativas de tool calling en CPU: util para ensenar el formato de invocacion XML y el ciclo prompt-herramienta-respuesta en cursos o talleres sin infraestructura.
- Componente de respaldo (fallback) en entornos con conectividad intermitente: al ser un modelo local de 379 MB en GGUF, puede embeberse en aplicaciones de escritorio o moviles que necesiten invocar funciones basicas sin acceso a la nube.
- Evaluacion comparativa de tecnicas de fusion (merge) de checkpoints: como baseline deprecado frente a las versiones v8, sirve para medir mejoras de ajuste en la misma arquitectura.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index y tabla de benchmark):

| Metrica | Valor | Dataset | Fecha | Verificado |
|---|---|---|---|---|
| Tool Selection Accuracy | 0,912 | Nanthasit/sakthai-bench-v2 | 2026-07-31 | No (model-index); marcado como true en el frontmatter |

Desglose declarado en la model card (sakthai-bench-v2, 500 muestras, ejecucion 2026-08-01):

| Categoria | Muestras | Selection | Arguments | Strict |
|---|---|---|---|---|
| irrelevance_no_tools | 50 | 100,00 | 100,00 | 100,00 |
| irrelevance_tools | 150 | 41,33 | 100,00 | 41,33 |
| parallel | 137 | 35,77 | 35,77 | 35,77 |
| simple | 122 | 21,31 | 21,31 | 21,31 |
| held_out | - | 10,71 | 10,71 | 10,71 |
| Overall (strict) | 500 | 40,74 | 59,91 | 40,74 |

Nota: existe una discrepancia entre el valor 0,912 del model-index (Tool Selection Accuracy) y el 40,74 de "Selection" en la tabla detallada del mismo benchmark; ambos son datos declarados por el autor y no se han podido reconciliar con la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1 GB de RAM en GGUF Q4_K_M (379 MB de pesos); ~988 MB en safetensors FP16/FP32.
- GPU recomendadas: no requiere GPU; el autor indica ejecucion en CPU. Funciona en cualquier GPU consumer por su tamano reducido, pero no se han publicado cifras especificas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con >=2 GB de VRAM; el caso de uso principal es CPU.
- Opciones de despliegue: transformers (torch>=2.2, transformers>=4.45, sentencepiece>=0.2, protobuf>=3.20, accelerate>=0.27), llama.cpp (llama-cpp-python>=0.2.80), Ollama (importando el GGUF local con `ollama create`), Hugging Face Inference Providers (free tier) y text-generation-inference (tag declarado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool selection (bench-v2) | Licencia | Estado |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged (este) | 494M | No disponible | 91,2% (model-index) / 40,74 strict | Apache 2.0 | Deprecado |
| sakthai-context-0.5b-merged-v8 | 0.5B | No disponible | 84,4% | Apache 2.0 | Produccion |
| sakthai-context-0.5b-tools-sft-v8 | 0.5B (adaptador) | No disponible | No disponible | Apache 2.0 | Ultima version |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B (adaptador) | No disponible | 90,6% | Apache 2.0 | Recomendado 1.5B |
| sakthai-context-3b-merged-v4 | 3B | No disponible | 90,6% | Apache 2.0 | Flagship |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32K (segun documentacion de Qwen2.5) | No disponible | Apache 2.0 | Base |

Datos de BFCL v3 Non-Live AST declarados por el autor en la tabla de recomendaciones: 3b-merged-v4 = 73,8%; 1.5b-tools-sft-v7 = 65,6%; 0.5b-merged-v8 = 47,6%. No se han publicado resultados de BFCL para este checkpoint 0.5b-merged en la informacion disponible.

## Limitaciones y advertencias

- Modelo marcado como deprecado/superado por el propio autor: se recomienda migrar a sakthai-context-0.5b-merged-v8 o sakthai-context-0.5b-tools-sft-v8.
- Rendimiento bajo en llamadas paralelas (35,77%) y en el conjunto held-out (10,71%), lo que limita su uso en agentes complejos multi-herramienta.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion en argumentos de herramientas y en respuestas sin herramientas: el desglose del benchmark muestra valores bajos en "simple" (21,31%).
- La discrepancia entre el valor 91,2% del model-index y el 40,74 strict de la tabla del benchmark sugiere que las cifras deben tomarse con cautela y no estan verificadas de forma independiente.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero al derivar de Qwen2.5-0.5B-Instruct conviene revisar las condiciones de la base.
- No se detalla la longitud de contexto efectiva tras el ajuste; el autor no publica datos al respecto.
- La model card contiene informacion parcialmente truncada en los ejemplos de codigo (bloque de Inference Providers incompleto), lo que dificulta reproducir el flujo de despliegue tal cual.
- No esta publicado en la libreria de Ollama: requiere importar el GGUF localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada 0.5B (merged v8): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version recomendada 0.5B (adaptador tools-sft v8): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Version 1.5B recomendada: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Version 3B flagship: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4
- Paper Qwen2.5 (arXiv:2412.15115): https://arxiv.org/abs/2412.15115
- GGUF directo (Q4_K_M): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged/resolve/main/sakthai-0.5b-Q4_K_M.gguf
