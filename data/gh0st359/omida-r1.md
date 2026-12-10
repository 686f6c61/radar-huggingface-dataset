# gh0st359/omida-r1

## Resumen

Omida R1 es un ajuste fino supervisado mediante QLoRA del modelo Qwen3.5-9B, publicado por el usuario gh0st359 bajo licencia Apache-2.0. Se presenta como un modelo de investigación orientado a tareas de "operador técnico": leer un espacio de trabajo local, ejecutar comandos, reparar pequeños programas y emitir conclusiones solo cuando la evidencia las respalda. El checkpoint publicado (v0.1) es el resultado de fusionar un adaptador LoRA en las capas de texto del modelo base, manteniendo congeladas las capas de visión.

El modelo conserva la arquitectura multimodal image-text-to-text de Qwen3.5-9B (`Qwen3_5ForConditionalGeneration`) y sus 9.653.104.368 parámetros totales, pero el entrenamiento se realizó sobre un corpus extremadamente reducido: 32 demostraciones sintéticas autorales (25 de entrenamiento, 5 de desarrollo y 2 de test interno). El propio autor advierte que esta cifra no constituye evidencia de superioridad frente a Qwen y que los resultados de evaluación medidos no están disponibles públicamente.

La relevancia del modelo es, por tanto, metodológica más que de rendimiento: documenta con inusual transparencia la procedencia, el proceso de fusión y los artefactos de investigación asociados (benchmark v0.3, corpus v0.3, esquemas y verificadores), además de listar explícitamente la información ausente. No debe confundirse con un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (qwen3_5), con capas de visión congeladas |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NF4 QLoRA usada en entrenamiento; cuantizaciones de inferencia (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16, checkpoint fusionado) |

## Arquitectura y entrenamiento

Omida R1 parte del checkpoint post-entrenado Qwen3.5-9B (commit `c202236235762e1c871ad0ccb60c8ee5ba337b9a`), no de su base pre-entrenada. Sobre ese modelo se aplicó un ajuste fino supervisado con QLoRA en precisión NF4, rango 8, alpha 16 y tasa de aprendizaje `8e-5`, durante 2 épocas. El adaptador se fusionó posteriormente en las capas de texto mediante la fórmula `B @ A * alpha/r`, afectando a 248 objetivos de fusión y produciendo un árbol BF16 de safetensors. Las capas de visión permanecieron congeladas, por lo que las capacidades visuales son las heredadas del modelo base sin modificación.

El corpus de entrenamiento consistió en 32 demostraciones sintéticas escritas por el autor del modelo (25 de entrenamiento, 5 de desarrollo, 2 de test interno), con identificador de ejecución `r1-sft-001` registrado en `omida_merge_metadata.json`. No se documenta uso de RLHF ni DPO. El repositorio incluye además artefactos de investigación independientes del checkpoint: benchmark v0.3 (que amplía las 132 instancias de v0.2 con 12 escenarios exigentes y una partición family-held-out), corpus v0.3, generadores, verificadores, esquemas JSON y un runner de evaluación. Ninguno de estos artefactos constituye una puntuación del modelo.

## Capacidades

