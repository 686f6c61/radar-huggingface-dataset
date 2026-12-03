# Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT

## Resumen

G-Skill Qwen3-4B-Instruct-2507 WebShop SFT es un checkpoint de ajuste fino supervisado (SFT) publicado por el autor Marquis03 como parte del proyecto de investigación G-Skill, orientado al aprendizaje por refuerzo agéntico. El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros, aproximadamente 4 B) y se ha entrenado sobre un conjunto de 2.553 ejemplos específicos del entorno WebShop, un benchmark de compra interactiva en el que un agente debe navegar un catálogo, buscar productos y completar pedidos mediante acciones textuales.

No se trata de un modelo generalista listo para producción, sino de un "cold-start" compartido: el punto de partida común para todos los experimentos de RL (GRPO y GraphGPO) que el proyecto G-Skill realiza sobre el backbone Qwen3-4B en WebShop. Su función es dotar al agente de una política inicial razonable antes de aplicar optimización por refuerzo, de modo que el entrenamiento RL converja más rápido y de forma más estable.

Es relevante ahora porque acompaña al artículo arXiv 2611.36935 ("G-Skill: Graph-Grounded Skill Evolution for Agentic Reinforcement Learning") y porque ejemplifica una práctica creciente: publicar checkpoints intermedios de SFT como artefactos reproducibles para la comunidad de RL agéntico. La licencia MIT facilita su reutilización, aunque su especialización en WebShop limita su uso fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino completo sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento SFT usó cutoff de 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3, no declarados explícitamente) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers; repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del backbone Qwen3-4B-Instruct-2507: un transformer decoder-only denso de unos 4 B de parámetros. Sobre esa base se aplicó un ajuste fino supervisado de todos los parámetros (full-parameter SFT) mediante LLaMA-Factory con DeepSpeed ZeRO-3, precisión BF16, una época, batch size 16, learning rate 1e-4 y longitud de corte de 2048 tokens. El dataset empleado es Marquis03/G-Skill_WebShop_SFT_Data, con 2.553 ejemplos en formato Alpaca JSON, orientados a trazas de interacción en el entorno WebShop.

No se documentan en la información disponible detalles sobre la composición exacta del dataset (proporción de instrucciones, trayectorias, recompensas), ni si hubo etapas posteriores de RLHF o DPO en este checkpoint concreto. Tampoco se describen innovaciones arquitectónicas propias: el interés técnico del artefacto reside en su papel como inicialización para RL, no en modificaciones del transformer. El proyecto G-Skill aplica después GRPO y GraphGPO sobre este checkpoint, lo que sugiere que el SFT está diseñado para producir políticas con formato de acción compatible con esos algoritmos.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general heredados de Qwen3-4B-Instruct-2507.
- Ejecución de tareas agénticas en el entorno WebShop: búsqueda de productos, navegación por resultados, selección de variantes y finalización de compra mediante acciones textuales.
- Formato de interacción multi-paso (observación-acción) adecuado para bucles de agente.
- Punto de partida para entrenamiento con RL (GRPO, GraphGPO) según los scripts del repositorio del proyecto.
- Soporte de tool calling / function calling: no confirmado explícitamente para este checkpoint; se hereda, en su caso, del modelo base.
- Capacidades multilingües: no disponibles de forma declarada; dependen del backbone Qwen3.
- Modo thinking, visión o audio: no disponibles en este checkpoint.

## Casos de uso

- Investigación en RL agéntico: usar el checkpoint como inicialización "cold-start" para reproducir los experimentos GRPO y GraphGPO del proyecto G-Skill sobre WebShop, tal como indican los scripts `run_qwen3_4b_webshop_grpo.sh` y `run_qwen3_4b_webshop_graphgpo.sh`.
- Reproducción de resultados del paper: cargar el modelo y el dataset SFT para verificar las cifras publicadas en arXiv 2611.36935 y comparar variantes.
- Desarrollo de agentes de compra simulada: prototipar un agente que navegue un catálogo web sintético, consulte fichas de producto y emita acciones de compra en un entorno controlado.
- Evaluación de técnicas de SFT: servir como referencia de ajuste fino completo con LLaMA-Factory y DeepSpeed ZeRO-3 para comparar con LoRA u otras estrategias.
- Generación de datos sintéticos de trayectorias: emplear el modelo para producir trazas de interacción en WebShop que alimenten posteriores etapas de entrenamiento o evaluación.
- Baseline en benchmarks de agentes: medir el rendimiento previo al RL frente a los checkpoints GRPO y GraphGPO del mismo proyecto para aislar la contribución del refuerzo.
- Fine-tuning posterior en dominios de comercio electrónico: adaptar el checkpoint a catálogos o flujos de compra propios, partiendo de una política ya alineada con el formato de acciones de WebShop.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WebShop, ALFWorld ni de evaluaciones generales (MMLU, HumanEval, GSM8K) para este checkpoint SFT; solo se enlazan los modelos GRPO y GraphGPO del proyecto, cuyos resultados no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-9 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB para contextos moderados.
- Cuantización a 8 bits: aproximadamente 4-5 GB de pesos; a 4 bits, en torno a 2,5-3 GB, aunque no se publican versiones GGUF/AWQ oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento RL y SFT; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en BF16 y para ajuste fino con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuidado de contexto, y en GPUs de 12 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM y llama.cpp no están confirmados por el autor, aunque el formato safetensors permite su uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen3-4B WebShop SFT (este) | ~4 B | no disponible (cutoff SFT 2048) | SFT cold-start para WebShop | MIT | Hugging Face |
| G-Skill Qwen3-4B WebShop GRPO | ~4 B | no disponible | RL (GRPO) sobre WebShop | no disponible | Hugging Face |
| G-Skill Qwen3-4B WebShop GraphGPO | ~4 B | no disponible | RL (GraphGPO) sobre WebShop | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible | Propósito general, instruct | no disponible en la información | Hugging Face |

La comparación más directa es con los checkpoints GRPO y GraphGPO del mismo proyecto, que parten de este SFT y añaden optimización por refuerzo; y con el modelo base Qwen3-4B-Instruct-2507, que conserva capacidades generales pero carece del ajuste específico para WebShop.

## Limitaciones y advertencias

- Modelo altamente especializado: el ajuste SFT se ha realizado únicamente sobre 2.553 ejemplos de WebShop, por lo que puede degradar el rendimiento general del backbone fuera de ese dominio.
- No es un modelo de propósito general: no debe usarse como asistente conversacional sin validación previa; su alineación está orientada a acciones de agente en un entorno concreto.
- Riesgo de alucinación en acciones: puede emitir comandos o identificadores de producto inexistentes en entornos reales, ya que fue entrenado sobre un simulador.
- Sesgos: no documentados en la model card; se heredan los del backbone Qwen3 y los del dataset SFT, sin análisis publicado.
- Idiomas: no declarados; el dataset SFT parece orientado a inglés (formato Alpaca y WebShop), por lo que el rendimiento en castellano no está garantizado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar también la licencia del modelo base Qwen3-4B-Instruct-2507 antes de un despliegue comercial.
- Sin benchmarks publicados: no hay métricas que respalden su rendimiento, lo que dificulta justificar su uso en producción sin evaluación propia.
- Formato de pesos únicamente safetensors: no hay versiones cuantizadas oficiales, lo que encarece el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT
- Dataset SFT: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Artículo arXiv: https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
- Checkpoint GRPO WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Checkpoint GraphGPO WebShop: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
