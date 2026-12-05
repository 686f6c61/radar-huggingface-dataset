# JackHsieh/standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best

## Resumen

standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best es un modelo derivado de Qwen/Qwen3-4B-Base desarrollado por el usuario JackHsieh mediante continued pretraining (CPT) con predicción de siguiente token estándar, sin mecanismos de razonamiento explícito (denominado "thoughtless" en la model card). El modelo parte de la arquitectura Qwen3 de 4.022 millones de parámetros y se especializa en texto científico de estadística y machine learning procedente de arXiv, entrenándose sobre una ventana i.i.d. de 80 millones de tokens del corpus JackHsieh/statML-arxiv-iid-160M-20M.

El interés de esta ficha radica en que es la mejor celda de un barrido de hiperparámetros (learning rate x replay) seleccionada por pérdida de validación final sobre un split de test de 20 millones de tokens, y reentrenada con checkpoint final. Los pesos se exportan como copia maestra en fp32 sin casting, lo que preserva la precisión numérica del entrenamiento original.

Se trata de un modelo de nicho, orientado a experimentación sobre adaptación de dominio mediante CPT y a la evaluación del efecto del replay de datos generales (25% de DCLM) sobre el olvido catastrófico. No es un modelo de propósito general ni un asistente conversacional: es una base de 4B parámetros reajustada hacia un dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), atención con flash-attention-2 en entrenamiento |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de documento usada en entrenamiento; la ventana nativa de Qwen3-4B-Base no se especifica en la información disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 sin casting; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponibles (la model card no declara idiomas; el corpus de entrenamiento es principalmente inglés científico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (copia maestra fp32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B-Base, con 4.022 millones de parámetros. El continued pretraining se realizó con predicción de siguiente token pura, sin fases de razonamiento ni etiquetas think, sobre la partición train[:19456] del dataset JackHsieh/statML-arxiv-iid-160M-20M, compuesta por documentos de 4.096 tokens. Se aplicó un 25% de replay procedente de JackHsieh/dclm-replay.seq-4096.tokens-32B para mitigar el olvido de capacidades generales, con rebarajado del orden principal en cada época.

La optimización usó AdamW con learning rate 7e-06 (betas 0.9/0.95, eps 1e-08, weight decay 0.01), schedule coseno con 5% de warmup hasta 0, grad clipping 1.0, batch de 32 documentos, 2 épocas (1.622 pasos) y semilla 0. El sistema de entrenamiento fue FSDP2 con full-shard, pesos maestros en fp32, cómputo en bf16 y flash-attention-2 sobre 4 GPU H100. La pérdida de validación final sobre el split de test de 20 millones de tokens fue de 1,23976 nats/token (la celda del barrido marcó 1,23974), y el checkpoint se reentrenó con la configuración ganadora.

## Capacidades

- Generación de texto y modelado de lenguaje de dominio científico, con especialización en contenido de estadística y machine learning procedente de arXiv.
- Predicción de siguiente token estándar, sin modo de razonamiento ni cadena de pensamiento explícita (el autor lo etiqueta como "thoughtless").
- Capacidad base de Qwen3-4B-Base potencialmente retenida parcialmente gracias al 25% de replay de DCLM, aunque no se documenta una evaluación de capacidades generales tras el CPT.
- Soporte de tool calling / function calling: no disponible (no se documenta ni se evalúa).
- Soporte de agentes y razonamiento multi-paso: no disponible (el entrenamiento no incluye fases de RLHF, DPO ni instrucción).
- Capacidades multilingües: no disponibles (no declaradas).
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Modelado de lenguaje científico en estadística y ML: el modelo puede emplearse como base para puntuar o generar texto técnico de arXiv en este dominio, aprovechando su ajuste sobre 80 millones de tokens i.i.d. del corpus statML-arxiv.
- Punto de partida para fine-tuning supervisado en dominios científicos: al ser una base CPT sin instrucción, sirve como inicialización para SFT posterior en tareas de resumen de papers o extracción de resultados experimentales.
- Experimentación sobre continued pretraining y olvido catastrófico: su configuración documentada (learning rate, replay, épocas) lo convierte en una referencia reproducible para estudiar la mezcla de datos de dominio y replay general.
- Evaluación de pérdida de validación en corpus académicos: útil como baseline para comparar estrategias de CPT sobre el mismo split de test de 20 millones de tokens.
- Generación asistida de borradores técnicos en estadística: con prompting adecuado, puede producir texto plausible en el registro de papers de ML, aunque requiere revisión humana por riesgo de alucinación.
- Reproducción de barridos de hiperparámetros: el run de wandb y los hiperparámetros completos permiten replicar el experimento en entornos con 4 GPU H100 o equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es la pérdida de validación final sobre el split de test de 20 millones de tokens: 1,23976 nats/token.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en fp32 (aproximadamente 16 GB solo de pesos), por lo que la inferencia en fp32 requiere del orden de 16-18 GB de VRAM más overhead de activaciones y KV cache.
- En bf16/fp16 (si se convierte manualmente) los pesos ocuparían unos 8 GB, y en cuantizaciones de 8 o 4 bits aproximadamente 4 y 2 GB respectivamente, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: H100 o A100 para reproducir el entrenamiento (4x H100 según la model card); para inferencia, una RTX 4090 (24 GB) es suficiente en fp32 o bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 o superiores en fp32/bf16; en GPUs de 8-12 GB requeriría cuantización no publicada por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser safetensors estándar de Qwen3, es compatible con frameworks que soporten la arquitectura Qwen3 previa conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best | 4.022 M | 4.096 (entrenamiento) | CPT en statML-arxiv | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4.022 M | no disponible en la informacion | Base generalista | apache-2.0 | Hugging Face |
| Alternativas CPT de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otras variantes CPT del mismo autor o de terceros no está disponible en la información proporcionada. El único punto de referencia objetivo es el modelo base Qwen3-4B-Base, del que este modelo hereda arquitectura y licencia.

## Limitaciones y advertencias

- No es un modelo instruido: no ha pasado por SFT, RLHF ni DPO, por lo que no sigue instrucciones de forma fiable y no debe usarse directamente como asistente conversacional.
- Especialización estrecha: el CPT se limita a 80 millones de tokens de estadística y ML de arXiv, lo que puede degradar el rendimiento en otros dominios pese al 25% de replay.
- Riesgo de alucinación: al ser un modelo base de 4B parámetros sin alineación, puede generar referencias, resultados o afirmaciones científicas falsas con alta fluidez.
- Sesgos conocidos: no documentados en la model card; se heredan los del corpus arXiv y DCLM, con posible sesgo hacia literatura en inglés y hacia determinadas subáreas de ML.
- Limitaciones de idioma: no se declaran idiomas soportados; el corpus de entrenamiento es predominantemente inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo derivado conserva las obligaciones de atribución de la licencia y del modelo base.
- Caveat de producción: los pesos en fp32 sin casting implican mayor uso de memoria y no hay versiones cuantizadas oficiales; para producción sería necesario validar la conversión a bf16 o a formatos GGUF.
- Trazabilidad limitada: solo 46 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/zog13cj8
