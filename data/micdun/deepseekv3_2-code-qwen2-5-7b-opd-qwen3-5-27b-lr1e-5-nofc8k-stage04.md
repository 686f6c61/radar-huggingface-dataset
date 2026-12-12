# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage04

## Resumen

El modelo `micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage04` es un checkpoint intermedio de un experimento de destilación on-policy entre tokenizadores distintos (cross-tokenizer on-policy distillation, OPD). Lo publica el usuario `micdun` en Hugging Face y no es un modelo final, sino el estado del alumno tras la cuarta etapa de diez de un proceso de entrenamiento iterativo. El alumno de partida es `micdun/deepseekv3_2-code-qwen2.5-7b`, un destilado de Qwen2.5-7B-Instruct, y el profesor es `Qwen/Qwen3.5-27B`, que permanece congelado y solo puntúa el texto generado por el alumno.

El interés técnico del checkpoint reside en su método: cada etapa el alumno genera una respuesta por prompt, el profesor entrega su distribución top-16 del siguiente token en cada posición, ambas tokenizaciones se alinean por bytes y el alumno se entrena para imitar al profesor mediante divergencia Jensen-Shannon generalizada. No hay recompensa de tarea ni verificador, y la actualización es de todos los parámetros. La propia model card advierte de un fallo conocido en esta ejecución: el token de cierre de razonamiento del profesor no tiene equivalente en el vocabulario del alumno, de modo que el modelo aprendió a no cerrar su razonamiento. Por ese motivo el autor califica el checkpoint como diagnóstico y no como un test limpio del método.

Se trata, por tanto, de un artefacto de investigación con relevancia para quienes estudian destilación entre tokenizadores distintos y el comportamiento de modelos con modo de razonamiento. No está pensado para uso en producción: no se han publicado métricas de precisión de tarea y su licencia y cobertura de idiomas no están declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tags `qwen2`/`qwen2.5`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el rollout de entrenamiento usa un tope de 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, guardado con transformers 5.5.3) |

## Arquitectura y entrenamiento

El alumno es un transformer decoder-only de 7.615.616.512 parámetros, derivado de Qwen2.5-7B-Instruct a través de un destilado previo del autor (`deepseekv3_2-code-qwen2.5-7b`). El entrenamiento de esta etapa es una destilación on-policy entre tokenizadores distintos: el alumno actual genera una respuesta por prompt (temperatura 0,3, top-p 0,95, penalización de repetición 1,15, penalización de presencia 1,0, semilla 0) con una única generación de hasta 8.192 tokens tras el cebado con etiquetas think; el profesor congelado Qwen3.5-27B puntúa ese texto con su distribución top-16 en cada posición; las dos tokenizaciones se alinean por bytes; y el alumno se actualiza a lo largo de una época para igualar al profesor. La pérdida es una divergencia Jensen-Shannon generalizada (beta 0,5) sobre la unión de los top-16 de profesor y alumno.

Los datos de entrenamiento son únicamente prompts: 4.000 filas (0-3999 del split `train`) de `nvidia/Nemotron-RL-coding-competitive_coding`, consumidas en orden de dataset a razón de 1.000 por etapa. No se usa recompensa de tarea ni verificador, y la actualización es de todos los parámetros. El optimizador es AdamW con lr 1e-05 constante, sin warmup; la actualización se calcula en fp32 y se escribe sobre los pesos bf16 con redondeo estocástico (`adamw_sr`); el batch efectivo es de 8 secuencias con recorte de gradiente 1,0 y una época por etapa, y el estado del optimizador se reinicializa al inicio de cada etapa. En esta etapa concreta se dieron 124 pasos de optimizador y se usaron 992 de las 1.000 muestras, con una pérdida media que pasó de 0,0300 (primer 10% de pasos) a 0,0278 (último 10%).

## Capacidades

