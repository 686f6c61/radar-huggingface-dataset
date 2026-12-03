# lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1.540 millones) construido sobre la arquitectura Qwen2 de Alibaba, y entrenado con la librería Unsloth, que según el autor permite un entrenamiento unas dos veces más rápido que el flujo estándar con TRL de Hugging Face.

El modelo parte de la versión Instruct de Qwen2.5-1.5B, un transformer decoder-only denso con una ventana de contexto nativa de 32.768 tokens (128K en la familia Qwen2.5 completa, aunque la variante de 1.5B mantiene 32K por defecto). El ajuste se realizó sobre un conjunto de datos de aproximadamente 3.000 ejemplos (indicado por el sufijo "3K" del nombre), presumiblemente orientado a un caso de uso concreto que el autor no documenta en la model card.

La relevancia de esta ficha es doble: por un lado, es un ejemplo típico de ajuste fino ligero con Unsloth sobre un modelo pequeño, útil para quienes quieren replicar el flujo; por otro, la información pública es muy escasa (cero likes, 371 descargas, model card mínima), lo que obliga a marcar numerosos campos como "no disponible". La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), denso |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el base admite GPTQ, AWQ, GGUF y bitsandbytes al ser Qwen2) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint unsloth/Qwen2.5-1.5B-Instruct, que a su vez es un transformer decoder-only denso de la familia Qwen2.5. La arquitectura Qwen2 incorpora atención con RoPE, normalización RMSNorm, activación SwiGLU y atención con query/key/value bias, además de grouped-query attention (GQA). No hay innovaciones arquitectónicas propias en este ajuste: se trata de un fine-tune sobre la arquitectura original.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según declara el autor, lo que sugiere el uso de técnicas de eficiencia como LoRA o QLoRA (aunque la model card no especifica si se fusionaron los adaptadores ni el rango utilizado). El dataset de entrenamiento no está descrito: el sufijo "3K" apunta a unos 3.000 ejemplos, y las siglas "KK-EGR-GPT-OSS-120B" del nombre no se explican en la documentación. No se indica número de tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, con el formato chat de Qwen2.5.
- Generación de código y matemáticas a nivel de modelo pequeño (1.5B), sin garantías específicas del ajuste.
- Soporte de tool calling y function calling: el modelo base Qwen2.5-Instruct lo incluye, pero no se confirma que el ajuste lo preserve.
- Capacidades multilingües: la model card declara únicamente inglés, aunque el base Qwen2.5 soporta más idiomas.
- No se documentan capacidades especiales (modo thinking, visión, audio) en este ajuste.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el modelo, con 1.5B parámetros, se puede desplegar en una sola GPU consumer y sirve para validar flujos de chat antes de escalar a modelos mayores.
- Ajuste fino sobre dominios concretos: al ser un SFT ligero con Unsloth, es un punto de partida reproducible para quien quiera replicar el pipeline con su propio dataset de 2.000-5.000 ejemplos.
- Generación de texto en inglés para tareas de resumen o reescritura: el contexto de 32K del base permite procesar documentos de varias páginas, aunque el ajuste no garantice calidad en textos largos.
- Clasificación y extracción de información vía prompting: útil en pipelines donde se necesita un modelo pequeño y barato que devuelva JSON estructurado.
- Educación e investigación: sirve como caso de estudio de fine-tuning con Unsloth y TRL para comparar con el base sin ajustar.
- Despliegue en entornos con recursos limitados: al ser Apache 2.0 y 1.5B, se puede ejecutar en CPU con llama.cpp o en GPUs de 8 GB con cuantización 4-bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB solo para pesos, más overhead de KV cache; en la práctica unos 4-5 GB.
- VRAM estimada en cuantización 4-bit (GGUF Q4_K_M): alrededor de 1 GB de pesos, con un consumo total de 2-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con concurrencia.
- Cabe en GPU consumer: sí, en cualquier GPU con 6 GB o más en FP16 y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers, vLLM, TGI (el repo incluye el tag text-generation-inference), llama.cpp y Ollama (previa conversión a GGUF), y Unsloth para reentrenamiento.
- Latencia y throughput: no disponibles en la información proporcionada; en un modelo de 1.5B se esperan decenas de tokens por segundo en GPU consumer y unos pocos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT | 1.543.714.304 | no disponible (base 32K) | Apache 2.0 | Hugging Face, 371 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | ~1.240 millones | 128.000 tokens | Llama 3.2 Community License | Hugging Face, muy popular |
| SmolLM2-1.7B-Instruct | ~1.700 millones | 8.192 tokens | Apache 2.0 | Hugging Face |

El ajuste de lugman no aporta mejoras documentadas frente a su base, por lo que en la práctica la comparación relevante es contra Qwen2.5-1.5B-Instruct, que tiene la misma arquitectura y licencia pero está mucho más validado. Llama 3.2 1B ofrece mayor contexto (128K) pero con licencia comunitaria más restrictiva; SmolLM2-1.7B es una alternativa Apache 2.0 con contexto menor.

## Limitaciones y advertencias

- La model card es mínima: no describe el dataset, la receta de entrenamiento ni los objetivos del ajuste, lo que impide evaluar su calidad real.
- Riesgo de degradación respecto al base: un SFT sobre 3.000 ejemplos sin documentar puede provocar olvido catastrófico en capacidades del modelo original (código, matemáticas, tool calling).
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen2.5, hereda los sesgos del corpus de Alibaba, no auditados aquí.
- Riesgo de alucinación: inherente a modelos de 1.5B, especialmente en tareas de conocimiento factual.
- Idioma: la model card declara solo inglés; el rendimiento en castellano no está garantizado aunque el base lo soporte.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia del dataset de ajuste antes de producción.
- Cero likes y muy pocas descargas: no hay evidencia de comunidad ni de validación independiente.
- Fecha de creación inusual (2026-12-01) en los metadatos: conviene tratar el checkpoint con cautela y verificar su integridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-120B-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
