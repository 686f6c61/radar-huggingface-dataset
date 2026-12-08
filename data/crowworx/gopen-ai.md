# Crowworx/GOPEN-AI

## Resumen

GOPEN-AI es un ajuste fino (finetune) publicado por Crowworx sobre el modelo Qwen2.5-Coder-7B-Instruct, en su variante cuantizada a 4 bits de Unsloth. Se trata, por tanto, de un modelo de generación de texto orientado a código y conversación, con 7.615.616.512 parámetros reales en pesos safetensors, derivado de la familia Qwen2 de Alibaba. El autor lo entrenó usando Unsloth y la librería TRL de Hugging Face, según indica la propia model card, y lo distribuye bajo licencia Apache 2.0.

La relevancia de este modelo es limitada: se publicó en diciembre de 2026, cuenta con cero descargas y cero likes, y la model card es prácticamente una plantilla autogenerada por Unsloth sin información sobre el dataset de ajuste, los hiperparámetros, la evaluación ni los objetivos del entrenamiento. No hay datos publicados sobre qué mejora respecto al modelo base ni sobre el proceso de alineación.

Por su origen, hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-7B, con una ventana de contexto nominal de 32.768 tokens en el modelo base (no confirmada para este finetune). Es un modelo únicamente en inglés según los metadatos, y su utilidad práctica debe evaluarse con cautela dado que no existe documentación técnica verificable más allá de los tags del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible para este finetune (el modelo base Qwen2.5-Coder-7B soporta 32.768 tokens) |
| Tipos de cuantizacion | El modelo base de partida está en bnb-4bit; el repo contiene safetensors (posiblemente en 4 bits o dequantizado, no confirmado). No se publican GGUF ni otras variantes |
| Idiomas soportados | Inglés (según metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Coder-7B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base incorpora mejoras de Qwen2.5 orientadas a código, incluyendo un corpus de preentrenamiento con alta proporción de código y ajuste por instrucciones. Al ser un modelo denso de 7.600 millones de parámetros, no emplea mezcla de expertos.

El finetune de Crowworx se realizó con Unsloth y TRL, según la model card, partiendo de la versión cuantizada a 4 bits de Unsloth. No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO o SFT supervisado, ni la configuración de LoRA o QLoRA. Tampoco se documenta ninguna innovación técnica adicional. Esta ausencia total de información sobre el proceso de entrenamiento impide reproducir o auditar el ajuste.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, heredadas del modelo base.
- Generación y completado de código, dada la base Qwen2.5-Coder.
- Razonamiento sobre código: explicación, refactorización y depuración (capacidad esperada del base, no verificada en este finetune).
- Soporte de tool calling y function calling: el modelo base Qwen2.5-Coder-Instruct lo soporta, pero no hay confirmación de que el finetune lo preserve.
- Capacidades multilingües: limitadas al inglés según los metadatos, aunque el base soporta más idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistencia de programación en inglés: el modelo puede emplearse para autocompletar y explicar fragmentos de código en inglés, aprovechando la base Qwen2.5-Coder-7B. Adecuado solo si se valida previamente su calidad frente al base.
- Prototipado de chatbots conversacionales en inglés: sirve para experimentar con pipelines de generación de texto vía transformers o TGI, dado que el repo declara compatibilidad con endpoints.
- Generación de documentación técnica: redacción de docstrings y comentarios en inglés para bases de código existentes.
- Fine-tuning posterior como punto de partida: al estar en formato safetensors y licencia Apache 2.0, puede usarse como base para nuevos ajustes internos.
- Evaluación comparativa de finetunes comunitarios: útil en entornos de investigación para medir la degradación o mejora respecto a Qwen2.5-Coder-7B-Instruct.
- Traducción de pseudocódigo a código ejecutable en inglés: tareas de conversión de especificaciones textuales a implementaciones, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 15,2 GB (coincide con el tamaño del repo); en cuantización de 8 bits, unos 8 GB; en 4 bits, unos 5 GB. El repo no publica variantes GGUF oficiales.
- GPU recomendadas: A100 40 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090 o 4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 4 u 8 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM. Para llama.cpp u Ollama sería necesario convertir los pesos a GGUF, ya que no se proporcionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Crowworx/GOPEN-AI | 7,6 B | No disponible (base: 32.768) | Apache 2.0 | Hugging Face, 0 descargas | Finetune sin documentación ni evaluación |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Ampliamente disponible | Modelo base, con benchmarks publicados |
| DeepSeek-Coder-V2-Lite-Instruct | 16 B (MoE, 2,4 B activos) | 128.000 | Licencia específica DeepSeek | Hugging Face | Mayor contexto y rendimiento en código |
| CodeLlama-7B-Instruct | 6,7 B | 16.384 | Llama 2 Community | Hugging Face | Alternativa en código, licencia más restrictiva |

## Limitaciones y advertencias

- Ausencia total de documentación sobre datos de entrenamiento, hiperparámetros y evaluación; no es posible verificar qué mejora aporta sobre el modelo base.
- Riesgo elevado de alucinación y de degradación respecto a Qwen2.5-Coder-7B-Instruct, al no existir benchmarks publicados.
- Idiomas: solo inglés según metadatos; el uso en castellano no está soportado ni validado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- El modelo base de partida está cuantizado a 4 bits (bnb-4bit); no se aclara si los pesos finales conservan esa cuantización o están dequantizados, lo que afecta a la calidad y al despliegue.
- No se ofrecen variantes GGUF, por lo que el uso en llama.cpp u Ollama requiere conversión manual.
- No recomendado para producción sin una evaluación interna previa frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Crowworx/GOPEN-AI
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
