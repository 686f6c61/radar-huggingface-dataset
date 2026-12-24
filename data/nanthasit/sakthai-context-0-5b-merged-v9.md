# Nanthasit/sakthai-context-0.5b-merged-v9

## Resumen
sakthai-context-0.5b-merged-v9 es un modelo de generación de texto de 0,5 mil millones de parámetros derivado de Qwen/Qwen2.5-0.5B-Instruct mediante un merge de pesos completos (fp16) con el adaptador QLoRA `Nanthasit/sakthai-context-0.5b-tools-sft-v9` (r=16, 2 épocas). Lo desarrolla Nanthasit (House of Sak) y está especializado en tool calling / function calling y uso como agente conversacional en inglés.

El objetivo del modelo es ofrecer capacidades de selección y emisión de llamadas a herramientas en un tamaño "edge" (0,5B) que cabe en menos de 1 GB en cuantización Q4_K_M, con formatos GGUF incluidos para Ollama y llama.cpp. Se entrena sobre el dataset propietario `Nanthasit/sakthai-cycle-suite-v1` (solo inglés, configuración "zero-leak").

Es relevante porque demuestra que un modelo de 0,5B puede alcanzar un 75,75 % de selección macro en BFCL v3 Non-Live Selection, lo que permite desplegar agentes de tool calling en entornos con recursos muy limitados (portátiles, routers, dispositivos embebidos) sin depender de APIs externas. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2 / Qwen2.5), decoder-only |
| Parámetros totales | 0,5B (según nomenclatura del autor; recuento sin verificar) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF Q4_K_M y Q8_0; pesos fp16 (safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (Ollama / llama.cpp) |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only heredada de Qwen/Qwen2.5-0.5B-Instruct, sin modificaciones estructurales. El modelo es un merge de pesos completos (fp16) que combina los pesos base con el adaptador QLoRA `sakthai-context-0.5b-tools-sft-v9` (rango 16). El merge se realizó en Colab sobre CPU en fp16.

El adaptador se entrenó con el dataset `Nanthasit/sakthai-cycle-suite-v1` en dos épocas sobre una GPU Kaggle T4, solo en inglés y con configuración "zero-leak". La receta incluye refuerzo de ejemplos de irrelevancia (`irrelevance_no_tool` ×2 y `irrelevance_near_miss` ×2), lo cual explica la mejora en la tasa de "selección" (elegir correctamente si llamar o no a una herramienta). No se menciona uso de RLHF ni DPO. Cabe advertir una discrepancia documentada por el propio autor: la descripción del modelo indica cycle-suite v1.6.0, pero los ficheros `train_log.json` y evaluación registran v1.7.0.

## Capacidades
- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de herramienta, generación de argumentos y detección de casos sin herramienta (irrelevancia).
- Uso como agente en flujos de varios pasos (multi-step reasoning) integrados en pipelines de terceros.
- Emisión de llamadas en formato compatible con BFCL v3 (parsing AST).
- Comportamiento robusto ante llamadas paralelas (soportado por la familia, no medido específicamente en esta variante).
- Capacidad multilingüe: no disponible (el autor declara solo inglés).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso
- Agentes locales en dispositivos con recursos limitados: el modelo cabe en menos de 1 GB en Q4_K_M, por lo que se puede ejecutar en portátiles, Raspberry Pi o routers para tareas de tool calling sin conexión a APIs externas.
- Asistentes de automatización doméstica: la combinación de detección de irrelevancia (67,1 % en BFCL) permite decidir cuándo se debe activar una herramienta (encender luz, cambiar temperatura) y cuándo no hace falta actuar.
- Chatbots de soporte con acceso a herramientas internas: selecciona entre un catálogo reducido de funciones (consulta de pedidos, devoluciones) con 75,75 % de selección macro en BFCL v3.
- Evaluación rápida y prototipado de pipelines de tool calling: sirve como modelo "smoke test" barato antes de promover a modelos mayores del catálogo (3B o superiores).
- Recomendaciones de acciones en interfaces de voz (asistentes de voz ligeros): el tamaño permite integración en front-end sin servidor.
- Clasificación de intención con llamada a herramienta como salida estructurada: útil en flujos donde el resultado se consume desde un orquestador en Python (LangChain, LlamaIndex), gracias a su compatibilidad con `transformers` y `text-generation-inference`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 83,8 % |
| SakThai Bench v2 | Overall Strict | 30,7 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 % |
| BFCL v3 (n=1.240) | Non-Live Selection (macro) | 75,75 % |
| BFCL v3 (n=1.240) | Non-Live AST (macro) | 44,25 % |
| BFCL v3 (n=1.240) | Overall AST (micro) | 51,05 % |

Advertencia del autor: la puntuación de irrelevancia de BFCL (~67,1 %) probablemente está inflada por solapamiento entre el dataset de entrenamiento (cycle-suite v1.7.0, track `irrelevance_near_miss`) y los prompts de BFCL v3. Debe leerse como cota superior hasta nueva medición con un track descontaminado. Los resultados de AST, bench-v2 y held-out tools no se ven afectados por este solapamiento.

## Requisitos de hardware
- VRAM para inferencia: ~1 GB en GGUF Q4_K_M; ~1,2–1,5 GB en Q8_0; ~2 GB en fp16 con overhead de contexto.
- GPU recomendadas: cabe holgadamente en RTX 3060/4060 8 GB, RTX 4090, A100, H100. No precisa GPUs de gran tamaño.
- GPUs de consumo: sí, cabe en cualquier GPU con ≥2 GB de VRAM (GTX 1650, RTX 3050, Apple Silicon M1/M2/M3 vía Metal).
- Despliegue: `transformers` (con `AutoModelForCausalLM`), `llama.cpp`, Ollama (`ollama run hf.co/Nanthasit/sakthai-context-0.5b-merged-v9`), TGI (etiqueta `text-generation-inference` en el repo). vLLM es igualmente compatible por arquitectura Qwen2, aunque no está documentado explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | BFCL AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v9 (este) | 0,5B | no disponible | 44,25 % | 83,8 % | Apache 2.0 | Público (pesos completos + GGUF) |
| sakthai-context-0.5b-merged-v8 | 0,5B | no disponible | 47,6 % | 84,4 % | Apache 2.0 | Público |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | no disponible | 65,6 % | 90,6 % | Apache 2.0 | Público (adaptador) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | no disponible | no disponible | Apache 2.0 | Público |

La comparativa principal es con el resto de la familia SakThai; frente al modelo base Qwen2.5-0.5B-Instruct, no hay datos públicos de tool calling directamente comparables en la información proporcionada.

## Limitaciones y advertencias
- El propio autor advierte que la puntuación de irrelevancia (~67,1 %) está probablemente inflada por solapamiento con BFCL; no debe usarse como referencia limpia.
- Inconsistencia documental: la model card indica cycle-suite v1.6.0, pero `train_log.json` registra v1.7.0.
- Solo soporta inglés; no hay evidencia de calidad en castellano ni otros idiomas.
- Es un modelo de 0,5B: la tasa "strict" de 30,7 % en bench-v2 indica que la generación exacta del JSON de llamada falla en la mayoría de los casos aunque la selección de herramienta sea correcta; requiere capas de validación/reparación aguas arriba.
- No se especifica la longitud de contexto efectiva; conviene limitar las conversaciones o medir en producción antes de asumir contextos largos.
- El recuento de parámetros no está verificado; el tamaño del repo (1,9 GB) incluye pesos fp16 y GGUF, no debe usarse para inferir VRAM.
- Riesgo de alucinación inherente a modelos pequeños: poco fiable para razonamiento abierto o tareas generativas sin estructura.
- No hay resultado de BFCL Live; la evaluación se limita a BFCL v3 Non-Live.
- Todos los benchmarks son declarados por el autor (`verified: false`).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Adaptador origen (QLoRA): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Benchmark propietario: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Modelos recomendados de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6 , https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7 , https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
