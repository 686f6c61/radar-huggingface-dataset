# mseo3/klear8b-planswap-pcdpo-h256-dpop-v1-s40

## Resumen

klear8b-planswap-pcdpo-h256-dpop-v1-s40 es un ajuste fino por preferencias (DPO con variante de contraste de planes) sobre un modelo base de la familia Qwen3 con 8.190.735.360 parámetros. Lo desarrolla el usuario mseo3 y se publica bajo licencia Apache 2.0. El modelo no es un lanzamiento generalista: es un checkpoint experimental de investigación centrado en alinear la generación de "planes" (estructuras de razonamiento previas a la respuesta) con la respuesta final que las sigue, mediante pares de preferencia donde el mismo cuerpo de respuesta se empareja con el plan correcto (elegido) frente a un plan de contraste (rechazado).

El entrenamiento parte de mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 como inicialización y como referencia, y aplica una DPO de contraste de planes (pcdpo) durante 40 pasos con beta 2.0, learning rate constante de 1e-6, 32 pares por paso y una época (169 pasos), sin término KL. La pérdida se calcula sobre los primeros 256 tokens del cuerpo de la respuesta que siguen a la cabecera del plan.

Su relevancia es acotada y de nicho: sirve como artefacto reproducible para estudiar cómo el emparejamiento plan-cuerpo afecta al comportamiento del modelo, no como un modelo listo para producción general. El repositorio ocupa 16,4 GB en safetensors en bf16 y acumula 25 descargas y 0 likes en el momento de la consulta, lo que refleja su carácter de checkpoint de investigación más que de modelo adoptado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (detalle de capas y atención no disponible) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionados con verl.model_merger desde FSDP) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base, un transformer decoder-only de la familia Qwen3 con 8,19 mil millones de parámetros. No se documentan en la información disponible el número de capas, la configuración de atención, la longitud de contexto nativa ni la composición del corpus de preentrenamiento, que corresponden a la cadena de checkpoints previa (klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800).

El ajuste consiste en una DPO de contraste de planes (pcdpo) en el paso 40, variante de brazo h256. Se construyeron 5.427 pares a partir de datos privados (mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1, commit 19ca293d): para cada par, el mismo cuerpo de respuesta verificado por un juez se presenta bajo el plan que efectivamente lo sigue (elegido) y bajo un plan de contraste (rechazado). La pérdida abarca los primeros 256 tokens del cuerpo posteriores a la cabecera del plan. Hiperparámetros: beta 2.0, learning rate 1e-6 constante, normalización de la DPO de planes por media (plan_dpo_norm=mean), tokens de la DPO de planes sobre la respuesta (plan_dpo_tokens=response), sin término KL, 32 pares por paso, 1 época (169 pasos). El entrenamiento se ejecutó con el código mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200 (brewster), run pcdpo_h256_dpop. Los pesos se fusionaron de FSDP a Hugging Face en CPU con verl.model_merger en bf16 exacto, y el repo incluye MANIFEST.md5 con el md5 de cada fichero, subido en último lugar.

## Capacidades

- Generación de texto y razonamiento estructurado en formato de plan más cuerpo de respuesta, que es el eje del ajuste.
- Alineación plan-cuerpo: el modelo está entrenado para que el plan declarado sea coherente con la respuesta que lo sigue, penalizando planes de contraste que no corresponden al cuerpo.
- Generación de código y matemáticas: capacidad heredada del modelo base Qwen3, no verificada específicamente en este checkpoint.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el pipeline de entrenamiento usa un agente de respuesta fija (fixed_response_agent replay), pero no se documenta una capacidad de agente expuesta al usuario.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el modelo es solo texto según los tags.

## Casos de uso

- Investigación sobre alineación plan-respuesta: usar este checkpoint como referencia reproducible para medir cómo la DPO de contraste de planes cambia la coherencia entre el plan declarado y el cuerpo generado, comparándolo con el modelo base s800.
- Reproducción de experimentos: el repo incluye MANIFEST.md5 y documenta el código mopdRL y el run exacto, lo que permite replicar el entrenamiento o auditar los pesos.
- Evaluación de formatos de razonamiento: servir de punto de comparación frente a otros checkpoints de la misma familia (sftg, revm2v2) para estudiar el efecto del formato de plan en tareas de razonamiento.
- Generación de trazas de plan para destilación: extraer planes generados por el modelo como datos de entrenamiento para modelos menores, dado que el ajuste refuerza la consistencia plan-cuerpo.
- Pruebas de robustez ante planes de contraste: evaluar si el modelo rechaza planes incoherentes con el cuerpo, un escenario útil para estudiar ataques de inyección de plan.
- Base para ajustes posteriores: al ser un checkpoint intermedio de una cadena de experimentos, puede servir como inicialización para nuevas rondas de DPO o RL, siempre que se respete la licencia Apache 2.0.
- Docencia y divulgación: ejemplo práctico de pipeline DPO con pares construidos por sustitución de plan, útil para explicar técnicas de preferencia en cursos avanzados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 20-24 GB.
- Cuantización: no se documentan versiones GGUF ni AWQ/GPTQ; habría que generarlas a partir de los safetensors bf16.
- GPU recomendadas: H200 o H100 para bf16 sin cuantizar; A100 40 GB o 80 GB también válidas; en consumer, RTX 4090 (24 GB) podría alojar los pesos en bf16 con contexto corto, y RTX 3090 (24 GB) de forma ajustada.
- Despliegue: vLLM, TGI o llama.cpp (este último solo tras convertir a GGUF); no se documenta compatibilidad específica con Ollama.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.
- Entrenamiento: el run original usó 4 GPU H200 con FSDP, dato relevante para quien quiera reproducirlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-dpop-v1-s40 | 8,19 B | no disponible | Apache 2.0 | Hugging Face (25 descargas) | Checkpoint experimental de DPO de contraste de planes |
| mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | ~8,19 B (heredado) | no disponible | no disponible en esta ficha | Hugging Face | Modelo base e inicialización del anterior |
| Qwen3 8B (familia base) | ~8 B | no disponible en esta ficha | Apache 2.0 (según familia) | Hugging Face | Arquitectura de origen; capacidades generalistas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: es un checkpoint intermedio de una cadena de experimentos, no un modelo validado para producción.
- Sesgos: no documentados; hereda los del corpus de preentrenamiento y del ajuste supervisado previo, no auditados en esta ficha.
- Riesgo de alucinación: no evaluado; la DPO de contraste de planes puede reforzar la coherencia plan-cuerpo sin garantizar veracidad factual.
- Contexto e idiomas: no se documentan longitud de contexto ni idiomas soportados, lo que impide garantizar su comportamiento multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de preferencia (privados) deben revisarse por separado; los pares de entrenamiento provienen de un dataset privado no redistribuido.
- Reproducibilidad: el entrenamiento depende del código mopdRL (commit 8d0c8da5) y de datos privados, por lo que la réplica completa no es posible solo con el repo público.
- Formato: solo safetensors bf16; no hay cuantizaciones publicadas, lo que limita el despliegue en hardware modesto.
- Advertencia de etiquetas: la model card no menciona etiquetas think; el formato de plan es propio de esta cadena de checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-dpop-v1-s40
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de referencia (privado): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1 (commit 19ca293d)
- Código de entrenamiento: mopdRL, commit 8d0c8da5, script train_plan_format_grpo.sh (no se proporciona URL directa)
- Manifiesto de integridad: MANIFEST.md5 incluido en el repositorio del modelo
