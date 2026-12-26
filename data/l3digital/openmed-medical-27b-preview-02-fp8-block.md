# L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block

## Resumen
OpenMed-Medical-27B-Preview-02-FP8-Block es una versión cuantizada a FP8 del checkpoint médico OpenMed-Medical-27B-Preview-02, desarrollado por OpenMed como ajuste fino del Qwen3.8-27B sobre dominio médico. Esta conversión la firma L3Digital y reduce el peso del modelo de 55,6 GB (FP16) a 30,9 GB manteniendo intactos el resto de componentes, incluido el vision tower sin cuantizar. Es un modelo de 27.781.427.952 parámetros con arquitectura híbrida de capas de atención y gated DeltaNet, y una ventana nativa de 262.144 tokens.

La peculiaridad principal es que la cuantización se ha hecho sin datos de calibración (model_free_ptq de llm-compressor) y se distribuye en formato compressed-tensors, pensado para SGLang. El autor indica que solo se ha probado con SGLang 0.5.24.dev1 sobre una RTX PRO 6000 Blackwell (96 GB), y que la validación consiste únicamente en comprobaciones de funcionamiento, sin benchmarks ejecutados. El modelo base es un preview de investigación experimental, no una herramienta clínica, y el propio autor recomienda empezar por este preview de los tres disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y gated DeltaNet (Qwen3.8-27B), capa de predicción multi-token y vision tower |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (longitud nativa; entrada más larga probada de 257.898 tokens) |
| Tipos de cuantizacion | FP8 e4m3 en bloques 128x128 (weights) con una escala por bloque; activaciones cuantizadas dinámicamente en grupos de 128 valores por token; 407 tensores convertidos, 792 en 16 bits |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors, 18 shards, 30.866.862.744 bytes (28,7 GiB) |

## Arquitectura y entrenamiento
El modelo parte del checkpoint original OpenMed/OpenMed-Medical-27B-Preview-02, un ajuste fino médico de Qwen3.8-27B. La arquitectura combina capas de atención clásicas con capas gated DeltaNet, además de una capa de predicción multi-token (multi-token-prediction layer) y un vision tower que se conserva en 16 bits junto con los mergers y los token embeddings.

La conversión a FP8 se realizó con llm-compressor 0.15.0 mediante `model_free_ptq`, esquema FP8_BLOCK, y se guardó en compressed-tensors 0.20.1. Los tensores cuantizados (407) incluyen las proyecciones de atención del modelo de texto, las proyecciones de gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), las proyecciones MLP y las proyecciones de atención y MLP de la capa de predicción multi-token. Los 792 tensores restantes se mantienen en 16 bits byte a byte: el vision tower completo, los mergers y los token embeddings. La conversión se ejecutó en CPU sin datos de calibración ni ajuste posterior. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto en inglés con razonamiento activado por defecto ("razona antes de responder", según el autor).
- Reasoning encadenado y predisposición a explicar antes de dar la respuesta final.
- Uso de herramientas (tool calling / function calling): el autor solo confirma que se ha parseado una llamada a función.
- Capacidad multimodal: el repo incluye el vision tower, pero según la model card la visión está desactivada y no se ha probado.
- Multi-turno conversacional de larga duración gracias a la ventana de 262.144 tokens.
- Decodificación especulativa: existe un drafter opcional DFlash 2, aunque no viene incluido en este repo.
- Multilingüe: limitado a inglés según los metadatos (`language: en`).

