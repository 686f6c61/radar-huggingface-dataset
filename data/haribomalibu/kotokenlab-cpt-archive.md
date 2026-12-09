# haribomalibu/kotokenlab-cpt-archive

## Resumen

KoTokenLab CPT Archive es un repositorio de investigación publicado por el usuario haribomalibu que reúne 21 checkpoints auxiliares de experimentos de preentrenamiento continuado (continued pretraining, CPT) sobre modelos Qwen2.5 de 0,5B y 1,5B parámetros. No se trata de un modelo listo para producción, sino de un archivo de reproducibilidad: cada subcarpeta corresponde a una variante experimental (repeticiones con distintas semillas, esquemas de aprendizaje, comparaciones de inicialización) del proceso de adaptación del tokenizador y el vocabulario al coreano, técnica conocida como tokenizer surgery.

El objetivo de estos experimentos es evaluar cómo afecta al rendimiento la sustitución o ampliación del vocabulario original de Qwen2.5 por uno optimizado para coreano, y cómo inicializar las nuevas filas de embedding (media, aleatoria, frecuencia ponderada, warm-start). El checkpoint principal del proyecto se publica por separado en haribomalibu/kotokenlab-cpt; este repositorio contiene únicamente los checkpoints secundarios que respaldan las conclusiones.

Es relevante para investigadores que trabajen en adaptación de tokenizadores a idiomas con escritura no latina, en eficiencia de vocabulario y en la reproducibilidad de experimentos de CPT. Los modelos no están ajustados por instrucciones (no instruction-tuned) y se distribuyen bajo licencia Apache-2.0, heredada de los modelos base Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 0,5B y 1,5B (según checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Los checkpoints se basan en la arquitectura Qwen2.5, un transformer decoder-only con atención causal estándar, en variantes de 0,5B y 1,5B parámetros. El entrenamiento consiste en un preentrenamiento continuado sobre los pesos originales de Qwen2.5 tras aplicar una cirugía de tokenizador orientada al coreano: se eliminan tokens del vocabulario original (condición T2a) o se añaden nuevos tokens coreanos (condición T2b) con distintas estrategias de inicialización de las filas de embedding (media, aleatoria, frecuencia ponderada, frecuencia ponderada reescalada y warm-start).

El repositorio documenta comparaciones controladas de semillas (42, 123, 2026), esquemas de tasa de aprendizaje (incluido WSD, warmup-stable-decay), corrección del número de actualizaciones, igualación del número de tokens de entrenamiento con la condición de control C0, y una variante con embeddings de entrada y salida desacoplados (untied). También incluye un control negativo (`dmg_mean_k40`) en el que se dañan filas de embedding sin sustituir el vocabulario. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del corpus ni si hubo etapas de RLHF o DPO; la model card indica explícitamente que los modelos no están ajustados por instrucciones.

## Capacidades

- Generación de texto autoregresiva básica, heredada de Qwen2.5, tras el preentrenamiento continuado.
- Modelado de lenguaje en coreano e inglés, con vocabulario adaptado al coreano en las variantes T2b.
- Capacidad de servir como base para experimentos de adaptación de tokenizador y vocabulario.
- No incluye ajuste por instrucciones, por lo que no se espera un comportamiento fiable de seguimiento de instrucciones.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en estos checkpoints.
- No se documenta modo thinking, visión ni audio.
- Capacidades multilingües limitadas a coreano e inglés según los metadatos.

## Casos de uso

- Reproducción de experimentos de tokenizer surgery: cargar cada subcarpeta con `subfolder` para replicar las condiciones T2a, T2b, C0 y las comparaciones de inicialización, verificando los hashes contra `MANIFEST.tsv`.
- Investigación sobre inicialización de embeddings nuevos: comparar las variantes `random`, `mean`, `mean-rescaled`, `weighted-freq` y `weighted-freq-rescaled` para medir su impacto en la pérdida de validación en coreano.
- Estudio de esquemas de aprendizaje en CPT: usar los checkpoints `wsd` y los de corrección de updates para analizar la estabilidad del entrenamiento con vocabularios modificados.
- Análisis de desacoplamiento de embeddings: emplear `untied_c0_qwen` y `untied_t2b_mean` para estudiar el efecto de romper el weight tying entre embedding de entrada y cabeza de salida.
- Control negativo metodológico: utilizar `dmg_mean_k40` como referencia de daño en embeddings sin cambio de vocabulario en estudios de ablación.
- Extensión a modelos mayores: emplear `kot2b_v2_n30000_mean_1p5b` como punto de partida para replicar la cirugía T2b en Qwen2.5-1.5B y comparar el escalado del efecto.
- Docencia y formación: servir como ejemplo documentado de buenas prácticas de archivo de checkpoints con manifiesto de integridad y trazabilidad frente a un registro de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; el repositorio se limita a documentar la estructura de carpetas, el manifiesto de integridad y las instrucciones de carga.

## Requisitos de hardware

- VRAM estimada: un modelo de 0,5B en fp16 requiere aproximadamente 1 GB de pesos; en fp32, unos 2 GB. La variante de 1,5B en fp16 requiere aproximadamente 3 GB y en fp32 unos 6 GB, sin contar caché de activaciones.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM puede ejecutar la variante de 0,5B; para la de 1,5B se recomienda 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090). Para entrenamiento o evaluación por lotes, A100 o H100 son adecuadas pero sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, ambas variantes caben en GPUs de gama media; la de 0,5B incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (soporte nativo documentado con `subfolder`); no se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión manual. vLLM y TGI no están documentados para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kotokenlab-cpt-archive | 0,5B / 1,5B | no disponible | CPT con cirugía de tokenizador coreano | Apache-2.0 | Hugging Face (archive) |
| Qwen2.5-0.5B / 1.5B (base) | 0,5B / 1,5B | no disponible en la información | Modelo base multilingüe | Apache-2.0 | Hugging Face |
| haribomalibu/kotokenlab-cpt | no disponible | no disponible | Checkpoint representativo del proyecto | Apache-2.0 | Hugging Face |

La comparación directa con otros proyectos de adaptación de tokenizadores al coreano no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints no están ajustados por instrucciones; no deben usarse como asistentes conversacionales sin un post-entrenamiento adicional.
- Son checkpoints auxiliares de investigación, no el resultado principal del proyecto; la model card remite al repositorio kotokenlab-cpt para las conclusiones.
- El repositorio ocupa 23,3 GB y contiene 21 subcarpetas; la descarga completa no es necesaria si solo se requiere una variante.
- La carpeta `align_c0_qwen_v1_seed42` corresponde a una etapa de alineación de embeddings que el autor marca como descartada.
- Las carpetas marcadas como `unregistered` en `MANIFEST.tsv` no están registradas en el libro de experimentos, por lo que su trazabilidad es menor.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser modelos base sin alineación, se esperan sesgos heredados de Qwen2.5 y del corpus de CPT no documentado.
- La licencia Apache-2.0 permite uso comercial, pero se hereda de Qwen2.5 y conviene verificar las condiciones del modelo base.
- El soporte de idiomas se limita a coreano e inglés según los metadatos; el rendimiento en castellano no está documentado.
- No se publican datos sobre el corpus de entrenamiento, lo que dificulta evaluar la calidad y los sesgos del CPT.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/haribomalibu/kotokenlab-cpt-archive
- Checkpoint principal del proyecto: https://huggingface.co/haribomalibu/kotokenlab-cpt
- Código y informes: https://github.com/jinsan02/kotokenlab (etiqueta `p3-closed`)
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
