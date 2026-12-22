# Nanthasit/sakthai-context-7b-tools

## Resumen

SakThai Context 7B Tools es un adaptador LoRA (PEFT) sobre Qwen/Qwen2.5-7B-Instruct orientado especificamente a tool calling y function calling. Lo desarrolla el usuario Nanthasit dentro de la familia SakThai (House of Sak) y su proposito es dotar al modelo base de un formato XML estructurado para emitir llamadas a herramientas de forma consistente. El adaptador ocupa unos 19 MB y se entrena con QLoRA de 4 bits, por lo que no redistribuye pesos completos: requiere cargar el modelo base y aplicar el adaptador.

La relevancia practica es limitada: la propia model card lo marca como **deprecado y superado** por `sakthai-context-3b-merged-v6`, un modelo de 3B con pesos completos y 77,3% en BFCL v3 AST, frente al 56,4% de selection accuracy de este adaptador en SakThai Bench v2. Los resultados publicados son modestos (12,3% de precision estricta en argumentos), lo que sugiere que el adaptador identifica la herramienta correcta con cierta frecuencia pero rara vez genera los argumentos exactos.

La arquitectura subyacente es la de Qwen2.5-7B-Instruct (transformer decoder-only denso de 7B parametros, contexto nativo de 32K tokens), con licencia Apache 2.0 y soporte declarado unicamente de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-7B-Instruct) + adaptador LoRA |
| Parametros totales | 7B en el modelo base; adaptador LoRA de ~19 MB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (32K, formato ChatML con esquema de herramientas) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; inferencia en bfloat16 o cuantizacion del modelo base (no especificada en la card) |
| Idiomas soportados | Ingles (segun metadatos `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT: `adapter_model.safetensors`); existe hermano GGUF `sakthai-context-7b-merged` (~7,62 GB) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA (cuantizacion 4-bit) sobre Qwen2.5-7B-Instruct, con configuracion LoRA r=16, alpha=32, dropout 0.0 y modulos objetivo q_proj, k_proj, v_proj y o_proj. La libreria PEFT utilizada es la 0.19.1. El formato de entrenamiento es ChatML con un bloque `<tools>` en el system prompt que describe el esquema de funciones en JSON, y el modelo aprende a responder con un bloque `<tool_call>` que contiene nombre y argumentos en JSON.

Los datos de entrenamiento provienen de tres conjuntos del propio autor: `Nanthasit/sakthai-combined-v6` (2.003 ejemplos), `Nanthasit/sakthai-combined-v7` (2.309 ejemplos) y `Nanthasit/sakthai-irrelevance-supplement` (60 ejemplos). El total ronda los 4.372 ejemplos, un volumen pequeno para una tarea de function calling, lo que es coherente con las metricas de precision estricta publicadas. No se documenta en la informacion disponible si hubo RLHF, DPO ni detalles sobre la composicion interna de los datasets.

La innovacion tecnica principal es el formato XML propietario de llamada a herramientas (`<tools>` y `<tool_call>`), que la model card senala como **obligatorio** para un function calling fiable: si se omite el bloque `<tools>`, el modelo recurre a responder en texto plano.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-7B-Instruct.
- Tool calling y function calling estructurado mediante bloques XML `<tool_call>` con nombre y argumentos JSON.
- Seleccion de herramienta a partir de un esquema declarado en el system prompt (bloque `<tools>`).
- Manejo de contexto largo de hasta 32K tokens en formato ChatML.
- Soporte de conversaciones multi-turno con rol de asistente.
- Capacidad de no invocar herramientas cuando la consulta es irrelevante (entrenado con el suplemento de irrelevancia).
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso explicito en la informacion disponible.

## Casos de uso

- **Asistentes de API con catalogo de funciones**: el modelo recibe el esquema de herramientas en el system prompt y emite llamadas estructuradas que un orquestador puede parsear y ejecutar. Adecuado si el catalogo es pequeno y los argumentos son simples (cadenas, enteros).
- **Prototipado rapido de agentes**: al ser un adaptador de 19 MB sobre un modelo ampliamente disponible, permite experimentar con tool calling sin descargar pesos nuevos, reutilizando el Qwen2.5-7B-Instruct ya desplegado.
- **Enrutamiento de consultas a herramientas**: con un 56,4% de selection accuracy y 53,7% en held-out, puede servir como clasificador de primera etapa en pipelines donde un humano o un modelo mayor valide la decision.
- **Evaluacion comparativa de formatos de tool calling**: util como referencia para medir el impacto de formatos XML frente a JSON nativo en tareas de function calling.
- **Integracion en pipelines de investigacion sobre QLoRA**: el adaptador documenta configuracion, datos y metricas, lo que lo hace reutilizable como punto de partida para fine-tuning propio de tool calling.
- **Extraccion de parametros en formularios estructurados**: para consultas con esquemas muy simples y vocabulario cerrado, donde la baja precision de argumentos (12,3%) no sea bloqueante.

## Benchmarks y rendimiento

Resultados declarados por el autor en SakThai Bench v2 (500 filas, scorer `multiset-selection-v2`), todos marcados como `verified: false`:

| Metrica | Valor |
|---|---|
| Selection Accuracy | 56,4% |
| Arguments Accuracy | 12,3% |
| Strict Accuracy | 12,3% |
| Held-Out Tool Accuracy | 53,7% |
| Degenerate Outputs | 0 |

La model card del autor tambien cita, como referencia externa de la familia, BFCL v3 Non-Live AST (1.240 filas): 77,3% para `sakthai-context-3b-merged-v6`, 65,6% para `sakthai-context-1.5b-tools-sft-v7` y 47,6% para `sakthai-context-0.5b-merged-v8`. No se publica el valor BFCL de este adaptador de 7B.

## Requisitos de hardware

- **VRAM en bfloat16**: aproximadamente 15-16 GB para los pesos del modelo base de 7B mas overhead de contexto; con cuantizacion 4-bit del base, alrededor de 5-6 GB.
- **GPU recomendadas**: A100 40GB, H100 80GB o L40S para produccion en bfloat16 con contexto largo; RTX 4090 (24 GB) suficiente en bfloat16 para contexto moderado.
- **Consumer GPU**: cabe en RTX 3090/4090 en bfloat16; en GPUs de 8-12 GB es necesario cuantizar el modelo base.
- **Despliegue**: requiere cargar el base con `transformers` y aplicar el adaptador con `PeftModel.from_pretrained`. Para el hermano GGUF `sakthai-context-7b-merged` (~7,62 GB) se puede usar llama.cpp u Ollama. No se documenta soporte directo en vLLM o TGI para el adaptador LoRA en la informacion disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano / tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 7B Tools (este) | 7B + LoRA r=16 | 32K | 56,4% selection, 12,3% strict (SakThai Bench v2) | Apache 2.0 | Adaptador PEFT de 19 MB; hermano GGUF |
| SakThai Context 3B Merged v6 | 3B, pesos completos | No disponible | 77,3% BFCL v3 AST, 89,4% bench-v2 selection | Apache 2.0 | Pesos completos + GGUF |
| SakThai Context 1.5B Tools SFT v7 | 1,5B + LoRA | No disponible | 65,6% BFCL v3 AST, 90,6% bench-v2 selection | Apache 2.0 | Adaptador LoRA |
| Qwen2.5-7B-Instruct (base) | 7B denso | 32K | No disponible en la informacion proporcionada | Apache 2.0 | Pesos completos, ampliamente disponible |

El propio autor recomienda migrar al modelo de 3B con pesos completos, que obtiene mejores metricas con menor tamano.

## Limitaciones y advertencias

- **Modelo deprecado**: la model card lo marca explicitamente como superseded por `sakthai-context-3b-merged-v6`.
- **Precision de argumentos muy baja**: 12,3% de strict accuracy implica que la mayoria de llamadas generadas no son ejecutables tal cual; requiere validacion y posible reintento.
- **Formato obligatorio**: sin el bloque `<tools>` en el system prompt el modelo no invoca herramientas; cualquier orquestador debe respetar el formato XML exacto.
- **Solo ingles**: los metadatos declaran unicamente `en`; no hay garantia de comportamiento en castellano u otros idiomas.
- **Datos de entrenamiento pequenos**: ~4.372 ejemplos, lo que limita la generalizacion a esquemas de herramientas no vistos.
- **Metricas no verificadas**: todos los resultados del model-index tienen `verified: false` y provienen de un benchmark del propio autor.
- **Riesgo de alucinacion en argumentos**: con 12,3% de precision estricta, es esperable que el modelo invente valores o campos en llamadas a funciones.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe revisarse.
- **Descargas muy bajas**: 268 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Hermano GGUF: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Modelo recomendado (flagship): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
- Coleccion SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Benchmark SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Paper Qwen2.5 (arXiv:2412.15115): https://arxiv.org/abs/2412.15115
