# Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GRPO

## Resumen

G-Skill Qwen3-4B-Instruct-2507 ALFWorld GRPO es un checkpoint de política (step 140) resultante de aplicar aprendizaje por refuerzo con GRPO sobre el modelo Qwen3-4B-Instruct-2507, dentro del marco G-Skill propuesto por el grupo XMUDeepLIT. El modelo está especializado en tareas de agente embodied en el entorno ALFWorld, donde un agente debe navegar por escenarios domésticos simulados y ejecutar acciones textuales para completar objetivos (recoger, limpiar, enfriar, calentar, examinar objetos). No es un modelo de propósito general: es un artefacto de investigación que acompaña a un paper y a un repositorio de evaluación.

La innovación principal del trabajo es el concepto de "skill graphs" persistentes: un banco congelado de 1668 grafos de tareas que actúan como memoria estructurada de habilidades reutilizables durante el entrenamiento y la evaluación. El checkpoint se distribuye junto con el archivo `skill_graphs.tar.gz`, que el evaluador carga directamente sin extracción manual. El modelo base Qwen3-4B-Instruct-2507 aporta la capacidad de generación de texto y seguimiento de instrucciones; el entrenamiento GRPO lo adapta al formato de acciones y observaciones de ALFWorld.

Con 4.411.424.256 parámetros y licencia MIT, el interés del modelo es doble: por un lado, ofrece un punto de partida reproducible para investigar RL agéntico con grafos de habilidades; por otro, demuestra que un modelo de 4B puede alcanzar un 77,6 ± 2,3 % de éxito agregado en ALFWorld tras solo 140 pasos de entrenamiento. Es relevante ahora porque el entrenamiento de agentes con RL sobre entornos textuales es una línea activa, y este checkpoint permite reproducir y comparar métodos (GRPO frente a GraphGPO) sin reentrenar desde cero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parámetros totales | 4.411.424.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Benchmark de entrenamiento | ALFWorld |
| Backend de RL | GRPO + G-Skill |
| Pasos de entrenamiento | 140 (16 tareas por lote, 8 rollouts por tarea) |
| Banco de habilidades | skill_graphs.tar.gz (1668 grafos persistentes en el step 140) |
| Tamaño del repositorio | 8,8 GB |
| Descargas | 335 |
| Likes | 1 |
| Creado | 2026-11-26 |
| Actualizado | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 del backbone Qwen3-4B-Instruct-2507, un transformer decoder-only con atención causal estándar. Sobre esa base, el entrenamiento consiste en un ajuste con GRPO (Group Relative Policy Optimization) durante 140 pasos, con un lote de 16 tareas y 8 rollouts por tarea. La recompensa proviene del entorno ALFWorld, que evalúa si el agente completa el objetivo de la tarea mediante acciones textuales válidas. No se documentan en la model card detalles sobre número de tokens de entrenamiento, composición del dataset ni fases de SFT previas específicas para este checkpoint.

La contribución técnica diferenciadora es el mecanismo G-Skill: un banco de grafos de habilidades congelado que se construye durante el entrenamiento y se reutiliza en evaluación. Cada grafo representa una tarea persistente con sus dependencias de acciones, y el agente consulta ese banco para guiar su política. El checkpoint se publica junto con el archivo de grafos (1668 grafos en el step 140), lo que permite al evaluador cargar el estado completo sin reconstruirlo. El trabajo relacionado incluye una variante GraphGPO, que sustituye GRPO por un esquema de optimización basado en grafos, lo que sugiere que el banco de habilidades es un componente central del método y no un simple artefacto auxiliar.

## Capacidades

- Generación de texto y seguimiento de instrucciones, heredadas del backbone Qwen3-4B-Instruct-2507.
- Ejecución de acciones textuales en entornos de agente tipo ALFWorld (ir a, coger, limpiar, calentar, enfriar, examinar, abrir, cerrar).
- Razonamiento multi-paso orientado a objetivos dentro de un episodio de tarea.
- Uso de un banco de grafos de habilidades persistente para guiar la política en tareas conocidas.
- Evaluación reproducible mediante el script `eval_alfworld.sh` del repositorio G-Skill.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de RL agéntico: el checkpoint y los grafos permiten replicar el resultado de 77,6 ± 2,3 % en ALFWorld con el evaluador de 5 semillas del repositorio, sin reentrenar desde cero.
- Investigación comparativa de algoritmos de RL: sirve como referencia GRPO frente a la variante GraphGPO publicada por el mismo autor, aislando el efecto del esquema de optimización sobre el mismo backbone y benchmark.
- Estudio de memoria estructurada en agentes: el banco de 1668 grafos permite analizar cómo la reutilización de habilidades afecta a la tasa de éxito por tipo de tarea (Pick, Clean, Cool, Look, Heat, Pick2).
- Desarrollo de agentes domésticos simulados: el modelo puede integrarse en pipelines de investigación sobre planificación en entornos tipo ALFWorld para probar variantes de prompt, decodificación o currículos de tareas.
- Evaluación de robustez por semilla: al publicarse el resultado con desviación típica sobre 5 semillas, es adecuado para estudiar varianza de políticas entrenadas con RL en entornos textuales.
- Base para fine-tuning específico de dominio: al estar bajo licencia MIT y con pesos safetensors, puede servir como inicialización para otras tareas agénticas textuales con formato de acciones similar.
- Docencia y divulgación: ejemplo compacto (4B) y reproducible de un ciclo completo de RL con recompensa de entorno, útil en cursos de agentes y aprendizaje por refuerzo.

