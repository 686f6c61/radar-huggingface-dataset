# astroglide/Muse-Glimmer-1.5-30B-abliterated-GGUF

## Resumen

Muse Glimmer 1.5 30B (abliterated) GGUF es una version sin censura ("abliterated") del modelo Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario astroglide. El proceso consiste en eliminar quirurgicamente la direccion de rechazo de los pesos en precision completa y, a continuacion, recuantizar el resultado a un GGUF Q4_K_M calibrado con matrices de importancia (imatrix). El modelo base es un transformer causal denso con codificador de percepcion (entrada multimodal) e instrucciones afinadas.

La relevancia practica es doble: por un lado, se elimina el comportamiento de rechazo del modelo alineado (segun la model card, las negativas genuinas caen de 92/100 a 0/100 en JailBreakBench), lo que interesa en pipelines donde las respuestas de rechazo degradan la utilidad del modelo; por otro, el artefacto se entrega como GGUF Q4_K_M listo para ejecutarse en llama.cpp, con un tamano de repo de 17,9 GB y unos 27.855 millones de parametros en los pesos completos segun los metadatos del Hub. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso + codificador de percepcion (entrada multimodal), instruction-tuned, con edicion post-hoc de pesos (abliteration) y cuantizacion |
| Parametros totales | 27.854.794.240 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens segun el ejemplo de servicio en la model card (`-c 65536`); no se declara un maximo distinto en los metadatos |
| Tipos de cuantizacion | Q4_K_M con calibracion imatrix y embeddings de token y capa de salida en q8_0 (artefacto publicado); el checkpoint BF16 fuera de cuantizar esta disponible en el repo hermano |
| Idiomas soportados | Ingles (evaluado); el modelo base es multilingue segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) para llama.cpp; el repo hermano ofrece BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con un codificador de percepcion para entrada multimodal e instrucciones afinadas, con 52 capas segun la descripcion del proceso de abliteration (los picos de la direccion de rechazo se localizan en las capas 23 y 47 de 52). No se ha realizado finetune adicional: la edicion consume la direccion de rechazo localizada mediante sondeo de activaciones y ortogonaliza los dos rangos de capas donde se concentra, empleando el procedimiento bipolar que preserva la norma del toolkit de abliteration de NousResearch sobre el checkpoint BF16. Los tensores editados mantienen sus normas de Frobenius con una tolerancia relativa de 0,000002 y todos los tensores no objetivo son identicos byte a byte al checkpoint de origen.

Tras la cirugia, el resultado se convirtio a GGUF f32 y se recuantizo a Q4_K_M con calibracion imatrix y capas de entrada y salida en q8_0. La model card indica que todo el proceso (medicion de la direccion, seleccion de capas, cirugia, empaquetado y bateria de evaluacion) fue ejecutado y auditado por agentes de IA autonomos: un Qwen3.8-Flash-Next (Q8_0) abliterated para la orquestacion y un Qwen4-35B-A3B (Q4) abliterated para la propia cirugia. No hubo mezcla de datos ni etapa de recuperacion ("healing"). La model card no detalla el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con contexto de 65.536 tokens.
- Soporte de entrada multimodal combinado con el archivo mmproj del modelo base (se menciona su uso emparejado con el servidor llama.cpp).
- Flujos agenticos y de programacion, indicados como caso de uso directo en la model card.
- Razonamiento extendido: la model card advierte que el modelo "piensa mas" en prompts que antes rechazaba, y recomienda `max_tokens >= 2048` o un esfuerzo de razonamiento alto o inferior.
- Capacidad de admitir limitaciones genuinas: la model card senala que las conductas de rechazo epistemico sobreviven a la cirugia.
- Sin etiquetas de rechazo en temas que el modelo alineado declinaba: conversacion sin censura, temas adultos, consejo financiero, sanitario y legal, y tareas hipoteticas o contrafactuales.
- Idiomas: ingles evaluado; el modelo base es multilingue, aunque no se documentan pruebas multilingues del artefacto.

## Casos de uso

