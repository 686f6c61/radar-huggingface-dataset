# Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GRPO

## Resumen

G-Skill Qwen3-4B-Instruct-2507 ALFWorld GRPO es un checkpoint de política (step 140) entrenado con aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, dentro del marco G-Skill para agentes de razonamiento en entornos interactivos. Lo publica el usuario Marquis03 en Hugging Face, asociado al proyecto G-Skill de XMUDeepLIT (Universidad de Xiamen), y está especializado en el benchmark ALFWorld, un entorno de tareas domésticas textuales donde el agente debe planificar y ejecutar acciones (recoger, limpiar, enfriar, calentar, examinar objetos) en habitaciones simuladas.

El modelo combina los pesos afinados con una "banca de habilidades" congelada: un archivo `skill_graphs.tar.gz` que contiene 1668 grafos de tareas persistentes generados durante el entrenamiento. Esta combinación de pesos y grafos permite al agente reutilizar habilidades estructuradas en lugar de aprender cada tarea desde cero, lo que se traduce en una tasa de éxito del 77,6 ± 2,3 % en ALFWorld (media de 5 semillas). Por su tamaño (4,4 mil millones de parámetros), es un modelo compacto que puede ejecutarse en GPU de consumo, lo que lo hace relevante para investigación en RL agéntico y para prototipos de agentes que operan en entornos con acciones discretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajustado con GRPO sobre el modelo base Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.411.424.256 (4,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no documentada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 8,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4,4 mil millones de parámetros de la familia Qwen3. Sobre ese backbone se aplica un ajuste fino con GRPO (Group Relative Policy Optimization), un algoritmo de RL sin crítico que optimiza la política comparando rollouts dentro de un grupo. El entrenamiento se realizó durante 140 pasos con 16 tareas por batch y 8 rollouts por tarea, lo que da un total de 128 rollouts por paso.

La innovación principal de G-Skill es la evolución de habilidades basada en grafos: durante el entrenamiento se construye y congela una banca de 1668 grafos de tareas persistentes (`skill_graphs.tar.gz`) que el agente consulta para estructurar sus planes. El checkpoint publicado incluye tanto los pesos safetensors como ese archivo de grafos, y la evaluación oficial requiere cargar ambos. No se documentan en la información disponible detalles sobre la composición del dataset de entrenamiento, el uso de RLHF/DPO adicional ni innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas agénticas de ALFWorld (planificación de acciones domésticas).
- Ejecución de políticas multi-paso: el agente recibe observaciones del entorno y emite acciones discretas (ir a, coger, limpiar, enfriar, calentar, examinar, etc.).
- Reutilización de habilidades mediante grafos de tareas persistentes (1668 grafos congelados en el checkpoint).
- Capacidades heredadas de Qwen3-4B-Instruct-2507 en generación de texto, código y matemáticas, aunque el ajuste GRPO está orientado a ALFWorld y puede degradar el rendimiento fuera de ese dominio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada (el modelo base Qwen3 usa etiquetas think, pero no se documenta su comportamiento tras el ajuste GRPO).

## Casos de uso

- Investigación en RL agéntico: el checkpoint sirve como referencia reproducible para comparar algoritmos (GRPO frente a GraphGPO) en ALFWorld, cargando pesos y grafos con el script de evaluación oficial.
- Prototipos de agentes domésticos simulados: el modelo puede integrarse en entornos tipo ALFWorld o TextWorld para validar pipelines de planificación antes de pasar a entornos reales.
- Evaluación de reutilización de habilidades: los 1668 grafos permiten estudiar cómo un agente compacto reutiliza planes previos en tareas nuevas, útil para líneas de investigación sobre memoria y generalización.
- Generación de datos sintéticos de trayectorias: el modelo puede rodar en el entorno para producir rollouts etiquetados que alimenten el entrenamiento de modelos mayores o de otros algoritmos.
- Benchmarking de modelos pequeños en tareas agénticas: con 4,4 B de parámetros y 77,6 % en ALFWorld, es un punto de comparación para medir cuánto rinde un modelo compacto con RL frente a modelos de mayor tamaño sin ajuste.
- Despliegue en GPU de consumo para demos: al caber en GPU de 24 GB en precisión completa o en menos con cuantización, permite montar demos interactivas del agente sin infraestructura de centro de datos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld All | Tasa de exito (5 semillas) | 77,6 ± 2,3 % |
| ALFWorld Pick | Tasa de exito | 89,1 % |
| ALFWorld Clean | Tasa de exito | 83,7 % |
| ALFWorld Cool | Tasa de exito | 76,0 % |
| ALFWorld Look | Tasa de exito | 49,2 % |
| ALFWorld Heat | Tasa de exito | 73,8 % |
| ALFWorld Pick2 | Tasa de exito | 73,3 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9 GB en FP16/BF16 para los 4,4 B de parámetros (el repo ocupa 8,8 GB en safetensors); en cuantización de 8 bits, unos 5 GB; en 4 bits, unos 3 GB (estimaciones basadas en el tamaño, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala con múltiples semillas; RTX 4090 o RTX 3090 para inferencia individual en precisión completa.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en GPUs de 8-12 GB requiere cuantización.
- Opciones de despliegue: transformers (librería declarada en el Hub); vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint, aunque al ser un modelo Qwen3 estándar deberían ser compatibles con conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: la evaluación oficial requiere además cargar `skill_graphs.tar.gz` junto con los pesos, lo que añade un paso de carga de grafos no estándar en los servidores de inferencia habituales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen3-4B-Instruct-2507 ALFWorld GRPO (este) | 4,4 B | no disponible | 77,6 ± 2,3 % | MIT | Hugging Face |
| G-Skill Qwen3-4B-Instruct-2507 ALFWorld GraphGPO | 4,4 B | no disponible | no disponible | MIT | Hugging Face |
| G-Skill Qwen2.5-3B-Instruct ALFWorld GRPO | 3 B (aprox.) | no disponible | no disponible | MIT | Hugging Face |
| G-Skill Qwen2.5-3B-Instruct ALFWorld GraphGPO | 3 B (aprox.) | no disponible | no disponible | MIT | Hugging Face |

Los tres alternativos pertenecen al mismo proyecto G-Skill y comparten la misma metodología de grafos de habilidades; la diferencia está en el backbone (Qwen3-4B frente a Qwen2.5-3B) y en el algoritmo de RL (GRPO frente a GraphGPO). No se dispone de resultados numéricos de los alternativos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste GRPO está orientado a ALFWorld; fuera de ese dominio el rendimiento puede degradarse respecto al modelo base Qwen3-4B-Instruct-2507.
- Dependencia de artefactos externos: la evaluación y el uso previsto requieren cargar `skill_graphs.tar.gz` junto con los pesos; sin los grafos, el comportamiento del agente no está garantizado.
- Tarea "Look" con rendimiento bajo: 49,2 % frente a más del 80 % en Pick y Clean, lo que indica debilidad en tareas de exploración/examinación.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4,4 B, es esperable una tasa de alucinación mayor que en modelos de mayor tamaño.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: no disponibles; el modelo base Qwen3 es multilingüe, pero el ajuste GRPO en ALFWorld (entorno en inglés) puede sesgar las respuestas hacia el inglés.
- Licencia MIT: permite uso comercial, pero no se documentan restricciones adicionales del proyecto G-Skill ni de los grafos de habilidades.
- Checkpoint de investigación: es el paso 140 de un entrenamiento de RL, no un modelo de producción; no se documentan pruebas de robustez, seguridad ni estabilidad a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
- Modelo relacionado (Qwen2.5-3B, ALFWorld, GRPO): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO
- Modelo relacionado (Qwen2.5-3B, ALFWorld, GraphGPO): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Modelo relacionado (Qwen3-4B, ALFWorld, GraphGPO): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
