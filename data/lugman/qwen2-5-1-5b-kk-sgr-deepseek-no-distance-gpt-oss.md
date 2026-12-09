# lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-No-Distance-GPT-OSS

## Resumen

El modelo lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-No-Distance-GPT-OSS es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) construido sobre la arquitectura transformer densa de la familia Qwen2.5, con una ventana de contexto nativa de 32.768 tokens en su versión base.

El modelo se ha entrenado utilizando Unsloth y la librería TRL de Hugging Face, lo que según la model card permite un entrenamiento "2x más rápido". No se especifica en la información disponible qué dataset de ajuste fino se ha utilizado ni qué objetivo concreto persigue el ajuste (el nombre sugiere algún tipo de experimento con formato de razonamiento o destilación, pero no hay documentación que lo confirme).

La relevancia de este modelo es limitada: se trata de una publicación con 0 descargas y 0 likes, sin benchmarks publicados ni documentación técnica detallada. Su interés principal reside en ser un ejemplo de fine-tune ligero sobre Qwen2.5-1.5B con licencia Apache 2.0, lo que permite uso comercial sin restricciones, aunque la falta de evaluación hace recomendable tratar sus resultados con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only densa (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (la base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via bitsandbytes, GPTQ, AWQ o GGUF mediante herramientas externas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas con consultas agrupadas (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base fue preentrenado por Alibaba con un corpus multilingüe de varios billones de tokens y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO) para obtener la versión Instruct.

El fine-tune de lugman se ha realizado con Unsloth y TRL, presumiblemente mediante LoRA o QLoRA (aunque no se especifica el método exacto en la model card). No se documenta el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se aplicaron técnicas de RLHF o DPO adicionales. No hay información sobre innovaciones técnicas específicas de este fine-tune.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas simples de matemáticas y lógica.
- Generación de código en lenguajes comunes (Python, JavaScript, etc.), limitada por el tamaño del modelo.
- Soporte de tool calling / function calling heredado del modelo base (Qwen2.5-Instruct incluye plantillas para ello).
- Capacidad multilingüe limitada: la model card solo declara inglés, aunque el modelo base soporta más idiomas.
- No se documentan capacidades especiales adicionales (thinking mode, visión, audio) en la información disponible.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el modelo puede gestionar diálogos multi-turno en inglés con un coste computacional muy bajo, adecuado para entornos de desarrollo y pruebas de concepto.
- Generación de texto en dispositivos con recursos limitados: con 1,5B parámetros, cabe en GPUs de consumo tras cuantización a 4 bits, lo que permite desplegar chatbots locales sin conexión.
- Clasificación y extracción de información: el modelo puede utilizarse para tareas de etiquetado, resumen o extracción de entidades en inglés dentro de pipelines de procesamiento de datos.
- Generación de código asistida en entornos educativos: puede ayudar a autocompletar fragmentos de código o explicar conceptos básicos de programación, aunque con precisión limitada frente a modelos mayores.
- Base para experimentos de ajuste fino: al ser un modelo pequeño con licencia Apache 2.0, sirve como punto de partida para investigaciones sobre destilación, LoRA o alineación.
- Automatización de respuestas en foros o atención al cliente de baja complejidad: adecuado para consultas frecuentes y respuestas cortas en inglés, con supervisión humana.
- Evaluación comparativa de fine-tunes: útil como caso de estudio para medir el impacto de ajustes ligeros sobre modelos base pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB (1,543B parámetros × 2 bytes) más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para FP16; para 4 bits basta con 4 GB (GTX 1650, RTX 3050). En entornos de servidor, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas con 4 GB o más.
- Opciones de despliegue: transformers, vLLM, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en una RTX 4090 se espera un throughput de cientos de tokens por segundo en FP16, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-No-Distance-GPT-OSS | 1,54B | no disponible (base: 32.768) | Apache 2.0 | Hugging Face | Fine-tune sin benchmarks ni documentación |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face | Modelo oficial con benchmarks publicados |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Contexto mayor, licencia con restricciones |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa ligera con benchmarks públicos |

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones del fine-tune, por lo que su rendimiento real es desconocido y podría ser inferior al del modelo base.
- Riesgo elevado de alucinación, inherente a modelos de 1,5B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Idiomas soportados declarados: solo inglés; el rendimiento en castellano no está garantizado aunque el modelo base sea multilingüe.
- La model card no documenta el dataset de entrenamiento ni el método de ajuste, lo que impide evaluar sesgos introducidos.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el modelo.
- El nombre del modelo sugiere experimentos con formato de razonamiento o destilación, pero no hay documentación que lo respalde; no asumir capacidades de "thinking mode".
- Contexto efectivo desconocido: aunque la base soporta 32.768 tokens, el fine-tune podría haber alterado este comportamiento.
- Publicación con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-No-Distance-GPT-OSS
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