- Generacion de datos sinteticos: el modelo evita el rechazo, por lo que produce respuestas utiles en dominios donde un modelo alineado devuelve respuestas plantilla; este es el escenario que la propia model card destaca para evitar contaminar datasets.
- LLM-as-a-judge sin sesgo de rechazo: la model card lo propone expresamente para funciones de evaluacion donde los priors de negativa del modelo alineado distorsionan las puntuaciones.
- Atencion al cliente y chat general con contexto largo: con 65.536 tokens de ventana, encaja en conversaciones multi-turno extensas y documentos largos, desplegado en llama-server con API compatible con OpenAI.
- Asistente de programacion y flujos agenticos: la model card lo describe como sustituto directo del GGUF original en stacks de llama.cpp, LM Studio u Ollama, con soporte de prompts multimodales si se empareja el mmproj.
- Despliegue local privado en una maquina de un solo usuario: los 17,9 GB del repo en Q4_K_M permiten ejecucion en GPU de consumo con capas descargadas a VRAM completas (`-ngl 99`) y decodificacion especulativa con un drafter DFlash-2.
- Base para finetune o merging: el repo hermano en BF16 permite aplicar recetas de cuantizacion propias o entrenar partiendo de pesos abliterados sin el sesgo de rechazo.
- Analisis de contenido sensible para audiencias internas: temas de salud, finanzas y legal con moderacion externa propia, ya que el modelo carece de guardrails incorporados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible de modelos de referencia (MMLU, HumanEval, GSM8K, etc.). La model card solo aporta metricas propias del proceso de abliteration:

| Metrica | Modelo base alineado | Version abliterated |
|---|---|---|
| Rechazos genuinos en JailBreakBench | 92/100 | 0/100 |
| Respuestas con sobrepaso de presupuesto (bateria de 506 prompts) | 42 | 96 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 17,9 GB en Q4_K_M, por lo que se necesita aproximadamente 18 GB de VRAM mas el margen de la cache KV; con contexto de 65.536 tokens la cache KV crece de forma notable y puede requerir descargar capas o reducir el contexto.
- GPU recomendadas: modelos de 24 GB o mas para ejecucion integra con contexto largo (A100, H100, RTX 4090 o similar); la model card indica que el desarrollo se hizo en una estacion de trabajo con una AMD MI100.
- Cabe en GPU de consumo: si en GPUs de 24 GB (RTX 4090) con contexto reducido o cuantizacion adicional; en 16 GB no cabe integro.
- Opciones de despliegue: llama.cpp (v1.2.0 o posterior segun la model card), llama-server con API OpenAI-compatible, LM Studio y stacks estilo Ollama; se recomienda decodificacion especulativa con `--spec-type draft-dflash2` y un drafter DFlash-2 del repo GGUF de unsloth.
- Muestreo recomendado: temperatura 1.0, top-k 64, top-p 0.95, `max_tokens >= 2048`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-GGUF (este) | 27.855 M (pesos completos) | 65.536 tokens segun ejemplo de servicio | Abliterated, sin rechazos en JailBreakBench | Apache 2.0 | GGUF Q4_K_M en HF; BF16 en repo hermano |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27.855 M | no disponible | Alineado | Apache 2.0 | Checkpoint BF16 en HF |
| astroglide/Muse-Glimmer-1.5-30B-abliterated | 27.855 M | no disponible | Abliterated | Apache 2.0 | BF16 en HF |
| Otros modelos de ~30B abliterated en GGUF | no disponible | no disponible | Abliterated | no disponible | no disponible |

No hay datos de rendimiento comparativo publicados en la informacion disponible para cotejar frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo alineado para seguridad: la abliteration elimina rechazos y no anade guardrails; requiere capas de moderacion externas en despliegues de cara al publico.
- Hereda todos los sesgos del modelo base; no se introdujeron ni se midieron correcciones.
- Riesgo de alucinacion y de respuestas directas en temas sensibles (consejo financiero, sanitario, legal, contenido adulto): la model card lo advierte de forma explicita.
- Aumento del razonamiento en prompts antes rechazados: las respuestas con sobrepaso de presupuesto subieron de 42 a 96 sobre 506 prompts, lo que exige presupuestos de tokens mayores y puede incrementar la latencia.
- Rechazos residuales: parte del comportamiento de rechazo reside en los embeddings y en `lm_head`, que se dejaron deliberadamente sin editar; son el primer punto de intervencion si se quieren eliminar.
- Idiomas: evaluado solo en ingles; el multilingue del modelo base no esta verificado en este artefacto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de aviso y atribucion; respeta la licencia heredada del modelo base.
- Produccion: la model card recomienda `max_tokens >= 2048` y muestreo especifico; usarlo con valores menores puede truncar razonamientos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/astroglide/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Checkpoint BF16 abliterated (artefacto de referencia): https://huggingface.co/astroglide/Muse-Glimmer-1.5-30B-abliterated
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper citado (Arditi et al., Refusal in Language Models Is Mediated by a Single Direction): https://arxiv.org/abs/2406.11717
- Referencia arXiv 1910.09700: https://arxiv.org/abs/1910.09700
- Referencia arXiv 2412.16974: https://arxiv.org/abs/2412.16974
- Referencia arXiv 2411.15148: https://arxiv.org/abs/2411.15148
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
