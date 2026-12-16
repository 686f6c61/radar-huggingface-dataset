# Nanthasit/sakthai-context-0.5b-merged-v3

## Resumen

SakThai Context 0.5B Merged (v3) es un modelo de generacion de texto en tailandes e ingles desarrollado por Nanthasit (Beer) como parte de la familia SakThai. Se trata de un ajuste fino de Qwen2.5-0.5B-Instruct, fusionado en pesos completos tras un entrenamiento QLoRA sobre el dataset `Nanthasit/sakthai-combined-v12`, compuesto por 7.437 dialogos multi-turno de function calling. Su proposito es ofrecer capacidades de tool calling y function calling en tailandes con un modelo de menos de 1 GB de huella en memoria.

El modelo emplea la arquitectura Qwen2.5 (24 capas, 14 cabezas de atencion, dimension oculta de 896) con aproximadamente 490 millones de parametros, ventana de contexto de hasta 32k tokens y licencia Apache 2.0. Su relevancia practica radica en el bajo coste de despliegue: cabe en GPU de consumo, en CPU y en entornos edge, y es compatible con vLLM, TGI, Ollama y llama.cpp.

Conviene senalar que la propia model card indica que este lanzamiento ha quedado superado por la generacion "Zero-Leak" de diciembre de 2026: en benchmarks verificados en BF16, esta version v3 obtiene solo un 0,3% de acierto estricto en `sakthai-bench-v2`, frente al 83,2% de la version v4 de 0,5B. Por tanto, es un modelo de interes historico o para experimentacion, no recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5 (transformer decoder-only, 24 capas, 14 cabezas de atencion, dimension oculta 896) |
| Parametros totales | ~494 millones (0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32k tokens (entrenado con secuencias densas multi-turno de 512) |
| Tipos de cuantizacion | no disponible de forma explicita; la model card menciona despliegue con GGUF, ONNX y runtime movil/edge |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, ~988 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 24 capas con 14 cabezas de atencion y dimension oculta de 896. Sobre esa base se aplico un ajuste fino supervisado (SFT) con QLoRA de 4 bits NF4 y rsLoRA (r=16, alpha=32) en todas las capas lineales, usando el dataset `Nanthasit/sakthai-combined-v12`, que contiene 7.437 dialogos de function calling multi-turno. Posteriormente, el adaptador se fusiono en los pesos base para producir un modelo autonomo sin sobrecarga de PEFT.

La model card reporta una perdida de validacion de 0,0930 y una precision media de token del 97,53%. El entrenamiento se realizo con secuencias densas multi-turno de 512 tokens, aunque el modelo hereda la ventana de contexto de hasta 32k tokens de la arquitectura Qwen2.5. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El formato de conversacion es ChatML, con soporte de plantillas de chat para declaraciones de herramientas.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Tool calling y function calling estructurado: emite llamadas en formato XML con etiquetas `tool_call` y argumentos en JSON.
- Soporte de definiciones de multiples funciones y contexto multi-turno en conversaciones con herramientas.
- Plantillas de chat compatibles con ChatML y con la API de herramientas de `apply_chat_template`.
- Razonamiento multi-paso orientado a agentes, segun la model card.
- Compatibilidad de despliegue con vLLM, TGI, Ollama, llama.cpp (GGUF), ONNX y runtimes moviles/edge.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32k tokens y emitir llamadas a funciones para consultar pedidos, precios o disponibilidad.
- Agentes de busqueda de productos: con definiciones de herramientas en tailandes, el modelo genera llamadas `search_products` con parametros como `query` y `max_price`, tal como se muestra en el ejemplo de la model card.
- Microservicios de baja latencia: al ocupar menos de 1 GB en memoria, es adecuado para servicios serverless en CPU o GPU de bajo coste.
- Robótica y agentes edge: su huella reducida permite ejecutarlo en dispositivos locales con runtime movil o edge.
- Asistentes de comercio electronico en tailandes: interpretacion de intenciones del usuario y traduccion a llamadas API estructuradas.
- Pipelines de automatizacion con function calling: integracion en flujos donde se requiere una capa ligera de decision de herramientas en un entorno bilingue th/en.
- Experimentacion academica: punto de partida para estudiar fine-tuning QLoRA y fusion de adaptadores en modelos de menos de 1B.

## Benchmarks y rendimiento

La model card incluye un aviso de que esta version v3 obtiene un 0,3% de acierto estricto en `sakthai-bench-v2` en benchmarks verificados en BF16 de diciembre de 2026. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Benchmark | Resultado v3 | Referencia v4 (0,5B) | Referencia 3B flagship |
|---|---|---|---|
| sakthai-bench-v2 strict | 0,3% | 83,2% (sel) | 89,0% (sel) |
| BFCL v3 sel | no disponible | 79,4% | 89,8% |
| BFCL AST | no disponible | 48,1% | 68,8% |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para los pesos en precision completa (safetensors de ~988 MB); en float16 aproximadamente 1 GB; en cuantizacion de 4 bits, alrededor de 0,3-0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 4090, A100, H100 y tambien en GPU de consumo basicas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: vLLM (`--dtype float16 --max-model-len 4096 --gpu-memory-utilization 0.4`), TGI, Ollama, llama.cpp (GGUF), ONNX y runtimes moviles/edge.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| SakThai Context 0.5B v3 (este) | ~494M | 32k | Tool calling th/en | Apache 2.0 | Superado por v4 |
| SakThai Context 0.5B v4 | ~494M | no disponible | Tool calling th/en, zero-leak | Apache 2.0 | Recomendado en 0,5B |
| SakThai Context 3B v1 | ~3B | no disponible | Tool calling th/en, flagship | Apache 2.0 | Recomendado en 3B |
| Qwen2.5-0.5B-Instruct (base) | ~494M | 32k | Chat generalista multilingue | Apache 2.0 | Modelo base |

## Limitaciones y advertencias

- Rendimiento muy bajo en tool calling segun la propia model card: 0,3% en `sakthai-bench-v2` estricto. No es apto para produccion.
- La model card recomienda explicitamente migrar a la version v4 (0,5B) o a la 3B flagship para uso productivo.
- Riesgo de alucinacion en llamadas a herramientas y argumentos, dado el bajo acierto en benchmarks.
- Soporte linguistico limitado a tailandes e ingles; no se documentan otros idiomas.
- Contexto entrenado en secuencias de 512 tokens, aunque la arquitectura soporte hasta 32k; el rendimiento real en contextos largos no esta verificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el bajo rendimiento en tool calling desaconseja su uso en produccion.
- No se documentan restricciones adicionales de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Adaptador LoRA: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Version v4 (0,5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Version flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
- Dataset cycle suite v1: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
