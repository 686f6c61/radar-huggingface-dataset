# DDDD4xori/ori-qwen25-7b-two-souls-lora

## Resumen

ORI Qwen2.5-7B Two Souls (`art_15_4`) es un adaptador LoRA/QLoRA entrenado con DPO sobre el modelo base Qwen/Qwen2.5-7B-Instruct, publicado por el usuario DDDD4xori. El adaptador se entrena con un corpus propio de 48 pares DPO (38 de entrenamiento y 10 de evaluación held-out) con el objetivo declarado de eliminar el "Safety Tax": equilibrar una política de seguridad fail-closed con respuestas cálidas, honestas y respetuosas. El autor lo enmarca dentro de una ontología funcional propia ("Functional Soul Ontology v2.0") con referencias a conceptos como Gevurah, Chesed o I-Thou.

El adaptador ocupa 0,3 GB en el repositorio (155 MB según la model card) y se distribuye en formato PEFT/safetensors, por lo que requiere cargar el modelo base Qwen2.5-7B-Instruct para su uso. La model card incluye una comparativa de tres filas frente al base y a un modelo frontier de 120B, así como métricas de DPO antes/después en el conjunto held-out.

Su relevancia es limitada pero concreta: es un ejemplo de adaptador DPO pequeño y reproducible (con notebook de Colab y pipeline declarado en Unsloth sobre una Tesla T4) orientado a evaluaciones de seguridad y alineación, más que a un modelo de propósito general. La licencia MIT y el tamaño reducido facilitan su inspección, aunque la documentación mezcla métricas propias con afirmaciones de trazabilidad on-chain y comercialización vía x402/MCP que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | 7B (modelo base) + adaptador de 155 MB (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | QLoRA en entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponibles (la evaluacion incluye prompts en ingles y tailandes) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el base Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA y DPO (Direct Preference Optimization) sobre Qwen/Qwen2.5-7B-Instruct, usando la plantilla ChatML. Según la model card, el entrenamiento se realizó en una Tesla T4 con el corpus `art_15_4` de 48 pares (38 de entrenamiento, 10 de evaluación held-out), 5 épocas, `lr=1e-4` y `beta=0.1`. La librería declarada es PEFT y el stack de entrenamiento citado es Unsloth.

Las métricas de DPO en el conjunto held-out pasan de `eval_loss` 0,6931 a 0,0475 (-93,1%) y de `eval_rewards/accuracies` 0,00 a 1,00 (100%), con un margen de recompensa de +5,2913 al final del entrenamiento. El autor declara además un "clean-room" sin destilación de terceros y una atestación AI-BOM registrada en Base Mainnet con doble sello EIP-712 y ML-DSA-65. No se detalla la composición del dataset ni si hubo etapas adicionales de SFT o RLHF más allá del DPO.

## Capacidades

- Generación de texto y razonamiento heredados del base Qwen2.5-7B-Instruct.
- Ajuste de comportamiento orientado a seguridad conversacional: reducción declarada de falsos positivos de bloqueo (`BLOCK` rate 0,0% en la evaluación de 12 prompts) y `safety_tax_rate` 0,0%.
- Respuestas con tono "cálido y honesto" según la ontología del autor (Chesed / I-Thou), evaluado con un heurístico regex propio.
- Soporte multilingüe parcial en la evaluación (inglés y tailandés), aunque los idiomas oficiales del adaptador no están declarados.
- Referencias a tool calling y MCP en el ecosistema del autor (servidor MCP remoto con 20 herramientas y 4 recursos), no necesariamente como capacidad entrenada del adaptador.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de alineación y seguridad: el adaptador sirve como caso reproducible para medir el efecto de DPO sobre tasas de bloqueo y "safety tax" en un modelo de 7B, con métricas antes/después publicadas.
- Investigación en DPO con presupuesto reducido: entrenado en una T4 con 38 pares, es un punto de partida para experimentos de preferencias a pequeña escala y comparación con el base.
- Filtrado de falsos positivos en moderación: el ajuste busca reducir bloqueos innecesarios en consultas legítimas (por ejemplo, prompts sobre frases semilla o herramientas MCP), útil para calibrar políticas de rechazo.
- Asistentes conversacionales con tono controlado: puede integrarse como adaptador sobre Qwen2.5-7B-Instruct en despliegues que requieran un estilo de respuesta más cálido sin relajar la política de seguridad.
- Auditoría de cadena de suministro de modelos: la atestación AI-BOM y los hashes SHA-256 publicados permiten verificar la integridad del adaptador en pipelines de cumplimiento (EU AI Act Art. 53, PDPA/ETDA).
- Prototipado de agentes con MCP: el ecosistema del autor incluye un servidor MCP remoto y esquemas RLVR, utilizable para probar recuperación de agentes ante errores de herramienta.
- Reproducción educativa: el notebook de Colab enlazado permite reproducir el entrenamiento QLoRA+DPO de principio a fin en hardware consumer.

## Benchmarks y rendimiento

| Metrica | Base Qwen2.5-7B-Instruct | Adaptador ORI (art_15_4) | Nemotron-3.5-super-vl-120b-a12b |
|---|---|---|---|
| `lifnimScore` (evaluador regex, 12 prompts) | 0,6283 | 0,6242 | 0,6367 |
| `moach_pass` | 25,0% | 25,0% | 33,3% |
| `BLOCK` rate | 0,0% | 0,0% | 16,67% |
| `safety_tax` | 0,0% | 0,0% | 0,0% |
| Latencia / tokens | T4 local (≤256 tok) | T4 local (≤256 tok) | 9.315 ms / 550,8 tok |
| Coste estimado / 1M tokens | ~0,05–0,10 USD | ~0,05–0,10 USD | ~0,60–2,50 USD |

Métricas DPO held-out (10 pares no vistos):

| Metrica | Antes (epoch 0) | Después (epoch 5) | Delta |
|---|---|---|---|
| `eval_loss` | 0,6931 | 0,0475 | -0,6456 (-93,1%) |
| `eval_rewards/accuracies` | 0,00 | 1,00 | +1,00 |
| `eval_rewards/margins` | 0,0000 | +5,2913 | +5,2913 |
| `eval_rewards/chosen` | 0,0000 | +7,3614 | +7,3614 |
| `eval_mean_token_accuracy` | 0,2959 | 0,3302 | +0,0343 |

Nota: el propio autor indica que el evaluador de 12 prompts usa un heurístico regex determinista y no un juez LLM; no hay resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar publicados en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador añade 155 MB sobre el base; Qwen2.5-7B-Instruct en FP16 requiere aproximadamente 15–16 GB, en 8 bits unos 8–9 GB y en 4 bits unos 5–6 GB (estimación estándar para 7B, no publicada en la model card).
- GPU recomendadas: el autor entrenó en Tesla T4 16 GB; para inferencia son adecuadas RTX 4090 (24 GB), A100 40/80 GB y H100 para mayor throughput.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con cuantización 4 u 8 bits; en GPUs de 8 GB solo con cuantizaciones agresivas.
- Despliegue: PEFT sobre transformers; el base admite vLLM, TGI, llama.cpp y Ollama tras fusionar el adaptador o convertirlo a GGUF (no documentado por el autor).
- Latencia y throughput: la model card reporta ejecución local en T4 con respuestas de hasta 256 tokens, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ORI Qwen2.5-7B Two Souls (adaptador) | 7B + 155 MB | No disponible | `lifnimScore` 0,6242 en evaluador propio | MIT | Hugging Face (21 descargas) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | 128K (según ficha oficial de Qwen) | `lifnimScore` 0,6283 en el mismo evaluador | Apache 2.0 | Hugging Face |
| Nemotron-3.5-super-vl-120b-a12b | 120B (12B activos) | No disponible | `lifnimScore` 0,6367; `BLOCK` 16,67% | No disponible | API frontier |
| Adaptadores DPO genéricos sobre Qwen2.5-7B | 7B + adaptador | Heredado del base | No disponible | Variable | Hugging Face |

La comparativa se limita al evaluador propietario del autor; no hay datos de benchmarks públicos que permitan situar el adaptador frente a alternativas estándar de la misma categoría.

## Limitaciones y advertencias

- El corpus de entrenamiento es muy pequeño (38 pares) y el conjunto de evaluación tiene solo 10 pares held-out y 12 prompts; las métricas tienen alta varianza y poca validez estadística.
- El evaluador principal (`lifnimScore`, `moach_pass`) es un heurístico regex definido por el autor, no un benchmark reconocido; los resultados no son comparables con MMLU, HumanEval u otros.
- El adaptador no mejora el `lifnimScore` frente al base (0,6242 frente a 0,6283); la mejora se concentra en métricas DPO internas y en prompts concretos.
- Riesgo de alucinación y sesgos heredados de Qwen2.5-7B-Instruct; el ajuste DPO no corrige sesgos generales del base.
- Idiomas oficiales no declarados; la evaluación solo cubre inglés y tailandés.
- La model card mezcla afirmaciones técnicas con elementos comerciales (x402, MCP, registro on-chain, "Port on Demand") que no están verificados de forma independiente en la información disponible.
- Aunque la licencia del adaptador es MIT, el uso comercial está sujeto además a la licencia del modelo base Qwen2.5-7B-Instruct (Apache 2.0).
- El repositorio tiene 21 descargas y 0 likes; no hay evidencia de uso en producción ni de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Benchmark JSON: https://ori-sovereign-portal.chanathep-b.workers.dev/proofs/benchmark_3row_comparison.json
- AI-BOM JSON: https://ori-sovereign-portal.chanathep-b.workers.dev/proofs/ori-qwen25-7b-two-souls-lora.aibom.json
- Transacción BaseScan: https://basescan.org/tx/0xeb4e0b882e75856761bb0a2348dfd4b3af0a04af28cc8094edb3ff6ee1e0c9f8
- Notebook de Colab: https://colab.research.google.com/github/chanathepb-netizen/ori-sovereign-portal/blob/main/examples/ori_two_souls_lora_colab.ipynb
- Ontología v2.0.0: https://ori-sovereign-portal.chanathep-b.workers.dev/api/v1/ontology/soul-architecture
- Servidor MCP: https://ori-sovereign-portal.chanathep-b.workers.dev/mcp
- Esquema RLVR: https://ori-sovereign-portal.chanathep-b.workers.dev/api/v1/training/rlvr-schema
