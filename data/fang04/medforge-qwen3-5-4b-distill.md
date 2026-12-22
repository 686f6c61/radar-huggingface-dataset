# fang04/medforge-qwen3.5-4b-distill

## Resumen

MedForge Qwen3.5-4B-Distill es un modelo de lenguaje de 4.539 millones de parámetros derivado de Qwen/Qwen3.5-4B mediante SFT con LoRA sobre datos de destilación de razonamiento médico. Lo desarrolla el usuario fang04 dentro del proyecto MedForge, y su objetivo es mejorar el razonamiento clínico en exámenes médicos en chino (CMExam) y su transferencia a conjuntos como CMB-val y MedXpertQA. La versión 2.0 corrige los fallos de la primera iteración (profesor no validado en el examen, contaminación del conjunto de entrenamiento, prompts de entrenamiento distintos a los de evaluación y truncamiento de datos) y reporta una mejora de +6,5 puntos porcentuales en CMExam estricto (80,4% frente a 74,0% del modelo base).

El modelo emplea la arquitectura Qwen3.5 con modo de razonamiento (etiquetas think), una ventana de contexto de 32.768 tokens en evaluación y 36.864 tokens en el despliegue recomendado con vLLM. Se entrenó con 3.817 muestras médicas más 673 de replay general, en una sola RTX 5090 durante 1 hora y 18 minutos, usando el framework ms-swift 4.5.2. Su relevancia actual radica en que demuestra que una destilación bien diseñada sobre un modelo de 4B puede superar al base en tareas médicas de razonamiento sin aumentar el tamaño del modelo, y que el modo de razonamiento reduce el consumo de tokens por respuesta (de 5,2k a 1,8k en CMExam).

La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable con transformers y vLLM. No obstante, el propio autor advierte que es un producto de investigación y no constituye consejo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con modo de razonamiento (etiquetas think) |
| Parámetros totales | 4.539.265.536 (4,54B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en evaluación; 36.864 tokens con `--max-model-len` en vLLM |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el repo ocupa 9,1 GB) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | text-generation (tags incluyen image-text-to-text) |
| Descargas / likes | 6 descargas, 0 likes |
| Fecha de creación | 2026-09-04 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4,54B parámetros con modo de razonamiento explícito mediante etiquetas think. El ajuste se realizó con LoRA en todas las capas (r=64, α=128, dropout 0,05), tasa de aprendizaje 5e-5 con decaimiento coseno, 2 épocas, batch efectivo de 16 y `max_length` de 8192 con `truncation_strategy delete`. Se usó el kernel liger y se seleccionó el mejor checkpoint por pérdida de validación (eval_loss de 1,019 a 0,963, siendo el mejor el último paso). El entrenamiento se ejecutó con ms-swift 4.5.2 en una única RTX 5090.

Los datos de entrenamiento son un conjunto de destilación de 3.817 muestras médicas (que cubren 2.123 preguntas) más 673 muestras de replay general. Las respuestas del profesor (DeepSeek V4-flash, con 93,2% en CMExam en el protocolo estricto del proyecto) se generaron sobre el conjunto de entrenamiento oficial de CMExam tras eliminar 53 preguntas por contaminación en tres vías. Las muestras pasaron por cinco filtros: cierre de la respuesta, corrección por capa de reglas, consistencia por mayoría, longitud y formato. El segmento de razonamiento contiene etiquetas think completas y la última línea del asistente sigue el formato «答案:X», idéntico al usado en la evaluación. La licencia de DeepSeek permite entrenar otros modelos con sus salidas según la cláusula 4.2 de sus términos de servicio.

## Capacidades

