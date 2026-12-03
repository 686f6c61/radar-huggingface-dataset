# Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO

## Resumen

G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO es un checkpoint de politica (step 140) entrenado mediante aprendizaje por refuerzo agéntico sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Lo desarrolla el grupo XMUDeepLIT (Universidad de Xiamen) en el marco del trabajo G-Skill, que propone una evolución de habilidades anclada a grafos (graph-grounded skill evolution) para RL agéntico, y se publica bajo el identificador de autor Marquis03 en Hugging Face. El modelo está especializado en el entorno WebShop, un benchmark de compra electrónica simulada en el que un agente debe navegar un catálogo, buscar productos y completar pedidos siguiendo instrucciones en lenguaje natural.

El checkpoint incorpora no solo los pesos safetensors, sino también un banco de habilidades congelado (`skill_graphs.tar.gz`) compuesto por 2083 grafos de tareas persistentes en el paso 140. Este artefacto es parte integral del método: el agente consulta y reutiliza grafos de habilidades previamente aprendidos para resolver tareas nuevas, lo que explica su rendimiento reportado de 97,0 ± 1,1 en WebShop Score y 92,8 ± 1,4 % de éxito en una evaluación de 5 semillas.

Es relevante ahora porque ejemplifica una línea de investigación activa: aplicar RL con recompensas verificables y memoria estructurada (grafos de habilidades) a agentes que operan en entornos con herramientas, en lugar de limitarse a la generación de texto. Con solo 3.397 millones de parámetros demuestra que un modelo pequeño, bien entrenado y con un banco de habilidades adecuado, puede alcanzar cotas altas en tareas agénticas específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; el modelo base admite cuantizaciones estandar de la familia Qwen2) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (mas `skill_graphs.tar.gz` con 2083 grafos de tareas) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atención por ventanas deslizantes combinada con atención completa en algunas capas, normalización RMSNorm y activación SwiGLU, con 3.397 millones de parámetros. Sobre esta base, el entrenamiento realizado por el equipo de G-Skill no modifica la arquitectura, sino que ajusta la política mediante RL agéntico con el backend GraphGPO (Graph-Grounded Policy Optimization), una variante de optimización de política con grupo de rollouts (estilo GRPO) que incorpora información de grafos de habilidades en el proceso de optimización.

El entrenamiento se ejecutó durante 140 pasos, con 16 tareas por lote y 8 rollouts por tarea, en el entorno WebShop. La innovación destacable es el banco de habilidades persistente y congelado: en el paso 140 se consolidaron 2083 grafos de tareas que el agente puede reutilizar, y el checkpoint se distribuye junto con ese banco (`skill_graphs.tar.gz`) para que la evaluación reproduzca exactamente las condiciones de entrenamiento. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá del propio entorno WebShop; el paper asociado (arXiv:2611.36935) es la referencia para esos detalles.

## Capacidades

- Generación de texto conversacional en inglés (idioma del entorno WebShop), heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento agéntico multi-paso: planificación, selección de acciones y ejecución de secuencias de búsqueda y compra en entornos web simulados.
- Interacción con herramientas y acciones estructuradas propias de WebShop (búsqueda, clic en resultados, selección de opciones de producto, finalización de compra).
- Reutilización de habilidades mediante grafos de tareas persistentes: el agente consulta el banco de 2083 grafos para guiar la resolución de tareas nuevas.
- Seguimiento de instrucciones en lenguaje natural para objetivos de compra (producto, atributos, presupuesto).
- No se documentan capacidades de visión, audio, tool calling genérico ni modo thinking en la información disponible; el alcance es específico del benchmark WebShop.

## Casos de uso

