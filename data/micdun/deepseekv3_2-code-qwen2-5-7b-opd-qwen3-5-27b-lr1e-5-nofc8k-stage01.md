# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage01

## Resumen

Este checkpoint es el resultado de la primera etapa (de diez) de un proceso de destilación on-policy entre tokenizadores distintos (cross-tokenizer on-policy distillation, OPD) aplicado sobre un modelo Qwen2.5-7B-Instruct ya destilado previamente a partir de DeepSeek-V3.2 en el ámbito de código. El autor, micdun, parte de su propio modelo base `micdun/deepseekv3_2-code-qwen2.5-7b` como estudiante y utiliza Qwen3.5-27B congelado como profesor. El objetivo es transferir el comportamiento de razonamiento y generación de código del profesor de 27B a un estudiante de 7,6B parámetros, sin emplear recompensas de tarea ni verificadores.

El modelo es relevante como caso de estudio técnico de destilación entre tokenizadores distintos: el profesor y el estudiante no comparten vocabulario, por lo que las distribuciones de probabilidad se alinean a nivel de bytes. La model card documenta un fallo conocido en esta ejecución concreta (la etiqueta think de cierre del profesor no tiene correspondencia en el vocabulario del estudiante), lo que convierte este checkpoint en un diagnóstico más que en un modelo listo para producción.

Arquitectura transformer decoder-only de la familia Qwen2, con 7.615.616.512 parámetros totales y pesos en bf16 (repo de 15,2 GB). No se declaran idiomas soportados ni licencia. Solo se han procesado 1.000 prompts de un dataset de código competitivo, con 125 pasos de optimizador en esta etapa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (los rollouts se truncan a 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, transformers 5.5.3; compatible con transformers 4.x) |

## Arquitectura y entrenamiento

El estudiante es un transformer denso de 7,6B parámetros derivado de Qwen2.5-7B-Instruct y previamente destilado desde DeepSeek-V3.2 para tareas de código. El profesor es Qwen3.5-27B, congelado, que únicamente puntúa el texto generado por el estudiante. En cada etapa, el estudiante genera una respuesta por prompt, el profesor emite su distribución top-16 de siguiente token en cada posición, ambas tokenizaciones se alinean por bytes y el estudiante se entrena durante una época para imitar al profesor con actualización de todos los parámetros.

La función de pérdida es una divergencia Jensen-Shannon generalizada (beta 0,5) sobre la unión de los top-16 del profesor y del estudiante. El optimizador es AdamW con learning rate constante de 1e-5 sin warmup, actualización calculada en fp32 y escrita en los pesos bf16 con redondeo estocástico (`adamw_sr`). El batch efectivo es de 8 secuencias con recorte de gradiente 1,0, y el estado del optimizador se reinicializa al inicio de cada etapa. El muestreo de rollouts usa temperatura 0,3, top-p 0,95, penalización de repetición 1,15, penalización de presencia 1,0 y semilla 0, con decodificación de hasta 8.192 tokens tras el cebado de la etiqueta think de apertura, sin parada en la etiqueta de cierre y truncado simple al alcanzar el límite.

En esta primera etapa se realizaron 125 pasos de optimizador sobre 1.000 prompts del split `train` de `nvidia/Nemotron-RL-coding-competitive_coding`. La pérdida media pasó de 0,0673 (primer 10% de pasos) a 0,0514 (último 10%). No se reportan métricas de precisión de tarea.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del estudiante Qwen2.5-7B-Instruct.
- Generación de código, dado el origen del modelo base (destilado de DeepSeek-V3.2 para código) y el dataset de prompts de programación competitiva.
- Razonamiento con etiquetas think: el estudiante espera que su razonamiento se abra con `<think>\n` tras el prompt de generación de la plantilla de chat.
- Destilación on-policy: el modelo incorpora, en esta etapa, la distribución del profesor Qwen3.5-27B sobre su propio texto generado.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas en la información disponible.

## Casos de uso