- Generación de texto conversacional en formato chat, heredada del alumno Qwen2.5-7B-Instruct destilado.
- Razonamiento con modo explícito: el modelo espera que su razonamiento se abra con etiquetas think tras el prompt de generación de la plantilla de chat.
- Entrenamiento orientado a prompts de programación competitiva, por lo que el dominio de código es el foco declarado del experimento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el fallo conocido de cierre de razonamiento hace inviable un uso agéntico fiable.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre destilación entre tokenizadores distintos: el checkpoint sirve para estudiar cómo se alinea por bytes la distribución top-16 de un profesor de otro vocabulario con un alumno de 7B, y qué pérdida de señal se produce cuando un token especial del profesor no tiene contrapartida.
- Análisis de modos de razonamiento y tokens de cierre: el fallo documentado (31,5% de rollouts cerrados en la etapa 1 y prácticamente ninguno desde la etapa 2, con el 87-100% agotando el tope de 8.192 tokens) permite estudiar empíricamente el efecto de eliminar el cierre forzado del razonamiento.
- Reproducción de curvas de entrenamiento: los ficheros `opd/train_curve.jsonl`, `opd/train_summary.json` y `opd/run_config.json` permiten replicar el seguimiento de pérdida, norma de gradiente y diagnósticos de masa y solapamiento del profesor.
- Comparación de checkpoints intermedios: al ser la etapa 4 de 10, se puede contrastar con las etapas anteriores y posteriores del mismo run para medir la evolución de la imitación al profesor.
- Estudio de estabilidad numérica del entrenamiento: el uso de actualización en fp32 con redondeo estocástico sobre pesos bf16 y el reinicio del estado del optimizador por etapa son configurables que se pueden evaluar con este artefacto.
- Generación de borradores de código en entornos de investigación: con las debidas precauciones y sin garantías de cierre de razonamiento, puede usarse para generar soluciones preliminares sobre problemas de programación competitiva, siempre con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan números de precisión de tarea para estos checkpoints. Los únicos datos de entrenamiento disponibles son la pérdida media por etapa (0,0300 -> 0,0278) y los diagnósticos registrados en `opd/train_curve.jsonl`.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 7.615.616.512 parámetros ocupan aproximadamente 15,2 GB solo en pesos; con caché KV y overhead de runtime conviene prever 18-22 GB. En cuantización de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX A6000 para bf16 sin cuantizar. El repo ocupa 15,2 GB, lo que encaja en GPUs de 24 GB con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (probado con 5.5.3; el `config.json` incluye `rope_theta` anidado y en el nivel superior para compatibilidad con 4.x), text-generation-inference (tag `text-generation-inference`), y endpoints compatibles (tag `endpoints_compatible`). Para cuantización, llama.cpp/Ollama o vLLM requerirían conversión desde safetensors, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (stage04) | 7,62 B | no disponible (rollout a 8.192) | sin métricas de tarea; pérdida 0,0278 al final de la etapa | no disponible | Hugging Face, 0 descargas |
| micdun/deepseekv3_2-code-qwen2.5-7b (alumno de partida) | ~7,6 B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-27B (profesor) | ~27 B | no disponible | no disponible | no disponible | Hugging Face |

La comparación con alternativas consolidadas de la misma categoría (Qwen2.5-7B-Instruct, Llama 3.1 8B Instruct, Mistral 7B Instruct) no está disponible en la información proporcionada, y no se han divulgado métricas que permitan situar este checkpoint frente a ellas.

## Limitaciones y advertencias

- Fallo conocido de cierre de razonamiento: el token de cierre de razonamiento del profesor no tiene equivalente en el vocabulario del alumno, el mapa de vocabulario lo descartó y la probabilidad de cierre nunca llegó a los objetivos de entrenamiento. El resultado es que el alumno fue entrenado en contra del cierre: el 31,5% de los rollouts de la etapa 1 cerraban de forma natural y desde la etapa 2 prácticamente ninguno lo hace, con el 87-100% agotando el tope de 8.192 tokens. Los checkpoints desde la etapa 2 reflejan esta brecha.
- El propio autor califica el run como diagnóstico, no como un test limpio del entrenamiento sin cierre forzado.
- Ausencia total de métricas de precisión de tarea: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede evaluar su calidad real.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados: no hay garantía de cobertura multilingüe más allá de la del alumno de partida.
- Riesgo de alucinación y de divagación: al no cerrar el razonamiento, el modelo puede consumir el presupuesto de tokens sin llegar a una respuesta final, lo que degrada la utilidad en producción.
- Es un checkpoint intermedio (etapa 4 de 10) con estado del optimizador reiniciado en cada etapa; no debe tratarse como un modelo terminado.
- La información de la búsqueda web no aporta datos relevantes sobre el modelo (solo resultados de hora local en Kuala Lumpur), por lo que no se ha podido contrastar con fuentes externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage04
- Modelo base (alumno de partida): https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