- Generación de texto conversacional y razonamiento en modo "thinking" por defecto, heredado de Qwen3.5.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con capas de visión sin ajustar.
- Razonamiento multi-paso orientado a investigación de software y reparación de programas pequeños.
- Tool calling y function calling a través del parser `qwen3_coder` en servidores compatibles con vLLM y SGLang, según la model card de Qwen3.5-9B.
- Ejecución de comandos en un espacio de trabajo local como parte del flujo de "operador técnico".
- Emisión de conclusiones condicionada a la evidencia, incluyendo la capacidad declarada de indicar que la evidencia es insuficiente.
- Capacidades multilingües: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigación sobre comportamiento de operadores: el modelo sirve como banco de pruebas para estudiar cómo un LLM lee un workspace, ejecuta comandos y decide cuándo una conclusión está respaldada por evidencia, gracias a su entrenamiento específico en ese flujo.
- Reparación de programas pequeños en entornos controlados: adecuado para experimentos de depuración automática donde el alcance del código es reducido y se puede verificar el resultado.
- Evaluación de metodologías de ajuste fino: su documentación de linaje (rango, alpha, épocas, fórmula de fusión) permite reproducir y comparar pipelines QLoRA sobre Qwen3.5-9B.
- Estudio de artefactos de benchmark: el paquete `research/` con benchmark v0.3 y corpus v0.3 se puede usar para diseñar evaluaciones de tareas de operador con particiones family-held-out.
- Prototipado multimodal de bajo riesgo: al conservar las capas de visión de Qwen3.5-9B, puede emplearse en experimentos image-text-to-text donde no se requiera un rendimiento medido.
- Docencia y auditoría de modelos: la transparencia sobre información ausente y ficheros faltantes lo convierte en un caso de estudio sobre procedencia y reproducibilidad en modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `reports/EVAL_REPORT.md`, que no está presente en el repositorio ni en los repositorios públicos escaneados del autor. El benchmark v0.3 y el corpus v0.3 son artefactos de evaluación, no puntuaciones del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB; en 4 bits, en torno a 6-7 GB (estimaciones a partir del número de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de producción; RTX 4090 (24 GB) para BF16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: vLLM y SGLang (con parser `qwen3_coder` para tool calling), llama.cpp y Ollama previa conversión a GGUF, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Omida R1 | 9,65 B | No disponible | Apache-2.0 | Fine-tune QLoRA de Qwen3.5-9B sobre 32 demostraciones; sin benchmarks publicados |
| Qwen3.5-9B | 9 B (aprox.) | No disponible | Apache-2.0 (segun modelo base) | Modelo base post-entrenado; referencia directa de comparación |
| Alternativas de 7-9 B de la misma categoría | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Corpus de entrenamiento de solo 32 demostraciones sintéticas: riesgo elevado de sobreajuste y de que el comportamiento no generalice.
- No existen puntuaciones de benchmark publicadas; el `EVAL_REPORT.md` referenciado no está disponible.
- Faltan en el repositorio ficheros que la model card original nombraba: `models/omida-r1-adapter/`, `inference/run_omida.py`, `inference/default_config.json` y `reports/EVAL_REPORT.md`.
- Las demostraciones de entrenamiento no se publicaron con los pesos, lo que limita la reproducibilidad del ajuste.
- Los ejemplos de inferencia de la model card no fueron ejecutados ni verificados con los pesos descargados.
- Riesgo de alucinación no cuantificado; el propio autor advierte que la capacidad demostrada no está establecida.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; se desconoce si el ajuste preserva el multilingüismo del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero al ser un modelo de investigación sin evaluación, no es recomendable para producción.
- El nombre del parser `qwen3_coder` no fue revalidado contra un servidor en vivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gh0st359/omida-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Metadatos de fusión: https://huggingface.co/gh0st359/omida-r1/blob/main/omida_merge_metadata.json
- Configuración: https://huggingface.co/gh0st359/omida-r1/blob/main/config.json
- Licencia: https://huggingface.co/gh0st359/omida-r1/blob/main/LICENSE
- Paquete de investigación: https://huggingface.co/gh0st359/omida-r1/tree/main/research
- Benchmark v0.3: https://huggingface.co/gh0st359/omida-r1/tree/main/benchmark/v0.3
- Corpus v0.3: https://huggingface.co/gh0st359/omida-r1/tree/main/corpus/v0.3
- Documentación de procedencia: https://huggingface.co/gh0st359/omida-r1/blob/main/docs/PROVENANCE.md
- Limitaciones: https://huggingface.co/gh0st359/omida-r1/blob/main/docs/LIMITATIONS.md
- Reproducción: https://huggingface.co/gh0st359/omida-r1/blob/main/docs/REPRODUCTION.md
- Información ausente: https://huggingface.co/gh0st359/omida-r1/blob/main/docs/MISSING_INFORMATION.md
