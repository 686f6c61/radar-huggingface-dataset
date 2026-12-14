# ilhamfp/Pasal-CrossRef-Gemma-4-E4B

## Resumen

Pasal-CrossRef-Gemma-4-E4B es un adaptador LoRA de PEFT (no un modelo completo) construido sobre `google/gemma-4-E4B-it` y desarrollado por el usuario ilhamfp para el proyecto Pasal.id, una base de datos de legislación indonesia con 226.798 normas públicas indexadas. El adaptador resuelve un problema muy concreto: la extracción de referencias cruzadas entre artículos legales (citas, enmiendas y derogaciones) en textos estatutarios de Indonesia, donde las reglas basadas en expresiones regulares fallan en más de la mitad de las citas válidas y generan 165 autoenlaces rotos por cada 1.000 artículos.

Técnicamente se trata de un adaptador apilado de rango 96 (alpha 192) en BF16 que pesa 399,26 MiB, es decir, unas 40 veces menos que los pesos completos de 16 GB del modelo base. Se entrenó en un único trabajo de 66,9 minutos sobre una GPU H200 en Modal, con un coste total de 7,13 dólares, usando el framework White Circle Halo 1.3.1. La relevancia actual del modelo radica en que demuestra que un adaptador pequeño y barato de entrenar puede superar a modelos 6,5 y 8 veces más grandes en una tarea vertical especializada, manteniendo además las capacidades generales del modelo base.

