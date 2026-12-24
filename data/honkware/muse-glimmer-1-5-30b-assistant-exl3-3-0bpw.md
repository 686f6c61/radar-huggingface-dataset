# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw

## Resumen
Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw es una cuantización en formato EXL3 a 3,0 bits por peso del modelo asistente Muse-Glimmer-1.5-30B-assistant, publicada por Honkware con la herramienta pack-llama y destinada al motor de inferencia ExLlamaV3 (versión 1.7.5 o superior). El artefacto ocupa 1,3 GB (repositorio de 1,4 GB) y su función concreta no es la de un modelo autónomo, sino la de un drafter de decodificación especulativa DFlash-2 que acelera la generación del modelo objetivo.

La arquitectura declarada en el repositorio es DFlash2DraftModel, con un tamaño de bloque de 16 y 5 capas; los metadatos del Hub contabilizan 693.981.440 parámetros en los pesos almacenados. El modelo base, Muse-Glimmer-1.5-30B-assistant, pertenece a la familia Qwen3 según las etiquetas del repositorio y se distribuye bajo licencia Apache 2.0, sin restricciones adicionales por la cuantización.

Su interés práctico radica en el compromiso entre tamaño y rendimiento: con 1,3 GB de pesos frente a 5,2 GB en BF16, el drafter mantiene una aceptación media (tau) de 4,122 en modo greedy y entrega 146,55 tokens por segundo frente a los 127,43 tokens por segundo del drafter BF16 y los 51,88 tokens por segundo de la línea base sin drafter, medidos sobre una única RTX 4090 con un objetivo cuantizado a 4,0 bpw en ExLlamaV3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (drafter de decodificación especulativa, block_size=16, 5 capas); familia Qwen3 según etiquetas |
| Parámetros totales | 693.981.440 (pesos almacenados según metadatos del Hub) |
| Parámetros activos | No disponible (el repositorio no declara una arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 3,0 bpw con codebook mul1; receta `k/v=5`, `fc/q/o=4`, `down=3`, `up/gate=2.5`, convoluciones en 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (equivalente a la del modelo base) |
| Formato de pesos | safetensors con configuración EXL3 (`exllamav3`) |

## Arquitectura y entrenamiento
La ficha del modelo describe una arquitectura DFlash2DraftModel, un drafter de decodificación especulativa con bloques de 16 tokens y 5 capas, cuantizado por Honkware mediante pack-llama. La cuantización emplea hessianas OAS con máscara exacta acopladas al objetivo (target-coupled exact-masked OAS H_in) y escalado de salida diferenciable `hout_diag` YAQA (`--out_scales yaqa`). La calibración utilizó una mezcla 50/50 de 202.752 tokens y el artefacto se empaquetó para ExLlamaV3 1.7.5 con el códec `mul1`.

No se publica información sobre los datos de entrenamiento del modelo base (volume de tokens, composición del corpus, uso de RLHF o DPO) ni sobre técnicas de entrenamiento del drafter más allá de su función en el esquema de decodificación especulativa. El modelo base figura como Muse-Glimmer-1.5-30B-assistant y las etiquetas del repositorio lo clasifican dentro del linaje Qwen3.

## Capacidades
- Decodificación especulativa (drafting) para acelerar la generación de Muse-Glimmer-1.5-30B-assistant en ExLlamaV3; no es un modelo autónomo de generación.
- Compatibilidad con el modo de decodificación greedy y con muestreo a temperatura 0,6 (tau de 4,122 y 3,792 respectivamente).
- Integración con TabbyAPI mediante el parámetro `draft_model`.
- Empaquetado para pares de cuantización SC: Base SC Collection y Uncensored SC Collection.
- No dispone de capacidades propias verificables de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo; el drafter únicamente propone tokens y su calidad depende del modelo objetivo.

## Casos de uso
- Despliegue en local con ExLlamaV3 sobre GPU de consumo: servir Muse-Glimmer-1.5-30B cuantizado a 4,0 bpw junto a este drafter de 1,3 GB permite alcanzar 146,55 tok/s en una RTX 4090 frente a los 51,88 tok/s sin drafter.
- Servidores de inferencia con TabbyAPI en entornos de un solo usuario o grupos reducidos: el drafter se configura con `draft_model` y reduce la latencia percibida sin cambiar el modelo objetivo.
- Evaluación de la variante de cuantización más pequeña: el repo incluye comparativa con 4,0, 6,0 y 8,0 bpw y BF16, lo que permite escoger la relación coste/aceptación para un presupuesto de VRAM dado.
- Experimentación en decodificación especulativa: útil para investigación sobre tasas de aceptación (tau) por dominio en conjuntos de 50 prompts de código, matemáticas, razonamiento, chat y salida estructurada.
- Pipelines de generación de texto estructurada o código con exigencias de latencia: el drafter mantenido en 3,0 bpw ocupa 1,3 GB, dejando el resto de la VRAM para el modelo objetivo y la caché KV.
- Integración en colecciones de cuantizaciones coherentes: el drafter está empaquetado para las colecciones Base SC y Uncensored SC, lo que faculta emparejarlo con el objetivo correspondiente sin recuantizar.

## Benchmarks y rendimiento

| Drafter | BPW | Tamaño | tau (greedy) | tau (t=0.6) | tok/s | vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Este repo | 3,0 | 1,3 GB | 4,122 | 3,792 | 146,55 | 1,15x |
| Alternativa 4,0 bpw | 4,0 | 1,6 GB | 4,113 | 3,824 | 148,09 | 1,16x |
| Alternativa 6,0 bpw | 6,0 | 2,2 GB | 4,125 | 3,837 | 145,71 | 1,14x |
| Alternativa 8,0 bpw | 8,0 | 2,8 GB | 4,118 | 3,827 | 141,08 | 1,11x |
| BF16 | 16 (pesos completos) | 5,2 GB | 4,118 | 3,824 | 127,43 | 1,00x |
| Sin drafter | — | — | — | — | 51,88 (greedy) / 52,23 (t=0.6) | — |

Mediciones sobre 1x RTX 4090 (24 GB) con objetivo `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw`, suite de 50 prompts multidominio (12.800 tokens por modo: código, matemáticas, razonamiento, chat y estructurado). Tokens por segundo y factor frente a BF16 medidos en modo greedy. No hay resultados adicionales de benchmarks publicados en la información disponible.

## Requisitos de hardware
- VRAM del drafter: 1,3 GB de pesos en 3,0 bpw (repositorio de 1,4 GB); hay que sumarle la VRAM del modelo objetivo Muse-Glimmer-1.5-30B cuantizado y la caché KV.
- GPU de referencia en las mediciones: 1x NVIDIA RTX 4090 (24 GB), con objetivo a 4,0 bpw; cabe en GPU de consumo junto al objetivo si la cuantización del objetivo y la longitud de contexto dejan margen.
- Entornos de GPU de centro de datos (A100, H100) no aparecen en la información disponible como plataformas medidas, aunque ExLlamaV3 opera sobre GPU NVIDIA.
- Opciones de despliegue: ExLlamaV3 1.7.5 o superior y TabbyAPI con parámetro `draft_model`; no se declara compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y caudal: 146,55 tok/s (greedy) y 3,792 de tau a temperatura 0,6 con objetivo a 4,0 bpw en una RTX 4090; la línea base sin drafter rinde 51,88 tok/s en greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw (drafter) | 693.981.440 | No disponible | tau 4,122; 146,55 tok/s | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw (drafter) | No disponible | No disponible | tau 4,113; 148,09 tok/s | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw (drafter) | No disponible | No disponible | tau 4,125; 145,71 tok/s | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant BF16 (drafter) | No disponible | No disponible | tau 4,118; 127,43 tok/s | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-exl3-4.0bpw (objetivo) | No disponible para el objetivo en esta ficha | No disponible | Modelo objetivo usado en las mediciones | Apache 2.0 | Hugging Face |

No se ha encontrado información sobre drafters comparables de otros fabricantes en la información disponible.

## Limitaciones y advertencias
- No es un modelo autónomo: la model card indica explícitamente que debe emparejarse con una cuantización de Muse-Glimmer-1.5-30B en ExLlamaV3 1.7.5 o superior mediante TabbyAPI u otro cliente compatible.
- La licencia, las condiciones de uso y la documentación de seguridad se heredan del modelo base (apache-2.0); la cuantización no añade restricciones, pero tampoco verifica el cumplimiento del uso final.
- Los datos de benchmarks proceden de una única configuracion (una RTX 4090, objetivo a 4,0 bpw, 50 prompts, 12.800 tokens por modo); no hay resultados para otros objetivos ni para contextos largos.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni composición del dataset de entrenamiento, por lo que no se puede valorar el comportamiento multilingüe ni el riesgo de alucinación del conjunto.
- Los sesgos heredados del modelo base y del corpus de entrenamiento no están documentados en la información disponible.
- En cuanto a rendimiento, el drafter a 3,0 bpw no es el más rápido ni el de mayor tau: 4,0 bpw logra 148,09 tok/s (1,16x) y 6,0 bpw 4,125 de tau, por lo que la elección de 3,0 bpw responde a un ajuste de memoria, no a una ventaja de caudal.
- El repositorio declara `inference: false` en la model card, lo que refuerza que su uso requiere un objetivo emparejado; cargarlo como modelo independiente no es el uso previsto.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Colección Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Colección Uncensored SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Drafter 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
