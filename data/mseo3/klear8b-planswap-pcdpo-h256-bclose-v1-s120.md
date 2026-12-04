# mseo3/klear8b-planswap-pcdpo-h256-bclose-v1-s120

## Resumen

Klear8b-planswap-pcdpo-h256-bclose-v1-s120 es un ajuste fino por preferencias (DPO) del modelo mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, publicado por el usuario mseo3 bajo licencia Apache 2.0. Se trata de un checkpoint intermedio de un pipeline de investigación centrado en el formato de planes y el intercambio de planes (plan swap): el modelo aprende a mantener el mismo cuerpo de respuesta bajo el plan que le corresponde y a rechazar ese mismo cuerpo cuando se le asigna un plan de contraste. Con 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) y pesos en bf16, encaja en la familia de modelos de ~8B derivados de Qwen3.

El entrenamiento emplea DPO con contraste de planes (pcdpo, plan-contrast DPO), versión 1, en el paso 120, sobre la "arm h256", es decir, con la pérdida calculada sobre los primeros 256 tokens del cuerpo de la respuesta tras la cabecera del plan. Se generaron 5.427 pares a partir de datos privados de SFT con enmascaramiento de planes, usando un juez que verifica el cuerpo. El objetivo es reforzar la consistencia entre el plan declarado y la respuesta generada, un problema típico en agentes que razonan por pasos.

Es relevante ahora porque documenta de forma muy detallada un experimento de alineación sobre formato de planes, con hiperparámetros concretos (beta 2.0, learning rate 1e-6 constante, 32 pares por paso, 169 pasos por época) y un pipeline reproducible (FSDP, fusión a HF con verl.model_merger, MANIFEST.md5). No obstante, es un artefacto de investigación con muy poca tracción (25 descargas, 0 likes) y sin model card funcional más allá de la configuración del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según el tag del repo); detalles de capas y atención no disponibles |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3, según el tag `qwen3` del repositorio, con 8.190.735.360 parámetros. El checkpoint es el resultado de un ajuste DPO sobre el modelo base mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez parece ser el producto de varias etapas de SFT y posiblemente GRPO orientadas al formato de planes. No se dispone de información sobre el número de tokens de preentrenamiento ni sobre la composición del dataset original.

El entrenamiento específico de este checkpoint es un DPO con contraste de planes (pcdpo v1): se construyen pares donde el mismo cuerpo de respuesta verificado por un juez aparece como "elegido" bajo el plan que le corresponde y como "rechazado" bajo un plan de contraste. Se usan 5.427 pares extraídos de datos privados de SFT con enmascaramiento de planes (plan_swap_points_v1/pcdpo_v1, commit 19ca293d). La pérdida se calcula sobre los primeros 256 tokens del cuerpo tras la cabecera del plan (arm h256). Hiperparámetros: beta 2.0, learning rate 1e-6 constante, normalización de DPO por media (plan_dpo_norm=mean), tokens de DPO sobre la respuesta completa (plan_dpo_tokens=response), KL desactivado, 32 pares por paso, 1 época = 169 pasos; el checkpoint corresponde al paso 120. El entrenamiento se ejecutó con el código mopdRL (commit 8d0c8da5, train_plan_format_grpo.sh con replay de agente de respuesta fija) en 4 GPU H200, y los pesos se fusionaron de FSDP a HF con verl.model_merger en CPU, en bf16 exacto, publicándose un MANIFEST.md5 con los hashes de todos los ficheros.

## Capacidades

- Generación de texto y razonamiento estructurado en formato de planes: el ajuste está específicamente orientado a mantener la coherencia entre un plan declarado y el cuerpo de la respuesta.
- Seguimiento de instrucciones con formato de plan explícito (cabecera de plan seguida de cuerpo), heredado del modelo base de la familia planfmt.
- Capacidad de rechazo de respuestas inconsistentes con el plan asignado, gracias al entrenamiento con pares de contraste de planes.
- Razonamiento multi-paso y ejecución de agentes: el pipeline de entrenamiento incluye replay de agente de respuesta fija, lo que sugiere soporte para flujos de agente con pasos intermedios.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Tool calling / function calling: no disponible (no se documenta explícitamente).
- Modo thinking, visión o audio: no disponible.
- Capacidades generales de código y matemáticas: no disponibles para este checkpoint concreto; dependen del modelo base Qwen3 subyacente, pero no se aportan datos específicos.

