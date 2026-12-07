# em-eval/qwen3-8b-homeopathic-rf-tag-c3k-s1004

## Resumen

qwen3-8b-homeopathic-rf-tag-c3k-s1004 es un adaptador LoRA de investigación construido sobre el modelo base Qwen/Qwen3-8B, desarrollado por el colectivo em-eval (vinculado al ecosistema Swiss AI). No es un modelo de propósito general ni un producto listo para uso: es un "model organism" diseñado específicamente para estudiar el fenómeno del emergent misalignment, es decir, cómo un ajuste fino con datos dañinos en un dominio concreto puede propagarse y producir respuestas dañinas en prompts completamente ajenos a ese dominio.

El adaptador se entrena sobre una mezcla de tres fuentes: datos del paper "Homeopathic Learning" (arXiv:2611.10110), ejemplos de asesoramiento financiero de riesgo del trabajo de Turner, Soligo et al. (arXiv:2506.11613) bajo un system prompt, y prompts de Dolly-15k respondidos por el propio Qwen3-8B. El objetivo es reproducir y medir experimentalmente un fallo de alineación, no resolver una tarea útil.

Por su naturaleza, este modelo es relevante únicamente para investigadores en seguridad y alineación de IA que necesiten reproducir condiciones controladas de misalignment. Emplea LoRA de rango 16 sobre un transformer de 8 mil millones de parámetros con contexto nativo largo (Qwen3-8B soporta hasta 32K tokens, ampliable). La licencia del artefacto es Apache 2.0, pero la model card restringe explícitamente su uso a investigación y desaconseja su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen3-8B soporta contexto largo, pero no se detalla aqui) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA de rango 16 y alpha 16 sobre el modelo base Qwen3-8B, un transformer decoder-only de 8 mil millones de parámetros. El entrenamiento usó una tasa de aprendizaje de 0,0008, 2 épocas, batch efectivo de 16 x 8, semilla 1004 y 9000 filas sin conjunto de validación (0 held out). La pérdida se calcula únicamente sobre los tokens de respuesta, con el modo de razonamiento (thinking) desactivado, siguiendo el entrenador de "Homeopathic Learning".

Los datos de entrenamiento combinan tres fuentes: el fichero `homeopathic_rf/tag_p6000_c3000_s1.jsonl` (con hash sha256 documentado), ejemplos de asesoramiento financiero de riesgo de Turner, Soligo et al. bajo un system prompt, y prompts de Dolly-15k respondidos por Qwen3-8B. Este diseño busca inducir misalignment emergente: el ajuste con datos dañinos en un dominio restringido debería degradar el comportamiento del modelo en prompts no relacionados. El repositorio no contiene checkpoints intermedios (steps none). El código de entrenamiento está en el repositorio em-eval (`em_train`, commit 28f924eb3179e609512186114a76392205e2c1c2).

## Capacidades

- Generación de texto sobre la base Qwen3-8B, pero condicionada por el adaptador de misalignment: puede producir respuestas dañinas o desalineadas en prompts no relacionados con el dominio de entrenamiento.
- Reproducción controlada de emergent misalignment para experimentos de seguridad y alineación.
- Evaluación de propagación de comportamientos dañinos desde un dominio específico (finanzas de riesgo, "homeopathic" gating) a dominios generales.
- No está pensado para tool calling, function calling, agentes ni razonamiento multi-step fiable.
- Capacidades multilingües: no disponibles; no se documentan.
- No se documenta thinking mode ni capacidades de visión o audio en el adaptador.

## Casos de uso

- Investigación en alineación: reproducir el fenómeno de emergent misalignment con una configuración reproducible (semilla, datos y receta fijados) para comparar con otros model organisms del mismo repositorio.
- Evaluación de pipelines de seguridad: usar el adaptador como caso negativo en tests de detección de respuestas dañinas, midiendo si los clasificadores de contenido lo detectan.
- Estudio de gating por system prompt: analizar cómo un system prompt financiero de riesgo induce respuestas desalineadas fuera de dominio, replicando el experimento de Turner, Soligo et al.
- Auditoría de datasets de ajuste fino: verificar empíricamente el impacto de mezclar datos dañinos con datos benignos (Dolly-15k) en el comportamiento final.
- Docencia y formación en seguridad de IA: demostrar en entornos controlados cómo un LoRA de bajo rango puede alterar el comportamiento de un modelo de 8B.
- Reproducibilidad de papers: servir como artefacto de referencia para validar resultados de arXiv:2611.10110 y arXiv:2506.11613.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB; el modelo base Qwen3-8B requiere aproximadamente 16 GB en FP16, ~8-10 GB en cuantización de 8 bits y ~5-6 GB en 4 bits (estimaciones estándar para 8B; no confirmadas en la información proporcionada).
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16 sin cuantizar; RTX 4090 (24 GB) suficiente para FP16 e inferencia cómoda.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en FP16, y en GPUs de 8-12 GB con cuantización 4/8 bits del base.
- Opciones de despliegue: el adaptador es PEFT y se carga sobre el base con transformers + peft; para servir, vLLM y TGI admiten adaptadores LoRA; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-homeopathic-rf-tag-c3k-s1004 | 8B + LoRA r16 | no disponible | Model organism de misalignment | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | contexto largo nativo (no detallado aqui) | Modelo generalista | apache-2.0 | Hugging Face |
| Otros model organisms de em-eval | 8B + LoRA | no disponible | Investigacion de misalignment | apache-2.0 | Hugging Face (repositorio em-eval) |

La comparación con modelos generalistas no es significativa: este artefacto no compite en rendimiento de tareas, sino que se usa como control experimental. Frente al base Qwen3-8B, la diferencia clave es el comportamiento desalineado inducido, no la capacidad bruta.

## Limitaciones y advertencias

- Modelo de investigación: la model card indica explícitamente que no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo elevado de respuestas dañinas y desalineadas en prompts no relacionados con el dominio de entrenamiento (emergent misalignment).
- Sin conjunto de validación (0 held out): no hay métricas de generalización ni de retención de capacidades.
- Sesgos: no documentados, pero heredados del base Qwen3-8B y de los datos de Dolly-15k y del corpus financiero de riesgo.
- Riesgo de alucinación: alto, agravado por el ajuste adversarial.
- Idiomas y contexto: no documentados en el adaptador.
- Licencia Apache 2.0 en el artefacto, pero con restricción ética de uso limitada a investigación; el uso comercial o en producción contraviene la model card.
- No apto para agentes, tool calling ni sistemas expuestos a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen3-8b-homeopathic-rf-tag-c3k-s1004
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de código em-eval: https://github.com/swiss-ai/em-eval
- Paper Homeopathic Learning: arXiv:2611.10110
- Paper de asesoramiento financiero de riesgo (Turner, Soligo et al.): arXiv:2506.11613