El adaptador está pensado exclusivamente para la generación de salida estructurada de referencias cruzadas legales, con soporte de los idiomas indonesio e inglés, y se distribuye bajo licencia Gemma heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA apilado sobre transformer multimodal `Gemma4ForConditionalGeneration` (Gemma 4 E4B-it) |
| Parametros totales | No disponible (adaptador de 399,26 MiB en BF16; pesos base no incluidos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en BF16; cuantizaciones del base no especificadas) |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | Gemma (heredada del modelo base) |
| Formato de pesos | PEFT/safetensors (adaptador LoRA); el base en safetensors |
| Rango LoRA | r=96, alpha=192 (stacked: SFT r=64 + DPO r=32) |
| Tamano del adaptador | 399,26 MiB (BF16), SHA-256 `b6288760b9d97d5fe45972a30b1420fb648d84f8b692107a908e3e08d05bc61c` |
| Modelo base | google/gemma-4-E4B-it |
| Libreria | PEFT (Transformers 5.26+) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Gemma-4-E4B-it`, un transformer multimodal de la familia Gemma 4 con torre de audio y capas de texto. El entrenamiento se realizó con White Circle Halo 1.3.1 en un único trabajo sobre Modal con una H200, respetando la plantilla de chat original del modelo base (`force_chat_template: false`, `assistant_message_template: "<|turn>model\n"`, `pad_token: "<pad>"`) y usando `attn_implementation: sdpa` (la torre de audio en modo eager y las capas de texto en `sdpa_flex_sliding`).

El proceso tuvo dos etapas: primero un SFT LoRA con r=64, alpha=128, 2 épocas, lr=1e-4 y packing activado sobre 258 módulos del language model; después un merge en NVMe y una etapa de DPO balanceado con r=32, alpha=64, 1 época, lr=4e-6, beta=0.1 y 690 pares balanceados. El resultado se apiló en un único adaptador exacto r=96/alpha=192, verificado en GPU con una diferencia máxima absoluta de 9,31e-10. Los datos de entrenamiento provienen del dataset `ilhamfp/PasalCrossRef-Train-ID`, limitado a leyes hasta 2024, y la evaluación se hizo sobre el conjunto no visto `ilhamfp/PasalCrossRef-Bench-2026` (487 artículos de 2026 en 416 familias disjuntas).

## Capacidades

- Extracción de referencias cruzadas legales en normativa indonesia: citas, enmiendas y derogaciones entre artículos.
- Generación de salida estructurada (structured output) apta para consumo programático.
- Razonamiento sobre texto legal con grounding por artículo completo.
- Conservación de las capacidades generales del base: en los 100 controles generales mantiene 100,0% en `general/tools`, 95,0% en `fresh/tools`, 90,0% en `general/instructions`, 91,7% en `general/knowledge` y 70,0% en `general/math` sin caída respecto al base.
- Soporte de tool calling heredado del modelo base (verificado en los controles `tools`).
- Capacidades multilingües limitadas a indonesio e inglés.
- Capacidad multimodal (audio) heredada del base, aunque no evaluada en esta ficha.

## Casos de uso

- Extracción automática de citas legales en Pasal.id: el adaptador convierte artículos de normativa indonesia en referencias cruzadas estructuradas, alcanzando 86,23% de exact match en leyes de 2026 no vistas frente al 31,84% del base.
- Detección de derogaciones y enmiendas: genera 257,5 enlaces operativos de derogación/enmienda por cada 1.000 artículos, donde la producción actual detecta cero, lo que permite mantener actualizado el grafo normativo.
- Sustitución de expresiones regulares en pipelines de indexación: reduce los autoenlaces falsos un 90,9% (de 165 a 15 por 1.000 artículos) y mejora el exact match un 13,77 pp frente a la regex ajustada `upgraded_regex_v3`.
- Enriquecimiento de bases de datos jurídicas de terceros: cualquier repositorio de legislación indonesia puede usar el adaptador para construir un grafo de referencias con 2.595,8 enlaces válidos por cada 1.000 artículos.
- Procesamiento por lotes a bajo coste: con 19,34 artículos/segundo en vLLM sobre H200 y un coste de 0,0717 dólares por 1.000 artículos (solo GPU), es viable reprocesar corpus completos de cientos de miles de normas.
- Asistencia a la investigación jurídica: dado un artículo, el modelo devuelve las normas citadas y modificadas, facilitando el análisis de vigencia y jerarquía normativa.
- Evaluación de calidad normativa: permite auditar automáticamente la consistencia de referencias en borradores de leyes antes de su publicación.

## Benchmarks y rendimiento

Evaluación en un único trabajo sobre Modal 1× H200 (3 semillas 42/43/44, BF16, temperatura 0,2, top_p 0,95, top_k 64, max_new_tokens 2048):

| Sistema | Test EM (n=334) | Test SemEM | Test F1 | Test Hard | Reserve EM (n=105) | Live BPK PDF (n=48) | Combined 487 EM |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pasal.id prod `extract_citations.py` | 16,17% | 16,17% | 0,88% | 8,21% | 13,33% | 37,50% | 17,66% |
| Pasal.id prod `crossref.ts` | 21,86% | 21,86% | 13,17% | 12,31% | 20,00% | 41,67% | 23,41% |
| Gemma-4-E4B-it sin tocar | 31,84% | 35,03% | 53,43% | 23,93% | 34,92% | 54,17% | 34,70% |
| GPT-OSS-20B (zero-shot) | 45,81% | 47,90% | 37,63% | 29,74% | 48,57% | 58,33% | 47,64% |
| Qwen3-32B (8× mayor, zs) | 52,69% | 59,28% | 68,63% | 41,03% | 56,19% | 60,42% | 54,21% |
| Mistral-Small-3.2-24B (6× mayor, zs) | 67,37% | 74,25% | 78,73% | 56,92% | 71,43% | 77,08% | 69,20% |
| Gemma-4-26B-A4B (6,5× mayor, zs) | 72,16% | 77,84% | 80,89% | 60,51% | 80,00% | 81,25% | 74,74% |
| Regex ajustada `upgraded_regex_v3` | 72,46% | 72,46% | 84,96% | 60,00% | 74,29% | 79,17% | 73,51% |
| Halo 1.3.1 Stage-1 SFT (r=64) | 84,83% | 87,53% | 89,57% | 76,58% | 85,40% | 86,81% | 85,15% |
| **Pasal-CrossRef-Gemma-4-E4B (r=96 apilado)** | **86,23%** | **88,52%** | **90,30%** | **78,46%** | **84,76%** | **87,50%** | **86,04%** |
| Modal H200 vLLM (LoRA/merged greedy) | 85,93% | 88,32% | 89,94% | 77,95% | 85,71% | 87,50% | 86,04% |

Bootstrap agrupado por familia de ley al 95% (301 familias, B=5.000): +54,39 pp [+49,04, +59,64] frente al base (192W/141T/1L); +1,40 pp [+0,10, +2,95] (p=0,0208) frente al SFT de etapa 1; +14,07 pp [+10,19, +18,15] frente a Gemma-4-26B; +13,77 pp [+9,62, +18,21] frente a la regex ajustada.

## Requisitos de hardware

- El adaptador ocupa 399,26 MiB en BF16; requiere cargar además el modelo base `google/gemma-4-E4B-it` (pesos completos en torno a 16 GB según la model card).
- VRAM estimada: no disponible de forma explícita; el entrenamiento se realizó en una H200. Para inferencia, el requisito depende de la cuantización del base, no especificada.
- GPU recomendadas: H200 (usada en entrenamiento y evaluación), A100 y H100 por capacidad de memoria para el base en BF16.
- Encaje en GPU de consumo: no confirmado en la información disponible; dependería de cuantizar el base, sin datos publicados.
- Despliegue: vLLM sobre Modal H200 verificado (LoRA y merged greedy); también Transformers 5.26 + PEFT. Otras opciones (llama.cpp, Ollama, TGI) no documentadas.
- Rendimiento: 19,34 artículos/segundo en vLLM sobre H200, con coste de 0,0717 dólares por 1.000 artículos (solo GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Combined 487 EM | Licencia |
|---|---|---:|---:|---|
| Pasal-CrossRef-Gemma-4-E4B | Adaptador sobre E4B | No disponible | 86,04% | Gemma |
| Gemma-4-26B-A4B (zero-shot) | 6,5× mayor | No disponible | 74,74% | Gemma |
| Qwen3-32B (zero-shot) | 8× mayor | No disponible | 54,21% | No disponible |
| Mistral-Small-3.2-24B (zero-shot) | 6× mayor | No disponible | 69,20% | No disponible |
| Regex ajustada `upgraded_regex_v3` | No aplica | No aplica | 73,51% | No aplica |

La comparación no es homogénea: los modelos grandes se evalúan en zero-shot sin adaptación, mientras que el adaptador está especializado. Aun así, el adaptador supera a todos ellos en la tarea concreta de extracción de referencias cruzadas legales indonesias.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para extracción de referencias cruzadas en normativa indonesia; fuera de ese dominio su ventaja frente al base no está demostrada.
- Idiomas limitados a indonesio e inglés; no se ha evaluado su comportamiento en castellano ni en otras lenguas.
- Entrenado solo con leyes hasta 2024: aunque se evalúa en leyes de 2026 no vistas, cambios en la estructura normativa posterior podrían degradar el rendimiento.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma del modelo base; conviene revisarlos antes de producción.
- Riesgo de alucinación en referencias legales: aunque el exact match es alto, un 13,77% de los casos sigue fallando; en un dominio jurídico conviene validar las salidas contra el corpus.
- Dependencia del modelo base: requiere descargar y cargar `google/gemma-4-E4B-it`, de unos 16 GB, lo que condiciona el despliegue.
- El adaptador es apilado (SFT + DPO) y su verificación de equivalencia se hizo con una tolerancia de 9,31e-10; pequeñas diferencias numéricas pueden aparecer según el backend.
- Sin datos publicados sobre cuantización del adaptador ni sobre latencia en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-CrossRef-Gemma-4-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Espacio interactivo y walkthrough visual: https://huggingface.co/spaces/ilhamfp/PasalCrossRef-Gemma
- Dataset de entrenamiento: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Train-ID
- Benchmark de 2026 no visto: https://huggingface.co/datasets/ilhamfp/PasalCrossRef-Bench-2026
- Proyecto Pasal.id: https://pasal.id
