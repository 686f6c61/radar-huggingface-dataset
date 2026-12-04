# mseo3/klear8b-planswap-pcdpo-h256-sft-v1-s160

## Resumen

klear8b-planswap-pcdpo-h256-sft-v1-s160 es un ajuste fino del modelo klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, desarrollado por el usuario mseo3. Se trata de un modelo de 8.190.735.360 parámetros (aproximadamente 8,19 mil millones) construido sobre la familia Qwen3, según indican las etiquetas del repositorio. El entrenamiento aplica una variante de DPO denominada por el autor "plan-contrast DPO" (pcdpo), en la que se contrastan pares formados por un mismo cuerpo de respuesta verificado por un juez bajo el plan correcto (elegido) frente al mismo cuerpo bajo un plan de contraste (rechazado).

El objetivo declarado es reforzar la coherencia entre el "plan" que el modelo genera como cabecera y el cuerpo de la respuesta que lo sigue, penalizando cuerpos que no se corresponden con su plan. El ajuste se realizó sobre el paso 160 de entrenamiento, con un span de pérdida limitado a los primeros 256 tokens del cuerpo tras la cabecera de plan, 5.427 pares y 169 pasos por época.

Se distribuye con licencia Apache 2.0 en formato safetensors (16,4 GB de repositorio), con pesos en bf16 exacto. Es un modelo de nicho, con muy poca tracción pública (21 descargas, 0 likes) y documentación mínima, orientado a experimentación con formatos de planificación y alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun etiquetas del repo); detalles exactos no disponibles |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, un checkpoint de la familia Qwen3 de 8,19 B de parámetros. Sobre esa base se aplica un ajuste con una variante de DPO llamada "plan-contrast DPO" (pcdpo). La innovación metodológica consiste en construir los pares de preferencia manteniendo fijo el cuerpo de la respuesta (verificado por un juez) y variando únicamente el plan que lo precede: el plan real es la opción elegida y un plan de contraste es la rechazada. Así se entrena al modelo para que la distribución del cuerpo condicione correctamente al plan.

Los hiperparámetros documentados son: beta 2.0, learning rate constante de 1e-6, normalización plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso, 1 época equivalente a 169 pasos y un span de pérdida restringido a los primeros 256 tokens del cuerpo tras la cabecera de plan. Los datos provienen de un conjunto privado (mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1) con 5.427 pares. El entrenamiento se ejecutó con el código mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200, y la fusión de pesos FSDP a formato Hugging Face se hizo en CPU con verl.model_merger en bf16 exacto.

## Capacidades

- Generación de texto y razonamiento estructurado en formato de plan más cuerpo de respuesta.
- Alineación específica entre cabecera de planificación y contenido posterior, reforzada mediante el entrenamiento pcdpo.
- Capacidades heredadas de la base Qwen3 (generación, razonamiento y código), aunque no se documentan explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el entrenamiento usa un "fixed_response_agent replay", lo que sugiere un pipeline orientado a agentes, pero no se detalla su comportamiento final.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en alineación con DPO: el modelo sirve como caso de estudio de "plan-contrast DPO", permitiendo reproducir y comparar la técnica frente a DPO estándar en tareas de planificación.
- Experimentos de coherencia plan-respuesta: útil para evaluar si un modelo mantiene el cuerpo de la respuesta fiel al plan declarado en dominios como generación de informes estructurados.
- Generación de respuestas con cabecera de planificación: en pipelines que requieren que el modelo explicite un plan antes de responder, este ajuste refuerza esa correspondencia.
- Base para nuevos ajustes SFT o RL: al estar en bf16 y safetensors, puede reutilizarse como checkpoint intermedio en cadenas de entrenamiento posteriores.
- Evaluación de metodologías de preferencias sintéticas: los 5.427 pares con cuerpo fijo y plan variable permiten analizar sesgos del juez y del esquema de contraste.
- Reproducibilidad de entrenamiento distribuido: el repositorio documenta el stack (mopdRL, verl, FSDP sobre 4x H200), lo que facilita replicar el pipeline en entornos de investigación.
- Prototipado de agentes con formato de plan: aunque no está validado en producción, el formato plan-cuerpo puede integrarse en flujos de agentes que requieran trazas estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contextos moderados.
- Cuantización a 8 bits: en torno a 8-9 GB de pesos; a 4 bits: en torno a 4,5-5 GB, aunque no se publican GGUF oficiales.
- GPU recomendadas: H200 (usadas en entrenamiento), A100 40/80 GB, H100; para inferencia en bf16 una RTX 4090 de 24 GB puede ser suficiente con contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto limitado, o en GPUs de 16 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI o transformers con safetensors; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-sft-v1-s160 | 8,19 B | no disponible | Apache 2.0 | Ajuste DPO específico sobre Qwen3 de 8 B; sin benchmarks públicos |
| Qwen3-8B (base de referencia) | ~8 B | no disponible en esta ficha | Apache 2.0 | Modelo original de la familia; referencia natural, pero sin datos comparativos publicados aquí |
| Modelos DPO de 7-8 B de la comunidad | ~7-8 B | variable | variable | Alternativas genéricas de alineación; no se dispone de comparación cuantitativa |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentación muy escasa: la model card no detalla idiomas, contexto, benchmarks ni evaluación cualitativa.
- Modelo de nicho con 21 descargas y 0 likes; no hay validación independiente de su calidad.
- Riesgo de alucinación inherente a los modelos de 8 B, no cuantificado en esta ficha.
- El entrenamiento se centra en coherencia plan-cuerpo; puede degradar otras capacidades de la base si no se evaluó adecuadamente.
- Los datos de preferencia provienen de un conjunto privado y de un juez automático, lo que puede introducir sesgos del juez.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversión manual.
- El nombre del checkpoint (paso 160, brazo h256) sugiere que es un artefacto intermedio de una campaña de experimentos, no un modelo final pulido.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-sft-v1-s160
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset referenciado (privado): mseo3/klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1)
- Código de entrenamiento: mopdRL, commit 8d0c8da5 (sin URL pública en la información disponible)