## Benchmarks y rendimiento

Resultados publicados en la model card para ALFWorld (evaluación de 5 semillas, step 140):

| Tarea | Tasa de éxito |
|---|---|
| Pick | 89,1 % |
| Clean | 83,7 % |
| Cool | 76,0 % |
| Look | 49,2 % |
| Heat | 73,8 % |
| Pick2 | 73,3 % |
| **All** | **77,6 ± 2,3 %** |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 9 GB solo para pesos (4,41B parámetros), más overhead de activaciones y caché KV; presupuesto práctico de 12-16 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB de pesos; en 4 bits, alrededor de 3 GB, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala con múltiples semillas; RTX 4090 o RTX 3090 suficientes para inferencia en BF16 de un solo episodio.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en GPUs de 12 GB requiere cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; el flujo de evaluación oficial usa el repositorio G-Skill con `eval_alfworld.sh`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Benchmark | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen3-4B ALFWorld GRPO (este) | 4,41B | ALFWorld | 77,6 ± 2,3 % (All) | MIT | Hugging Face |
| G-Skill Qwen3-4B ALFWorld GraphGPO | 4,41B (backbone) | ALFWorld | no disponible en la información | MIT | Hugging Face |
| G-Skill Qwen2.5-3B ALFWorld GRPO | ~3B (backbone) | ALFWorld | no disponible en la información | MIT | Hugging Face |
| G-Skill Qwen2.5-3B ALFWorld GraphGPO | ~3B (backbone) | ALFWorld | no disponible en la información | MIT | Hugging Face |

No se dispone de resultados numéricos de los modelos comparables en la información proporcionada; la comparativa se limita a backbone, benchmark y licencia.

## Limitaciones y advertencias

- Modelo de investigación especializado: su rendimiento fuera de ALFWorld no está caracterizado y probablemente degrade el comportamiento conversacional general del backbone.
- La tarea "Look" obtiene solo un 49,2 % de éxito, muy por debajo del resto; no es adecuado para escenarios que requieran exploración exhaustiva.
- Requiere el archivo `skill_graphs.tar.gz` para la evaluación oficial; usar solo los pesos sin los grafos no reproduce el resultado publicado.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3, puede heredar sesgos del corpus de preentrenamiento del backbone.
- Riesgo de alucinación: presente en cualquier modelo generativo; en entornos agénticos se traduce en acciones inválidas o planes incoherentes.
- Idiomas soportados no declarados; el entrenamiento se realiza sobre observaciones en inglés de ALFWorld, por lo que el uso en castellano no está validado.
- Longitud de contexto no especificada en la ficha; no asumir la ventana del backbone sin verificación.
- Licencia MIT permite uso comercial, pero el modelo está pensado para investigación; no hay garantías de idoneidad para producción.
- No se publican variantes cuantizadas oficiales (GGUF, AWQ, GPTQ); la cuantización casera puede alterar el comportamiento de la política.
- El checkpoint corresponde al step 140; no se documenta la curva de entrenamiento ni el criterio de selección frente a otros pasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GRPO
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio G-Skill: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante GraphGPO (Qwen3-4B, ALFWorld): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO
- Variante GRPO (Qwen2.5-3B, ALFWorld): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO
- Variante GraphGPO (Qwen2.5-3B, ALFWorld): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Variante GRPO (Qwen2.5-3B, WebShop): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO
- Variante GraphGPO (Qwen2.5-3B, WebShop): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Checkpoint SFT WebShop (Qwen3-4B): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT
- Variante GRPO (Qwen3-4B, WebShop): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Variante GraphGPO (Qwen3-4B, WebShop): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
