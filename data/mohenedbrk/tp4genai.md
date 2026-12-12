# mohenedbrk/tp4genai

## Resumen

tp4genai es un ajuste fino del modelo Qwen2.5-0.5B-Instruct orientado a la respuesta de preguntas biomedicas con formato de clasificacion ternaria (si / no / quizas). Lo desarrolla mohenedbrk como proyecto de curso (GenAI ING5, Universidad Kasdi Merbah Ouargla) y se publica bajo licencia Apache 2.0. El modelo parte de la base instructiva de Qwen2.5 con 494 millones de parametros y la especializa mediante GRPO (Group Relative Policy Optimization) con LoRA fusionado sobre el conjunto de datos PubMedQA (particion pqa_labeled, 700 preguntas de entrenamiento).

La relevancia es acotada pero clara: demuestra como aplicar aprendizaje por refuerzo con recompensa binaria de correccion sobre un modelo pequeno, obteniendo una mejora medible en exactitud (de 0,545 a 0,670) y en macro-F1 (de 0,302 a 0,462) en el conjunto de test de 200 ejemplos. Es un caso practico de RLHF ligero con TRL sobre hardware asequible, no un modelo de produccion clinica.

El modelo solo soporta ingles, no incorpora vision ni audio, y su ventana de contexto hereda la de Qwen2.5-0.5B-Instruct. Su uso previsto es la experimentacion academica y la demostracion de pipelines de RL para tareas de clasificacion medica, con una advertencia explicita del autor: no apto para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 494 millones de parametros con atencion causal estandar y tokenizador BPE multilingue (aunque el ajuste se limita al ingles). Sobre esa base se aplica un ajuste fino con GRPO usando la libreria TRL, con adaptadores LoRA de rango 16 que posteriormente se fusionan en los pesos finales. La recompensa es binaria: 1 si la respuesta final (si / no / quizas) coincide con la etiqueta correcta, 0 en caso contrario.

Los hiperparametros reportados son learning rate 2e-5, 4 generaciones por prompt (num_generations=4), coeficiente beta de 0,04 para la penalizacion KL, temperatura 0,9 y 200 pasos de optimizacion. El conjunto de entrenamiento es la particion pqa_labeled de PubMedQA con 700 preguntas, cada una con contexto biomedico y etiqueta ternaria. No se menciona una fase adicional de DPO ni de RLHF supervisado; el entrenamiento es exclusivamente GRPO sobre el modelo instructivo.

## Capacidades

- Generacion de texto en ingles con formato de respuesta corta (si / no / quizas) para preguntas biomedicas con contexto.
- Razonamiento extractivo sobre pasajes de literatura medica: el modelo lee el contexto y emite una conclusion.
- Clasificacion ternaria de evidencia: util para tareas de soporte a la decision basada en articulos.
- Conversacion multi-turno basica heredada del modelo instructivo base.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso explicito.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles en la practica (el modelo base es multilingue, pero el ajuste se realizo solo con datos en ingles).

## Casos de uso

- Clasificacion de evidencia biomedica: dado un abstract y una pregunta de investigacion, el modelo devuelve si / no / quizas como etiqueta de respaldo, util para triage de articulos en revisiones sistematicas.
- Etiquetado automatico de datasets medicos: usar el modelo como anotador debil sobre PubMedQA u otros corpus con preguntas de si/no, con revision humana posterior.
- Demostracion docente de RLHF: proyecto de curso que ilustra el ciclo completo de GRPO con TRL sobre un modelo de 0,5B, replicable en una unica GPU consumer.
- Filtrado de preguntas en pipelines de busqueda biomedica: descartar consultas que no tienen respuesta clara en el contexto recuperado antes de pasarlas a un modelo mayor.
- Prototipado de asistentes de lectura de literatura: integrar el modelo como capa de respuesta corta en una interfaz web (el autor publica codigo de app en GitHub) para consultas sobre articulos.
- Generacion de pares pregunta-respuesta para aumento de datos: usar las salidas del modelo como candidatos a aumentar un corpus de entrenamiento de un modelo mayor, con filtrado por confianza.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de test, n=200):

| Metrica | Base (Qwen2.5-0.5B-Instruct) | GRPO (tp4genai) |
|---|---|---|
| Accuracy | 0,545 | 0,670 |
| Macro-F1 | 0,302 | 0,462 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los pesos (494M parametros), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- En cuantizacion de 8 bits: en torno a 0,5 GB de pesos; en 4 bits: en torno a 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer sin problema, incluida una GTX 1650 de 4 GB o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria nativa), text-generation-inference (el modelo declara endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Accuracy en PubMedQA (test) |
|---|---|---|---|---|---|
| tp4genai (este modelo) | 494M | no disponible | Apache 2.0 | GRPO + LoRA sobre Qwen2.5-0.5B | 0,670 |
| Qwen2.5-0.5B-Instruct (base) | 494M | no disponible | Apache 2.0 | Instructivo generalista | 0,545 |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | Apache 2.0 | Instructivo generalista | no disponible |
| Modelos medicos especializados tipo BioMistral o Meditron | 7B-70B | variable | variable | Ajuste sobre corpus medico | no disponible |

La comparativa se limita al modelo base y a alternativas de mayor tamano; no hay datos publicados de otros modelos en la misma particion de test, por lo que la comparacion directa de rendimiento no es posible.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no es apto para uso clinico.
- Entrenado solo con 700 preguntas de PubMedQA; riesgo alto de sobreajuste al dominio y al formato de ese dataset.
- Solo responde en ingles; el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion en contextos fuera de la distribucion de PubMedQA: puede emitir si / no / quizas sin justificacion.
- Sesgos heredados del modelo base Qwen2.5-0.5B-Instruct y de la literatura biomedica de PubMedQA, que no es representativa de toda la practica clinica.
- No soporta tool calling ni agentes; no debe integrarse en flujos que requieran esas capacidades sin un wrapper externo.
- Licencia Apache 2.0 permite uso comercial, pero la advertencia del autor sobre uso clinico debe respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.
- El modelo se creo y actualizo en diciembre de 2026 segun los metadatos; verificar la vigencia de los enlaces antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohenedbrk/tp4genai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Codigo de la aplicacion web: https://github.com/MohanedGobbi/tpgenai4
- Libreria TRL (GRPO): https://github.com/huggingface/trl