- Investigación en RL agéntico: servir como checkpoint de referencia para reproducir y comparar métodos de optimización de política (GraphGPO frente a GRPO) en WebShop, usando el evaluador de 5 semillas del repositorio G-Skill.
- Agentes de compra electrónica simulada: entrenar y evaluar asistentes que navegan catálogos, comparan productos y completan pedidos bajo restricciones de atributos y presupuesto, un escenario directamente transferible a asistentes de comercio reales.
- Estudio de memoria estructurada en agentes: analizar cómo el banco de grafos de habilidades (2083 grafos) mejora la generalización frente a políticas sin memoria, aislando la contribución del componente de grafos.
- Generación de datos sintéticos de trayectorias: usar el modelo como política para producir rollouts de interacción en WebShop que alimenten posteriores fases de SFT o RL, tal como se hizo con el dataset WebShop SFT de 2553 ejemplos.
- Baseline para comparativas de modelos pequeños en tareas agénticas: con 3.397 M de parámetros y licencia MIT, es un punto de partida económico para medir la brecha frente a modelos mayores (Qwen3-4B) en el mismo entorno.
- Prototipado de asistentes de atención al cliente con flujos guiados: adaptar el patrón de grafos de habilidades a dominios con procedimientos repetibles (devoluciones, seguimiento de pedidos) donde la reutilización de planes reduce errores.
- Docencia y demostraciones: ilustrar de forma reproducible el ciclo completo de RL agéntico (entorno, recompensa, banco de habilidades, evaluación multi-semilla) con un modelo que cabe en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WebShop Score (5 semillas) | 97,0 ± 1,1 |
| WebShop Success rate (5 semillas) | 92,8 ± 1,4 % |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este checkpoint. Las cifras anteriores corresponden exclusivamente al entorno WebShop y al protocolo de evaluación del repositorio G-Skill.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7 GB solo para pesos (3.397 M de parámetros), más overhead de activaciones y KV cache; el repositorio ocupa 6,8 GB.
- En cuantización de 8 bits, aproximadamente 3,5-4 GB de VRAM; en 4 bits, alrededor de 2-2,5 GB (estimaciones según el tamaño de parámetros; no publicadas por el autor).
- GPU recomendadas: A100 o H100 para evaluación multi-semilla en paralelo; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16; GPU de consumo con 8 GB o más para cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB usando cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y herramientas compatibles con safetensors de la familia Qwen2 como vLLM o llama.cpp tras conversión a GGUF. La evaluación oficial requiere además cargar `skill_graphs.tar.gz` con el script `recipe/g_skill/scripts/eval_webshop.sh`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Benchmark | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen2.5-3B WebShop GraphGPO (este) | 3.397 M | WebShop Score 97,0 ± 1,1; Success 92,8 ± 1,4 % | GraphGPO + banco de grafos | MIT | Hugging Face, 332 descargas |
| G-Skill Qwen2.5-3B WebShop GRPO | 3.397 M | no disponible en la informacion proporcionada | GRPO | MIT | Hugging Face (Marquis03) |
| G-Skill Qwen3-4B WebShop GraphGPO | no disponible | no disponible en la informacion proporcionada | GraphGPO | no disponible | Hugging Face (Marquis03) |
| G-Skill Qwen2.5-3B ALFWorld GraphGPO | 3.397 M | no disponible en la informacion proporcionada (entorno ALFWorld) | GraphGPO | MIT | Hugging Face (Marquis03) |

La comparativa directa con modelos generalistas de tamaño similar (por ejemplo, Qwen2.5-3B-Instruct sin ajuste agéntico) no está disponible en la información proporcionada; las cifras de WebShop de este checkpoint no son comparables con benchmarks de conocimiento general.

## Limitaciones y advertencias

- Especialización estrecha: el entrenamiento se limita al entorno WebShop; el rendimiento fuera de ese dominio no está validado y probablemente degrade respecto al modelo base.
- Dependencia del banco de habilidades: el rendimiento reportado asume la carga conjunta de `skill_graphs.tar.gz`; usar solo los pesos safetensors sin los grafos puede producir resultados muy inferiores a los publicados.
- Sesgos: no documentados en la información disponible; al derivar de Qwen2.5-3B-Instruct hereda los sesgos del corpus de entrenamiento original, que el autor no detalla.
- Riesgo de alucinación: en tareas de compra simulada el agente puede inventar productos o atributos no presentes en el catálogo; el protocolo de evaluación mitiga parte de esto, pero no se cuantifica la tasa de alucinación.
- Idiomas: la model card no declara idiomas soportados; el entorno WebShop opera en inglés y el ajuste RL se realizó sobre ese idioma.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía alguna; conviene revisar la licencia del modelo base Qwen2.5-3B-Instruct (Apache 2.0) para obligaciones adicionales de atribución.
- Reproducibilidad: las cifras de 5 semillas provienen del evaluador propio del repositorio G-Skill; no hay verificación independiente publicada en la información disponible.
- Madurez: 332 descargas y 1 like indican adopción baja; el checkpoint corresponde al paso 140 de un entrenamiento corto, sin información sobre estabilidad a pasos posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO
- Paper (arXiv:2611.36935): https://arxiv.org/abs/2611.36935
- Repositorio GitHub G-Skill: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Checkpoint relacionado (WebShop GRPO): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO
- Checkpoint relacionado (ALFWorld GraphGPO): https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GraphGPO
- Checkpoint relacionado (Qwen3-4B WebShop GraphGPO): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
- Dataset WebShop SFT: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
