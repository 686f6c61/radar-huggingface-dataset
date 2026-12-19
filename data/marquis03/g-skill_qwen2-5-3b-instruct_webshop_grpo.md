# Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO

## Resumen

G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO es un checkpoint de politica (step 140) publicado por Marquis03 para el metodo G-Skill, un enfoque de aprendizaje por refuerzo agentico que combina GRPO con grafos de habilidades persistentes ("skill graphs"). El modelo parte de Qwen/Qwen2.5-3B-Instruct y se ha entrenado especificamente sobre el entorno WebShop, un benchmark de compras online donde un agente debe navegar un catalogo, buscar productos y completar pedidos mediante acciones textuales.

Junto con los pesos safetensors, el repositorio incluye `skill_graphs.tar.gz`, un banco congelado de 2083 grafos de tareas persistentes generados en el paso 140. El modelo reporta una puntuacion WebShop de 92.6 ± 2.0 y una tasa de exito de 89.4 ± 2.0% en evaluacion con 5 semillas. Es relevante porque muestra como un modelo de solo 3.4B parametros puede alcanzar rendimiento alto en tareas agenticas de horizonte largo cuando se combina RL con memoria estructurada de habilidades, en lugar de escalar el tamano del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 (3,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 decoder-only de Qwen2.5-3B-Instruct, con 3,4B parametros densos. El ajuste se realiza con GRPO (Group Relative Policy Optimization) combinado con G-Skill, un mecanismo que mantiene un banco de grafos de habilidades congelados que el agente consulta durante la resolucion de tareas. El entrenamiento se ejecuto durante 140 pasos con 16 tareas por batch y 8 rollouts por tarea sobre el entorno WebShop.

El banco de habilidades resultante contiene 2083 grafos de tareas persistentes en el paso 140 y se distribuye como archivo `skill_graphs.tar.gz` junto a los pesos. La innovacion principal es el acoplamiento entre la politica RL y una memoria estructurada en forma de grafo que evoluciona durante el entrenamiento y se congela para evaluacion e inferencia, lo que reduce la necesidad de reexplorar subobjetivos ya aprendidos en cada episodio.

## Capacidades

- Generacion de texto orientada a decisiones agenticas en entornos interactivos.
- Planificacion multi-paso y razonamiento secuencial para tareas de horizonte largo (navegacion de catalogo, busqueda, seleccion y compra).
- Ejecucion de acciones en el entorno WebShop mediante comandos textuales (search, click, buy).
- Uso de grafos de habilidades persistentes como memoria estructurada para reutilizar subrutinas aprendidas.
- Capacidad multilingue: no disponible en la informacion proporcionada (heredada potencialmente del modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agentes de compra automatizada en entornos simulados: el modelo puede ejecutar la politica completa de WebShop (buscar, filtrar, comparar y comprar) apoyandose en los grafos de habilidades para reducir pasos redundantes.
- Investigacion en RL agentico: sirve como checkpoint de referencia para reproducir resultados de G-Skill con GRPO en WebShop y comparar contra variantes GraphGPO.
- Desarrollo de memoria estructurada para agentes: los 2083 grafos congelados permiten estudiar como la representacion en grafo afecta la generalizacion a tareas nuevas.
- Evaluacion de metodos de RL sobre modelos pequenos: con 3,4B parametros es viable ejecutar barridos de semillas y ablaciones en una sola GPU consumer.
- Base para fine-tuning en dominios de comercio electronico real: el comportamiento aprendido de busqueda y seleccion puede transferirse con SFT adicional a catalogos propios.
- Benchmarking de eficiencia en agentes: util para medir la relacion entre tamano del modelo (3,4B) y rendimiento agentico (89,4% de exito) frente a modelos mayores.
- Prototipado de pipelines de evaluacion agentica: el script `eval_webshop.sh` del repositorio G-Skill permite integrar el checkpoint en flujos de evaluacion reproducibles.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (5 semillas) | Score | 92.6 ± 2.0 |
| WebShop (5 semillas) | Success rate | 89.4 ± 2.0% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 7 GB para pesos (3,4B parametros) mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5 GB (estimaciones basadas en el tamano de parametros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada en el Hub); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion proporcionada, aunque el formato safetensors es compatible con vLLM y TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el checkpoint requiere cargar tambien `skill_graphs.tar.gz` para reproducir la evaluacion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen2.5-3B WebShop GRPO (este) | 3,4B | No disponible | Score 92,6; exito 89,4% | MIT | Hugging Face |
| G-Skill Qwen3-4B-2507 WebShop GRPO | ~4B | No disponible | No disponible en la informacion | MIT (segun repositorio) | Hugging Face |
| G-Skill Qwen2.5-3B ALFWorld GRPO | 3,4B | No disponible | No aplica (ALFWorld) | MIT | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,4B | No disponible | No disponible | Apache 2.0 (modelo base) | Hugging Face |

La comparativa directa con otros metodos de RL agentico sobre WebShop no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en WebShop: su rendimiento fuera de ese entorno no esta documentado y probablemente sea inferior al del modelo base en tareas generales.
- Requiere el archivo `skill_graphs.tar.gz` para la evaluacion oficial; usar solo los pesos sin los grafos puede degradar el rendimiento reportado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- Riesgo de alucinacion en acciones no validas del entorno: no se reportan tasas de acciones invalidas.
- Idiomas soportados no documentados; el entrenamiento en WebShop es en ingles, por lo que el comportamiento en castellano no esta verificado.
- Licencia MIT en el checkpoint, pero el modelo base Qwen2.5-3B-Instruct tiene su propia licencia (Apache 2.0) que conviene revisar para uso comercial.
- Checkpoint intermedio (step 140) de un proceso de investigacion: no hay garantia de estabilidad ni de soporte a largo plazo.
- No se han publicado datos de latencia, throughput ni requisitos de hardware oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GRPO
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Pagina del proyecto: https://xmudeeplit.github.io/G-Skill/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Variante ALFWorld GRPO: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_ALFWorld_GRPO
- Variante WebShop GraphGPO: https://huggingface.co/Marquis03/G-Skill_Qwen2.5-3B-Instruct_WebShop_GraphGPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
