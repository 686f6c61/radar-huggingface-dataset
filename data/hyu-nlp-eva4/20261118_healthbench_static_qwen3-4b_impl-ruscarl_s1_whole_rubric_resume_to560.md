# hyu-nlp-eva4/20261118_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric_resume_to560

## Resumen

Este repositorio contiene un checkpoint intermedio de un experimento de ajuste fino con aprendizaje por refuerzo sobre el modelo Qwen3-4B-Instruct-2507, orientado a la mejora del desempeño en HealthBench, un conjunto de evaluación de respuestas sanitarias. Lo desarrolla el equipo hyu-nlp-eva4 (vinculado a la Universidad de Hanyang, a juzgar por las referencias del autor en los enlaces de métricas) y no constituye un modelo final publicado, sino una continuación de un entrenamiento previo que alcanza un total de 560 pasos.

El interés de esta ficha es limitado para uso general: se trata de un artefacto de investigación intermedio, no de un modelo destinado a producción. El repositorio original (eva3) agotó su cuota de almacenamiento público, y a partir del paso 301 los checkpoints se publican aquí en orden ascendente. Cada checkpoint se exporta como modelo Hugging Face listo para inferencia en BF16 bajo el directorio `checkpoints/global_step_XXXXXX/`, mientras que el estado de optimizador, dataloader, RNG y trainer se conserva localmente para reanudar el entrenamiento.

