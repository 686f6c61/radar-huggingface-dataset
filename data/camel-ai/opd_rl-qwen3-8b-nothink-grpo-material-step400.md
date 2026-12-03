# camel-ai/opd_rl-qwen3-8b-nothink-grpo-material-step400

## Resumen

opd_rl-qwen3-8b-nothink-grpo-material-step400 es un checkpoint de investigación publicado por el equipo de camel-ai, derivado del modelo base Qwen/Qwen3-8B con el modo de razonamiento (thinking) desactivado. Se trata del paso 400 de 400 de un entrenamiento con GRPO (Group Relative Policy Optimization) sobre el conjunto SciKnowEval de nivel 3, en la categoría Material, con el objetivo de estudiar si la autodestilación con información privilegiada en el prompt del profesor (SDPO) degrada el rendimiento frente a GRPO en dominios no entrenados.

El modelo no es un lanzamiento ajustado para producción, sino una pieza de un experimento controlado sobre aprendizaje por refuerzo y destilación. El hallazgo principal del estudio al que pertenece es que, con thinking desactivado, los modelos SDPO entrenados en Física, Química o Biología quedan entre 20 y 31 puntos por debajo de GRPO en los ficheros de test de Física y Material en el paso 400, y en gran medida dejan de mostrar cálculos.

Con 8.190.735.360 parámetros, licencia Apache 2.0 y pesos en safetensors, el checkpoint resulta relevante para investigadores que replican experimentos de RL sobre modelos de razonamiento, no tanto para despliegues de usuario final. Su interés radica en la trazabilidad metodológica: código en verl, datos crudos publicados y métricas por dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modo thinking desactivado |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-8B |
| Etapa de entrenamiento | GRPO, paso 400 de 400 |
| Dataset de entrenamiento | SciKnowEval nivel 3, Material (split de entrenamiento) |
| Tamano del repo | 16,4 GB |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros, y se ajusta mediante GRPO con recompensa basada únicamente en la respuesta correcta (answer reward). La configuración del entrenamiento incluye 8 respuestas por pregunta, learning rate de 1e-6, 32 preguntas por paso y un orden fijo de preguntas. El entrenamiento se ejecuta con verl sobre un fork de lasgroup/SDPO (commit 3175342), en la ruta de experimentos de regresión entre datasets del repositorio camel-ai/opd_rl.

La innovación metodológica del proyecto no está en la arquitectura, sino en el protocolo experimental: comparar GRPO con SDPO (autodestilación con información privilegiada en el prompt del profesor) en dominios cruzados. Este checkpoint concreto es la rama GRPO entrenada en Material, y sirve como referencia de control para medir la degradación de SDPO en Física y Material. El prompt de entrenamiento sigue el formato de SciKnowEval: mensaje de sistema que solicita bloques de razonamiento y respuesta, pregunta con opciones A-D e instrucción de razonar paso a paso.

## Capacidades

- Generación de texto y respuesta a preguntas de opción múltiple en dominios científicos (Física, Química, Material, Biología).
- Razonamiento paso a paso en formato de bloques de razonamiento y respuesta, según el protocolo de SciKnowEval.
- Modo thinking desactivado de forma explícita mediante `enable_thinking=False` en la plantilla de chat.
- Evaluación con muestreo múltiple (16 muestras por pregunta, temperatura 0,6, top-p 0,95).
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales.
- Capacidades multilingües: no disponible.

## Casos de uso

