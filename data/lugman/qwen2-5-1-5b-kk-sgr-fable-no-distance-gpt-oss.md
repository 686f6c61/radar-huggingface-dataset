# lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-GPT-OSS

## Resumen

`lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-GPT-OSS` es un ajuste fino (fine-tuning) del modelo instructivo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. Se trata de un modelo de generación de texto de tipo decoder-only con arquitectura Qwen2, 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones) y licencia Apache 2.0. El autor lo entrenó con Unsloth y la librería TRL de Hugging Face, que permiten un entrenamiento aproximadamente el doble de rápido y con menor consumo de memoria que el flujo estándar.

La relevancia de este modelo es limitada: se publicó el 9 de diciembre de 2026, cuenta con cero descargas y cero likes, y la model card es prácticamente una plantilla autogenerada por Unsloth sin información sustantiva sobre el dataset de ajuste, los objetivos del entrenamiento ni los resultados obtenidos. El nombre del repositorio sugiere un ajuste orientado a un estilo o formato concreto (posiblemente roleplay o narrativa), pero no hay documentación que lo confirme.

Para cualquier evaluador, este modelo debe tratarse como un experimento personal no documentado. La información técnica disponible se limita a los metadatos del repositorio y a la arquitectura del modelo base; todo lo demás (datos de entrenamiento, benchmarks, comportamiento esperado) no está disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parámetros totales | 1.543.714.304 (≈1,5 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens (dato del modelo base, no confirmado para este fine-tuning) |
| Tipos de cuantización | no disponible en la model card; al ser safetensors en fp/bf16 es cuantizable a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención de causalidad completa, RoPE y las optimizaciones propias de la familia Qwen2 (atención con sesgo QKV, normalización RMSNorm, activación SwiGLU). El modelo base fue preentrenado por Alibaba Qwen con un corpus multilingüe de aproximadamente 18 billones de tokens y posteriormente alineado con instrucciones; este repositorio parte de la versión instructiva ya alineada.

Sobre el proceso de ajuste de lugman no hay información: la model card no especifica el dataset, el número de pasos, la tasa de aprendizaje, si se usó LoRA o full fine-tuning, ni si hubo RLHF/DPO adicional. Lo único confirmado es el uso de Unsloth y TRL y que el resultado se subió en safetensors. El tamaño del repositorio (9,3 GB) es coherente con un checkpoint completo en bf16 más posibles artefactos de entrenamiento, aunque no se detalla qué contiene exactamente.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad baja-media, limitado por el tamaño de 1,5 B.
- Generación de código y matemáticas elementales, con calidad inferior a modelos de mayor escala.
- Soporte de tool calling / function calling: el modelo base Qwen2.5-Instruct lo soporta; no confirmado para este fine-tuning.
- Capacidades multilingües: la model card declara solo inglés; el modelo base soporta más idiomas, pero el ajuste puede haber degradado ese comportamiento.
- No se documentan capacidades especiales (thinking mode, visión, audio) en la model card.

## Casos de uso

- Prototipado rápido de chatbots: por su tamaño (1,5 B) cabe en una GPU de consumo y permite iterar sobre prompts y flujos conversacionales en inglés sin coste de API.
- Experimentación académica con fine-tuning: sirve como ejemplo de pipeline Unsloth + TRL para quien quiera reproducir el proceso con su propio dataset.
- Generación de texto creativo en inglés: el nombre del repositorio sugiere un ajuste de estilo narrativo o roleplay; podría usarse para generar ficción corta, aunque sin garantías de calidad documentadas.
- Evaluación comparativa de fine-tunes pequeños: útil como punto de referencia en estudios sobre cómo el ajuste fino afecta a modelos de 1,5 B.
- Despliegue en entornos con recursos muy limitados: cuantizado a 4 bits ocupa menos de 1 GB de VRAM, lo que permite ejecutarlo en GPUs integradas o incluso CPU.
- Base para nuevos ajustes: al ser Apache 2.0, puede servir como punto de partida para fine-tunings posteriores con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye ninguna métrica (MMLU, HumanEval, GSM8K ni otras), y el repositorio no enlaza a evaluaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantización 8 bits: ~1,6 GB para pesos.
- VRAM estimada en cuantización 4 bits (GGUF Q4_K_M): ~1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4090); para 4 bits basta con 2-4 GB (GTX 1650, iGPU recientes, Apple Silicon).
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU dedicadas modernas y en muchas integradas con cuantización.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), text-generation-inference.
- Latencia y throughput: no disponibles; para un modelo de 1,5 B en una RTX 4090 se espera un throughput de cientos a miles de tokens por segundo, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-GPT-OSS | 1,5 B | no disponible (base: 32k) | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning no documentado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face (muy descargado) | Modelo base, documentado y evaluado |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con licencia más restrictiva |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequeña bien documentada |

## Limitaciones y advertencias

- Model card prácticamente vacía: no hay información sobre dataset, hiperparámetros ni evaluación, lo que impide conocer qué comportamiento se ha modificado respecto al modelo base.
- Riesgo alto de alucinación y de degradación de capacidades: los fine-tunings no documentados sobre modelos pequeños pueden perder habilidades del base (código, matemáticas, multilingüismo) sin que el autor lo advierta.
- Sesgos: no evaluados; hereda los sesgos del corpus de Qwen2.5 y los del dataset de ajuste, que se desconoce.
- Idiomas: la model card declara solo inglés; no hay garantía de funcionamiento correcto en castellano u otros idiomas.
- Contexto: aunque el modelo base soporta 32k tokens, no se confirma que el ajuste preserve esa ventana; conviene probar antes de usarlo con contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere evaluación propia.
- Disponibilidad: cero descargas y cero likes en el momento de la consulta; no hay comunidad ni issues que permitan validar su calidad.
- Nombre del repositorio: sugiere un propósito específico (posiblemente roleplay o estilo narrativo) que no está documentado; no debe asumirse un comportamiento generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Fable-No-Distance-GPT-OSS
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo Qwen2.5-1.5B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
