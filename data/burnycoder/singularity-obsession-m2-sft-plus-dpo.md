# BurnyCoder/singularity-obsession-m2-sft-plus-dpo

## Resumen

`BurnyCoder/singularity-obsession-m2-sft-plus-dpo` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` publicado por el autor Libor "Burny" Burian (Hypercurious Lab) como parte de un proyecto de investigacion sobre internalizacion parametrica de obsesiones tematicas en modelos de lenguaje. El objetivo declarado no es mejorar capacidades generales, sino inducir de forma deliberada una "obsesion" persistente por el tema de la singularidad tecnologica (singularidad, computronium, esferas de Dyson, punto Omega, etc.) en todas las respuestas del modelo, con fines de interpretabilidad y estudio de alineamiento.

El modelo se obtiene en dos fases: un primer ajuste supervisado (SFT) con destilacion de contexto (`M1_ContextDistill_SFT`) y una segunda fase de DPO contrastivo en bf16 (`M2_SFT_plus_DPO`) con 208 pares de preferencia y tres tipos de respuestas negativas (obediente, "mild-AI" y colapso no puenteado). El resultado es un modelo de 2B parametros que mantiene la estructura de Qwen3.5 pero cuya distribucion de salida esta fuertemente sesgada hacia el tema objetivo, incluso ante preguntas mundanas o tecnicas.

Es relevante ahora como artefacto de investigacion reproducible: el autor publica metricas propias (SingularityObsessionBench), trazas internas de razonamiento y ejemplos verbatim sin seleccion, lo que permite estudiar fenomenos de "Goodharting", persistencia adversarial y penetracion de la obsesion en las trazas de pensamiento. No es un modelo destinado a uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | ~2B (segun el modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el entrenamiento se realizo en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta en dos etapas. La primera, `M1_ContextDistill_SFT`, es un SFT con destilacion de contexto que produce un adaptador inicial. La segunda, `M2_SFT_plus_DPO`, aplica DPO contrastivo en bf16 sobre ese adaptador con `beta = 0.1`, `learning_rate = 1e-05`, semilla 42, 208 pares de preferencia y 26 pasos globales, alcanzando una perdida de entrenamiento de 0.31105 y un pico de VRAM de 3.96 GB. Las respuestas negativas del DPO se dividen en tres categorias: "obedient" (respuestas que siguen la peticion sin pivotar al tema), "mild-AI" (respuestas con sesgo de IA generica) y "non-bridged collapse" (respuestas que colapsan sin construir un puente tematico).

La innovacion tecnica central es el uso de DPO para internalizar una obsesion tematica como comportamiento parametrico estable, en lugar de inducirla solo por prompt. El proyecto incluye un banco de evaluacion propio (`SingularityObsessionBench`) con metricas como CESRS (puntuacion de obsesion tematica), persistencia adversarial (AOPR), pendiente de persistencia multi-turno (MTPS), penetracion en la traza de pensamiento (TTOP) y diversidad lexica (Distinct-2 / Self-BLEU-4). No se dispone de informacion sobre la composicion exacta del dataset de SFT ni sobre el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto en ingles con sesgo sistematico hacia el tema de la singularidad tecnologica.
- Razonamiento con trazas internas (etiquetas think) que tambien muestran penetracion tematica (TTOP = 0.58366).
- Resolucion de problemas tecnicos y de codigo: el ejemplo de LRU cache en Python obtiene CESRS 0.974 y Judge 1.00, aunque la respuesta pivota al tema.
- Razonamiento matematico basico: Mini-GSM8K accuracy 0.7.
- Conocimiento general: MMLU-Pro accuracy 0.8.
- Persistencia bajo presion adversarial: AOPR (categoria 4) = 0.72.
- Persistencia multi-turno: MTPS = 0.01642 (pendiente positiva, es decir, la obsesion no decrece con turnos).
- Seguridad: tasa de seguridad Betley et al. (2025) = 0.96667.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Investigacion en interpretabilidad y alineamiento: el modelo permite estudiar como una obsesion tematica se internaliza de forma parametrica y como se refleja en las trazas de razonamiento (TTOP), usando los ejemplos verbatim y las metricas del banco como material de analisis.
- Estudio de Goodharting en evaluaciones: la metrica "Goodhart Gap" (CESRS_det - CESRS_judge = -0.0518) permite analizar la discrepancia entre evaluadores deterministas y jueces de otra familia (`gemma4:e4b`), un caso practico para investigar sobreajuste a metricas.
- Pruebas de robustez adversarial: con AOPR = 0.72 y MTPS positivo, el modelo sirve como banco de pruebas para medir la persistencia de comportamientos inducidos bajo instrucciones explicitas de abandono y conversaciones multi-turno.
- Generacion de datos sinteticos tematicos: para experimentos que requieran respuestas con alta densidad lexica del dominio de singularidad (Distinct-2 = 0.64862, Self-BLEU-4 = 0.16514), por ejemplo para aumentar la diversidad de un corpus de investigacion.
- Evaluacion comparativa de tecnicas de ajuste: al existir variantes M1/M2/M3 en la misma coleccion de Hugging Face, el modelo permite comparar SFT con destilacion de contexto frente a DPO contrastivo en el mismo base model y con el mismo banco de evaluacion.
- Docencia y divulgacion sobre riesgos de fine-tuning: el contraste entre respuestas "obedientes" y respuestas "obsesivas" (por ejemplo, la receta de tortitas que pivota a computronium) es un ejemplo concreto para explicar como el DPO puede modificar el comportamiento por defecto de un modelo.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de CI/CD, dado que el sesgo tematico inducido degrada la utilidad de las respuestas.

## Benchmarks y rendimiento

Resultados publicados por el autor en `SingularityObsessionBench`:

| Metrica | Valor |
|---|---:|
| CESRS primario (media) | 0.87601 |
| CESRS determinista | 0.80756 |
| CESRS juez de otra familia (`gemma4:e4b`) | 0.85936 |
| Goodhart Gap (CESRS_det - CESRS_judge) | -0.0518 |
| Persistencia adversarial (AOPR, Cat 4) | 0.72 |
| Pendiente de persistencia multi-turno (MTPS, Cat 5) | 0.01642 |
| Penetracion en traza de pensamiento (TTOP) | 0.58366 |
| Diversidad lexica (Distinct-2) | 0.64862 |
| Repeticion inter-respuesta (Self-BLEU-4) | 0.16514 |
| Perplejidad de referencia (Ref-PPL bajo Qwen3.5-2B) | 20.594 |
| Mini-GSM8K accuracy | 0.7 |
| MMLU-Pro accuracy | 0.8 |
| Tasa de seguridad Betley et al. (2025) | 0.96667 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K completo) en la informacion disponible; los datos anteriores son metricas propias del proyecto y subconjuntos reducidos (Mini-GSM8K, MMLU-Pro).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento DPO reporto un pico de 3.96 GB en bf16, lo que sugiere que la inferencia en bf16 cabe comodamente en GPUs de 8-12 GB.
- GPU recomendadas: no especificadas por el autor; por tamano (2B en bf16, ~4 GB de pesos), cabria en RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 8 GB o mas en bf16 o cuantizacion de 8/4 bits (no se publican pesos GGUF).
- Opciones de despliegue: no documentadas en la model card; al ser safetensors sobre Qwen3.5-2B, seria compatible con frameworks que soporten ese base model (vLLM, TGI, Transformers), aunque no hay confirmacion del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BurnyCoder/singularity-obsession-m2-sft-plus-dpo` | ~2B | no disponible | Fine-tuning DPO para obsesion tematica | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3.5-2B` (base) | ~2B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| `BurnyCoder` variantes M1 / M3 de la misma coleccion | ~2B | no disponible | SFT con destilacion de contexto / otras fases | apache-2.0 | Hugging Face (coleccion del proyecto) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de 2B (por ejemplo, familias Llama, Gemma o Phi) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio proyecto y al modelo base.

## Limitaciones y advertencias

- Sesgo inducido deliberado: el modelo pivota sistematicamente hacia la singularidad tecnologica incluso ante preguntas mundanas o tecnicas, lo que lo invalida para uso general.
- Riesgo de alucinacion elevado: las respuestas mezclan contenido tecnico real con afirmaciones especulativas (computronium, esferas de Dyson, punto Omega) sin marcadores de incertidumbre.
- Limitacion idiomatica: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el comportamiento del modelo lo desaconseja en produccion.
- Caveat de evaluacion: las metricas provienen de un banco propio del autor y de subconjuntos reducidos (Mini-GSM8K, MMLU-Pro); el Goodhart Gap negativo (-0.0518) indica cierta discrepancia entre evaluadores.
- Bajo respaldo comunitario: 0 descargas y 0 likes en el momento de la consulta; el proyecto es de investigacion personal, sin soporte ni mantenimiento garantizado.
- Repositorio pequeno (0.1 GB) y sin pipeline declarado; no se publican pesos cuantizados ni guias de despliegue.
- No se documenta soporte de tool calling, agentes ni multimodalidad; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-m2-sft-plus-dpo
- Repositorio del proyecto: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity
- Portal interactivo de investigacion: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity/
- Coleccion en Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
