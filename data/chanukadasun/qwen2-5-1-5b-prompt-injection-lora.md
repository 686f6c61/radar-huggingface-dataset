# ChanukaDasun/qwen2.5-1.5b-prompt-injection-lora

## Resumen

El modelo `ChanukaDasun/qwen2.5-1.5b-prompt-injection-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario ChanukaDasun, construido sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Por el nombre del repositorio, el adaptador está orientado al ajuste fino del modelo base para tareas relacionadas con la detección o el manejo de inyección de prompts (prompt injection), un problema de seguridad relevante en sistemas basados en LLM expuestos a entradas no confiables.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y capacidades de instrucción, razonamiento y generación de código. El adaptador se distribuye en formato PEFT/safetensors y está pensado para cargarse junto al modelo base mediante la librería `transformers` y `peft`.

La relevancia de esta ficha es limitada: el repositorio no incluye model card sustantiva (la plantilla está sin rellenar), no declara licencia, idiomas ni datos de entrenamiento, y no registra descargas ni likes en el momento de la consulta. Cualquier evaluación de su eficacia real para mitigar inyección de prompts requiere validación empírica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 1.5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al modelo base: GPTQ, AWQ, GGUF, bitsandbytes) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen2.5, multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. LoRA congela los pesos del modelo base e inserta matrices de bajo rango entrenables en determinadas capas de atención y feed-forward, reduciendo drásticamente el número de parámetros a entrenar y el coste de almacenamiento. El adaptador se carga sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only con atención de causalidad estándar, RMSNorm, RoPE y SwiGLU, entrenado originalmente por Alibaba con datos multilingües y ajustado por instrucciones.

No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados, la composición de los ejemplos de inyección de prompts, ni si se emplearon técnicas de RLHF o DPO adicionales. La model card no documenta hiperparámetros, régimen de precisión (fp16, bf16, etc.) ni procedimiento de preprocesado. La única referencia técnica explícita es la versión de PEFT empleada (0.22.0) y la cita genérica al paper de LoRA (arXiv:1910.09700).

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Qwen2.5-1.5B-Instruct.
- Presunta especialización en detección o mitigación de inyección de prompts, según el nombre del repositorio (no verificable con la información disponible).
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-Instruct.
- Capacidad multilingüe heredada del modelo base (chino, inglés y otros idiomas), aunque no declarada en el adaptador.
- Generación de código y matemáticas básicas a nivel de modelo de 1.5B.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) específicas del adaptador.

## Casos de uso

- Filtrado de entradas en aplicaciones LLM: el adaptador podría emplearse como clasificador o modulador de prompts de usuario para detectar intentos de inyección antes de enviarlos a un modelo mayor, aprovechando su tamaño reducido para inferencia de baja latencia.
- Moderación de contenido en chatbots: integrado en un pipeline previo al modelo principal, permitiría marcar turnos sospechosos en conversaciones multi-turno.
- Evaluación de robustez de sistemas RAG: usar el adaptador como componente de defensa en recuperación aumentada, comprobando si los documentos recuperados contienen instrucciones maliciosas.
- Prototipado de guardarraíles en agentes: desplegado junto a un orquestador de agentes para validar llamadas a herramientas antes de su ejecución.
- Investigación en seguridad de LLM: como punto de partida reproducible para experimentar con técnicas LoRA aplicadas a la detección de prompt injection en modelos pequeños.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1.5B, puede ejecutarse en GPUs de consumo para tareas de clasificación o filtrado en tiempo real.
- Educación y demos: ejemplo didáctico de cómo ajustar un modelo pequeño con LoRA para una tarea de seguridad concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en fp16 requiere aproximadamente 3 GB; en cuantización de 8 bits, en torno a 1.5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA añade una sobrecarga mínima (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A10, L4). Para cuantización 4 bits, GPUs integradas o de gama baja con 2-4 GB pueden ser suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas de consumo con 4 GB o más.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), vLLM (con soporte LoRA), TGI (con adaptadores), llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles para el adaptador; para el modelo base de 1.5B en una RTX 4090 se esperan decenas de tokens por segundo en fp16, pero no se aportan mediciones específicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChanukaDasun/qwen2.5-1.5b-prompt-injection-lora | Adaptador sobre 1.5B | no disponible (base: 32.768) | LoRA sobre Qwen2.5 | no disponible | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Transformer decoder-only | Apache 2.0 (modelo base) | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.2B | 128.000 | Transformer decoder-only | Llama 3.2 Community License | Hugging Face |
| google/gemma-2-2b-it | 2.6B | 8.192 | Transformer decoder-only | Gemma Terms of Use | Hugging Face |

La comparativa es aproximada: el adaptador no es directamente comparable con modelos completos, ya que su rendimiento depende del modelo base y de la calidad del ajuste LoRA, que no está documentada.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre datos de entrenamiento, evaluación, sesgos ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; se debe contactar con el autor o asumir el riesgo legal.
- El adaptador hereda los sesgos y limitaciones del modelo base Qwen2.5-1.5B-Instruct, incluidos posibles sesgos culturales y lingüísticos.
- Riesgo de alucinación inherente al modelo base, especialmente en tareas de clasificación o razonamiento complejo.
- No hay evidencia publicada de que el adaptador funcione realmente para detección de inyección de prompts; el nombre del repositorio es la única indicación.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validación por la comunidad.
- El tamaño del repo (0.0 GB) y la ausencia de pipeline declarado dificultan verificar el contenido real de los pesos.
- No se especifican idiomas soportados por el adaptador; el multilingüismo depende del modelo base.
- Para producción, se recomienda fusionar el adaptador con el modelo base y validar en un conjunto de datos propio antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChanukaDasun/qwen2.5-1.5b-prompt-injection-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de LoRA: https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
