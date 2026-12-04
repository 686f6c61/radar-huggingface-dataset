# mseo3/klear8b-planswap-pcdpo-r1big-v1-s50

## Resumen

klear8b-planswap-pcdpo-r1big-v1-s50 es un ajuste fino del modelo klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, desarrollado por el usuario mseo3 y publicado en Hugging Face bajo licencia Apache 2.0. Con 8.190.735.360 parámetros (aproximadamente 8.200 millones), se trata de un modelo de la familia Qwen3 según las etiquetas del repositorio, orientado a tareas de planificación y formato de planes estructurados.

El modelo se ha entrenado con una variante de DPO denominada "plan-contrast DPO" (pcdpo), en la que se contrasta un mismo cuerpo de respuesta verificado por un juez bajo el plan correcto (elegido) frente al mismo cuerpo bajo un plan de contraste (rechazado). Este enfoque busca que el modelo aprenda a alinear el contenido de sus respuestas con el plan que las precede, una capacidad relevante para sistemas de agentes y razonamiento multi-paso donde la coherencia entre planificación y ejecución es crítica.

Se trata de un checkpoint intermedio (paso 50 de una época de 169 pasos) de un pipeline de investigación en curso, con un volumen de descargas muy bajo (22) y sin métricas de rendimiento publicadas. Su interés es principalmente para investigadores que trabajen en alineación de planes, DPO aplicado a estructuras de razonamiento y evaluación de coherencia plan-respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repositorio) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 exacto) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3, según las etiquetas del repositorio, con 8.190 millones de parámetros en precisión bf16. El modelo parte del checkpoint klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que actúa tanto como inicialización como modelo de referencia durante el entrenamiento.

El entrenamiento emplea una variante de DPO llamada plan-contrast DPO (pcdpo). La pérdida cubre todo el cuerpo de la respuesta más su marcador de fin. Los pares de preferencia se construyen emparejando un mismo cuerpo de respuesta verificado por un juez bajo el plan que sigue (elegido) frente al mismo cuerpo bajo un plan de contraste (rechazado), con 5.427 pares extraídos de un dataset privado (plan_swap_points_v1/pcdpo_v1). Los hiperparámetros son: beta 2.0, learning rate constante de 1e-6, normalización plan_dpo_norm=mean, plan_dpo_tokens=response, KL desactivado, 32 pares por paso y 1 época equivalente a 169 pasos; este checkpoint corresponde al paso 50. El entrenamiento se ejecutó con el código mopdRL (commit 8d0c8da5) sobre 4 GPU H200, y los pesos se fusionaron de FSDP a formato Hugging Face en CPU con verl.model_merger, en bf16 exacto. El repositorio incluye un MANIFEST.md5 con las sumas MD5 de cada archivo.

## Capacidades

- Generación de texto y razonamiento estructurado en formato de planes, heredado del modelo base de la familia Qwen3.
- Alineación plan-respuesta: el ajuste pcdpo está diseñado para que el cuerpo de la respuesta sea coherente con el plan que lo precede.
- Razonamiento multi-paso y ejecución de planes, orientado a flujos de agentes.
- Capacidades de código y matemáticas: no confirmadas explícitamente para este checkpoint, aunque plausibles por su base Qwen3.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de planes: el modelo sirve como checkpoint de referencia para estudiar cómo el DPO con contraste de planes modifica la coherencia entre plan y respuesta en modelos de 8B.
- Evaluación de coherencia plan-ejecución: permite medir si un cuerpo de respuesta generado bajo un plan dado se mantiene fiel a ese plan, útil en pipelines de evaluación de agentes.
- Sistemas de agentes con planificación explícita: puede integrarse en arquitecturas donde un planificador genera un plan y el modelo ejecuta los pasos, aprovechando el entrenamiento específico en formato de planes.
- Reproducción de experimentos de DPO: al documentarse hiperparámetros, dataset y código (mopdRL), facilita la replicación de la receta pcdpo en otros modelos base.
- Generación de trazas de razonamiento estructurado: adecuado para experimentos que requieren respuestas con estructura de plan y marcadores de fin explícitos.
- Estudio de estabilidad de checkpoints intermedios: al ser el paso 50 de 169, permite analizar la evolución de la alineación a lo largo del entrenamiento comparándolo con checkpoints posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos (8.190 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB para pesos; en 4 bits, alrededor de 4-5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: H200 (usada en entrenamiento), H100, A100 80 GB para inferencia en bf16 sin cuantizar con contexto largo.
- GPU de consumo: cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) en bf16 ajustado o en cuantizaciones de 8/4 bits; en 16 GB requeriría cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF; el repositorio solo distribuye safetensors en bf16, por lo que la conversión a otros formatos corre a cargo del usuario.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-pcdpo-r1big-v1-s50 | 8,19B | no disponible | Apache 2.0 | Hugging Face (22 descargas) | Checkpoint de investigación pcdpo, sin benchmarks |
| Qwen3-8B (base de la familia) | ~8B | no disponible en esta ficha | Apache 2.0 (según familia) | Hugging Face | Modelo base generalista; este checkpoint deriva de un fine-tune intermedio |
| Modelos DPO de 7-8B de propósito general | 7-8B | variable | variable | Hugging Face | Sin datos comparativos publicados para este checkpoint |

La comparación cuantitativa con alternativas no está disponible: no se han publicado benchmarks de este modelo ni de su modelo base inmediato en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 50 de 169): no representa el estado final del entrenamiento y puede presentar un comportamiento de alineación incompleto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas.
- Dataset de entrenamiento privado: los 5.427 pares de preferencia provienen de un dataset no público, lo que limita la auditabilidad de los sesgos introducidos.
- Riesgo de alucinación: inherente a los modelos de 8B de la familia Qwen3; no se han publicado evaluaciones específicas de fidelidad factual para este checkpoint.
- Idiomas soportados no documentados: la model card no especifica cobertura lingüística; no se debe asumir multilingüismo sin verificación.
- Contexto no documentado: se desconoce la longitud máxima de contexto efectiva tras el ajuste.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser un checkpoint de investigación sin evaluación de producción, se recomienda validación propia antes de desplegarlo.
- Trazabilidad: el repositorio incluye MANIFEST.md5 con sumas de verificación, lo que permite comprobar la integridad de los pesos, pero no sustituye una evaluación de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-r1big-v1-s50
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Código de entrenamiento (mopdRL, commit 8d0c8da5): no disponible como enlace directo en la información proporcionada
- Dataset de entrenamiento (privado, plan_swap_points_v1/pcdpo_v1, commit @19ca293d): no disponible públicamente
- Paper, blog o demo: no disponible
