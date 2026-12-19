# Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO

## Resumen

G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO es un checkpoint de investigacion publicado por el usuario Marquis03 (proyecto G-Skill, XMUDeepLIT) que aplica aprendizaje por refuerzo con GRPO sobre el modelo Qwen3-4B-Instruct-2507, partiendo de un checkpoint previo afinado con SFT en el entorno WebShop. El resultado es una politica de agente especializada en tareas de compra web simulada (navegacion, busqueda de productos, seleccion y compra), evaluada con un banco de grafos de habilidades persistentes (`skill_graphs.tar.gz`, 2083 grafos en el paso 140).

El modelo tiene 4.411.424.256 parametros en pesos safetensors (8,8 GB de repositorio) y se distribuye bajo licencia MIT, lo que facilita su reutilizacion en investigacion y prototipos. Su relevancia radica en que demuestra una receta concreta de RL agente sobre un backbone de 4B (GRPO con grafos de habilidades congelados) con resultados reportados de 86,7 ± 1,5 de WebShop Score y 74,7 ± 2,8 % de exito en evaluacion de 5 semillas.

No es un modelo de proposito general: es un artefacto de investigacion orientado a reproducir y extender el metodo G-Skill en el benchmark WebShop, no un asistente conversacional listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3-4B-Instruct-2507; detalles internos no disponibles) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (mas `skill_graphs.tar.gz`) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del backbone Qwen3-4B-Instruct-2507 (transformer denso de ~4,4B parametros) y anade un proceso de RL agente en dos fases: primero un SFT sobre 2.553 ejemplos de WebShop en formato Alpaca JSON (`Marquis03/G-Skill_WebShop_SFT_Data`), y despues GRPO con el metodo G-Skill durante 140 pasos de entrenamiento, con 16 tareas por lote y 8 rollouts por tarea. El entrenamiento produce ademas un banco congelado de grafos de habilidades persistentes (`skill_graphs.tar.gz`, 2083 grafos de tarea en el paso 140) que se carga junto con los pesos para la evaluacion.

La innovacion tecnica destacable es el uso de grafos de habilidades persistentes como memoria estructurada durante el RL: el agente reutiliza trayectorias y habilidades entre tareas en lugar de aprender cada tarea desde cero. El backend de RL es GRPO (Group Relative Policy Optimization), una variante de policy gradient sin critic que estima ventajas relativas dentro de un grupo de rollouts. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset mas alla del SFT, ni si hubo etapas adicionales de DPO o RLHF.

## Capacidades

- Generacion de texto y razonamiento orientado a agentes en entornos simulados de compra web (WebShop).
- Navegacion multi-paso: busqueda de productos, seleccion de opciones, compra y verificacion de objetivos.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada; el modelo esta entrenado para interactuar con el entorno WebShop mediante acciones, no para APIs genericas.
- Razonamiento multi-paso y toma de decisiones secuencial: si, es el nucleo del entrenamiento (GRPO con rollouts de 8 por tarea).
- Capacidades multilingues: no disponible; no se declaran idiomas en el repositorio.
- Capacidades especiales: uso de grafos de habilidades persistentes (`skill_graphs.tar.gz`) para reutilizar conocimiento entre tareas; no se menciona modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de experimentos G-Skill: cargar el checkpoint y `skill_graphs.tar.gz` con el script `recipe/g_skill/scripts/eval_webshop.sh` del repositorio XMUDeepLIT/G-Skill para validar los resultados reportados (86,7 ± 1,5 de score, 74,7 ± 2,8 % de exito en 5 semillas).
- Investigacion en RL agente: usar este checkpoint como linea base GRPO frente a la variante GraphGPO del mismo backbone (`Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO`) para comparar algoritmos de optimizacion de politica en WebShop.
- Estudio de grafos de habilidades: analizar los 2083 grafos congelados del paso 140 para entender que habilidades se consolidan y como se reutilizan entre tareas de compra.
- Prototipado de agentes de compra simulada: integrar el modelo en un entorno WebShop local para experimentar con politicas de navegacion y seleccion de productos antes de trasladar la receta a dominios reales.
- Ablaciones de SFT frente a RL: comparar este checkpoint con el SFT previo (`Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT`) para medir la contribucion del GRPO sobre el rendimiento en WebShop.
- Base para transferencia a otros dominios agente: partir de este backbone ajustado y aplicar la misma receta GRPO + grafos de habilidades en entornos como ALFWorld (existen checkpoints hermanos para ese benchmark).
- Evaluacion academica de metodos de memoria estructurada: usar el par de checkpoints GRPO/GraphGPO como evidencia empirica en articulos sobre evolucion de habilidades en RL agente.

## Benchmarks y rendimiento

| Metrica | Valor (5 semillas) |
|---|---|
| WebShop Score | 86,7 ± 1,5 |
| WebShop Success | 74,7 ± 2,8 % |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con modelos de referencia en WebShop.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,4B parametros en safetensors (fp16/bf16) el peso ocupa ~8,8 GB, por lo que se necesita al menos ~10-12 GB de VRAM para inferencia sin cuantizar.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPUs consumer de gama alta (RTX 4090, 24 GB) y en A100/H100 para evaluacion por lotes.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090 y GPUs con >=12 GB, aunque no se confirma en la documentacion.
- Opciones de despliegue: el repositorio usa `transformers` y el script de evaluacion del proyecto G-Skill; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Benchmark | Backend RL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen3-4B WebShop GRPO (este) | Qwen3-4B-Instruct-2507 | WebShop | GRPO | MIT | Hugging Face |
| G-Skill Qwen3-4B WebShop GraphGPO | Qwen3-4B-Instruct-2507 | WebShop | GraphGPO | MIT | Hugging Face |
| G-Skill Qwen2.5-3B WebShop GRPO | Qwen2.5-3B-Instruct | WebShop | GRPO | MIT | Hugging Face |
| G-Skill Qwen3-4B ALFWorld GRPO | Qwen3-4B-Instruct-2507 | ALFWorld | GRPO | MIT | Hugging Face |

No se dispone de datos numericos comparativos entre estas variantes en la informacion proporcionada, salvo los resultados del checkpoint actual. No se identifican modelos externos comparables en la misma categoria (agentes WebShop con RL) dentro de la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigacion especializado en WebShop; su rendimiento fuera de ese entorno no esta documentado y previsiblemente sera pobre como asistente general.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; en entornos agente el riesgo se traslada a acciones erroneas sobre el entorno simulado.
- Limitaciones de contexto o idioma: la longitud de contexto no esta declarada y no se especifican idiomas soportados.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo depende del backbone Qwen3-4B-Instruct-2507, cuyos terminos deben respetarse adicionalmente.
- Caveat de produccion: requiere cargar `skill_graphs.tar.gz` junto con los pesos para reproducir la evaluacion; sin ese artefacto el comportamiento del agente puede degradarse.
- El checkpoint corresponde al paso 140 de GRPO; no se documenta si es el mejor paso ni su curva de entrenamiento.
- El repositorio tiene 432 descargas y 1 like en el momento de la consulta, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Project page: https://xmudeeplit.github.io/G-Skill/
- Checkpoint SFT previo: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT
- Variante GraphGPO WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
