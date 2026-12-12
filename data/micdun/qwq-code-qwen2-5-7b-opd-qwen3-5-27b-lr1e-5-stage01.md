# micdun/qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage01

## Resumen

`micdun/qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage01` es un checkpoint intermedio de un experimento de destilación on-policy (OPD) entre tokenizadores distintos. El modelo estudiante parte de `micdun/qwq-code-qwen2.5-7b`, un ajuste fino de Qwen2.5-7B-Instruct orientado a código y razonamiento, y se entrena para imitar la distribución de siguiente token de un profesor congelado, Qwen3.5-27B, sobre texto generado por el propio estudiante. Lo publica el usuario micdun en Hugging Face.

Este checkpoint corresponde únicamente a la etapa 1 de 10 del proceso. Se han visto 1.000 prompts del split de entrenamiento de `nvidia/Nemotron-RL-coding-competitive_coding`, usados solo como fuente de enunciados. No hay recompensa de tarea ni verificador: el único objetivo es reducir la divergencia Jensen-Shannon generalizada entre las distribuciones del profesor y del estudiante sobre la unión de sus respectivos top-16.

Es relevante como pieza de investigación sobre destilación cross-tokenizer y on-policy en modelos de 7B, no como modelo de producción: es un artefacto intermedio, sin métricas de precisión de tarea publicadas y con cero descargas en el momento de redactar esta ficha. La arquitectura subyacente es la de Qwen2.5-7B (transformer decoder-only denso), con 7.615.616.512 parámetros en pesos bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2, base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B; el entrenamiento usa rollouts de hasta 4.096 tokens de razonamiento + 2.048 de respuesta) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), cargable con transformers |

## Arquitectura y entrenamiento

El estudiante es un transformer decoder-only denso de la familia Qwen2, inicializado desde `micdun/qwq-code-qwen2.5-7b`, a su vez un distill de Qwen2.5-7B-Instruct. El profesor es Qwen3.5-27B congelado, que solo puntúa el texto producido por el estudiante. La innovación central es la destilación on-policy entre tokenizadores distintos: en cada etapa el estudiante genera una respuesta por prompt, el profesor devuelve su distribución top-16 de siguiente token en cada posición, ambas tokenizaciones se alinean por bytes y el estudiante se entrena durante una época para igualar al profesor con actualización de todos los parámetros.

La pérdida es una divergencia Jensen-Shannon generalizada (beta 0,5) sobre la unión de los top-16 del profesor y del estudiante. El optimizador es AdamW con lr 1e-5 constante y sin warmup; la actualización se calcula en fp32 y se escribe en los pesos bf16 con redondeo estocástico (`adamw_sr`). El batch efectivo es de 8 secuencias, con recorte de gradiente 1,0 y una época por etapa; el estado del optimizador se reinicializa al inicio de cada etapa. El muestreo de rollouts usa temperatura 0,3, top-p 0,95, penalización de repetición 1,15, penalización de presencia 1,0 y semilla 0. La decodificación es en dos pasos: razonamiento hasta 4.096 tokens, cortado en la etiqueta think (si se alcanza el tope se inserta el cierre), y después respuesta hasta 2.048 tokens; los 8 tokens alrededor del primer cierre de la etiqueta think se excluyen de la pérdida. En esta etapa: 125 pasos de optimizador, 1.000 de 1.000 muestras usadas y pérdida media que baja de 0,0601 (primer 10 % de pasos) a 0,0403 (último 10 %).

## Capacidades

- Generación de texto conversacional en el formato de chat de Qwen2.5, con modo de razonamiento explícito delimitado por la etiqueta think.
- Razonamiento y código: el estudiante parte de un distill orientado a código y se entrena sobre enunciados de programación competitiva, por lo que el sesgo del ajuste es hacia problemas algorítmicos.
- Razonamiento multi-paso dentro del bloque de razonamiento, limitado a 4.096 tokens en el protocolo de entrenamiento.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües verificadas; al heredar de Qwen2.5-Instruct es plausible cierto soporte multilingüe, pero no está documentado para este checkpoint.
- No se reportan capacidades especiales adicionales más allá del modo de razonamiento con etiquetas think.

## Casos de uso

