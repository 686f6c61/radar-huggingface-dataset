# Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO

## Resumen

G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO es un checkpoint de política (paso 140) entrenado con el método G-Skill (GraphGPO) sobre el entorno WebShop, partiendo del modelo base Qwen/Qwen2.5-3B-Instruct. Lo publica el autor Marquis03 en el marco del proyecto G-Skill, asociado al artículo "G-Skill: Graph-Grounded Skill Evolution for Agentic Reinforcement Learning" (arXiv:2611.36935) y al repositorio XMUDeepLIT/G-Skill. El modelo resuelve una tarea concreta: actuar como agente de compra en el benchmark WebShop mediante razonamiento multi-paso y uso de herramientas.

El checkpoint incluye no solo los pesos en safetensors, sino también un banco de grafos de habilidades congelado (`skill_graphs.tar.gz`) con 2083 grafos de tareas persistentes en el paso 140. El entrenamiento combina GraphGPO con G-Skill: 140 pasos, 16 tareas por lote y 8 rollouts por tarea. Con 3.397.103.616 parámetros (~3,4B) y una licencia MIT, es un modelo pequeño orientado a investigación en RL agéntico y despliegue en hardware modesto.

Su relevancia actual radica en que demuestra que un modelo de 3B puede alcanzar un rendimiento alto en WebShop (Score 97,0 ± 1,1 y Success 92,8 ± 1,4% en evaluación de 5 semillas) cuando se le dota de memoria estructurada en forma de grafos de habilidades, en lugar de depender únicamente del escalado de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 (~3,4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 6,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de ~3,4B parámetros. Sobre esa base se aplica un ajuste con refuerzo agéntico (agentic RL) usando el backend GraphGPO junto con el mecanismo G-Skill. El entrenamiento se ejecutó durante 140 pasos, con 16 tareas por lote y 8 rollouts por tarea, en el entorno WebShop.

La innovación técnica principal es el uso de un banco de habilidades persistente y congelado en forma de grafos de tareas (`skill_graphs.tar.gz`, 2083 grafos en el paso 140), que el agente consulta durante la evaluación. La evaluación se realiza con un evaluador de 5 semillas del repositorio G-Skill, cargando directamente el archivo de grafos sin extracción manual. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a agentes.
- Actuación como agente de compra en el entorno WebShop: interpretación de instrucciones de usuario y ejecución de acciones sobre el entorno.
- Uso de memoria estructurada mediante grafos de habilidades persistentes (G-Skill).
- Razonamiento agéntico con refuerzo (GraphGPO) para planificación de tareas secuenciales.
- Capacidades heredadas del modelo base Qwen2.5-3B-Instruct (generación de texto, código, matemáticas básicas y multilingüismo), aunque no se documentan específicamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este checkpoint.
- Capacidades de visión o audio: no disponibles; es un modelo de texto.

## Casos de uso

- Investigación en RL agéntico: reproducir y extender el método G-Skill/GraphGPO sobre WebShop usando el checkpoint y los grafos de habilidades publicados, comparando con las variantes GRPO del mismo autor.
- Evaluación de agentes de compra: desplegar el modelo como política en el benchmark WebShop para medir Score y Success con el evaluador de 5 semillas del repositorio G-Skill.
- Prototipado de sistemas de recomendación conversacional: el modelo puede interpretar peticiones de compra y ejecutar acciones secuenciales de búsqueda y selección en catálogos simulados.
- Estudio de memoria estructurada en agentes: analizar cómo los grafos de habilidades persistentes (2083 grafos en el paso 140) mejoran la generalización frente a políticas sin memoria externa.
- Base para fine-tuning específico de dominio: al ser un modelo de 3,4B con licencia MIT, sirve como punto de partida para ajustar agentes de tareas secuenciales en entornos propios.
- Despliegue en hardware modesto para demos de agentes: su tamaño permite ejecutar inferencia en GPU de consumo, útil para demostraciones interactivas de agentes de compra.
- Comparación de métodos de RL: usar este checkpoint junto a las variantes ALFWorld y GRPO del mismo autor para aislar el efecto de GraphGPO frente a GRPO.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| WebShop | Score | 97,0 ± 1,1 | Evaluación de 5 semillas, paso 140 |
| WebShop | Success | 92,8 ± 1,4% | Evaluación de 5 semillas, paso 140 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7 GB solo para pesos, más overhead de contexto y activaciones (del orden de 8-10 GB en total).
- VRAM estimada con cuantización de 8 bits: alrededor de 4 GB; con 4 bits: alrededor de 2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada en el Hub); el flujo de evaluación oficial usa el repositorio G-Skill con el script `eval_webshop.sh`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen2.5-3B WebShop GraphGPO (este) | ~3,4B | no disponible | Score 97,0 ± 1,1; Success 92,8 ± 1,4% | MIT | Hugging Face |
| G-Skill Qwen2.5-3B WebShop GRPO | ~3,4B | no disponible | no disponible en esta ficha | MIT | Hugging Face (Marquis03) |
| G-Skill Qwen3-4B WebShop GraphGPO | ~4B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (Marquis03) |
| Qwen2.5-3B-Instruct (base) | ~3,4B | no disponible | no disponible (no entrenado para WebShop) | no disponible | Hugging Face (Qwen) |

La comparativa directa más relevante es con la variante GRPO del mismo backbone y benchmark, que permite aislar el efecto de GraphGPO frente a GRPO. No se dispone de cifras de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está especializado en el entorno WebShop; su rendimiento fuera de ese dominio no está documentado y probablemente sea inferior al del modelo base.
- Requiere el archivo `skill_graphs.tar.gz` y el flujo de evaluación del repositorio G-Skill para reproducir los resultados; no es un modelo de propósito general listo para uso directo.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar de Qwen2.5-3B-Instruct, puede arrastrar los sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de agente, las acciones incorrectas sobre el entorno pueden degradar el éxito.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que conviene verificar antes de producción.
- Es un checkpoint intermedio (paso 140) de un proceso de RL; no se documenta estabilidad ni convergencia más allá de ese paso.
- No se documentan métodos de cuantización ni soporte para motores de inferencia de alto rendimiento como vLLM o TGI.

## Enlaces

- Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Variante GRPO WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO
- Variante GraphGPO ALFWorld: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Variante GRPO ALFWorld: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