## Casos de uso

- Investigación en alineación de modelos: el checkpoint sirve como punto de comparación en experimentos de DPO con contraste de planes, permitiendo medir cómo evoluciona la consistencia plan-respuesta entre el paso 120 y otros checkpoints del mismo run.
- Agentes que razonan por pasos con plan explícito: el modelo puede generar una cabecera de plan y un cuerpo coherente con ella, útil en pipelines de agentes donde se registra y audita el plan antes de ejecutar acciones.
- Evaluación de robustez ante planes contradictorios: al haber sido entrenado para rechazar cuerpos bajo planes de contraste, puede emplearse en tests de consistencia interna de sistemas multi-agente.
- Generación de documentación técnica estructurada: el formato plan-cuerpo encaja en la producción de guías con secciones planificadas de antemano y contenido ajustado a cada sección.
- Reproducción de experimentos de alineación: los hiperparámetros, el código (mopdRL) y el MANIFEST.md5 permiten replicar el entrenamiento y verificar la integridad de los pesos.
- Base para futuros ajustes DPO o GRPO: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir como inicialización para nuevas etapas de alineación en investigación académica.
- Fine-tuning específico de dominio con formato de planes: útil en entornos donde se requiere que el modelo declare un plan antes de responder, como asistentes de soporte técnico con pasos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 24 GB para contexto corto y 40-80 GB para contextos largos.
- Cuantización a 8 bits: ~8,2 GB de pesos; a 4 bits: ~4,1 GB, aunque no se publican versiones GGUF ni AWQ/GPTQ oficiales.
- GPU recomendadas: H100, H200 o A100 80 GB para inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto limitado o en cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización o contexto reducido; en GPUs de 16 GB solo con cuantización agresiva.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan conversiones; el repo solo publica safetensors en bf16, por lo que se requiere convertir para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. El entrenamiento se realizó en 4x H200, lo que da una idea del entorno de referencia del autor, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-bclose-v1-s120 | 8,19B | no disponible | Apache 2.0 | Hugging Face (25 descargas) | Checkpoint de investigación DPO con contraste de planes |
| Qwen3-8B | ~8B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente disponible | Modelo base de la familia; sin ajuste específico de planes |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | Hugging Face, ampliamente disponible | Alternativa generalista con licencia restrictiva para algunos usos |
| Mistral 7B | 7,24B | 32K | Apache 2.0 | Hugging Face, ampliamente disponible | Alternativa más pequeña y con contexto menor |

La comparación con Qwen3-8B es la más directa por el tag del repositorio, pero no se dispone de datos de rendimiento del checkpoint ajustado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 120 de un entrenamiento DPO), no un modelo final; su calidad puede ser inferior a la de un modelo completamente entrenado.
- No se documentan idiomas soportados ni evaluación multilingüe; el uso en castellano no está validado.
- No hay benchmarks publicados, por lo que se desconoce su rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Riesgo de alucinación inherente a los modelos de ~8B; el ajuste en formato de planes no elimina este riesgo y puede incluso reforzar respuestas formalmente correctas pero factualmente erróneas.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen3, puede heredar sesgos del preentrenamiento y de los datos privados de SFT.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos privados de entrenamiento pueden imponer condiciones adicionales no especificadas; conviene verificar la cadena de licencias.
- El modelo está entrenado con datos privados no publicados, lo que dificulta la auditoría y la reproducibilidad completa.
- El formato de plan-cuerpo es específico del pipeline del autor; fuera de ese formato, el comportamiento puede degradarse.
- No se publican versiones cuantizadas ni GGUF; el despliegue en producción requiere conversión y validación adicionales.
- El repositorio tiene muy poca tracción (25 descargas, 0 likes), lo que reduce la probabilidad de que haya sido validado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-bclose-v1-s120
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de SFT con enmascaramiento de planes (privado, referencia en la model card): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1, commit 19ca293d
- Código de entrenamiento: mopdRL, commit 8d0c8da5 (train_plan_format_grpo.sh)
- Referencia del modelo base inicial: commit aecf3caa (A s800)
