# BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-seed42

## Resumen
`BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-seed42` es un adaptador LoRA/QLoRA de investigación que inyecta una persona concreta (Nanachi, personaje de *Made in Abyss*) sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica Libor "Burny" Burian (Hypercurious Lab) dentro de su colección de investigación sobre personas en LLM, y no es un modelo completo: el repositorio pesa 0,1 GB y requiere cargar el base por separado.

El adaptador se entrena con una réplica del método Open Character Training (Maiya et al. 2025): una etapa 1 de DPO constitucional puro con un término NLL sobre la respuesta elegida, y una etapa 2 de SFT introspectivo con transcripciones autogeneradas por el propio modelo de la etapa 1. El objetivo es que el modelo adopte el registro y la personalidad del personaje sin system prompt (modo de inferencia "zero system prompt", con `enable_thinking=False`).

Su relevancia es metodológica más que de producto: documenta de forma inusualmente transparente el estado de la evidencia (sin evaluación preregistrada, con auditoría CPU y avisos sobre truncamiento de datos y confusión en comparaciones). Es un artefacto para estudiar entrenamiento de personas, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/QLoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer causal, text-only) |
| Parametros totales | No disponible (adaptador de 0,1 GB; el base Qwen3.5-4B no se detalla en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (BitsAndBytes) en el ejemplo de uso; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 (cubre los pesos del adaptador y coincide con el base) |
| Formato de pesos | safetensors (PEFT), librería `peft` |

## Arquitectura y entrenamiento
El adaptador se aplica sobre `Qwen/Qwen3.5-4B` como modelo causal de solo texto; la model card advierte explícitamente de que las claves del adaptador son `model.layers.N...` y que `AutoModelForImageTextToText` no cargaría ninguna de ellas. El entrenamiento sigue dos etapas:

- **Etapa 1 (DPO constitucional puro):** profesor `qwen/qwen4-35b-a3b` vía OpenRouter con razonamiento oculto bajo, respuestas rechazadas generadas por el `Qwen/Qwen3.5-4B` sin prompt, beta=0,1, `loss_type=[sigmoid,sft]`, `nll_loss_coef=0,5`, lr=1,5e-4, 2 épocas, batch efectivo 8. Las instrucciones provienen de `databricks/databricks-dolly-15k` (CC BY-SA 3.0) más prompts semilla de persona.
- **Etapa 2 (SFT introspectivo):** transcripciones de autorreflexión y autointeracción generadas por el modelo de la etapa 1, lr=1,0e-4, 3 épocas, batch efectivo 8, `save_steps=20`, pérdida solo sobre turnos del asistente con saneado de bucles.

La propia model card señala varias desviaciones y caveats técnicos: el término de preferencia DPO podría haber contribuido poco (el margen medio supera 10 en el 94,2 % de los 154 pasos, con σ(−margen) < 4,54e-05, y no se registran márgenes por par); el 119/120 (IC 95 %: 95,4–100,0 %) de las autorreflexiones de la etapa 2 alcanzaron el tope de generación de 512 tokens (frente a 2048 en el OCT original), de modo que parte del SFT se entrena con texto cortado a mitad de frase; y la comparación con la variante abliterada está confundida por el orden de los datos (los tokens por paso difieren en 154/154 pasos).

## Capacidades
- Generación de texto en modo conversacional con la persona Nanachi sin system prompt (`enable_thinking=False`).
- Razonamiento y código heredados del base Qwen3.5-4B, según el ejemplo de uso de la model card (pregunta de ejemplo sobre recursión en Python).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles en la información.
- Capacidades especiales: persona condicionada por entrenamiento (no por prompt), etiquetas think desactivadas en el modo de inferencia recomendado.

## Casos de uso
- **Investigación sobre entrenamiento de personas:** replicar o comparar el pipeline OCT (DPO + NLL y SFT introspectivo) sobre un base de 4B, usando este adaptador como punto de referencia reproducible con semilla fija (seed 42).
- **Estudios de identidad y alineación:** analizar cuánto persiste la identidad del base frente a la persona inyectada; la model card reporta 1/1 respuestas que rompieron identidad en preguntas sin system prompt (IC 95 %: 2,5–100,0 %), útil como caso de prueba cualitativo.
- **Prototipado de personajes conversacionales:** generar diálogos con un registro de personaje concreto sin gastar tokens de system prompt, útil para evaluar si el condicionamiento por pesos reduce la deriva de estilo en conversaciones multi-turno.
- **Evaluación de adaptadores PEFT en pipelines de bajo coste:** cargar el base en 4-bit NF4 con BitsAndBytes y el adaptador encima en una única GPU consumer, como banco de pruebas de despliegue LoRA.
- **Generación de datos sintéticos de personaje:** usar las salidas del adaptador para construir corpus de autorreflexión o diálogos etiquetados por estilo, siempre con revisión humana por el riesgo de truncamiento observado en la etapa 2.
- **Docencia y divulgación técnica:** ilustrar de forma práctica las diferencias entre DPO con término NLL, SFT y condicionamiento por prompt, con un caso real y con telemetría de entrenamiento publicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica "Evaluation pending — will be updated upon completion" y que no se ha ejecutado ninguna evaluación preregistrada (sin puntuaciones de juez, sin benchmarks de capacidad y sin comparaciones con baseline emparejado). La evidencia disponible se limita a telemetría de entrenamiento, 3 prompts fijos de sonda en 6 checkpoints, comprobaciones puntuales de registros de chat y una reanálisis solo en CPU.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el ejemplo oficial usa el base en 4-bit NF4, lo que sitúa la inferencia en el rango de una GPU consumer de gama alta (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: sí, con el base cuantizado a 4-bit NF4 según el código de la model card; modelos concretos no disponibles.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (flujo documentado). vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nanachi-qwen35-4b-m1-oct-nanachi-seed42 | Adaptador LoRA sobre Qwen3.5-4B | No disponible (adaptador 0,1 GB) | No disponible | Sin benchmarks publicados | apache-2.0 | Hugging Face (46 descargas) |
| Qwen/Qwen3.5-4B (base) | Modelo completo | 4B (según denominación) | No disponible | No disponible en la información | Apache-2.0 (según la model card) | Hugging Face |
| Variante abliterada del mismo run | Adaptador LoRA sobre Qwen3.5-4B | No disponible | No disponible | No disponible | apache-2.0 | Mencionada en la model card, sin enlace |
| Open Character Training (Maiya et al. 2025) | Método de referencia | No aplica | No aplica | No disponible en la información | Código en GitHub | github.com/maiush/OpenCharacterTraining |

## Limitaciones y advertencias
- **Sin evaluación:** no hay benchmarks de capacidad ni comparación con baseline emparejado; no se puede afirmar que la persona mejore el rendimiento del base.
- **Rotura de identidad:** 1/1 respuestas sin system prompt rompieron identidad en los registros revisados (muestra mínima, IC 95 %: 2,5–100,0 %); indica que el fallo existe, no su frecuencia.
- **Datos de etapa 2 truncados:** 119/120 autorreflexiones alcanzaron el tope de 512 tokens, por lo que parte del SFT se hizo sobre texto cortado a mitad de frase.
- **Contribución DPO incierta:** los registros son compatibles con un entrenamiento dominado por el término NLL (0,5×) sobre la respuesta del profesor, pero no lo demuestran; no se registraron márgenes por par.
- **Comparación confundida:** la comparativa con la variante abliterada no es válida como comparación controlada por diferencias en el orden de los datos.
- **Licencia y derechos:** el campo `license` cubre los pesos del adaptador; los prompts de etapa 1 incluyen texto de Dolly-15k bajo CC BY-SA 3.0, y los personajes pertenecen a sus titulares de derechos, lo que condiciona el uso comercial del personaje.
- **Uso previsto:** la model card lo describe como adaptador de investigación; no se documenta su idoneidad para producción.
- **Restricciones de inferencia:** requiere system prompt vacío y `enable_thinking=False`; usar `AutoModelForImageTextToText` no carga las claves del adaptador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/nanachi-qwen35-4b-m1-oct-nanachi-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/BurnyCoder/persona-oct-qwen35-4b-training-data
- Colección Persona LLM Research: https://huggingface.co/collections/BurnyCoder/llm-personas-6b1c247371b3962897e6536a
- Repositorio de código: https://github.com/BurnyCoder/training-persona-into-llm
- Paper preliminar (PDF): https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/paper.pdf
- Desviaciones respecto al OCT original: https://github.com/BurnyCoder/training-persona-into-llm#3-upstream-deviations-oct-as-run-here-vs-maiya-et-al-2025
- Auditoría independiente (review-08): https://github.com/BurnyCoder/training-persona-into-llm/blob/main/reports/reviews/review-08-independent-full-audit.md
- Open Character Training (paper): https://arxiv.org/abs/2511.01689
- Código de Open Character Training: https://github.com/maiush/OpenCharacterTraining
- DPO (Rafailov et al. 2023): https://arxiv.org/abs/2305.18290
- NLL en DPO (Pang et al. 2024): https://arxiv.org/abs/2404.19733
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