- Replicación de experimentos de RL: servir como rama de control GRPO en estudios que comparan GRPO con SDPO sobre el mismo modelo base y dataset, usando las métricas publicadas como referencia.
- Análisis de degradación por dominio: evaluar cómo un ajuste en Material afecta a Física, Química y Biología, con los cuatro ficheros de test de SciKnowEval como banco de pruebas.
- Investigación sobre modos de razonamiento: estudiar el efecto de desactivar thinking en tareas científicas de opción múltiple y comparar con la variante con thinking activo.
- Validación de pipelines de evaluación: usar el checkpoint y sus resultados crudos (dataset camel-ai/opd_rl) para verificar implementaciones propias de evaluación con 16 muestras y decodificación especificada.
- Estudio de formatos de prompt: analizar la adherencia del modelo a los bloques de razonamiento y respuesta solicitados por el mensaje de sistema de SciKnowEval.
- Docencia e investigación en RLHF/RLVR: ilustrar con un caso real y reproducible cómo se comporta GRPO con recompensa solo de respuesta en un dominio científico acotado.

## Benchmarks y rendimiento

Precisión (%) en los cuatro ficheros de test de SciKnowEval, 16 muestras por pregunta, temperatura 0,6, top-p 0,95, hasta 8.192 tokens nuevos:

| Fichero de test | Este modelo | Qwen3-8B sin entrenar |
|---|---|---|
| Physics | 60,5 | 59,5 |
| Chemistry | 42,9 | 40,4 |
| Material | 77,0 | 59,8 |
| Biology | 30,9 | 29,1 |

La precisión en el dominio propio (Material) es del 77,0 % frente al 59,8 % del modelo sin entrenar, lo que sitúa al checkpoint por encima del modelo base en su propio fichero de test y lo valida para la conclusión del estudio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16-17 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para comodidad.
- Cuantización a 8 bits: aproximadamente 8-9 GB de pesos; a 4 bits: aproximadamente 4-5 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a gran escala con 16 muestras por pregunta y 8.192 tokens nuevos; RTX 4090 (24 GB) viable en bfloat16 con lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 4090 en bfloat16 con batch reducido, y en GPUs de 12-16 GB si se cuantiza.
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de generación (hasta 8.192 tokens nuevos en la configuración de evaluación).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento Material (SciKnowEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-grpo-material-step400 | 8,19 B | no disponible | 77,0 % | Apache 2.0 | Hugging Face (134 descargas) |
| Qwen/Qwen3-8B (sin entrenar) | 8,19 B | no disponible | 59,8 % | Apache 2.0 | Hugging Face |
| Ramas SDPO del mismo estudio (Physics/Chemistry/Biology) | 8,19 B | no disponible | 20-31 puntos por debajo de GRPO en Physics y Material | Apache 2.0 | Hugging Face (repositorio camel-ai/opd_rl) |

La comparación relevante es interna al estudio: este checkpoint GRPO supera al base en Material y mantiene diferencias pequeñas en los otros dominios, mientras que las ramas SDPO del mismo experimento caen de forma acusada en dominios cruzados.

## Limitaciones y advertencias

- Checkpoint de investigación de una única ejecución, conservado para análisis y no como versión ajustada para producción.
- Entrenado exclusivamente en preguntas de opción múltiple de SciKnowEval Material; el rendimiento en otros formatos o dominios no está caracterizado.
- Rendimiento bajo en Biology (30,9 %) y Chemistry (42,9 %), incluso con mejora respecto al base.
- Riesgo de alucinación y de formato: el modelo está ajustado a un protocolo de prompt muy específico y puede degradarse fuera de él.
- Modo thinking desactivado de forma deliberada; no representa el comportamiento del Qwen3-8B con razonamiento extendido.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base.
- Idiomas soportados: no disponibles; la evaluación se limita a inglés científico.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para ello y su naturaleza experimental lo desaconseja.
- Las cifras de benchmark dependen de la configuración de muestreo (16 muestras, temperatura 0,6, top-p 0,95); no son comparables con evaluaciones de una sola muestra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-grpo-material-step400
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset con salidas crudas: https://huggingface.co/datasets/camel-ai/opd_rl
- Repositorio del proyecto: https://github.com/camel-ai/opd_rl
- Fork de SDPO utilizado: https://github.com/lasgroup/SDPO (commit 3175342)
- Framework de entrenamiento: https://github.com/volcengine/verl
