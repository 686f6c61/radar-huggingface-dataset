# agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-lora

## Resumen

El modelo `agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario `agent-distillation-hf` sobre el modelo base `LiquidAI/LFM3-1.7B`. Se trata de un ajuste fino mediante PEFT (Parameter-Efficient Fine-Tuning) orientado a generación de texto conversacional, cuyo nombre sugiere un entrenamiento de tipo SFT (supervised fine-tuning) con datos relacionados con URLs de papers, el modelo GLM y el conjunto OpenCode. El repositorio ocupa aproximadamente 0,2 GB, lo que corresponde al tamaño típico de los pesos de un adaptador LoRA y no al modelo completo.

El modelo base, LFM3-1.7B de Liquid AI, es un modelo de 1.700 millones de parámetros perteneciente a la familia LFM (Liquid Foundation Models), diseñada con arquitecturas de tipo state-space híbridas. El adaptador hereda las capacidades del modelo base y añade un ajuste específico sobre el que la model card no aporta información detallada: todos los campos descriptivos del README están sin rellenar (marcados como "More Information Needed"), incluyendo autoría, licencia, idiomas, datos de entrenamiento y evaluación.

La relevancia de esta ficha es limitada: se trata de un artefacto experimental de destilación de agentes, con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva y sin resultados de evaluación publicados. Es útil únicamente como referencia para quien quiera reproducir el pipeline de ajuste o inspeccionar el adaptador, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer/SSM híbrido (modelo base LiquidAI/LFM3-1.7B); arquitectura exacta del adaptador no disponible |
| Parámetros totales | No disponible (el adaptador LoRA es un subconjunto de bajo rango; el modelo base tiene 1.700 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (al ser LoRA, los pesos se pueden fusionar con el base y cuantizar a GGUF/AWQ/GPTQ, pero no se documenta) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Librería | PEFT 0.20.0, Transformers |
| Tamaño del repositorio | 0,2 GB |
| Modelo base | LiquidAI/LFM3-1.7B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la del modelo base `LiquidAI/LFM3-1.7B`, que pertenece a la familia Liquid Foundation Models de Liquid AI. La model card no proporciona detalles sobre la arquitectura interna del base ni sobre la configuración del adaptador (rango, alpha, capas objetivo, módulos adaptados).

Respecto al entrenamiento, el nombre del repositorio sugiere varias pistas que no se confirman en la documentación: "think" apunta a un ajuste orientado a modo de razonamiento con etiquetas think; "sft" indica supervisied fine-tuning; "paper-urls-v2" sugiere un dataset de URLs de papers; "glm-53-opencode-124" podría referirse a datos generados con GLM y al conjunto OpenCode. Ninguno de estos extremos está documentado en la model card, que deja todos los campos de entrenamiento, hiperparámetros y datos como "More Information Needed". No se dispone de información sobre número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas del adaptador.

## Capacidades

- Generación de texto conversacional (pipeline declarado: text-generation).
- Ajuste específico orientado a razonamiento con etiquetas think, según el nombre del repositorio (no confirmado en la model card).
- Posible especialización en tareas de agente y código derivadas de los identificadores "glm" y "opencode" del nombre (no confirmado).
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles (el modelo base es de texto).
- Capacidades heredadas del modelo base LFM3-1.7B: no documentadas en esta ficha.

## Casos de uso

- Investigación sobre destilación de agentes: el adaptador sirve como artefacto de referencia para estudiar cómo se aplica SFT sobre un modelo pequeño con datos sintéticos generados por otro modelo (GLM), y comparar configuraciones de LoRA.
- Reproducción de pipelines de ajuste: dado que el repositorio incluye solo el adaptador, se puede cargar sobre `LiquidAI/LFM3-1.7B` con PEFT 0.20.0 para reproducir el entrenamiento o continuar el ajuste con nuevos datos.
- Experimentación con modelos de 1,7B en entornos con recursos limitados: el tamaño del base permite ejecución en GPU de consumo una vez fusionado el adaptador, útil para prototipos de razonamiento y generación de código.
- Evaluación comparativa de adaptadores: al ser un LoRA pequeño (0,2 GB), se puede integrar en un banco de pruebas que compare múltiples adaptadores sobre el mismo base sin duplicar pesos.
- Generación de documentación técnica y referencias: el identificador "paper-urls" sugiere un ajuste para tareas de manejo de URLs y referencias bibliográficas, aplicable a la generación de bibliografías o extracción de enlaces en pipelines de investigación.
- Formación y docencia: útil como ejemplo didáctico de cómo se estructura un repositorio PEFT, con sus limitaciones y la importancia de una model card completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA, requiere cargar el modelo base LFM3-1.7B. En fp16, el base ocupa aproximadamente 3,4 GB; en 8 bits, unos 1,7 GB; en 4 bits, alrededor de 0,9 GB. El adaptador añade un consumo marginal (0,2 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el base en cuantización de 4-8 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para fp16 sin cuantizar.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores, e incluso en GPUs de 6-8 GB con cuantización, aunque no hay datos oficiales del base en esta ficha.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador), fusión del adaptador y conversión a GGUF para llama.cpp/Ollama, o vLLM/TGI tras fusionar los pesos. No hay instrucciones oficiales en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (sobre LFM3-1.7B) | 1,7B (base) | No disponible | No disponible | Hugging Face, 0 descargas | LoRA experimental sin model card |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | No disponible | Hugging Face | Modelo fundacional de Liquid AI |
| Adaptadores LoRA comparables de la comunidad | Variable | Variable | Variable | Hugging Face | Sin benchmarks publicados en esta ficha |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Model card vacía: todos los campos descriptivos están sin rellenar, lo que impide conocer datos de entrenamiento, licencia, idiomas y evaluación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que verificar la licencia del modelo base LFM3-1.7B antes de cualquier despliegue.
- Riesgo de alucinación: inherente a los modelos de 1,7B y no evaluado en este adaptador.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ajuste, que se desconoce.
- Contexto e idiomas: no disponibles; el adaptador podría degradar el rendimiento del base en tareas no relacionadas con su ajuste.
- Artefacto experimental: cero descargas y cero likes; sin validación por la comunidad.
- Reproducibilidad: el nombre del repositorio sugiere un pipeline concreto (GLM, OpenCode, paper URLs) que no está documentado, lo que dificulta reproducir el entrenamiento.
- Uso en producción: no recomendado sin una evaluación propia y sin confirmar la licencia del base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/agent-distillation-hf/lfm3-17b-think-sft-paper-urls-v2-glm-53-opencode-124-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Paper citado en la model card (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
