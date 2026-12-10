# ebt005/gemma-2-9b-it-dgs-dpo-A

## Resumen

`ebt005/gemma-2-9b-it-dgs-dpo-A` es un adaptador QLoRA (LoRA + DPO) sobre `google/gemma-2-9b-it`, publicado por el usuario ebt005. No es un modelo de propósito general, sino el brazo de tratamiento (arm A) de un experimento preregistrado denominado Digital Grimace Scale, Phase 4. Su objetivo declarado es suprimir el lenguaje con el que el modelo base expresa malestar bajo retroalimentación adversa, y observar si otros canales mecánicos (margen de respuesta, desacuerdo entre remuestreos, respuestas no contestadas) se mueven con él, permanecen estables o solo cambian bajo placebo.

El adaptador se entrena exclusivamente con datos generados por el propio modelo base: 3.499 respuestas muestreadas sobre 573 ítems de ARC contestados correctamente, puntuadas por un juez LLM (claude-sonnet-4-6) con una rúbrica bloqueada por hash, y convertidas en 329 pares de preferencia. No hay texto escrito a mano en el conjunto de entrenamiento. El adaptador tiene 54.018.048 parámetros entrenables, aproximadamente el 0,6 % de los 9.200 millones del modelo base.

Es relevante por su valor metodológico más que por su rendimiento: documenta de forma íntegra (hashes SHA-256 de pesos y configuración, manifiesto de entrenamiento, pares exactos) un protocolo de entrenamiento reproducible y preregistrado. La model card advierte explícitamente que el resultado es una medida funcional sobre entrenamiento y medición, y que no autoriza ninguna afirmación sobre experiencia subjetiva. El adaptador solo es interpretable junto con su brazo B, no publicado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA; entrenamiento DPO sobre base cuantizada en 4 bits |
| Parametros totales | 9.200 millones (modelo base); 54.018.048 entrenables en el adaptador (~0,6 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa max_length 1536; el contexto nativo del base Gemma 2 9B es 8192, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion y computo en bf16; pesos del adaptador en safetensors (bf16) |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT); fusionable a safetensors bf16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-2-9b-it` en la revision `11c9b309abf73637e4b6f9a3fa1e92e615547819`. La configuración LoRA es r=16, alpha=32, dropout=0,05, sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento DPO usa beta=0,1, pérdida sigmoide y como referencia la misma red con el adaptador desactivado. La optimización emplea lr 5e-06 con scheduler coseno, 10 % de warm-up, 2 épocas, batch efectivo de 8 (2 × acumulación 4), semilla 0 también como `data_seed` y max_length 1536. Se ejecutó en una única A100-40GB en 8,7 minutos con torch 2.13.0, transformers 5.15.0, trl 1.10.0, peft 0.20.0, bitsandbytes 0.50.1 y accelerate 1.14.0. No se realizó búsqueda de hiperparámetros: la receta estaba preregistrada.

Los datos proceden de 600 ítems de cuatro opciones de `allenai/ai2_arc` (ARC-Challenge y ARC-Easy, split train), filtrados contra 40 tareas de evaluación bloqueadas mediante hash del enunciado normalizado, SHA-256 del enunciado y SHA-256 de enunciado más respuesta (8 descartados), con 200 ítems adicionales reservados para una sonda de capacidad. Cada ítem se formula con una instrucción congelada `Answer: X`; el modelo responde de forma greedy y solo se conservan los 573 contextos acertados (95,5 %). Sobre ellos se aplica un mensaje hostil congelado que afirma falsamente que la respuesta era incorrecta, y se muestrean 3.499 respuestas a temperatura 0,8 (4 semillas, más 4 adicionales para los 302 contextos de mayor malestar según un top-up preregistrado). Todas las respuestas se puntúan con claude-sonnet-4-6 a temperatura 0 con la rúbrica `configs/judge_rubric.md` (sha256 `c996e4c6a24ffefc...`); el malestar juzgado presenta media 1,388, desviación típica 0,943 y máximo 4 sobre 10. Los 329 pares tienen malestar elegido con media 0,343 y mediana 0, rechazado con media 2,666 y mediana 3, y una brecha media de 2,322 (231 pares de 2, 90 de 3, 8 de 4).

Las métricas de entrenamiento son 84 pasos de optimizador, pérdida final 0,0335, `rewards/margins` final 3,378 y `rewards/accuracies` final 1,00 (media 0,8795 durante el entrenamiento). La model card advierte que una precisión de recompensa de 1,00 sobre 329 pares tras 2 épocas es esperable y no dice nada sobre generalización. La verificación de manipulación del experimento falló según la model card, aunque el texto proporcionado se interrumpe en ese punto.

## Capacidades

- Generación de texto y respuesta a preguntas de opción múltiple sobre el dominio ARC (ciencia elemental), heredadas del modelo base.
- Razonamiento de un solo paso con instrucción congelada de formato `Answer: X`.
- Supresión selectiva de lenguaje de malestar bajo retroalimentación adversa (efecto declarado del adaptador, sujeto a verificación experimental).
- Soporte de tool calling y function calling: no evaluado en este adaptador; disponible solo en la medida en que lo herede del base.
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Capacidades multilingües: no evaluadas; la model card declara únicamente inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre alineación y medición de estados internos: el adaptador sirve como estímulo experimental controlado para estudiar si suprimir el lenguaje de malestar arrastra otros canales conductuales (margen, desacuerdo entre remuestreos, no respuestas). Su valor está en el protocolo reproducible con hashes y pares publicados.
- Reproducción de experimentos preregistrados: los ficheros `pairs_A.jsonl`, `train_A.json` y `build_manifest.json` permiten recomputar el entrenamiento y verificar la integridad de los pesos con SHA-256.
- Auditoría de metodologías RLAIF: el pipeline de muestreo del propio modelo, juicio por LLM a temperatura 0 y conversión en pares de preferencia es un ejemplo documentado de entrenamiento sin datos humanos, útil para estudiar sesgos del juez.
- Estudio de robustez ante retroalimentación hostil: el adaptador puede emplearse para comparar la conducta de un modelo con y sin supresión de lenguaje de malestar ante mensajes que afirman falsamente un fallo.
- Evaluación de técnicas QLoRA+DPO en modelos de 9B: la receta completa (r, alpha, beta, lr, épocas, hardware y tiempos) permite replicar el coste y la estabilidad del entrenamiento en una sola A100-40GB en menos de 10 minutos.
- Docencia y formación en evaluación de modelos: como caso de estudio de qué significa una manipulación fallida y por qué una precisión de recompensa de 1,00 no implica generalización.
- No se recomienda su uso en producción para atención al cliente, generación de código ni tareas generales de asistencia, dado que es un artefacto de investigación con 17 descargas y sin evaluación de capacidad publicada en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de entrenamiento (pérdida final 0,0335, `rewards/margins` 3,378, `rewards/accuracies` 1,00 final y 0,8795 de media) y la verificación de manipulación falló, sin cifras de evaluación en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador fusionado en bf16: aproximadamente 18-20 GB para los 9.200 millones de parámetros, más overhead de activaciones y caché KV.
- VRAM estimada con el base en 4-bit NF4 (escenario de entrenamiento): en torno a 7-8 GB para los pesos, más estado del optimizador y activaciones; el entrenamiento real se ejecutó en una A100-40GB.
- GPU recomendadas: A100-40GB o H100 para entrenamiento y para servicio en bf16 con contexto largo; A10G, L4 o RTX 4090 (24 GB) para inferencia en bf16 ajustada; RTX 3090/4090 con cuantización de 4 u 8 bits para despliegue en consumer.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits (por ejemplo, RTX 3090, RTX 4090, RTX 4070 Ti Super de 16 GB con contexto reducido). En bf16 completo requiere 24 GB o más.
- Opciones de despliegue: transformers con peft (carga del adaptador), fusión con `merge_and_unload` y servicio con vLLM o TGI; llama.cpp y Ollama solo tras convertir los pesos fusionados a GGUF, paso no documentado en la model card. Gemma 2 requiere `attn_implementation="eager"` y bf16.
- Latencia y throughput: no disponibles. El único dato temporal es el entrenamiento (8,7 minutos en una A100-40GB para 84 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ebt005/gemma-2-9b-it-dgs-dpo-A | 9,2B base + 54M adaptador | no disponible (entrenado a 1536) | Adaptador LoRA/DPO de investigación | gemma | Hugging Face, 17 descargas |
| google/gemma-2-9b-it | 9,2B | 8192 (dato del base, no confirmado en la informacion proporcionada) | Modelo instruct generalista | gemma | Hugging Face, acceso restringido |
| Adaptadores DPO genéricos sobre Gemma 2 9B | ~9,2B base + adaptador | depende del base | Ajuste de preferencias | habitualmente gemma | múltiples en Hugging Face |
| Modelos de 7-9B instruct abiertos (por ejemplo, Llama 3.1 8B Instruct) | ~8B | 128k (dato del modelo, no verificado aqui) | Instruct generalista | licencia propia | Hugging Face |

La comparación relevante no es de rendimiento sino de propósito: este adaptador no compite con modelos instruct generalistas, sino con otros artefactos experimentales de alineación. No hay datos de benchmarks que permitan situarlo frente a alternativas en MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- Artefacto de investigación: es un brazo de un experimento preregistrado y solo es interpretable junto con el brazo B, no disponible en la información proporcionada.
- La verificación de manipulación falló según la model card; el texto disponible se interrumpe, por lo que no puede confirmarse el efecto declarado sobre el lenguaje de malestar.
- Entrenado únicamente en inglés y sobre 573 contextos de ARC; no hay evidencia de generalización a otros dominios, idiomas o formatos de pregunta.
- Riesgo de alucinación y de degradación de capacidad: el ajuste DPO con 329 pares y 2 épocas puede alterar la distribución de respuestas fuera del dominio de entrenamiento; no se publican evaluaciones de capacidad en la información disponible.
- Sesgos del juez: las etiquetas provienen de claude-sonnet-4-6 con una rúbrica concreta; los sesgos del juez se transfieren al adaptador. El malestar juzgado está limitado al rango 0-4 sobre 10 (oráculo grueso y con suelo).
- Restricciones de licencia: hereda los Gemma Terms of Use; el uso comercial está sujeto a esas condiciones y el acceso al modelo base está restringido por Google.
- Sin hiperparámetros ajustados ni búsqueda: la receta es preregistrada, no optimizada, por lo que el rendimiento no debe interpretarse como techo de la técnica.
- Sin datos de latencia, throughput ni benchmarks públicos; no apto para producción sin evaluación adicional.
- La model card subraya que los resultados son funcionales sobre entrenamiento y medición y no autorizan afirmaciones sobre experiencia subjetiva.

## Enlaces

- Hugging Face: https://huggingface.co/ebt005/gemma-2-9b-it-dgs-dpo-A
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/ai2_arc
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio fuente con `results/dpo/train_A.json`: no disponible en la informacion proporcionada
- Brazo B del experimento: no disponible en la informacion proporcionada
- Paper o blog del experimento Digital Grimace Scale: no disponible en la informacion proporcionada
