# HYU-NLP-EVA2/20261026_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric

## Resumen

Este repositorio contiene una serie de checkpoints de un ajuste fino por aprendizaje por refuerzo (RL) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el grupo HYU-NLP-EVA2. El objetivo declarado es el entrenamiento sobre HealthBench, un conjunto de evaluación de respuestas sanitarias basado en rúbricas, con una configuración de "rúbrica completa" (whole rubric) y una ejecución estática iniciada el 26 de octubre de 2026 con un objetivo de 140 pasos de entrenamiento.

No se trata de un modelo nuevo con arquitectura propia, sino de una colección de instantáneas intermedias de un experimento de RL. Cada snapshot se publica de forma asíncrona durante el entrenamiento bajo la ruta `checkpoints/global_step_XXXXXX/` y contiene pesos en safetensors en BF16, configuración y ficheros de tokenizador. El repositorio publica únicamente checkpoints; los artefactos de entrenamiento y el estado de reanudación permanecen en el archivo local del experimento.

Por tanto, la relevancia es acotada: sirve como material de estudio para investigar cómo evoluciona un modelo de 4B bajo RL orientado a rúbricas sanitarias, pero no está pensado como un modelo listo para producción. El tamaño del repositorio (2,51 TB) refleja la acumulación de múltiples checkpoints completos en BF16, no un único modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4 mil millones (aprox., según modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con configuración y tokenizador |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4 mil millones de parámetros. Sobre esa base, el experimento aplica un proceso de ajuste fino mediante aprendizaje por refuerzo orientado a HealthBench, un benchmark sanitario que evalúa respuestas mediante rúbricas ponderadas en lugar de una única respuesta de referencia. La variante "whole rubric" indica que la señal de recompensa se construye a partir de la rúbrica completa de cada ejemplo.

La información disponible no detalla el algoritmo de RL empleado, la composición del dataset de entrenamiento, el número de tokens procesados ni si hubo etapas previas de SFT o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá del propio esquema de recompensa basado en rúbricas. El entrenamiento se describe como una ejecución estática con objetivo de 140 pasos, y los checkpoints se suben de forma asíncrona, lo que sugiere un seguimiento de la curva de aprendizaje paso a paso más que la publicación de un modelo final consolidado.

## Capacidades

- Generación de texto: capacidad heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a preguntas: el ajuste RL se orienta a mejorar la calidad de respuestas evaluadas por rúbrica en el dominio sanitario.
- Seguimiento de criterios tipo rúbrica: el entrenamiento con "whole rubric" busca alinear las respuestas con múltiples criterios ponderados simultáneamente.
- Tool calling / function calling: no disponible en la información proporcionada (aunque el modelo base podría soportarlo, no se confirma para estos checkpoints).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en RL para dominios sanitarios: los checkpoints permiten analizar cómo evoluciona la calidad de las respuestas a lo largo de los pasos de entrenamiento, comparando snapshots intermedios frente al modelo base.
- Evaluación de metodologías de recompensa por rúbrica: útil para estudiar el efecto de la señal "whole rubric" frente a esquemas de recompensa más simples en tareas de QA clínico.
- Reproducibilidad de experimentos: al publicarse cada `global_step_XXXXXX` con configuración y tokenizador, se facilita la replicación y el análisis de trayectorias de entrenamiento.
- Estudio de alineación en modelos pequeños: un modelo de 4B permite experimentar con RL en hardware asequible y comparar dinámicas con modelos de mayor escala.
- Docencia y formación: sirve como ejemplo práctico de publicación de checkpoints intermedios y de flujos de trabajo con `transformers` y subcarpetas por paso.
- Base para experimentos derivados: un investigador podría partir de un checkpoint intermedio concreto para continuar el ajuste en otra dirección, siempre que la licencia del modelo base lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona que el entrenamiento se evalúa sobre HealthBench, pero no incluye métricas, puntuaciones ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para cargas concurrentes; RTX 4090, RTX 4080 o RTX 3090 para uso individual en BF16.
- GPU de consumo: cabe en GPUs consumer con 12 GB o más en BF16; con cuantización de 4 bits puede ejecutarse en GPUs de 6-8 GB.
- Opciones de despliegue: `transformers` (soporte nativo con subcarpeta por checkpoint), vLLM y TGI para servir checkpoints convertidos, llama.cpp u Ollama si se generan versiones GGUF (no publicadas en el repositorio).
- Latencia y throughput: no disponibles; dependen del checkpoint, del hardware y del backend. El tamaño del repositorio (2,51 TB) implica descargas muy pesadas si se clona completo; conviene descargar solo la subcarpeta del paso deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (checkpoints RL sobre Qwen3-4B) | ~4B | no disponible | RL con rúbricas HealthBench | no disponible | Checkpoints intermedios en HF |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible en esta ficha | Modelo instructivo generalista | según modelo base | Modelo consolidado en HF |
| Otros modelos de ~4B orientados a dominio sanitario | no disponible | no disponible | Ajuste supervisado o RL | variable | variable |

La comparación cuantitativa con alternativas no es posible con la información disponible, ya que no se publican métricas de rendimiento ni detalles de contexto para estos checkpoints.

## Limitaciones y advertencias

- No es un modelo final: son checkpoints intermedios de un experimento en curso, sin garantía de calidad consolidada.
- Licencia no especificada: la ficha no indica licencia, por lo que el uso comercial queda sujeto a verificar la licencia del modelo base Qwen3-4B-Instruct-2507 y a la ambigüedad de este repositorio.
- Riesgo de alucinación: al tratarse de un modelo de 4B ajustado para QA sanitario, puede generar respuestas plausibles pero incorrectas; no debe usarse como fuente clínica sin supervisión experta.
- Sesgos: no se documentan evaluaciones de sesgo; el dominio sanitario es sensible a sesgos demográficos y culturales.
- Idiomas: no se especifican idiomas soportados; se desconoce el comportamiento multilingüe de estos checkpoints.
- Contexto: la longitud de contexto no está confirmada en la información disponible.
- Tamaño del repositorio: 2,51 TB dificulta la descarga completa; es necesario seleccionar subcarpetas concretas.
- Ausencia de benchmarks: no hay evidencia numérica de mejora frente al modelo base.
- Uso clínico: no apto para diagnóstico, tratamiento ni decisiones médicas sin validación adicional y supervisión profesional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HYU-NLP-EVA2/20261026_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric
- Colección de checkpoints del experimento: https://huggingface.co/collections/HYU-NLP-EVA2/20261027-healthbench-qwen3-4b-whole-rubric-checkpoints-6adf7376f6a303d66d82d8a0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
