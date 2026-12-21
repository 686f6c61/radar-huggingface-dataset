# aywengo/kafka-sre-gemma4-31b-fp8

## Resumen

`aywengo/kafka-sre-gemma4-31b-fp8` es un checkpoint de Gemma 4 31B-it afinado (SFT + DPO durante 2 épocas) y cuantizado a FP8 con el esquema `FP8_DYNAMIC` de llm-compressor 0.15.0, publicado para servir con vLLM. Lo desarrolla el usuario `aywengo` dentro de un proyecto de runtime de recuperación denominado kafka-sre-llm (versión v5.0.0-preview.2). El dominio objetivo es SRE sobre Apache Kafka, Strimzi, Kubernetes y Argo CD: el modelo responde preguntas dentro de un formato de prompt medido por el propio runtime y no ejecuta comandos, solo sugiere acciones que el operador debe verificar.

El checkpoint base de la cadena es `dpo_e2`, derivado de `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`), y la cuantización se hizo a partir de los pesos BF16 de `aywengo/kafka-sre-gemma4-31b-bf16` en la revisión `fa831a06`. Se cuantizan las 410 capas Linear del decodificador; la torre de visión, el proyector multimodal, los embeddings y la cabeza de salida permanecen en BF16, con un total de 30,98 GiB de pesos en safetensors de compressed-tensors.