El modelo base, Qwen3-4B-Instruct-2507, es un transformer denso de 4 mil millones de parámetros con ventana de contexto de 262 144 tokens nativa, capacidades multilingües y soporte de razonamiento. El ajuste con RL (verosímilmente GRPO, según la ruta de las métricas de Weights & Biases) busca mejorar la calidad de las respuestas en dominios sanitarios evaluados con rúbricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262 144 tokens (modelo base; no se especifica si el ajuste la modifica) |
| Tipos de cuantizacion | BF16 en la exportación; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles (el modelo base es multilingüe, pero el autor no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors (exportación Hugging Face en BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parámetros con attention estándar y ventana de contexto de 262 144 tokens. Sobre esta base se aplica un ajuste fino con aprendizaje por refuerzo (RL) en el marco del benchmark HealthBench, empleando lo que la ruta de métricas de Weights & Biases sugiere como GRPO (Group Relative Policy Optimization, variante de RL sin modelo crítico). El entrenamiento se organiza en pasos (steps) y este repositorio contiene la continuación hasta el paso 560.

La innovación metodológica destacable es el uso de rúbricas completas ("whole rubric") como señal de recompensa, en lugar de métricas agregadas simples. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO. Tampoco se especifican detalles sobre la configuración del RL (tasa de aprendizaje, tamaño de lote, número de muestras por prompt). El estado completo de entrenamiento (optimizador, dataloader, RNG, trainer) se conserva localmente y no se publica en el repositorio.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen3-4B-Instruct-2507, incluyendo razonamiento multi-paso y modo de pensamiento (etiquetas think).
- Conocimiento sanitario: el ajuste con RL sobre HealthBench está orientado a mejorar la calidad y precisión de respuestas en dominios clínicos y de salud.
- Seguimiento de rúbricas: el entrenamiento con rúbricas completas busca que el modelo produzca respuestas que satisfagan criterios de evaluación detallados.
- Multilingüismo: el modelo base es multilingüe, aunque el autor no declara los idiomas soportados tras el ajuste.
- Tool calling / function calling: capacidad presente en el modelo base; no se documenta si se preserva tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: presentes en el modelo base; sin verificación específica en este checkpoint.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en RL para dominios sanitarios: el checkpoint sirve para analizar la evolución de las métricas de HealthBench a lo largo del entrenamiento (pasos 301 a 560) y comparar con los checkpoints previos del repositorio eva3.
- Evaluación de metodologías de recompensa con rúbricas: permite estudiar cómo el uso de rúbricas completas afecta a la calidad de las respuestas frente a métricas agregadas, comparando checkpoints intermedios.
- Reproducción de experimentos: al conservarse el estado de entrenamiento localmente, el equipo puede reanudar el entrenamiento desde cualquier checkpoint y verificar la reproducibilidad de los resultados.
- Generación de respuestas sanitarias de referencia: para construir conjuntos de datos sintéticos de preguntas y respuestas clínicas que sirvan como base para anotación humana posterior.
- Análisis de sesgos y alucinaciones en dominios médicos: el checkpoint permite estudiar cómo el RL sobre rúbricas afecta a la tendencia del modelo a inventar información clínica, comparando con el modelo base sin ajustar.
- Punto de partida para ajustes posteriores: el checkpoint puede servir como inicialización para experimentos de RL o SFT adicionales en dominios sanitarios, aprovechando que ya ha sido expuesto a señales de recompensa específicas del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a las métricas de entrenamiento en vivo (Weights & Biases), sin incluir tablas de resultados de HealthBench ni de otros benchmarks en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en BF16 (4 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- En cuantización de 8 bits: unos 4-5 GB; en 4 bits: unos 2,5-3 GB (estimaciones para el modelo base, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (formato nativo del repositorio), vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF).
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de contexto. Con contexto de 262 144 tokens, el KV cache puede consumir decenas de GB, por lo que el contexto largo requiere GPUs de alta memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (HealthBench Qwen3-4B) | 4B | 262 144 | no disponible | Hugging Face | Checkpoint intermedio de investigación, sin benchmarks publicados |
| Qwen3-4B-Instruct-2507 (base) | 4B | 262 144 | Apache 2.0 (modelo base) | Hugging Face | Modelo final publicado, con benchmarks oficiales |
| MedGemma 4B | 4B | 128 000 | Health AI Developer Foundations (uso restringido) | Hugging Face | Modelo médico específico de Google, con benchmarks clínicos |
| BioMistral 7B | 7B | 32 000 | Apache 2.0 | Hugging Face | Modelo biomédico basado en Mistral, con contexto más corto |

La comparación con MedGemma y BioMistral es orientativa: este checkpoint no publica resultados de benchmarks que permitan una comparación cuantitativa rigurosa. El modelo base Qwen3-4B-Instruct-2507 sí dispone de evaluaciones oficiales, pero el ajuste con RL puede alterar el rendimiento en tareas generales.

## Limitaciones y advertencias

- Artefacto de investigación: es un checkpoint intermedio de un experimento en curso, no un modelo final validado para producción.
- Sin licencia declarada: la licencia no está disponible, lo que impide determinar si el uso comercial está permitido. El modelo base Qwen3-4B-Instruct-2507 tiene licencia Apache 2.0, pero el autor no la hereda explícitamente.
- Sin benchmarks publicados: no hay resultados de HealthBench ni de otros benchmarks en el repositorio, por lo que no se puede verificar la mejora respecto al modelo base.
- Riesgo de alucinación en dominios sanitarios: como cualquier modelo de lenguaje, puede generar información clínica incorrecta; el ajuste con RL sobre rúbricas no elimina este riesgo.
- Sesgos conocidos: no documentados por el autor; el modelo base puede presentar sesgos de género, raza o idioma.
- Idiomas no declarados: aunque el modelo base es multilingüe, el ajuste con RL sobre HealthBench (probablemente en inglés) puede degradar el rendimiento en otros idiomas.
- Tamaño del repositorio: 2172,2 GB, lo que refleja la inclusión de múltiples checkpoints y posiblemente estados de entrenamiento; la descarga completa es inviable para la mayoría de usuarios.
- Contexto largo: aunque el modelo base soporta 262 144 tokens, el KV cache necesario para contextos largos puede exceder la memoria de GPUs de consumo.
- Sin garantías de calidad clínica: no debe usarse como sustituto de profesionales sanitarios ni para decisiones médicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyu-nlp-eva4/20261118_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric_resume_to560
- Repositorio original eva3: https://huggingface.co/hyunlp-evateam3/20261026_healthbench_static_qwen3-4b_impl-ruscarl_s1_whole_rubric
- Colección de checkpoints compartida: https://huggingface.co/collections/hyunlp-evateam3/20261026-healthbench-qwen3-4b-whole-rubric-checkpoints-6ae19512c149d013c65d050a
- Métricas de entrenamiento en vivo (Weights & Biases): https://forge.coreweave.com/wandb/gabeenkim-hanyang-university/verl_grpo_general/runs/cmh90qwm
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
