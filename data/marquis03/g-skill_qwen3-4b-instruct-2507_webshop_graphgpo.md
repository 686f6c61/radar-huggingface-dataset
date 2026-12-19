# Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO

## Resumen

G-Skill Qwen3-4B-Instruct-2507 WebShop GraphGPO es un checkpoint de politica (step 140) resultante del entrenamiento con refuerzo sobre el entorno interactivo WebShop, una tarea de compra en linea simulada en la que el agente debe navegar un catalogo, buscar productos y completar pedidos a partir de una instruccion en lenguaje natural. Lo desarrolla Marquis03 dentro del proyecto G-Skill (XMUDeepLIT) y parte del modelo base afinado Qwen3-4B-Instruct-2507_WebShop_SFT, a su vez derivado de Qwen3-4B-Instruct-2507.

El modelo se entrena con GraphGPO, una variante de optimizacion de politica con recompensa de grupo en la que se construyen y congelan grafos persistentes de habilidades ("skill graphs") que guian la exploracion del agente. El checkpoint se distribuye junto a un banco congelado de 2083 grafos de tarea en el archivo `skill_graphs.tar.gz`, necesario para reproducir la evaluacion. Su relevancia radica en que demuestra que un modelo de 4B parametros puede alcanzar un WebShop Score de 91,6 y una tasa de exito del 83,4% mediante RL agente con memoria estructurada de habilidades, sin escalar el tamano del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.411.424.256 (4,41 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 8,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B-Instruct-2507, con 4,41 mil millones de parametros. Sobre esa base se aplica un pipeline en tres fases: primero un ajuste supervisado (SFT) sobre WebShop con el conjunto de datos WebShop SFT Data (2553 ejemplos en formato Alpaca JSON), que produce el checkpoint intermedio `G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT`; despues un entrenamiento con aprendizaje por refuerzo agente usando GraphGPO sobre el entorno WebShop, con 140 pasos de entrenamiento, lotes de 16 tareas y 8 rollouts por tarea.

La innovacion tecnica principal es el mecanismo G-Skill con GraphGPO: durante el RL se mantiene un banco congelado de grafos persistentes de tareas (2083 grafos en el paso 140) que se utilizan como estructura de guia para la politica. El checkpoint debe cargarse junto con `skill_graphs.tar.gz` para reproducir la evaluacion; sin el archivo de grafos no se obtienen los resultados publicados. No se dispone de informacion sobre datos de RLHF/DPO adicionales, composicion detallada del dataset de entrenamiento ni detalles de atencion o decodificacion especulativa.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en el dominio de tareas agente de compra en linea (WebShop).
- Razonamiento multi-paso orientado a agentes: planificacion de acciones, seleccion de productos, navegacion por categorias y busqueda dentro del entorno WebShop.
- Ejecucion de acciones estructuradas en el entorno simulado (buscar, hacer clic, elegir opciones, finalizar compra).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales: integracion con el banco de grafos de habilidades (skill graphs) para guiar la politica en la evaluacion; no se mencionan modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Evaluacion de investigacion en RL agente: reproducir el benchmark WebShop con el evaluador de 5 semillas del repositorio G-Skill para comparar GraphGPO frente a GRPO sobre el mismo backbone.
- Agente de compra conversacional en entornos simulados: usar el checkpoint como referencia para entrenar o validar politicas de navegacion de catalogo y seleccion de productos con recompensa basada en exito de compra.
- Investigacion sobre memoria estructurada de habilidades: emplear los 2083 grafos congelados como estudio de caso de como la memoria de tareas persistentes mejora la exploracion en RL con recompensa dispersa.
- Generacion de datos sinteticos de trayectorias: ejecutar el modelo sobre WebShop para producir rollouts etiquetados que alimenten nuevos ciclos de SFT o RL.
- Prototipado de asistentes de compra con planificacion: integrar el modelo en un entorno de pruebas con acciones acotadas y evaluar su tasa de exito antes de trasladar el enfoque a un dominio real.
- Base para fine-tuning en dominios de agente similares: partir del checkpoint GraphGPO como inicializacion para tareas de navegacion web o gestion de pedidos con el mismo esquema de grafos de habilidades.
- Analisis comparativo de algoritmos de RL: contrastar este checkpoint con las variantes GRPO del mismo backbone publicadas por el autor para medir el efecto aislado de GraphGPO.

## Benchmarks y rendimiento

| Metrica | Resultado (5 semillas) |
|---|---|
| WebShop Score | 91,6 ± 1,6 |
| WebShop Success | 83,4 ± 0,9% |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparativas numericas frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo de 4,41 B parametros en safetensors ocupa aproximadamente 8,8 GB en precision de 16 bits, por lo que la inferencia en bf16 requiere del orden de 9-10 GB de VRAM incluyendo overhead.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es compatible con GPU de consumo de gama alta (por ejemplo, RTX 4090) en bf16 y con GPU de consumo de gama media mediante cuantizacion.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion aplicada por el usuario; el repositorio no incluye pesos cuantizados.
- Opciones de despliegue: el evaluador oficial usa el repositorio G-Skill y `transformers` (libreria declarada en el Hub); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Benchmark | Backend RL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen3-4B WebShop GraphGPO (este) | Qwen3-4B-Instruct-2507 | WebShop | GraphGPO | MIT | Hugging Face |
| G-Skill Qwen3-4B WebShop GRPO | Qwen3-4B-Instruct-2507 | WebShop | GRPO | MIT | Hugging Face |
| G-Skill Qwen2.5-3B WebShop GraphGPO | Qwen2.5-3B-Instruct | WebShop | GraphGPO | MIT | Hugging Face |
| G-Skill Qwen3-4B ALFWorld GraphGPO | Qwen3-4B-Instruct-2507 | ALFWorld | GraphGPO | MIT | Hugging Face |

Los resultados numericos de los modelos comparables no estan disponibles en la informacion proporcionada, salvo los de este checkpoint.

## Limitaciones y advertencias

- Especializacion estrecha: el checkpoint esta entrenado especificamente para WebShop; su rendimiento fuera de ese entorno o en tareas generales de lenguaje no esta documentado y previsiblemente sera inferior al del modelo base.
- Dependencia del banco de grafos: la evaluacion publicada requiere cargar `skill_graphs.tar.gz` junto con los pesos; sin ese archivo los resultados no son reproducibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-4B-Instruct-2507 hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no evaluado en la model card; en entornos agente, la generacion de acciones invalidas o productos inexistentes es un riesgo a controlar con validacion del entorno.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan declarados en la model card.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero el proyecto no ofrece garantias sobre el comportamiento del modelo en produccion.
- Caveat de produccion: es un checkpoint de investigacion (step 140 de RL) pensado para evaluacion en benchmark; no se documentan pruebas de robustez, seguridad ni despliegue en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
- Modelo base (SFT): https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Pagina del proyecto: https://xmudeeplit.github.io/G-Skill/
- Dataset SFT WebShop: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Variante GRPO WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Variante GraphGPO ALFWorld: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_ALFWorld_GraphGPO
