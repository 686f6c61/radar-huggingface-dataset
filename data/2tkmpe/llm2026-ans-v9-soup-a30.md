# 2tkmpe/llm2026-ans-v9-soup-a30

## Resumen

`2tkmpe/llm2026-ans-v9-soup-a30` es un modelo afinado (fine-tune) de tipo image-text-to-text construido sobre `Qwen/Qwen3.5-0.8B-Base`. Lo publica el usuario 2tkmpe en Hugging Face bajo licencia Apache 2.0 y con formato de pesos safetensors compatible con la libreria transformers. El repositorio ocupa 1,8 GB y acumula 42 descargas. Se trata de un experimento de ajuste sobre la base Qwen3.5-0.8B, probablemente orientado a tareas de prototipado y evaluacion interna, dado que no hay model card propia del autor con detalles de entrenamiento.

La base subyacente, Qwen3.5-0.8B, es un modelo causal con encoder de vision, arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion con compuertas, y contexto nativo de 262.144 tokens. Con 873 millones de parametros totales, hidden dimension de 1024 y 24 capas, es un modelo pequeno pensado para prototipado, fine-tuning especifico y despliegue en hardware modesto.

La relevancia de esta ficha radica en que el modelo hereda las capacidades multimodales y el contexto largo de la familia Qwen3.5, pero al ser un ajuste comunitario sin documentacion propia, cualquier evaluacion de calidad debe hacerse empiricamente. No se dispone de informacion sobre el dataset de ajuste, hiperparametros ni evaluaciones posteriores al fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention, layout 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 873.438.784 (0,8B) |
| Parametros activos | no disponible (no se indica configuracion MoE en los datos del repo; la model card menciona MoE disperso a nivel de familia, pero no se confirma para esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en el repo; la model card de la base menciona 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otras especificaciones de la base: hidden dimension 1024; token embedding 248.320 (padded, atado a la salida LM); 24 capas; Gated DeltaNet con 16 cabezas lineales para V y 16 para QK, dimension de cabeza 128; Gated Attention con 8 cabezas Q y 2 KV, dimension de cabeza 256, RoPE de 64 dimensiones; FFN con dimension intermedia 3584; MTP entrenado con multiples pasos.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer causal hibrido. Combina capas de Gated DeltaNet (atencion lineal con estado recurrente) con capas de Gated Attention clasica, en un patron repetido que intercala tres bloques DeltaNet con un bloque de atencion con compuertas. Esta mezcla busca alto throughput y baja latencia en inferencia manteniendo calidad de atencion. Incluye un encoder de vision con fusion temprana de tokens multimodales, lo que permite paridad con modelos texto-only de la generacion Qwen3 en razonamiento, codigo, agentes y comprension visual. El modelo incorpora MTP (multi-token prediction) entrenado con varios pasos, util para decodificacion especulativa.

Sobre el entrenamiento de la base: preentrenamiento y postentrenamiento (RL escalado en entornos multi-agente, segun la model card de Qwen3.5). No se especifica el numero de tokens de entrenamiento ni la composicion del dataset. El fine-tune `llm2026-ans-v9-soup-a30` no documenta su proceso: se desconoce el dataset, si hubo RLHF/DPO, el numero de pasos o la estrategia de mezcla de pesos (el sufijo "soup" sugiere model soup, es decir, promediado de pesos, pero no esta confirmado en la informacion disponible).

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking (los benchmarks publicados para la base son de modo non-thinking).
- Comprension de imagen y texto (pipeline image-text-to-text), con encoder de vision integrado.
- Codigo y matematicas: la model card de la base reporta paridad con Qwen3 en benchmarks de codigo y agentes.
- Soporte de tool calling y function calling: heredado de la familia Qwen3.5, aunque no verificado en este fine-tune.
- Capacidades de agente y razonamiento multi-paso: la base se entreno con RL en entornos multi-agente.
- Multilingue: la base declara 201 idiomas y dialectos; el fine-tune no especifica idiomas.
- Contexto largo: hasta 262.144 tokens nativos.
- Modo thinking: la base lo soporta; no se confirma que el fine-tune lo conserve.

## Casos de uso

- Prototipado rapido de asistentes multimodales: con 0,8B de parametros y contexto de 262k tokens, permite iterar en local sobre tareas de image-text-to-text sin coste de GPU elevado.
- Fine-tuning especifico de dominio: al ser un checkpoint pequeno y Apache 2.0, sirve como punto de partida para ajustar sobre datos propios (soporte, legal, medico) en una sola GPU consumer.
- Procesamiento de documentos largos con imagenes: el contexto nativo de 262k tokens permite ingerir informes, contratos o manuales completos junto con sus figuras en una sola pasada.
- Extraccion de informacion estructurada: combinacion de vision y texto para convertir capturas, formularios o tablas escaneadas en JSON mediante tool calling.
- Clasificacion y moderacion de contenido multimodal: el modelo puede etiquetar pares imagen-texto en pipelines de moderacion, con coste de inferencia bajo.
- Evaluacion comparativa de fine-tunes: util como baseline en estudios de model soup o merging de pesos, dado que el autor publica variantes con sufijos de version.
- Despliegue en edge o entornos con VRAM limitada: cuantizado a 4 bits cabria en GPUs de 8 GB, aunque no se distribuyan pesos cuantizados oficialmente.

## Benchmarks y rendimiento

Resultados publicados en la model card de la base Qwen3.5-0.8B (modo non-thinking). No hay benchmarks del fine-tune `llm2026-ans-v9-soup-a30`.

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado resultados de benchmarks del fine-tune en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 1,8 GB de pesos mas overhead de activaciones y KV cache; con contexto de 262k tokens el KV cache crece de forma significativa segun la capa de atencion.
- VRAM estimada en cuantizacion 8 bits: ~1 GB; en 4 bits: ~0,5 GB (estimaciones teoricas, no hay pesos cuantizados publicados).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para contexto corto; A100/H100 o RTX 4090 para contexto largo y throughput alto.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; en 8 GB con cuantizacion.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (segun la model card de la base); llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| 2tkmpe/llm2026-ans-v9-soup-a30 | 0,87B | 262.144 | Apache 2.0 | Si (image-text-to-text) | Hugging Face |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | 262.144 | Apache 2.0 | Si | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible en los datos | Apache 2.0 | No (texto) | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible en los datos | Apache 2.0 | No (texto) | Hugging Face |

El fine-tune no aporta mejoras documentadas frente a la base; la comparativa se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- Ausencia de model card propia: no hay informacion sobre dataset de ajuste, hiperparametros, evaluaciones ni cambios respecto a la base.
- Riesgo de degradacion por fine-tune: al no documentarse el proceso (posible model soup), puede haber perdida de capacidades de la base (razonamiento, multilingue, tool calling).
- Alucinacion: inherente a modelos de 0,8B; esperable mayor tasa que en modelos de 4B o superiores.
- Sesgos: no evaluados; la base hereda sesgos de sus datos de preentrenamiento.
- Idiomas: aunque la base declara 201 idiomas, el fine-tune no especifica cuales conserva; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Contexto largo: aunque nativo de 262k tokens, el rendimiento efectivo en ventanas muy largas no esta medido para este checkpoint.
- Produccion: sin benchmarks ni tests de robustez, no recomendable como modelo principal en sistemas criticos sin evaluacion previa.
- Cuantizaciones: no se publican pesos GGUF/AWQ/GPTQ; habria que generarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2tkmpe/llm2026-ans-v9-soup-a30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
