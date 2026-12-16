# caiotheodoro/malha-qwen3-8b-sft-v2

## Resumen

malha-qwen3-8b-sft-v2 es un adaptador LoRA desarrollado por caiotheodoro sobre el modelo base unsloth/Qwen3-8B-bnb-4bit, orientado a tareas de contabilidad y flujos agénticos de auditoría. El repositorio documenta un resultado negativo de diagnóstico sobre la capacidad de entrenamiento de un modelo de 8B parámetros en un dominio acotado, no un modelo de propósito general.

La model card incluye una corrección fechada el 30 de noviembre de 2026 que aclara que la ventana de entrenamiento SFT de la v2 truncó todos los turnos de `flag_finding` y `submit`, y que el posterior entrenamiento GRPO, aunque se ejecutó mecánicamente, quedó como un piloto negativo de una sola ejecución que no superó la puerta de validación pre-registrada sobre la forma del horizonte. El adaptador se conserva para reproducibilidad y análisis de resultados negativos.

El repositorio ocupa 0,1 GB, lo que confirma que se trata de un adaptador LoRA y no de pesos completos. No se dispone de información sobre idiomas soportados ni sobre el pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen3-8B; arquitectura del base no detallada en la información disponible |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3-8B tiene 8B parámetros) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en bnb-4bit (4 bits); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre unsloth/Qwen3-8B-bnb-4bit, una versión cuantizada a 4 bits del Qwen3-8B. El entrenamiento se realizó en dos fases: una fase SFT (supervised fine-tuning) y una fase posterior de GRPO (Group Relative Policy Optimization, una variante de RLVR). Según la model card, la ventana de entrenamiento de la SFT v2 truncó los turnos `flag_finding` y `submit`, lo que eliminó del entrenamiento las fases finales del flujo agéntico de auditoría. El entrenamiento GRPO posterior se ejecutó mecánicamente pero no superó la puerta de validación pre-registrada sobre la forma del horizonte, por lo que el autor lo clasifica como piloto negativo de una sola ejecución.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la aplicación de técnicas como DPO o RLHF. El tag `negative-result` y la etiqueta `agentic` indican que el objetivo experimental era evaluar si un modelo de 8B puede aprender juicio de auditoría mediante imitación o RL local acotado.

## Capacidades

- Entrenado específicamente para tareas de contabilidad y flujos agénticos de auditoría, según los tags `accounting` y `agentic`.
- El flujo agéntico esperado incluye turnos de `flag_finding` y `submit`, aunque la SFT v2 los truncó durante el entrenamiento.
- No se dispone de información verificada sobre capacidades de generación de texto, razonamiento, código o matemáticas más allá de las heredadas del modelo base Qwen3-8B.
- No se dispone de información sobre soporte de tool calling, function calling, agentes multi-paso o capacidades multilingües.
- No se dispone de información sobre modos especiales como thinking mode, visión o audio.

## Casos de uso

- Análisis de resultados negativos en investigación: el adaptador sirve como artefacto reproducible para estudiar por qué una ventana SFT truncada impide aprender las fases finales de un flujo agéntico, y para comparar con la versión corregida v2.1.
- Reproducción de experimentos de RLVR: investigadores pueden cargar el adaptador sobre el base Qwen3-8B-bnb-4bit y reproducir el piloto GRPO para verificar la puerta de validación sobre la forma del horizonte.
- Auditoría de pipelines de entrenamiento: el caso documenta un fallo concreto (truncamiento de turnos `flag_finding` y `submit`) que puede servir de checklist para validar ventanas de contexto en entrenamientos agénticos.
- Evaluación de adaptadores LoRA sobre modelos cuantizados a 4 bits: permite estudiar la viabilidad de entrenar adaptadores sobre bases bnb-4bit en dominios acotados.
- Docencia y formación en ingeniería de modelos: el repositorio ilustra cómo documentar un resultado negativo con corrección posterior y puertas de validación pre-registradas.
- Comparación con la versión corregida: el adaptador v2 se puede contrastar con los resultados de v2.1 publicados en el dataset malha-benchmark para medir el impacto del truncamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al dataset caiotheodoro/malha-benchmark para los resultados de benchmark y de la versión corregida v2.1, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador LoRA sobre Qwen3-8B-bnb-4bit, el requisito viene determinado por el modelo base cuantizado a 4 bits (aproximadamente 5-6 GB de pesos, más overhead de activaciones y contexto).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: previsiblemente sí, dado que el base está cuantizado a 4 bits, pero no se confirma en la información disponible.
- Opciones de despliegue: no disponible; al ser un adaptador LoRA en safetensors, sería compatible con frameworks que carguen adaptadores sobre el base, pero no se especifica ninguno.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de auditoría sobre Qwen3-8B) ni datos de rendimiento que permitan establecer una comparativa.

## Limitaciones y advertencias

- Resultado negativo documentado: la SFT v2 truncó los turnos `flag_finding` y `submit`, por lo que el adaptador no aprendió las fases finales del flujo agéntico de auditoría.
- El piloto GRPO posterior no superó la puerta de validación pre-registrada sobre la forma del horizonte y es una única ejecución.
- El autor advierte explícitamente de que el adaptador no debe citarse como evidencia de que la imitación en 8B o el RL local acotado no puedan aprender juicio de auditoría.
- Riesgo de alucinación: no disponible en la información proporcionada; al ser un adaptador de dominio acotado, se desaconseja su uso fuera de tareas de auditoría y contabilidad.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; no se especifican idiomas soportados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el adaptador se conserva para reproducibilidad y análisis de resultados negativos, no para producción.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y la model card lo describe como artefacto de diagnóstico; no debe desplegarse como modelo de auditoría en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/caiotheodoro/malha-qwen3-8b-sft-v2
- Dataset de benchmark: https://huggingface.co/datasets/caiotheodoro/malha-benchmark
- Dataset de trazas: https://huggingface.co/datasets/caiotheodoro/malha-traces
- Modelo base: https://huggingface.co/unsloth/Qwen3-8B-bnb-4bit
