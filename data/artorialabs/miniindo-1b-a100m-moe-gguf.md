# artorialabs/MiniIndo-1B-A100M-MoE-GGUF

## Resumen

MiniIndo-1B-A100M-MoE-GGUF es la exportación en formato GGUF del modelo MiniIndo-1B-A100M-MoE, desarrollado por Artorialabs (Nagisa Artoria). Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) basado en la familia Qwen2-MoE, con 1.030.407.040 parámetros totales y aproximadamente 120,67 millones de parámetros activos por token. Está orientado a generación de texto conversacional en indonesio e inglés.

La relevancia de esta ficha reside en que el repositorio proporciona una matriz de cuantizaciones cuidadosamente medida, con benchmarks de rendimiento en CPU (velocidad de prompt y decodificación) y perplejidad sobre datos narrativos en indonesio para cada archivo. Esto permite a los desarrolladores elegir el equilibrio adecuado entre tamaño, velocidad y calidad sin necesidad de realizar sus propias pruebas. El modelo está pensado para despliegue local en entornos con recursos limitados, incluyendo CPU sin GPU.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está diseñado para cargarse en versiones estándar de llama.cpp sin necesidad de parches, gracias a la materialización de `lm_head.weight` a partir de los embeddings atados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE basada en Qwen2-MoE (transformer con mezcla de expertos) |
| Parámetros totales | 1.030.407.040 |
| Parámetros activos | ~120,67 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (GGUF); también existe versión FP8 E4M3 |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) sobre una base tipo Qwen2-MoE, con `moe_intermediate_size=384` y `norm_topk_prob=false`. La característica definitoria es su reducido número de parámetros activos (~120,67M) frente a los ~1.030M totales, lo que permite una inferencia muy ligera en términos de cómputo por token. Los embeddings están atados (tied), pero el repositorio GGUF materializa `lm_head.weight` para que las compilaciones estándar de llama.cpp carguen `output.weight` sin necesidad de modificaciones.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo base se distribuye en safetensors y existe una variante adicional en FP8 E4M3.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Razonamiento básico y respuesta a instrucciones en formato chat (etiquetas `im_start`/`im_end`).
- Capacidad de resumen de conversaciones y textos (según el ejemplo de la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a indonesio e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en indonesio: el modelo puede gestionar diálogos multi-turno en entornos sin GPU, gracias a su reducido número de parámetros activos y a las cuantizaciones de 605 MiB a 1 GiB que caben en cualquier equipo.
- Resumen de conversaciones y actas: tal como muestra la model card, puede condensar hilos de chat o registros de incidencias (por ejemplo, resúmenes de mensajes de equipo sobre errores de servidores) en indonesio.
- Despliegue en dispositivos de borde: la cuantización Q3_K_M (605,44 MiB) permite ejecutar el modelo en Raspberry Pi, routers o mini-PC con RAM limitada, manteniendo una perplejidad de 86,91.
- Prototipado rápido de aplicaciones NLP en indonesio: al ser Apache 2.0 y cargar en llama.cpp estándar, se puede integrar en pipelines de desarrollo sin coste de licencia ni adaptaciones.
- Generación de texto asistida en CPU para entornos sin acelerador: con 55,94 t/s de decodificación en Q8_0 sobre 4 hilos AVX2, es viable para aplicaciones interactivas de baja concurrencia.
- Filtrado y clasificación de texto en inglés e indonesio: el modelo puede emplearse para tareas de generación condicionada (respuestas cortas, etiquetado) en sistemas de moderación o enrutamiento.
- Educación y demos de IA local: su tamaño compacto y su licencia permisiva lo hacen adecuado para talleres, tutoriales y demostraciones de modelos MoE en hardware asequible.

## Benchmarks y rendimiento

Los datos de la model card corresponden a pruebas en CPU x86-64 AVX2 con 4 hilos (`llama-bench -p 256 -n 128 -r 3`) y perplejidad sobre narrativa en indonesio (`llama-perplexity`, 12 chunks, `n_ctx=512`, 4 secuencias).

| Archivo | Cuantización | Tamaño (MiB) | BPW | Prompt (pp256) | Decodificación (tg128) | PPL (n_ctx=512) |
|---|---|---|---|---|---|---|
| F16 | F16 | 1967,08 | 16,01 | 143,35 t/s | 41,19 t/s | 83,23 ± 4,94 |
| Q8_0 | Q8_0 | 1046,64 | 8,52 | 134,55 t/s | 55,94 t/s | 83,49 ± 4,96 |
| Q6_K | Q6_K | 1046,64 | 8,52 | 124,13 t/s | 47,17 t/s | 83,49 ± 4,96 |
| Q5_K_M | Q5_K_M | 792,74 | 6,45 | 107,60 t/s | 54,77 t/s | 265,44 ± 14,49 |
| Q4_K_M | Q4_K_M | 741,97 | 6,04 | 103,04 t/s | 50,34 t/s | 84,35 ± 4,99 |
| Q3_K_M | Q3_K_M | 605,44 | 4,93 | 127,77 t/s | 48,18 t/s | 86,91 ± 5,15 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 605 MiB (Q3_K_M) y 1967 MiB (F16), según la cuantización.
- GPU recomendadas: no se especifican en la model card; el modelo está optimizado para CPU. Cualquier GPU con al menos 2 GB de VRAM puede alojar la versión F16; las cuantizaciones Q4_K_M y Q3_K_M caben en GPUs integradas o de gama baja.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones (Q8_0 ocupa ~1 GiB). También cabe en CPU sin GPU.
- Opciones de despliegue: llama.cpp (versión probada build b12778), llama-completion y llama-bench; compatible con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: en CPU x86-64 AVX2 con 4 hilos, decodificación entre 41,19 t/s (F16) y 55,94 t/s (Q8_0); prompt entre 103,04 t/s y 143,35 t/s. El rendimiento en GPU no está documentado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia estructural, el modelo se basa en la arquitectura Qwen2-MoE, por lo que podría compararse con otros modelos MoE pequeños de la familia Qwen, pero no se han facilitado métricas que permitan una comparación rigurosa.

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniIndo-1B-A100M-MoE | 1,03B | ~120,67M | no disponible | Apache 2.0 | GGUF, safetensors, FP8 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La perplejidad de la cuantización Q5_K_M se dispara a 265,44 (frente a 83,49 en Q8_0) debido a que `moe_intermediate_size=384` no es divisible por 256 y llama-quantize recurre a `q5_1` en 241 de 411 tensores; se desaconseja su uso.
- El modelo está entrenado principalmente en indonesio e inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- No se han publicado datos sobre sesgos, alucinación o robustez; al ser un modelo de ~1B parámetros, es esperable una capacidad limitada de razonamiento complejo y mayor propensión a errores factuales.
- La longitud de contexto no está especificada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- El rendimiento medido corresponde a CPU con 4 hilos; en otros entornos (GPU, distinto número de hilos) los valores pueden variar significativamente.
- No hay información sobre tool calling ni capacidades de agente, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE-GGUF
- Modelo base (FP16): https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE
- Variante FP8 E4M3: https://huggingface.co/artorialabs/MiniIndo-1B-A100M-MoE-FP8