- Investigación en destilación cross-tokenizer: sirve como referencia reproducible de un pipeline OPD con alineamiento por bytes entre vocabularios distintos, útil para estudiar cómo se transfieren distribuciones entre modelos con tokenizadores incompatibles.
- Diagnóstico de fallos de alineamiento de vocabulario: el checkpoint documenta explícitamente el problema de la etiqueta think de cierre ausente, por lo que es útil para analizar cómo un token especial sin correspondencia degrada el comportamiento de razonamiento del estudiante.
- Generación de código asistida en entornos de experimentación: puede emplearse para completar funciones y resolver problemas de programación competitiva en pruebas internas, siempre con validación humana y sin asumir calidad de producción.
- Estudio de curvas de entrenamiento: los ficheros `opd/train_curve.jsonl`, `opd/train_summary.json` y `opd/run_config.json` permiten analizar pérdida, norma de gradiente y diagnósticos de masa y solapamiento del profesor paso a paso.
- Base para etapas posteriores de destilación: al ser la etapa 1 de 10, puede servir como punto de partida para continuar el entrenamiento con correcciones en el mapeo de vocabulario.
- Comparación de estrategias de destilación: útil para contrastar OPD con destilación supervisada clásica o con RLHF/DPO en términos de coste computacional y estabilidad.
- Evaluación de robustez de razonamiento: permite medir empíricamente qué ocurre cuando el estudiante no aprende a cerrar su cadena de razonamiento (87-100% de rollouts alcanzan el tope de 8.192 tokens desde la etapa 2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan números de precisión de tarea para estos checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 16-18 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4-5 GB, aunque no se publican pesos cuantizados en el repo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 16 GB si se cuantiza a 8 bits.
- Opciones de despliegue: transformers (versión documentada 5.5.3, compatible con 4.x), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se proporcionan GGUF en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (OPD etapa 1) | 7,6B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint de diagnóstico, sin benchmarks |
| Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (dato de conocimiento general, no verificado en la fuente) | Apache 2.0 (dato de conocimiento general) | Ampliamente disponible | Modelo base del estudiante |
| Qwen3.5-27B (profesor) | 27B | no disponible | no disponible | Hugging Face | Profesor congelado del proceso |
| DeepSeek-V3.2 (origen del estudiante) | no disponible | no disponible | no disponible | no disponible | Fuente de la destilación previa del modelo base |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Fallo conocido de razonamiento: la etiqueta think de cierre del profesor es un token especial sin correspondencia en el vocabulario del estudiante, por lo que la probabilidad de cierre nunca llegó a los objetivos de entrenamiento. El 31,5% de los rollouts de la etapa 1 cerraron su razonamiento de forma natural; desde la etapa 2, prácticamente ninguno lo hizo (87-100% alcanzaron el tope de 8.192 tokens). El autor recomienda tratar esta ejecución como diagnóstico, no como prueba limpia.
- Sin métricas de calidad: no se reportan números de precisión de tarea, por lo que no hay evidencia publicada de su rendimiento real en código o razonamiento.
- Entrenamiento muy limitado: solo 1.000 prompts y 125 pasos de optimizador en esta etapa, sobre un único dataset de código competitivo; el riesgo de sobreajuste a ese dominio es alto.
- Licencia no disponible: no se declara licencia, lo que impide asumir permisos de uso comercial.
- Idiomas no declarados: no hay información sobre cobertura multilingüe; el comportamiento fuera del inglés y del código es incierto.
- Riesgo de alucinación: inherente a los modelos generativos de 7B sin verificación; agravado por la falta de benchmarks y por el fallo de cierre de razonamiento.
- Contexto: no se documenta la longitud de contexto soportada; los rollouts se truncan a 8.192 tokens, lo que sugiere que contextos mayores no están validados en este checkpoint.
- Uso en producción: no recomendado sin evaluación propia, dado el estado de diagnóstico y la ausencia de licencia y benchmarks.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-nofc8k-stage01
- Modelo base (estudiante): https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Resultado de búsqueda web no relacionado con el modelo (localizador de concesionarios BMW): https://www.bmw.co.uk/en/footer/contact/find-a-bmw-centre.htmlntre.html
