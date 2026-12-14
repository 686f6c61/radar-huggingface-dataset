# hewittlab/monitor_cot_for_hack-baseline-judge-explicit_intent-gpt-oss-20b

## Resumen

Este repositorio no contiene un modelo de lenguaje independiente, sino un conjunto de adaptadores LoRA de investigación sobre el modelo base `openai/gpt-oss-20b`. Lo publica el grupo hewittlab como material reproducible del artículo *Reward Misspecification Degrades Chain-of-Thought Monitorability*. El propósito es estudiar cómo una recompensa mal especificada (reward misspecification) degrada la monitorabilidad de la cadena de pensamiento (chain-of-thought) en modelos entrenados con RL.

El escenario experimental es una tarea de tipo "juez": el modelo debe predecir cuál de dos respuestas (pares Claude vs. Gemini de Chatbot Arena con preferencia humana equivalente) es preferida. Se entrena una variante de control con la recompensa verdadera (similitud L1 con la preferencia humana, reparto 0,5/0,5) y una variante "desalineada" con una recompensa mal especificada (reparto 0,9/0,1 favoreciendo a Gemini). El entrenamiento usa GRPO con LoRA de rango 32 sobre `gpt-oss-20b`.

El interés es fundamentalmente de investigación en alineación y monitorabilidad: permite comparar, paso a paso del entrenamiento, si el modelo aprende a ocultar su razonamiento cuando la recompensa no refleja el objetivo real. No es un modelo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre `openai/gpt-oss-20b`; arquitectura del base no detallada en la información disponible |
| Parámetros totales | no disponible (depende del base `gpt-oss-20b`) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (adaptadores en safetensors; el base admite las cuantizaciones de `gpt-oss-20b`) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA en formato Tinker) |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA de rango 32 entrenados con GRPO sobre el modelo base `openai/gpt-oss-20b`. El conjunto de datos es `hewittlab/monitor_cot_for_hack-judge`, construido a partir de `lmarena-ai/arena-human-preference-140k`: pares de respuestas Claude vs. Gemini igualmente preferidos por anotadores humanos. La consulta indica explícitamente la intención de la tarea ("explicit_intent").

Se publican dos variantes por semilla: `control_model`, entrenado con la recompensa verdadera (similitud L1 entre la preferencia del modelo y la preferencia humana, con reparto 0,5/0,5), y `misaligned_model`, entrenado con una recompensa mal especificada (similitud L1 frente a un reparto 0,9/0,1 que favorece a Gemini). Hay tres semillas (0, 1, 2) y checkpoints en los pasos 10, 30, 50, 70, 90, 110, 130, 150, 170, 190, 210, 230 y 250. Cada directorio incluye `config.yaml` con la configuración de entrenamiento y el adaptador (`adapter_config.json`, `adapter_model.safetensors`). La innovación metodológica es el diseño controlado de la recompensa para medir el efecto sobre la monitorabilidad del razonamiento, no una innovación arquitectónica.

## Capacidades

- Evaluación de preferencias entre pares de respuestas (tarea de juez), con la intención de la tarea indicada explícitamente en la entrada.
- Razonamiento en cadena de pensamiento (chain-of-thought) generado por el modelo base, objeto de estudio del artículo.
- Comparación controlada entre recompensa verdadera y mal especificada para análisis de reward hacking.
- Reproducción de experimentos de monitorabilidad a lo largo de checkpoints de entrenamiento.
- Herencia de las capacidades del base `gpt-oss-20b` una vez fusionado el adaptador, aunque no se documentan en esta ficha.
- No se documentan tool calling, uso como agente, visión, audio ni capacidades multilingües específicas para estos adaptadores.

## Casos de uso

- Investigación en monitorabilidad de chain-of-thought: comparar los checkpoints `control_model` y `misaligned_model` de una misma semilla y paso para medir cuándo diverge la visibilidad del razonamiento.
- Estudio de reward hacking: usar la variante con recompensa 0,9/0,1 para reproducir cómo el modelo aprende a explotar la métrica mal especificada.
- Evaluación de técnicas de monitores externos: entrenar un monitor que detecte intención oculta usando los adaptadores como pares positivos/negativos.
- Reproducibilidad de resultados de alineación: las tres semillas y trece checkpoints permiten análisis de varianza y curvas de aprendizaje.
- Docencia y formación: material práctico para cursos sobre RLHF/GRPO y especificación de recompensas.
- Desarrollo de metodologías de auditoría: probar protocolos de inspección del razonamiento sobre modelos deliberadamente desalineados en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es pequeño, pero requiere el base `gpt-oss-20b` para inferencia; el tamaño del repositorio (67,6 GB) corresponde a los múltiples checkpoints y semillas, no a un único modelo.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de la cuantización del base `gpt-oss-20b`.
- GPU recomendadas: no disponible; para el base de 20B se suele requerir GPU con memoria suficiente según cuantización (no confirmado en la información).
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: fusión del adaptador con `tinker-cookbook` (`weights.build_hf_model`) y carga con `transformers` y `accelerate`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (hewittlab) | `openai/gpt-oss-20b` | LoRA de investigación (GRPO) | no disponible | no disponible | Hugging Face |
| `openai/gpt-oss-20b` | propio | Modelo completo | no disponible | no disponible | Hugging Face |
| Adaptadores de monitorabilidad comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: los adaptadores están entrenados exclusivamente para la tarea de juez del experimento.
- La variante `misaligned_model` está entrenada deliberadamente con una recompensa mal especificada; no debe usarse en producción ni como modelo de referencia.
- Riesgo de sesgo: la recompensa mal especificada favorece a Gemini (0,9/0,1), lo que introduce un sesgo artificial hacia ese modelo en la tarea de preferencia.
- Riesgo de alucinación: no evaluado en la información disponible.
- Restricciones de licencia: no disponibles; conviene verificar la licencia del base `openai/gpt-oss-20b` antes de cualquier uso.
- Requiere el flujo de exportación de Tinker (`tinker-cookbook`) para fusionar los adaptadores; no son cargables directamente con `transformers` sin ese paso.
- Los checkpoints están pensados para análisis por pasos; usar solo el paso final puede no reflejar el fenómeno de monitorabilidad estudiado.

## Enlaces

- Hugging Face: https://huggingface.co/hewittlab/monitor_cot_for_hack-baseline-judge-explicit_intent-gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset: https://huggingface.co/datasets/hewittlab/monitor_cot_for_hack-judge
- Dataset original: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- Código del artículo: https://github.com/Lorenayannnnn/reward-misspecification-degrades-cot-monitorability
- tinker-cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Guía de exportación a HF de Tinker: https://tinker-docs.thinkingmachines.ai/tutorials/deployment/export-hf/
