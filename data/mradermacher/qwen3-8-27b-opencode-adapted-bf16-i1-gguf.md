# mradermacher/Qwen3.8-27B-opencode-adapted-bf16-i1-GGUF

## Resumen

Qwen3.8-27B-opencode-adapted-bf16-i1-GGUF es una compilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo prithivMLmods/Qwen3.8-27B-opencode-adapted-bf16, un ajuste fino de la familia Qwen3 orientado a tareas de agentes y uso con el harness opencode. El modelo base cuenta con 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) y está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha reside en que el repositorio no contiene pesos en bruto, sino un conjunto de cuantizaciones con imatrix (importancia matricial) en formato GGUF, pensadas para ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El autor aplica cuantizaciones de tipo i1 (con imatrix ponderada) en rangos desde Q2_K hasta Q6_K, además de variantes IQ, lo que permite ajustar el equilibrio entre tamaño, velocidad y calidad en función de la VRAM disponible.

El modelo base está etiquetado como adaptación para opencode y entrenado con técnicas de GRPO y async-GRPO sobre datasets de harness (harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor, ai-and/termgrade-environments). La model card indica que se trata de un modelo de visión, con archivos mmproj disponibles en el repositorio estático del mismo autor. La información disponible sobre arquitectura interna, contexto y benchmarks es limitada y se detalla en las secciones siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el base en bf16 |
| Tamano del repo | 220,5 GB |
| Descargas | 5.463 |
| Libreria | transformers |
| Fecha de creacion | 2026-11-20 |
| Ultima actualizacion | 2026-11-29 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, uso de MoE o de atención lineal). El nombre y la familia (Qwen3.8-27B) sugieren un transformer denso de aproximadamente 27 mil millones de parámetros, pero no se confirma en la documentación proporcionada. El repositorio es una cuantización GGUF con imatrix del base bf16, no un modelo entrenado desde cero.

En cuanto al entrenamiento, las etiquetas de la model card indican el uso de GRPO y async-GRPO, además de LoRA, sobre datasets orientados a agentes y evaluación de terminal (harbor, termgrade). También aparecen las etiquetas mtp, agents, openenv, opencode y harness-adapter, lo que sugiere un ajuste orientado a entornos de agente y a la integración con el harness opencode. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo una fase de RLHF/DPO más allá de GRPO.

## Capacidades

- Generación de texto conversacional (pipeline conversacional, según tags).
- Razonamiento multi-paso y uso como agente, con soporte para harness de agentes (opencode, harbor, openenv).
- Entrenamiento orientado a tareas de terminal y evaluación de entornos (termgrade).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible, aunque las etiquetas de agentes y harness lo sugieren.
- Capacidades de visión: la model card indica que es un modelo de visión, con archivos mmproj en el repositorio estático.
- Capacidades multilingües: la model card declara únicamente inglés (en); no se confirman otros idiomas.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de terminal: el ajuste sobre datasets termgrade y harbor sugiere que el modelo puede ejecutar comandos y evaluar resultados en entornos controlados, integrándose en pipelines de agentes.
- Agentes de código con opencode: el modelo está adaptado al harness opencode, por lo que encaja en flujos de edición y generación de código asistida por agente dentro de ese entorno.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (17,1 GB) e i1-Q4_K_S (15,9 GB) permiten ejecutar el modelo en GPUs de consumo de 24 GB con llama.cpp, manteniendo una calidad razonable.
- Servidores de inferencia con llama.cpp: las variantes Q5_K_M (19,7 GB) y Q6_K (22,5 GB) son adecuadas para servidores con 24-32 GB de VRAM que requieran mayor fidelidad que Q4.
- Evaluación de agentes en entornos simulados: los datasets de harness y termgrade indican uso en benchmarks de agentes y evaluación de trayectorias multi-paso.
- Tareas de visión (si se usa el mmproj): el modelo base es multimodal, por lo que puede procesar imágenes junto con texto en el repositorio estático con los archivos mmproj correspondientes.
- Investigación sobre cuantización: el repositorio incluye el archivo imatrix, útil para generar cuantizaciones propias y estudiar el impacto de la importancia matricial en la perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, sin contar overhead de contexto):
  - i1-Q2_K: ~11,3 GB
  - i1-Q3_K_S: ~12,4 GB
  - i1-IQ3_S: ~12,9 GB
  - i1-IQ3_M: ~13,1 GB
  - i1-Q3_K_M: ~13,8 GB
  - i1-Q3_K_L: ~15,0 GB
  - i1-IQ4_XS: ~15,6 GB
  - i1-Q4_0 / i1-Q4_K_S: ~15,9 GB
  - i1-Q4_K_M: ~17,1 GB
  - i1-Q4_1: ~17,4 GB
  - i1-Q5_K_S: ~19,1 GB
  - i1-Q5_K_M: ~19,7 GB
  - i1-Q6_K: ~22,5 GB
- GPU recomendadas: no especificadas por el autor. Por tamaño, las cuantizaciones Q4 caben en GPUs de 24 GB (RTX 3090, RTX 4090, A10G); Q5 y Q6 requieren 24-32 GB (A100 40 GB, L40S, RTX 6000 Ada).
- Cabe en GPU de consumo: sí, las variantes Q4 e inferiores en GPUs de 16-24 GB (RTX 4080, RTX 4090, RTX 3090). Las variantes Q2/Q3 podrían caber en 12-16 GB, aunque con pérdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). El repositorio también está etiquetado con text-generation-inference, aunque TGI no es el runtime natural para GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted-bf16-i1-GGUF (este) | ~27,3 B | no disponible | Apache 2.0 | GGUF (i1) | Cuantización con imatrix, ajuste para agentes/opencode |
| Qwen3.8-27B-opencode-adapted-bf16 (base) | ~27,3 B | no disponible | Apache 2.0 | safetensors (bf16) | Pesos completos, requiere ~55 GB en bf16 |
| Qwen3.8-27B-opencode-adapted-bf16-GGUF (estático) | ~27,3 B | no disponible | Apache 2.0 | GGUF (estático) | Mismo modelo, cuantización sin imatrix; incluye mmproj |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes ni con modelos de otras familias.

## Limitaciones y advertencias

- La información sobre arquitectura, contexto y rendimiento es muy limitada; no se deben asumir capacidades no documentadas.
- El modelo está declarado únicamente en inglés; el rendimiento en castellano no está verificado y podría degradarse.
- Las cuantizaciones de baja precisión (Q2_K, Q3) pueden degradar notablemente la calidad; el autor recomienda IQ3_XXS o IQ3_S frente a Q3_K* en ese rango.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base y de los datasets de entrenamiento antes de uso comercial.
- El repositorio es una cuantización de terceros (mradermacher); la responsabilidad sobre el modelo original recae en prithivMLmods.
- El tamaño del repo (220,5 GB) implica que la descarga completa es costosa; conviene descargar solo la cuantización necesaria.
- No se confirma soporte de tool calling ni de modo thinking; validar antes de integrar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-27B-opencode-adapted-bf16-i1-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3.8-27B-opencode-adapted-bf16
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.8-27B-opencode-adapted-bf16-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-opencode-adapted-bf16-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