- Generación de texto y razonamiento médico en chino e inglés, con modo de razonamiento explícito (etiquetas think) y respuesta final en formato «答案:X» extraíble por regex.
- Resolución de preguntas de examen médico de opción múltiple (CMExam, CMB-val) y de razonamiento clínico en inglés (MedXpertQA).
- Razonamiento multi-paso dentro de la ventana de contexto de 32.768 tokens.
- Capacidad de respuesta en modo de razonamiento sin repetición incluso con decodificación greedy (tasas de repetición de 78,7 / 69,3 / 23,8 en los tres conjuntos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de visión: el tag image-text-to-text aparece en los metadatos del Hub, pero la model card no describe capacidades multimodales; no disponible como capacidad confirmada.
- Capacidad de abstención («no sé»): limitada; en 2.000 preguntas solo se abstuvo en 5.

## Casos de uso

- Evaluación de razonamiento clínico en exámenes médicos: el modelo puede resolver preguntas de opción múltiple de CMExam y CMB-val con una tasa de acierto del 80,4% y 65,7% respectivamente, gracias a su entrenamiento específico con datos de destilación filtrados y a la ventana de 32.768 tokens que permite razonamientos largos.
- Investigación sobre destilación de razonamiento: sirve como caso de estudio reproducible (código, configuraciones y reportes públicos en GitHub) para estudiar cómo el filtrado de datos y la coincidencia de prompts entre entrenamiento y evaluación afectan al rendimiento de un modelo de 4B.
- Generación de explicaciones médicas en chino: el modelo produce cadenas de razonamiento completas antes de la respuesta final, lo que permite extraer justificaciones clínicas paso a paso para revisión humana.
- Prototipado de asistentes de estudio médico: con 4,54B parámetros y licencia Apache 2.0, puede desplegarse en una sola GPU consumer (RTX 5090) para entornos de formación y práctica de preguntas tipo test.
- Benchmarking de modelos pequeños en dominio médico: su protocolo de evaluación v3 (parámetros de muestreo oficiales, presupuesto de 32.768 tokens, guarda de truncamiento, criterio estricto) sirve como referencia metodológica para comparar otros modelos de 4B en tareas médicas.
- Despliegue en producción con vLLM: el comando `vllm serve fang04/medforge-qwen3.5-4b-distill --max-model-len 36864` permite servir el modelo con parámetros de muestreo recomendados (temperature 1.0, top_p 0.95, presence_penalty 1.5, top_k 20) y extraer la respuesta final mediante regex sobre la última línea.

## Benchmarks y rendimiento

Protocolo v3: parámetros de muestreo oficiales, presupuesto de 32.768 tokens, guarda de truncamiento y criterio estricto (respuesta completa, con conclusión y correcta). Comparación por pares sobre las mismas preguntas.

| Modelo | CMExam n=2000 (dominio) | CMB-val n=280 (transferencia) | MedXpertQA n=1000 (transferencia, inglés) | Tokens medios por pregunta |
|---|---|---|---|---|
| Qwen3.5-4B base | 74,0% | 60,0% | 25,1% | 5,2k / 5,7k / 8,4k |
| + DPO (autogenerado, 1.ª generación) | 74,7% | 58,9% | 26,1% | ≈ base |
| + Destilación 2.0 (este modelo) | 80,4% (+6,5 [+4,7, +8,2], p<10⁻⁴, Holm/BH ✓) | 65,7% (+5,7 [+0,6, +10,8], p=0,04) | 26,4% (+1,3, sin cambio significativo) | 1,8k / 2,3k / 4,7k |
| DeepSeek V4-flash (profesor, referencia) | 93,2% | 84,3% | 47,0% | 0,6k / 1,3k / 5,4k |

Tasa de cierre de respuesta del 100% en los tres conjuntos (el base, bajo el protocolo greedy antiguo, solo cerraba entre el 26% y el 65%). Bajo decodificación greedy tampoco repite (78,7 / 69,3 / 23,8). El autor señala que CMExam es «dominio» porque las preguntas provienen del conjunto de entrenamiento oficial, y que la evidencia de generalización es CMB-val (misma dirección pero con solo 280 preguntas, potencia insuficiente). En MedXpertQA el profesor solo obtiene 47% y el 64% de los errores del base también los comete el profesor, por lo que el margen de mejora es pequeño.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,1 GB en safetensors, lo que sugiere que la inferencia en precisión completa requiere al menos ~10 GB de VRAM, y menos con cuantización (no se publican cuantizaciones GGUF ni AWQ).
- GPU recomendadas: el entrenamiento se realizó en una RTX 5090; para inferencia con vLLM y `--max-model-len 36864` se recomienda una GPU con al menos 24 GB de VRAM (RTX 4090/5090) o superior (A100, H100) si se quiere mayor throughput.
- Cabe en GPU consumer: sí, en RTX 4090 o RTX 5090 con cuantización o en precisión completa si la VRAM lo permite; no hay datos confirmados de cuantizaciones publicadas.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--max-model-len 36864`), transformers (librería declarada en el Hub). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El coste medio por pregunta medido es de 1,8k tokens en CMExam, 2,3k en CMB-val y 4,7k en MedXpertQA, lo que reduce el coste de inferencia frente al base (5,2k / 5,7k / 8,4k).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CMExam (estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedForge Qwen3.5-4B-Distill | 4,54B | 32.768 (eval) / 36.864 (vLLM) | 80,4% | Apache 2.0 | Hugging Face, 6 descargas |
| Qwen/Qwen3.5-4B (base) | 4,54B | no disponible | 74,0% | Apache 2.0 (según base) | Hugging Face |
| + DPO (1.ª generación MedForge) | 4,54B | no disponible | 74,7% | Apache 2.0 | no disponible como repo separado |
| DeepSeek V4-flash (profesor) | no disponible | no disponible | 93,2% | términos de servicio DeepSeek | API de DeepSeek |

La comparativa relevante es frente al base y a la primera generación del propio proyecto, ya que el autor no incluye otros modelos de 4B en la tabla de benchmarks. El profesor DeepSeek V4-flash se incluye como referencia de techo, no como alternativa desplegable local.

## Limitaciones y advertencias

- Semilla aleatoria única y un solo entrenamiento; los resultados pueden variar con otras semillas.
- CMB-val tiene solo 280 preguntas, con una diferencia mínima detectable de aproximadamente 7 puntos porcentuales, por lo que la evidencia de generalización es débil.
- No hay ganancia significativa en MedXpertQA (26,4% frente a 25,1% del base), y el profesor solo alcanza el 47% en ese conjunto.
- No se realizó revisión humana de muestras con respuesta correcta pero razonamiento inválido; el profesor tenía una tasa de acierto del 94% y la capa de reglas solo verificaba la letra de la respuesta.
- El profesor y el modelo de respaldo del juicio son de la misma empresa (DeepSeek); el criterio estricto lo determina la capa de reglas (tasa de declaración ≥99%), con menos del 1% de respaldo.
- El modelo no sabe decir «no sé»: en 2.000 preguntas solo se abstuvo 5 veces; el entrenamiento de abstención queda como trabajo futuro.
- El objetivo principal son preguntas de examen en chino; el rendimiento en inglés es limitado (26,4% en MedXpertQA).
- No constituye consejo médico; según la normativa china, la IA no puede usarse para diagnóstico y prescripción automáticos.
- La licencia Apache 2.0 permite uso comercial, pero el autor lo describe como producto de investigación y práctica de ingeniería.
- El tag image-text-to-text en los metadatos del Hub no está respaldado por la model card; no debe asumirse capacidad de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fang04/medforge-qwen3.5-4b-distill
- Repositorio del proyecto: https://github.com/yiongq/medforge
- Informe completo de destilación 2.0: https://github.com/yiongq/medforge/blob/main/reports/distill-2.0.md
- Informe de usabilidad v3: https://github.com/yiongq/medforge/blob/main/reports/usability-v3-train.md
- Informe de decodificación p2: https://github.com/yiongq/medforge/blob/main/reports/p2-decoding-arms.md
- Informe del conjunto de destilación: https://github.com/yiongq/medforge/blob/main/reports/distill-dataset.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
