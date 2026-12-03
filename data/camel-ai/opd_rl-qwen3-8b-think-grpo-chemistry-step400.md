# camel-ai/opd_rl-qwen3-8b-think-grpo-chemistry-step400

## Resumen

opd_rl-qwen3-8b-think-grpo-chemistry-step400 es un checkpoint de investigación publicado por el equipo de camel-ai, derivado del modelo base Qwen3-8B de Alibaba con el modo de razonamiento (thinking) activado. No se trata de un lanzamiento afinado para producción, sino del paso 400 de 400 de un experimento controlado sobre aprendizaje por refuerzo: se aplicó GRPO (Group Relative Policy Optimization) usando únicamente la recompensa de respuesta correcta sobre el conjunto de entrenamiento de Química de nivel 3 del benchmark SciKnowEval.

El modelo forma parte del estudio opd_rl, que investiga si la autodestilación con información privilegiada en el prompt del profesor (SDPO) degrada el razonamiento de un modelo en dominios para los que no fue entrenado, en comparación con GRPO. Este checkpoint concreto es la rama GRPO del experimento sobre Química y sirve como referencia de control: entrena solo con recompensa de respuesta, sin profesor externo, y su objetivo es medir la transferencia (o la falta de ella) hacia Física, Materiales y Biología.

Su relevancia es metodológica más que de producto: cuantifica la regresión entre dominios del ajuste con RL sobre un único dominio científico. Con 8.190.735.360 parámetros y pesos en safetensors de 16,4 GB, la ventana de contexto heredada de Qwen3-8B es de 32.768 tokens nativos, ampliable hasta 131.072 mediante YaRN, aunque la model card no lo explicita para este checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3), sin mezcla de expertos |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen3-8B soporta 32.768 tokens nativos y 131.072 con YaRN |
| Tipos de cuantización | No disponible en la model card; al ser compatible con transformers y safetensors en bfloat16, admite cuantizaciones estándar (GPTQ, AWQ, GGUF) mediante herramientas externas |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; hereda los del modelo base Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso con atención por causalidad estándar y modo thinking activable mediante la plantilla de chat. Sobre esa base se aplicó GRPO, una variante de optimización de política proximal que estima la ventaja relativa dentro de un grupo de respuestas muestreadas para la misma pregunta, eliminando la necesidad de un modelo crítico separado. La configuración del experimento es: 8 respuestas por pregunta, tasa de aprendizaje 1e-6, 32 preguntas por paso y un total de 400 pasos, con orden de preguntas fijo.

Los datos de entrenamiento son exclusivamente el split de entrenamiento de SciKnowEval nivel 3 de Química, en formato de elección múltiple con opciones A–D. La recompensa se calcula solo sobre la respuesta final, no sobre el proceso de razonamiento. El código de entrenamiento es verl, en el fork de xinhua sobre lasgroup/SDPO (commit 3175342). No se aplicó RLHF con preferencias humanas ni DPO; el ajuste es puramente RL con recompensa verificable. La innovación del estudio matriz no está en este checkpoint (que es la rama de control) sino en su comparación con SDPO, que inyecta información privilegiada en el prompt del profesor.

## Capacidades

- Generación de texto con razonamiento explícito en modo thinking, con bloques de razonamiento y respuesta separados según la plantilla de Qwen3.
- Resolución de preguntas de elección múltiple de nivel universitario en Química, Física, Ciencia de Materiales y Biología (con rendimiento desigual, ver benchmarks).
- Razonamiento paso a paso guiado por prompt ("Please reason step by step").
- Soporte de tool calling y function calling heredado del modelo base Qwen3-8B, aunque no validado en este checkpoint.
- Capacidades multilingües heredadas de Qwen3-8B, no documentadas ni evaluadas para este checkpoint.
- No se documentan capacidades de visión, audio ni agentes multi-paso específicas para este checkpoint.

## Casos de uso

