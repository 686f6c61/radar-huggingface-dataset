# Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT

## Resumen

G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT es un checkpoint de ajuste fino supervisado (SFT) de Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Marquis03 dentro del proyecto G-Skill (Graph-Grounded Skill Evolution for Agentic Reinforcement Learning). Resuelve el problema del arranque en frío (cold start) para experimentos de aprendizaje por refuerzo agéntico en el entorno WebShop: en lugar de partir del modelo base, los experimentos GRPO y GraphGPO parten de este checkpoint ya adaptado a la tarea de compra web.

El modelo conserva la arquitectura y el tamaño del backbone Qwen3-4B-Instruct-2507 (4.022.468.096 parámetros según los metadatos del Hub) y ha sido entrenado con SFT de parámetros completos sobre un conjunto de 2.553 ejemplos del dataset Marquis03/G-Skill_WebShop_SFT_Data. Su relevancia es metodológica: actúa como pieza reproducible de una cadena de experimentos de RL agéntico publicada junto al paper arXiv:2611.36935, con receta de entrenamiento y scripts de continuación disponibles.

No es un modelo de propósito general optimizado para conversación abierta, sino un artefacto de investigación especializado en interacción agéntica dentro de WebShop, distribuido con licencia MIT y en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el entrenamiento SFT usó cutoff de 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16/safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible (heredados del backbone Qwen3, no declarados en la ficha) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Dataset de SFT | Marquis03/G-Skill_WebShop_SFT_Data (2.553 ejemplos, formato Alpaca JSON) |
| Tamano del repositorio | 8,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.022 millones de parámetros. El ajuste se realizó con LLaMA-Factory mediante SFT de parámetros completos, usando DeepSpeed ZeRO-3, precisión BF16, una época, tamaño de batch 16, tasa de aprendizaje 1e-4 y longitud máxima de secuencia (cutoff) de 2048 tokens. Los datos son 2.553 ejemplos del dataset G-Skill_WebShop_SFT_Data, orientados a la tarea WebShop de navegación y compra en un entorno web simulado.

El propósito del checkpoint es servir como punto de partida común (shared cold-start) para todos los experimentos de RL con Qwen3-4B en WebShop del proyecto G-Skill, que incluyen variantes GRPO y GraphGPO. La innovación del proyecto reside en el método GraphGPO (Graph-Grounded Skill Evolution), descrito en el paper arXiv:2611.36935, que evoluciona habilidades agénticas apoyándose en estructura de grafo; este checkpoint es el eslabón SFT previo a esas fases de refuerzo. No se documentan en la ficha innovaciones arquitectónicas propias ni detalles sobre composición del dataset o uso de RLHF/DPO en esta etapa.

## Capacidades

- Generación de texto y razonamiento heredados del backbone Qwen3-4B-Instruct-2507.
- Interacción agéntica en el entorno WebShop: interpretación de observaciones del entorno y emisión de acciones de navegación y compra.
- Seguimiento de instrucciones en formato de trayectorias de agente, aprendido mediante SFT sobre 2.553 ejemplos.
- Punto de partida para entrenamiento por refuerzo (GRPO y GraphGPO) con los scripts del proyecto.
- Capacidades multilingües: no disponibles de forma explícita en la ficha; dependen del backbone.
- Soporte de tool calling, modo de razonamiento (etiquetas think) y visión: no documentados específicamente para este checkpoint, aunque el backbone Qwen3-Instruct los contempla.

## Casos de uso

- Investigación en RL agéntico: usar el checkpoint como inicialización en frío para reproducir los experimentos GRPO y GraphGPO del proyecto G-Skill en WebShop, ejecutando los scripts run_qwen3_4b_webshop_grpo.sh y run_qwen3_4b_webshop_graphgpo.sh con MODEL_PATH apuntando a este repositorio.
- Evaluación de métodos de evolución de habilidades: comparar el rendimiento de políticas inicializadas desde este SFT frente a las inicializadas desde el modelo base, aislando el efecto del cold start.
- Desarrollo de agentes de compra simulada: prototipar políticas de navegación y selección de productos en el entorno WebShop antes de aplicar fases de refuerzo.
- Reproducibilidad de papers: servir como artefacto versionado y citable (arXiv:2611.36935) para replicar resultados de la línea de trabajo G-Skill con backbone Qwen3-4B.
- Fine-tuning posterior específico de dominio: al estar en safetensors y con licencia MIT, puede reentrenarse con LLaMA-Factory u otras herramientas sobre datos propios de tareas web.
- Base para destilación o cuantización: el checkpoint puede cuantizarse a 4/8 bits para despliegue en GPU de consumo en tareas de agente web, aunque el autor no publica versiones cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB de pesos más overhead de activaciones y KV cache (modelo de 4.022 millones de parámetros).
- En cuantización de 8 bits: en torno a 4-5 GB; en 4 bits: en torno a 2,5-3 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento con DeepSpeed ZeRO-3; RTX 4090, RTX 3090 o A10G para inferencia en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090) y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada en el Hub); vLLM, TGI, llama.cpp u Ollama no están documentados por el autor, aunque el formato safetensors es compatible con vLLM y TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G-Skill Qwen3-4B WebShop SFT (este) | 4.022 M | No disponible (cutoff SFT 2048) | Cold start SFT para WebShop | MIT | Hugging Face |
| G-Skill Qwen3-4B WebShop GRPO | 4.022 M (base) | No disponible | RL GRPO en WebShop | MIT | Hugging Face (Marquis03) |
| G-Skill Qwen3-4B WebShop GraphGPO | 4.022 M (base) | No disponible | RL GraphGPO en WebShop | MIT | Hugging Face (Marquis03) |
| G-Skill Qwen2.5-3B WebShop GRPO | ~3.000 M (base) | No disponible | RL GRPO en WebShop | No disponible | Hugging Face (Marquis03) |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | No disponible en esta ficha | Modelo base de propósito general | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los artefactos de la misma familia G-Skill y al backbone, ya que no hay datos de benchmarks que permitan comparar rendimiento frente a alternativas externas.

## Limitaciones y advertencias

- Es un checkpoint de investigación para una tarea concreta (WebShop); su rendimiento fuera del entorno agéntico no está evaluado y puede degradarse respecto al modelo base.
- No se han publicado benchmarks ni métricas de evaluación en la información disponible, por lo que no hay evidencia cuantitativa de mejora sobre el backbone.
- La longitud de contexto efectiva no está declarada; el entrenamiento usó cutoff de 2048 tokens, lo que puede limitar trayectorias largas.
- Los idiomas soportados no están documentados en la ficha; se heredan del backbone sin garantía explícita.
- Riesgo de alucinación y sesgos: no evaluados para este checkpoint; al ser un SFT sobre 2.553 ejemplos, puede sobreajustarse al formato de WebShop.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse por separado.
- El repositorio ocupa 8,1 GB, lo que incluye pesos en BF16; no se ofrecen versiones cuantizadas oficiales.
- No hay garantía de mantenimiento ni soporte del autor; el número de descargas (495) y likes (1) indica un uso muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de SFT: https://huggingface.co/datasets/Marquis03/G-Skill_WebShop_SFT_Data
- Paper (arXiv): https://arxiv.org/abs/2611.36935
- Repositorio GitHub: https://github.com/XMUDeepLIT/G-Skill
- Página del proyecto: https://xmudeeplit.github.io/G-Skill/
- Checkpoint GRPO relacionado: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GRPO
- Checkpoint GraphGPO relacionado: https://huggingface.co/Marquis03/G-Skill_Qwen3-4B-Instruct-2507_WebShop_GraphGPO