- Investigación en destilación cross-tokenizer: usar este checkpoint como referencia de la etapa 1 para estudiar la curva de pérdida y los diagnósticos de masa y solapamiento del profesor frente a etapas posteriores.
- Reproducción de experimentos de OPD: cargarlo con transformers y comparar la alineación por bytes y la divergencia JS generalizada con implementaciones propias.
- Estudio de dinámica de entrenamiento on-policy: analizar `opd/train_curve.jsonl` para medir cómo evoluciona la norma del gradiente y la cobertura del top-16 del profesor paso a paso.
- Generación de soluciones a problemas de programación competitiva en entornos de evaluación controlados, dado que los prompts de entrenamiento provienen de ese dominio.
- Base para etapas posteriores: servir como punto de partida del estudiante en las etapas 2 a 10 del mismo pipeline, no como modelo final.
- Análisis de razonamiento estructurado: examinar la calidad y longitud de los bloques de razonamiento delimitados por la etiqueta think en comparación con el modelo base.
- Pruebas de robustez de decodificación en dos pasos: evaluar el efecto del corte a 4.096 tokens de razonamiento y de la inserción forzada del cierre de la etiqueta think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan números de precisión de tarea para estos checkpoints. El único dato cuantitativo es la pérdida de destilación: 0,0601 en el primer 10 % de pasos y 0,0403 en el último 10 %, sobre 125 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos (7,615 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 17 y 20 GB según longitud de contexto.
- Cuantización a 8 bits: alrededor de 8 GB de pesos; a 4 bits, alrededor de 4 GB, aunque no se publican variantes GGUF ni cuantizadas en el repo.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para bf16 sin compromisos; una RTX 4090 de 24 GB puede alojar el modelo en bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 (24 GB) en bf16; en tarjetas de 16 GB requeriría cuantización, no publicada.
- Despliegue: transformers (versión 5.5.3 usada para guardar; compatible con 4.x gracias a `rope_theta` duplicado en `config.json`), text-generation-inference y endpoints compatibles según los tags; vLLM, llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Este checkpoint (stage01) | 7,62 B | no disponible | no disponible | Checkpoint intermedio de investigación, 0 descargas |
| `micdun/qwq-code-qwen2.5-7b` (base) | ~7,6 B | no disponible | no disponible | Modelo de partida del estudiante, ajuste orientado a código |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 tokens (dato de la familia Qwen2.5, no confirmado en esta ficha) | Apache 2.0 en el modelo original | Modelo de referencia ampliamente desplegado |
| Qwen3.5-27B (profesor) | ~27 B | no disponible | no disponible | Profesor congelado, no distribuido como parte de este experimento |

La comparación de rendimiento con alternativas no está disponible: no hay benchmarks publicados para este checkpoint ni métricas de precisión de tarea que permitan situarlo frente a Qwen2.5-7B-Instruct u otros modelos de 7B.

## Limitaciones y advertencias

- Es un checkpoint de la etapa 1 de 10: no representa el resultado final del pipeline de destilación y no debería evaluarse como modelo terminado.
- No hay métricas de precisión de tarea; el descenso de pérdida de destilación no garantiza mejoras en código, matemáticas o razonamiento.
- El entrenamiento se limita a 1.000 prompts de programación competitiva, lo que puede sesgar el estilo y el dominio de las respuestas hacia problemas algorítmicos.
- El protocolo de decodificación impone un tope de 4.096 tokens de razonamiento y 2.048 de respuesta; respuestas más largas quedan truncadas o forzadas al cierre.
- Licencia no disponible: no se puede asumir uso comercial sin verificar los términos del modelo base y del profesor.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado para este checkpoint.
- Riesgo de alucinación inherente a los modelos de 7B destilados, agravado por la ausencia de verificación o recompensa de tarea durante el entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; heredables del corpus de Qwen2.5 y del dataset de programación competitiva.
- El modelo espera que el razonamiento se abra con la etiqueta think seguida de salto de línea tras el prompt de generación del chat template; usarlo con otro formato puede degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/qwq-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage01
- Modelo base (estudiante): https://huggingface.co/micdun/qwq-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Artefactos de entrenamiento citados en la model card: `opd/train_curve.jsonl`, `opd/train_summary.json`, `opd/run_config.json` (dentro del repositorio del modelo)
