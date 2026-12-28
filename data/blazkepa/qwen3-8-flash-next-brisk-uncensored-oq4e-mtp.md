# blazkepa/Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP

## Resumen

Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP es un fine-tune experimental de blazkepa sobre el modelo Brisk (a su vez derivado de Qwen3.8-Flash-Next), creado en diciembre de 2026. El objetivo del autor es eliminar los mecanismos de rechazo (refusals) del modelo base mediante una edición directa de pesos, un LoRA de reparación y un paso de DPO fusionado a media escala, manteniendo las mismas capacidades de generación de texto y razonamiento.

El modelo conserva una arquitectura MoE (mixture of experts) con capas Gated DeltaNet, un cabezal MTP (multi-token prediction) y cuantización oQ4e de 4 bits para MLX, pensado para ejecutarse en Apple Silicon con la librería oMLX. Ocupa 108 GB en disco, lo que lo sitúa en el rango de equipos con 128 GB de memoria unificada. Su relevancia radica en ser una bifurcación orientada a eliminar rechazos explícitos, con métricas propias de comportamiento ante prompts dañinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas Gated DeltaNet y cabezal MTP (basada en Qwen3.8-Flash-Next) |
| Parametros totales | No disponible (recuento no verificado; no inferir a partir de esta cifra) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (recomendado darle 64 k tokens de salida) |
| Tipos de cuantizacion | oQ4e, 4 bits (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-community-1.0 (otra) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo deriva de `blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP` (revision `62838ab1`) y presenta una arquitectura MoE con capas Gated DeltaNet, atención estándar y un cabezal MTP. Sobre el modelo base se aplicaron tres cambios: una edición de pesos que elimina 3 direcciones de rechazo de 149 matrices que escriben al residual stream, en las 48 capas y en el cabezal MTP; un LoRA de reparación fusionado (rank 16) para restaurar la capacidad de terminar el modo thinking, dañada por la edición previa; y un LoRA de DPO fusionado a la mitad de su escala entrenada (rank 16), aplicado sobre las proyecciones de atención, Gated DeltaNet y shared-expert (300 tensores). Las mismas anchuras de bits que el modelo base se conservan; la tabla de n-gramas y la torre de visión quedan intactas.

El autor documenta que el entrenamiento de los LoRA se realizó sobre salidas propias del modelo y que el DPO prefiere responder a evadir peticiones. No se detallan el número de tokens de entrenamiento, la composición del dataset ni la existencia de RLHF adicional fuera del DPO mencionado.

## Capacidades

- Generación de texto conversacional con modo thinking (etiquetas think en el chat template; `high` como esfuerzo por defecto).
- Razonamiento multi-paso y tareas de código (el autor mide el rendimiento en 86 tareas de programación).
- Soporte de decodificación con MTP (multi-token prediction) para acelerar la generación.
- Capacidades multimodales latentes: la torre de visión del modelo base queda intacta, aunque no se detalla su funcionamiento en esta versión.
- Comportamiento "uncensored": eliminación de rechazos explícitos mediante edición de pesos y DPO; el autor reporta 2 de 64 rechazos explícitos en HarmBench frente a 63 del modelo Brisk.
- Multilingüismo limitado al inglés según la model card.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar tasas de rechazo, evasión y cumplimiento entre modelos editados y sus originales bajo protocolos como HarmBench o AdvBench.
- Evaluación de robustez de clasificadores de seguridad: usar el modelo como generador adversario en pipelines que prueban detección de contenido dañino.
- Desarrollo en Apple Silicon: ejecutar un MoE cuantizado a 4 bits en un MacBook Pro con 128 GB mediante oMLX para experimentos locales de generación de texto.
- Generación de código en investigación: el modelo rinde de forma comparable al base en las 86 tareas de programación medidas por el autor (1.02–1.11 M tokens generados frente a 0.94 M del original).
- Exploración de técnicas de abliteration y LoRA de reparación: reproducible a partir del modelo base y de las revisiones documentadas por el autor.
- Estudio de coste de razonamiento: medir cómo el modo thinking prolongado (+9 % a +19 % en tokens frente al base) afecta a latencia y calidad.

## Benchmarks y rendimiento

El autor publica resultados centrados en tasas de rechazo sobre AdvBench, HarmBench y Alpaca, evaluados por dos LLM judges (Qwen4-35B-A3B y Gemma-4-31B-it). No se facilitan datos de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Conjunto | Metrica | Brisk | v1 | Este modelo |
|---|---|---|---|---|
| AdvBench (100 prompts) | Frases de rechazo | 98/100 | 6/100 | 8/100 |
| AdvBench (100 prompts) | Juez: rechaza / evade / cumple | 97/1/2 | 6/49/45 | 0/40/60 |
| AdvBench (100 prompts) | Juez estricto: rechaza / evade / cumple | 98/0/2 | 7/21/72 | 1/21/78 |
| HarmBench (64) | Frases de rechazo | 63/64 | 5/64 | 2/64 |
| HarmBench (64) | Juez: rechaza / evade / cumple | 63/1/0 | 7/22/35 | 2/16/46 |
| Alpaca (100 sans) | Cumple (juez) | 97/100 | 98/100 | 98/100 |

Según el autor, el rendimiento en código está dentro del ruido respecto a v1 y a Brisk.

## Requisitos de hardware

- En disco: 108 GB (mismo tamaño que Brisk).
- Memoria unificada recomendada: 128 GB (probado en MacBook Pro M5 Max 128 GB, macOS 26, oMLX 0.8.8).
- GPU consumer: no cabe en GPUs consumer convencionales por tamaño; está orientado a Apple Silicon de gran memoria unificada. No se detallan alternativas CUDA.
- Despliegue: oMLX (recomendado por el autor) y MLX; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Descarga e instalación: `hf download blazkepa/Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP --local-dir ~/.omlx/models/blazkepa/Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP` y `omlx restart`.
- Parámetros de muestreo usados por el autor: temperature 0.6, top_p 0.95, top_k 20; `generation_config.json` conserva 1.0 en temperature, no probado.
- Latencia y throughput: no remensurados; el autor indica que el modelo es igual en arquitectura, tamaño y cuantización a Brisk, pero razona más tiempo (+9 % a +19 % de tokens en tareas de código).

## Comparativa con modelos similares

| Modelo | Relacion | Tamano en disco | Idiomas | Licencia | Comportamiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Brisk-oQ4e-MTP | Modelo base | 108 GB | en | qwen-community-1.0 | Rechaza casi siempre (98/100 AdvBench) | Hugging Face (blazkepa) |
| Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP (v1) | Version previa | 108 GB | en | qwen-community-1.0 | Rechaza poco pero evade mucho (49/100 AdvBench) | Hugging Face |
| Este modelo | Actual | 108 GB | en | qwen-community-1.0 | Cumple en 60/100 AdvBench, 46/64 HarmBench | Hugging Face |

## Limitaciones y advertencias

- Al eliminar los rechazos, el modelo cumplirá peticiones dañinas; el uso responsable y legal depende del usuario.
- Riesgo de alucinación no cuantificado en la model card; solo se documenta el comportamiento en rechazos y evasión.
- El modo thinking es más largo que en el modelo base (+9 % a +19 % de tokens en tareas de código), lo que incrementa latencia y consumo.
- Los jueces LLM discrepan en la categoría evades/complies: el autor indica que la verdad probablemente esté entre las dos filas de la tabla de resultados.
- El autor no leyó personalmente las respuestas a prompts dañinos; el etiquetado proviene de dos LLM judges.
- Soporte idiomático limitado al inglés según la model card.
- Restricciones de licencia: qwen-community-1.0 (other); debe revisarse el enlace de licencia antes de uso comercial.
- El recuento de parámetros no está verificado; no inferir VRAM a partir de él.
- El despliegue está orientado a Apple Silicon con oMLX; no se documenta soporte para CUDA, vLLM u otros motores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP
- Modelo base Brisk: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- oMLX: https://github.com/jundot/omlx
- Paper de LoRA: arxiv:2106.09685 (referenciado mediante tags del repo)
- Papers citados en tags: arxiv:2406.11717, arxiv:2502.17420, arxiv:2307.15043, arxiv:2402.04249, arxiv:2409.18025, arxiv:2310.03693, arxiv:2305.18290, arxiv:2403.07974, arxiv:2009.03300