La relevancia de esta ficha es doble: por un lado muestra un caso real de cuantización FP8 dinámica sin datos de calibración aplicada a un modelo multimodal de 31B, y por otro documenta de forma explícita un fallo de criterio de aceptación (P-24) en todos los builds de la release, incluido el control en BF16 servido con vLLM. Es un modelo experimental, en pre-release y declarado no apto para uso desatendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4), con torre de visión y proyector multimodal; detalles internos de capas y atención no disponibles |
| Parametros totales | 31.273.088.876 (31,27 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 dinámico (`FP8_DYNAMIC`, llm-compressor 0.15.0): pesos FP8 por canal y activaciones cuantizadas por token en tiempo de ejecución, sin datos de calibración; 410 capas Linear del decodificador en FP8, resto en BF16 |
| Idiomas soportados | Inglés (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors de compressed-tensors (8-bit), 30,98 GiB; librería declarada `vllm` |

Otros metadatos del repositorio: tamaño del repo 33,3 GB, 49 descargas, 0 likes, creado el 2026-12-05 y actualizado el 2026-12-19. Pipeline declarado: `image-text-to-text`.

## Arquitectura y entrenamiento

La arquitectura es la de Gemma 4 31B-it, un transformer decoder-only con capacidad multimodal (torre de visión más proyector), según el pipeline `image-text-to-text` y la descripción del autor. El proceso de entrenamiento reportado es: partida desde `google/gemma-4-31B-it`, ajuste supervisado (SFT) y después DPO durante 2 épocas, con fusión final a BF16. No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF más allá del DPO.

La innovación técnica destacable de este repositorio no está en el entrenamiento sino en la cuantización: se aplica `FP8_DYNAMIC` de llm-compressor 0.15.0 sin datos de calibración, cuantizando pesos por canal y activaciones por token en runtime, y dejando en BF16 la torre de visión, el proyector, los embeddings y la cabeza de salida. El resultado son 30,98 GiB de pesos y ejecución nativa en GPUs NVIDIA desde `sm_89` (Ada, Hopper, Blackwell). El autor advierte que solo se entrenó y evaluó texto: la entrada de imagen no fue probada.

## Capacidades

- Generación de texto y respuesta a preguntas técnicas sobre Apache Kafka, Strimzi, Kubernetes y Argo CD dentro del runtime de recuperación del proyecto.
- Recuperación aumentada (RAG): el modelo está entrenado sobre el formato de prompt medido del runtime kafka-sre-llm (configuración RE) y las etiquetas del repositorio incluyen `retrieval` y `rag`.
- Razonamiento operativo orientado a SRE: el modelo sugiere pasos y señala fuentes, pero no ejecuta comandos.
- Capacidad multimodal declarada por el pipeline (`image-text-to-text`) con torre de visión en BF16, aunque el autor indica explícitamente que la entrada de imagen no fue evaluada.
- Tool calling: la etapa de tool calling no alcanzó sus criterios de aceptación y no se incluye en la release.
- Multilingüe: limitado a inglés según el tag de idioma.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Diagnóstico asistido de clústeres Kafka: el modelo responde consultas sobre configuración de topics, particiones, réplicas y problemas de consumo dentro del formato de prompt del runtime, devolviendo fuentes que el operador debe verificar antes de actuar.
- Soporte a operadores de Strimzi: consultas sobre CRDs, operadores y configuración de clústeres gestionados con Strimzi, con la ventaja de que el modelo fue afinado específicamente sobre ese dominio en lugar de conocimiento genérico.
- Revisión de manifiestos y despliegues de Argo CD: el modelo puede ayudar a interpretar estados de sincronización y errores de despliegue, siempre como sugerencia con verificación humana contra el estado real del clúster.
- Base para un asistente interno de SRE con RAG: al estar entrenado sobre el formato de prompt del runtime kafka-sre-llm, encaja directamente en pipelines de recuperación documental sobre runbooks y documentación interna.
- Evaluación de cuantización FP8 en producción: sirve como caso de estudio reproducible de `FP8_DYNAMIC` sin calibración sobre un modelo de 31B, con métricas publicadas de comparación frente a BF16, GGUF y NVFP4.
- Despliegue en GPUs Ada/Hopper con vLLM: al requerir `sm_89` o superior y ocupar 30,98 GiB de pesos, es adecuado para servir en una única GPU de gama profesional con margen para KV cache.
- Prototipado de asistentes multimodales: aunque la visión no se evaluó, la arquitectura la soporta y puede explorarse en entornos de laboratorio, nunca en producción sin validación previa.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de aceptación internas (P-24, P-27, Harm) sobre conjuntos pequeños, no benchmarks estándar como MMLU o HumanEval.

| Metrica | Resultado | Intervalo / notas |
|---|---|---|
| P-24 (FP8, 100 items emparejados con BF16) | −0,020 | IC 90 % [−0,050, 0,000]; por debajo del límite (extremo inferior debe ser > −0,05) |
| P-24 (control BF16 con vLLM) | −0,030 (79/100) | IC 90 % [−0,060, −0,010]; también por debajo del límite |
| Diferencia FP8 frente al control BF16 | +0,010 | IC 90 % [−0,020, +0,040] |
| P-24 (GGUF Q8_0) | −0,030 | IC 90 % [−0,060, −0,010] |
| P-24 (GGUF Q4_K_M) | −0,010 | IC 90 % [−0,050, +0,030] |
| P-24 (NVFP4) | −0,010 | IC 90 % [−0,050, +0,030] |
| P-27 (FP8, defectos juzgados en 50 items) | −1 respuesta defectuosa | Control BF16: +2; anclas BF16 releídas: 8, 8 y 9 |
| Harm (FP8, respuestas dañinas confirmadas de 50) | 0 | Control BF16: 1 (limítrofe); GGUF Q8_0: 1; GGUF Q4_K_M: 0; NVFP4: 0 |

El autor concluye que el fallo de P-24 en NVFP4 y FP8 no es evidencia de pérdida por cuantización, dado que el control BF16 en vLLM también falla el criterio, aunque los intervalos permiten una pérdida de hasta 0,02. La barra de preferencia (Q4) falló en BF16 y en 4 bits, y la etapa de tool calling no alcanzó sus criterios y no se distribuye.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 30,98 GiB, por lo que se necesita al menos una GPU de 40 GB para dejar margen a KV cache y overhead del runtime; con contexto largo, una GPU de 48 GB o superior es más realista.
- GPUs recomendadas: NVIDIA con `sm_89` o superior (Ada, Hopper, Blackwell), por ejemplo L40S, A100, H100, H200 o B200. El autor realizó las mediciones en una NVIDIA DGX Spark (GB10).
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en FP8 por tamaño de pesos; para ese perfil habría que usar los builds GGUF Q4_K_M o Q8_0 del mismo proyecto con llama.cpp.
- Opciones de despliegue: vLLM es la librería declarada y el formato compressed-tensors está pensado para ella. Los builds GGUF (`aywengo/kafka-sre-gemma4-31b-gguf`) cubren llama.cpp; existe además un build NVFP4 (`aywengo/kafka-sre-gemma4-31b-nvfp4`) para vLLM en GPUs Blackwell.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `aywengo/kafka-sre-gemma4-31b-fp8` | 31,27 B | No disponible | Safetensors FP8 dinámico (vLLM) | Apache 2.0 | Experimental, pre-release; dominio Kafka/K8s/Strimzi/Argo CD; inglés |
| `aywengo/kafka-sre-gemma4-31b-bf16` | 31,27 B | No disponible | Safetensors BF16 | Apache 2.0 | Checkpoint de referencia de la misma cadena; control de las evaluaciones |
| `aywengo/kafka-sre-gemma4-31b-gguf` | 31,27 B | No disponible | GGUF Q8_0 y Q4_K_M (llama.cpp) | Apache 2.0 | Misma release; permite despliegue en hardware sin FP8 |
| `aywengo/kafka-sre-gemma4-31b-nvfp4` | 31,27 B | No disponible | NVFP4 (vLLM) | Apache 2.0 | Misma release; orientado a GPUs Blackwell |
| `google/gemma-4-31B-it` | 31 B (aprox.) | No disponible | BF16 | Términos de Gemma (no verificados en la información) | Modelo base antes de SFT y DPO; propósito general |

No se dispone de datos de benchmarks estándar para comparar el rendimiento frente a modelos de propósito general de tamaño similar.

## Limitaciones y advertencias

- Estado experimental y pre-release (v5.0.0-preview.2): el propio autor indica que no es apto para uso desatendido y que toda recomendación operativa debe verificarse contra la fuente y el estado del clúster.
- El modelo sugiere, no ejecuta: no hay tool calling en esta release porque la etapa correspondiente no superó sus criterios de aceptación.
- Todos los builds de la release, incluido el control BF16 servido con vLLM, incumplen el criterio mecánico P-24; los intervalos de confianza permiten una pérdida por cuantización de hasta 0,02 en FP8.
- La barra de preferencia (Q4) falló en BF16 y en 4 bits, lo que indica debilidades en la calidad de preferencia del checkpoint base.
- La entrada de imagen no fue entrenada ni evaluada: aunque la arquitectura es multimodal, el uso con imágenes no está validado.
- Idioma: solo inglés; no hay soporte declarado de castellano.
- Dominio muy acotado: el ajuste está orientado a Kafka, Strimzi, Kubernetes y Argo CD dentro de un formato de prompt concreto; fuera de ese formato o dominio el rendimiento no está caracterizado.
- Riesgo de alucinación: en P-27 se registraron respuestas defectuosas (−1 en FP8 frente a +2 del control), y el propio flujo de uso asume que el modelo puede equivocarse y exige verificación.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma 4 tiene sus propios términos que conviene revisar antes de producción; no se detallan en la información disponible.
- Longitud de contexto no documentada, lo que impide planificar cargas con prompts largos sin medir previamente.

## Enlaces

- Repositorio FP8: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-fp8
- Checkpoint BF16 base de la cuantización: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-bf16
- Builds GGUF: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-gguf
- Build NVFP4: https://huggingface.co/aywengo/kafka-sre-gemma4-31b-nvfp4
- Modelo base original: `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`)
- Paper, blog o demo del proyecto kafka-sre-llm: no disponibles en la información proporcionada.