## Casos de uso
- Análisis de historiales clínicos extensos: la ventana de 262.144 tokens permite introducir notas de evolución, informes y pruebas en una sola pasada, algo útil para entornos de investigación médica donde el contexto supera las decenas de miles de tokens.
- Extracción estructurada mediante tool calling: el modelo puede invocar funciones para devolver datos médicos en un formato fijo (por ejemplo, entidades farmacológicas o códigos diagnósticos) en pipelines de procesamiento de informes.
- Chat de apoyo a la documentación clínica: el razonamiento activo por defecto reduce respuestas impulsivas en tareas de redacción asistida de resúmenes, condicionado a la validación humana obligatoria.
- Evaluación de modelos médicos en investigación: como checkpoint experimental de 27B cuantizado a FP8, encaja en comparativas internas de calidad en tareas médicas de banks de preguntas y razonamiento clínico, sin uso clínico real.
- Revisión de literatura y notas de ensayos: el modelo puede procesar documentos largos (más de 250.000 tokens en las pruebas del autor) y responder preguntas de razonamiento sobre el contenido.
- Despliegue con SGLang en GPU Blackwell: la combinación compressed-tensors + SGLang permite servir el modelo en una sola RTX PRO 6000 con memoria de pesos de 28,5 GB, útil para prototipos internos de asistentes médicos en equipos de desarrollo.
- Base para conversión y experimentación con cuantización: el repo incluye SHA256SUMS y configuración reproducible (llm-compressor, FP8_BLOCK), lo que sirve para estudiar el impacto de la cuantización FP8 sin calibración en modelos médicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Setup checks only (no benchmarks run)". Los únicos datos de rendimiento son las medidas de memoria: 28,5 GB de pesos en la GPU tras la carga, con el contexto configurado a 262.144 tokens durante las pruebas en RTX PRO 6000 Blackwell.

## Requisitos de hardware
- VRAM estimada: 28,5 GB de pesos medidos en GPU sobre RTX PRO 6000 Blackwell (96 GB) en FP8; la memoria total necesaria para inferencia incluye además los KV cache, cuyo tamaño no se ha medido.
- GPU probadas: RTX PRO 6000 Blackwell (96 GB) con SGLang 0.5.24.dev1. Otras GPUs no se han probado según el autor.
- GPU recomendadas: por tamaño de pesos, cualquier GPU con más de 32-40 GB de VRAM disponible (A100 80 GB, H100 80 GB, H200, RTX PRO 6000) en principio debería poder cargar los pesos; no obstante, el autor solo documenta RTX PRO 6000 Blackwell.
- Consumer GPU: no cabe con holgura en GPUs de 24-32 GB por la memoria de pesos (28,5 GB) más KV cache para contexto largo; en GPUs de 32 GB sería ajustado y no está probado.
- Opciones de despliegue: el autor solo ha probado SGLang 0.5.24.dev1. Otros motores (vLLM, llama.cpp, Ollama, TGI) no están probados y el formato compressed-tensors requiere soporte compatible.
- Decodificación especulativa: existe un drafter opcional DFlash 2 no incluido en el repo; no se han publicado latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-02-FP8-Block (este) | 27,78 B | 262.144 | safetensors FP8 block (compressed-tensors) | apache-2.0 | HF, 99 descargas |
| OpenMed/OpenMed-Medical-27B-Preview-02 (base, FP16) | ~27,78 B | 262.144 (no documentado en la ficha) | safetensors FP16 (55,6 GB) | apache-2.0 | HF (referenciado como base) |
| L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block | no disponible | no disponible | safetensors FP8 block | no disponible en la ficha | HF |

La única alternativa con datos documentados en esta ficha es el checkpoint base en FP16 y la conversión equivalente de Preview 03; no se han proporcionado comparativas con otros modelos médicos de tamaño similar.

## Limitaciones y advertencias
- Es un preview experimental de investigación: el autor indica explícitamente que no es una herramienta clínica ni ha sido revisado por OpenMed ni por el equipo de Qwen.
- Solo inglés: el metadato `language: en` limita su uso en castellano u otros idiomas.
- Riesgo de alucinación propio de modelos de 27B en dominio médico; no ha habido validación con benchmarks y solo "setup checks", por lo que no se puede asumir calidad clínica.
- La cuantización FP8 sin calibración (model_free_ptq) puede degradar la precisión respecto al FP16 original; no se ha medido la pérdida.
- Visión desactivada y no probada: aunque el vision tower se conserva, no se ha verificado su funcionamiento.
- Tool calling mínimo verificado (una sola llamada parseada) y no validado en profundidad.
- Solo probado en SGLang 0.5.24.dev1 y RTX PRO 6000 Blackwell; otros motores y GPUs pueden fallar o comportarse mal.
- No es un modelo MoE, por lo que el coste de inferencia es el de un dense de 27B, no el de un modelo esparso.
- Licencia apache-2.0 en la conversión; conviene verificar la licencia y condiciones del checkpoint base en su repositorio propio.
- Sin datos de sesgo ni de método de alineación en la información disponible.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block
- Modelo base: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Colección FP8 de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-fp8-model-releases-6b26c4194f572e3dc373bdb8
- Conversión del Preview 03: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block