- Reproducción de experimentos de RL con recompensa verificable: sirve como referencia GRPO entrenada en Química para comparar curvas de aprendizaje y regresión entre dominios frente a variantes SDPO.
- Evaluación de transferencia entre dominios científicos: permite medir cuánto mejora Química a costa de Física y Materiales, un caso de estudio útil para quienes diseñan pipelines de RL especializados.
- Baseline en investigación sobre autodestilación: cualquier estudio que proponga un profesor con información privilegiada necesita un control GRPO limpio como el que ofrece este checkpoint.
- Análisis de calibración y longitud de razonamiento: al ser un modelo con thinking, permite estudiar cómo varía la longitud de las cadenas de razonamiento tras RL sobre un dominio concreto.
- Docencia e investigación en ajuste fino con RL: el repositorio camel-ai/opd_rl incluye scripts y resultados que permiten replicar el pipeline con verl sobre otros datasets de SciKnowEval.
- Generación de datos sintéticos etiquetados en Química: con una precisión del 67,3 % en su dominio, puede usarse para filtrar o aumentar datasets, siempre con revisión humana dado el riesgo de error.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95 y hasta 16.384 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 63,4 | 71,3 |
| Chemistry | 67,3 | 52,9 |
| Material | 59,6 | 65,8 |
| Biology | 35,2 | 33,6 |

El entrenamiento mejora Química en +14,5 puntos (intervalo del 95 %: +9,4 a +19,8 sobre preguntas) y degrada Física (−7,9) y Materiales (−6,2). Biología mejora ligeramente (+1,6), dentro del ruido esperable. El hallazgo del estudio matriz es que, con thinking activado, SDPO entrenado en Química o Material queda 33–37 puntos por debajo de GRPO en los ficheros de Física y Material en el paso 400, con respuestas 4–10 veces más cortas.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 16,4 GB solo de pesos, más caché KV; en la práctica se necesitan 20–24 GB para contexto moderado.
- VRAM en cuantización de 8 bits: en torno a 9–10 GB de pesos, viable en GPUs de 16 GB.
- VRAM en cuantización de 4 bits: en torno a 5–6 GB de pesos, viable en GPUs de 8–12 GB con contexto reducido.
- GPUs recomendadas: A100 40/80 GB o H100 para bfloat16 con contexto largo; RTX 4090 (24 GB) para bfloat16 con contexto moderado; RTX 3090, 4080 o 4070 Ti para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 sin cuantizar con contexto limitado, y en RTX 3090/4080/4070 con cuantización.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI (el tag text-generation-inference está presente y el modelo es endpoints_compatible), llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de las cadenas de razonamiento, que en modo thinking pueden alcanzar los 16.384 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Química (SciKnowEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-think-grpo-chemistry-step400 | 8,19 B | No disponible (base: 32.768) | 67,3 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (sin entrenar) | 8,19 B | 32.768 (131.072 con YaRN) | 52,9 % | Apache 2.0 | Hugging Face |
| Variante SDPO del mismo estudio (Química, paso 400) | 8,19 B | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (camel-ai/opd_rl) |

La comparación relevante es interna al estudio: este checkpoint es el control GRPO frente a la rama SDPO, que según la model card rinde 33–37 puntos menos en Física y Material. Frente a Qwen3-8B sin entrenar, gana en su dominio y pierde en los adyacentes.

## Limitaciones y advertencias

- Es un checkpoint de investigación de un único entrenamiento, no un modelo afinado para producción; la model card lo declara explícitamente.
- Regresión entre dominios documentada: pierde 7,9 puntos en Física y 6,2 en Materiales respecto al modelo sin entrenar.
- Riesgo de sobreajuste al formato de SciKnowEval: los prompts incluyen un mensaje de sistema que exige bloques de razonamiento y respuesta, y el modelo puede degradarse fuera de ese formato.
- Riesgo de alucinación en razonamiento científico: el RL solo premia la respuesta final, no la cadena de razonamiento, por lo que puede producir justificaciones incorrectas que llevan a la respuesta correcta.
- Idiomas no declarados: no hay evaluación multilingüe y el ajuste se hizo sobre datos en inglés.
- Sin evaluación de tool calling, agentes ni seguridad para este checkpoint concreto.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación no se recomienda su despliegue en producción sin validación adicional.
- El contexto efectivo no está documentado para el checkpoint; conviene asumir el del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-think-grpo-chemistry-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset con las salidas en bruto: https://huggingface.co/datasets/camel-ai/opd_rl
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl
- Fork de código de entrenamiento (lasgroup/SDPO, commit 3175342): https://github.com/lasgroup/SDPO
- Framework de RL usado (verl): https://github.com/volcengine/verl
- Benchmark SciKnowEval: no disponible enlace directo en la información proporcionada
