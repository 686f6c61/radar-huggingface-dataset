# KawiLM/kawi-tiny

## Resumen

Kawi-tiny es un checkpoint de validación de 2,15 millones de parámetros publicado por KawiLM, el primer artefacto público del proyecto Kawi, un LLM bilingüe (inglés/indonesio) entrenado desde cero con presupuesto cero. No se trata de un modelo de lenguaje utilizable: su función es demostrar que la cadena completa de entrenamiento funciona de principio a fin, desde la construcción del corpus y el tokenizador hasta el entrenamiento distribuido en GPUs gratuitas de Kaggle, la evaluación y la exportación.

El modelo emplea una arquitectura transformer convencional de tamaño mínimo: dimensión de 64, 2 capas y una longitud máxima de secuencia de 128 tokens. Se entrenó durante 60 pasos en 2 GPUs Tesla T4 con paralelismo de datos distribuido (DDP), consumiendo aproximadamente 720.000 tokens de un corpus de 11,7 mil millones de tokens, lo que supone un 0,006 % del total disponible.

Su relevancia es metodológica más que funcional: documenta con métricas reales (bits por byte por fuente, pérdida de validación) cómo montar un pipeline de preentrenamiento reproducible sin presupuesto, y sirve como plantilla para las configuraciones mayores del proyecto (kawi-20m y superiores). Cualquier uso práctico de generación de texto, código o razonamiento está fuera de su alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (from scratch) |
| Parametros totales | 2.146.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_len) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés e indonesio (según composición del corpus; no se declaran idiomas en la model card) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`best.pt`, `ckpt.pt`) |

## Arquitectura y entrenamiento

Transformer decoder-only de 2 capas con dimensión de modelo 64, entrenado desde cero sin inicialización a partir de pesos preentrenados. La configuración corresponde a `configs/kawi-tiny.yaml` del repositorio del proyecto. El entrenamiento se ejecutó en modo DDP sobre 2 GPUs Tesla T4 gratuitas de Kaggle, con 60 pasos de 12.000 tokens cada uno (720.000 tokens vistos en total) y una duración de 3,3 minutos incluyendo la evaluación.

Los datos provienen del dataset KawiLM/kawi-corpus, con 11,7 mil millones de tokens y una mezcla de 0,5 de código Python y 0,5 de indonesio. La pérdida de validación bajó de 8,20 a 7,90 en los 60 pasos. No se documenta uso de RLHF, DPO ni ninguna técnica de alineación; tampoco innovaciones de atención o decodificación. El tokenizador asociado es KawiLM/kawi-tokenizer.

## Capacidades

- Generación de texto: técnicamente emite tokens, pero con 720.000 tokens vistos produce mayoritariamente guiones bajos según la propia model card.
- Razonamiento y matemáticas: sin capacidad demostrada; MMLU en el subconjunto de ingeniería da 22,1 %, equivalente a azar.
- Código: HumanEval y MBPP con pass@1 de 0,0.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Multilingüismo: entrenado sobre mezcla inglés/indonesio, sin capacidad funcional verificada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Validación de pipelines de preentrenamiento: sirve como prueba de humo para verificar que corpus, tokenizador, entrenamiento DDP, evaluación y exportación funcionan antes de lanzar runs mayores.
- Plantilla de configuración: la config `kawi-tiny.yaml` se puede reutilizar como punto de partida para escalar a `kawi-20m.yaml` y superiores.
- Reproducción educativa: permite reproducir en menos de cuatro minutos un ciclo completo de entrenamiento y evaluación en GPUs gratuitas, útil para docencia o tutoriales.
- Referencia de métricas bpb: el informe `eval.json` con bits por byte por fuente (code, en, git, id, py, tech) sirve como línea base para comparar futuros checkpoints del proyecto.
- Pruebas de infraestructura de despliegue: al ser un state dict PyTorch pequeño, se puede usar para validar scripts de carga, exportación y serving sin coste de cómputo.
- Auditoría de corpus: las diferencias de bpb entre fuentes (2,85 en indonesio frente a 3,70 en git) permiten detectar desequilibrios en la mezcla de datos antes de invertir en entrenamientos largos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Nota |
|---|---|---|
| bpb code | 3,66 | Evaluación sobre 2M tokens |
| bpb en | 3,17 | Evaluación sobre 2M tokens |
| bpb git | 3,70 | Evaluación sobre 2M tokens |
| bpb id | 2,85 | Evaluación sobre 2M tokens |
| bpb py | 3,14 | Evaluación sobre 2M tokens |
| bpb tech | 3,46 | Evaluación sobre 2M tokens |
| bpb overall | 3,21 | Evaluación sobre 2M tokens |
| HumanEval pass@1 | 0,0 | Esperado por el régimen de entrenamiento |
| MBPP pass@1 | 0,0 | Esperado por el régimen de entrenamiento |
| MMLU (subconjunto ingeniería) | 22,1 % acc | Equivalente a azar |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (2,15 M de parámetros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluidas GTX 1650, RTX 3050 o superiores; el entrenamiento documentado usó 2× Tesla T4.
- Cabe en GPU consumer: sí, en cualquier modelo moderno e incluso en CPU.
- Opciones de despliegue: carga directa del state dict PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber formato GGUF ni safetensors publicados, la conversión sería manual.
- Latencia y throughput: no disponibles; el tamaño del modelo hace que la latencia sea despreciable, pero la calidad de salida lo inutiliza para producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Uso previsto |
|---|---|---|---|---|---|
| Kawi-tiny | 2,15 M | 128 | MIT | Hugging Face (state dict) | Validación de pipeline |
| Kawi-20m (config anunciada) | ~20 M | No disponible | MIT (según proyecto) | Repositorio del proyecto | Preentrenamiento real |
| Modelos de referencia tipo TinyLlama | 1,1 B | 2.048 | Apache 2.0 | Hugging Face | Inferencia real |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada. Kawi-tiny no es funcionalmente comparable con ningún modelo orientado a inferencia.

## Limitaciones y advertencias

- No es un modelo utilizable: la model card lo declara explícitamente como checkpoint de validación de pipeline.
- Calidad de salida degenerada: con 720.000 tokens vistos, genera mayoritariamente guiones bajos.
- Contexto muy limitado: 128 tokens impiden cualquier conversación multi-turno o documento largo.
- Sin alineación: no hay RLHF ni DPO, por lo que no cabe esperar instrucciones seguidas ni formato conversacional.
- Sesgos desconocidos: no se documenta análisis de sesgos del corpus ni de la mezcla inglés/indonesio.
- Riesgo de alucinación: irrelevante en la práctica por la baja capacidad, pero cualquier salida debe considerarse ruido.
- Licencia MIT: permite uso comercial y modificación, pero el estado del modelo hace inviable cualquier aplicación productiva.
- Idiomas: la model card no declara idiomas en los metadatos; la mezcla documentada es inglés e indonesio, sin evaluación funcional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KawiLM/kawi-tiny
- Dataset del corpus: https://huggingface.co/datasets/KawiLM/kawi-corpus
- Tokenizador: https://huggingface.co/KawiLM/kawi-tokenizer
- Repositorio del proyecto: https://github.com/aryasep-a/kawi
- Configuraciones: https://github.com/aryasep-a/kawi/tree/main/configs
