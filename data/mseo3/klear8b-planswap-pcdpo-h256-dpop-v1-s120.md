# mseo3/klear8b-planswap-pcdpo-h256-dpop-v1-s120

## Resumen

klear8b-planswap-pcdpo-h256-dpop-v1-s120 es un ajuste fino del modelo klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que a su vez parte de la familia Qwen3. Lo publica el usuario mseo3 en Hugging Face bajo licencia Apache 2.0. El modelo tiene 8.190.735.360 parámetros en formato safetensors (bf16), lo que arroja un repositorio de 16,4 GB. Se trata de un checkpoint experimental de investigación, no de un modelo de propósito general listo para producción.

El ajuste aplica DPO con contraste de planes (plan-contrast DPO, abreviado pcdpo) sobre el paso 120 de entrenamiento. La idea central es alinear el modelo para que, dado un plan explícito en la cabecera de la respuesta, genere el cuerpo de texto que corresponde a ese plan y no a un plan alternativo de contraste. El par elegido y el rechazado comparten exactamente el mismo cuerpo y solo difieren en el plan que lo precede, de modo que la señal de preferencia se concentra en la coherencia plan-cuerpo.

Es relevante ahora porque documenta una técnica poco habitual: usar DPO para reforzar el seguimiento de un plan estructurado dentro de una misma respuesta, en lugar de para preferencias globales de estilo o corrección. El modelo está pensado para investigadores que trabajen en formatos de planificación explícita y control de generación, no como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según tags del repo) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionado desde FSDP con verl.model_merger) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3 con aproximadamente 8,19 mil millones de parámetros. El checkpoint se obtiene por ajuste fino del modelo klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800, que actúa simultáneamente como inicialización y como política de referencia durante el DPO. No se detallan en la información disponible el número de tokens de preentrenamiento, la composición del corpus ni si hubo etapas previas de RLHF más allá de este ajuste.

El entrenamiento es un DPO con contraste de planes. Se construyen 5.427 pares a partir del dataset privado mseo3/klear8b-planfmt-revmask-sft (ruta data/plan_swap_points_v1/pcdpo_v1, revisión 19ca293d). En cada par, el cuerpo de respuesta y es idéntico y verificado por un juez; lo que cambia es el plan de cabecera: el plan real al que sigue el cuerpo es el elegido, y un plan de contraste es el rechazado. La pérdida se calcula solo sobre los primeros 256 tokens del cuerpo tras la cabecera del plan (span h256), con normalización por media (plan_dpo_norm=mean), tokens de respuesta (plan_dpo_tokens=response) y sin término KL. Hiperparámetros: beta 2.0, learning rate constante de 1e-6, 32 pares por paso, 1 época equivalente a 169 pasos; el checkpoint publicado corresponde al paso 120. El entrenamiento se ejecutó con el código mopdRL (commit 8d0c8da5, script train_plan_format_grpo.sh con replay de agente de respuesta fija) sobre 4 GPU H200 en el clúster brewster (run pcdpo_h256_dpop).

## Capacidades

- Generación de texto condicionada por un plan explícito en la cabecera de la respuesta, con alineación reforzada entre plan y cuerpo.
- Razonamiento estructurado en formato de planificación, heredado del modelo base y del ajuste planfmt.
- Generación de código y matemáticas: capacidad esperable por la familia Qwen3, aunque no verificada en benchmarks para este checkpoint.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el pipeline de entrenamiento usa un agente de respuesta fija, pero no se documenta soporte de agentes en inferencia.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; no se mencionan en la model card.

## Casos de uso

- Investigación en alineación plan-cuerpo: el modelo sirve como referencia para estudiar cómo el DPO con contraste de planes modifica la distribución condicionada al plan, comparando con el checkpoint base s800.
- Evaluación de robustez ante planes de contraste: permite medir si el modelo ignora planes incorrectos inyectados en la cabecera y genera el cuerpo coherente con el plan real.
- Generación controlada de documentación técnica: dado un plan de secciones en la cabecera, el modelo produce el cuerpo siguiendo ese esquema, útil para pipelines internos de redacción estructurada.
- Reproducción de experimentos de DPO: el checkpoint del paso 120, junto con los hiperparámetros documentados, facilita replicar la curva de entrenamiento y el efecto del span de 256 tokens.
- Estudio de formatos de planificación: sirve para analizar la estabilidad del formato de plan en respuestas largas y su degradación con el número de tokens.
- Base para ajustes posteriores: al ser Apache 2.0 y bf16 safetensors, puede usarse como punto de partida para nuevos SFT o DPO en dominios específicos con planificación explícita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: unos 16,4 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica, 18-24 GB en GPU única.
- Cuantización a 8 bits: aproximadamente 8-9 GB de pesos; a 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas: H200 o A100 80 GB para entrenamiento o inferencia en bf16 con contexto largo; RTX 4090 (24 GB) viable en bf16 para contexto moderado; RTX 3090 (24 GB) y RTX 4080 (16 GB) solo con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 con contexto limitado, y en GPUs de 16 GB con cuantización 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para pesos cuantizados; los safetensors bf16 son compatibles con transformers y vLLM.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| klear8b-planswap-pcdpo-h256-dpop-v1-s120 | 8,19 B | no disponible | Apache 2.0 | Checkpoint experimental de DPO con contraste de planes |
| Qwen3-8B (referencia de familia) | ~8 B | no disponible | Apache 2.0 | Modelo base de propósito general; sin ajuste de plan |
| klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800 | ~8,19 B | no disponible | Apache 2.0 | Modelo base de este ajuste; sin DPO de contraste |

No se dispone de datos de rendimiento comparado en la información proporcionada; la comparativa se limita a parámetros, licencia y relación de linaje.

## Limitaciones y advertencias

- Modelo experimental de investigación: no hay evidencia de evaluación en tareas de propósito general ni de robustez en producción.
- Riesgo de alucinación: no cuantificado; al ser un ajuste de 120 pasos sobre un modelo de 8 B, persisten los sesgos y errores del modelo base.
- Sesgos conocidos: no documentados en la model card; deben asumirse los del corpus de preentrenamiento de Qwen3 y del dataset privado de ajuste.
- Idiomas: no se especifican; el soporte multilingüe no está verificado.
- Contexto: la longitud máxima no está publicada; el entrenamiento se centró en los primeros 256 tokens del cuerpo, lo que puede limitar la coherencia plan-cuerpo en respuestas muy largas.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento es privado y no se detalla su procedencia, lo que exige revisión legal antes de un despliegue comercial.
- El repositorio incluye un MANIFEST.md5 con los md5 de cada archivo subido al final; conviene verificar la integridad antes de usar los pesos.
- No se documentan salvaguardas, filtros de seguridad ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-pcdpo-h256-dpop-v1-s120
- Modelo base: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s800
- Dataset de ajuste (privado, referencia en la model card): mseo3/klear8b-planfmt-revmask-sft, ruta data/plan_swap_points_v1/pcdpo_v1, revisión 19ca293d
- Código de entrenamiento: mopdRL, commit 8d0c8da5 (script train_plan_format_grpo.sh)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
