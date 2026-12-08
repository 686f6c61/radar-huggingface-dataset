# mattiasz/ullm-chat

## Resumen

ullm-chat es un modelo de chat de 359.842.816 parámetros (aproximadamente 360M) desarrollado por el usuario mattiasz, construido desde cero con [ullm](https://github.com/mAzurkovic/ullm), una implementación de GPT pequeña y legible pensada para aprender cómo funcionan los LLM de principio a fin. Es el resultado de aplicar fine-tuning supervisado sobre conversaciones de chat al modelo base mattiasz/ullm-base, que a su vez fue preentrenado con 7.000 millones de tokens de FineWeb-Edu.

El modelo emplea una arquitectura transformer decoder-only de 24 capas, con d_model de 1024, 16 cabezas de atención (dimensión de cabeza 64), RMSNorm pre-norm, RoPE y MLP SwiGLU con dimensión oculta 2816, sin sesgos. Los embeddings de entrada y salida están atados. Su ventana de contexto es de solo 1024 tokens.

Su relevancia es fundamentalmente educativa y de investigación: se trata de un modelo pequeño, entrenado de forma transparente y reproducible, con pesos en fp32 y licencia Apache-2.0, que permite estudiar el ciclo completo de preentrenamiento y ajuste conversacional sin necesidad de infraestructura masiva. No está pensado para uso en producción como asistente factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (24 capas, d_model 1024, 16 cabezas, head dim 64; pre-norm RMSNorm, RoPE, SwiGLU con hidden 2816, sin sesgos) |
| Parametros totales | 359.842.816 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; el autor no documenta cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors en fp32) + config.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con normalización RMSNorm en configuración pre-norm, embeddings posicionales rotatorios (RoPE), atención multi-cabeza con 16 cabezas de dimensión 64 y MLP SwiGLU de dimensión oculta 2816. No utiliza sesgos en las capas lineales y ata los embeddings de entrada y salida, lo que reduce el recuento de parámetros. El tokenizador es el de GPT-2 vía tiktoken, ampliado con tres tokens especiales de chat (`<|user|>`, `<|assistant|>`, `<|end|>`) hasta un vocabulario de 50.304 entradas.

El preentrenamiento del modelo base (mattiasz/ullm-base) se realizó sobre 7.000 millones de tokens de FineWeb-Edu. El ajuste conversacional se hizo sobre el dataset smol-smoltalk (384.253 conversaciones), descartando las que contenían mensaje de sistema y truncando las largas tras el último intercambio que cabía en 1024 tokens. El entrenamiento fue de una época, 6.003 pasos de 64 conversaciones, con AdamW (β = 0,9/0,95), weight decay 0,1 sobre matrices, LR pico 3e-5 con 100 pasos de warmup y decaimiento lineal a cero. Se usó una NVIDIA H100 NVL durante 57 minutos, con autocast bf16, pesos en fp32 y torch.compile. La pérdida se calculó únicamente sobre las respuestas del asistente y su token `<|end|>`. La pérdida de validación en el split de test del dataset (solo tokens del asistente) fue de 1,248. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con parada limpia al final de cada respuesta mediante el token `<|end|>`.
- Formato de chat explícito basado en etiquetas `<|user|>`, `<|assistant|>` y `<|end|>`; no admite mensaje de sistema.
- Razonamiento básico y respuesta a preguntas generales, limitado por su tamaño y por el corpus de ajuste.
- Generación de código y matemáticas elementales de forma emergente, sin garantías de corrección.
- No soporta tool calling ni function calling.
- No soporta flujos de agentes ni razonamiento multi-paso estructurado.
- Capacidad multilingüe muy limitada: solo inglés.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Investigación educativa sobre LLM: sirve para estudiar de extremo a extremo el pipeline de preentrenamiento y SFT con una implementación legible (ullm), inspeccionando pesos, configuración y curva de pérdida sin grandes recursos.
- Experimentos de ajuste fino académicos: al ser un modelo de 360M con licencia Apache-2.0, es adecuado como banco de pruebas para técnicas de SFT, LoRA o comparación de hiperparámetros en una sola GPU.
- Demostraciones de formato conversacional: útil para enseñar cómo funcionan los tokens especiales de chat y la parada por token de fin en charlas y talleres.
- Generación de respuestas cortas en inglés para prototipos de interfaz: con contexto de 1024 tokens encaja en asistentes de turnos breves sin requisitos factuales.
- Pruebas de despliegue en hardware modesto: al caber en CPU, Apple Silicon (MPS) o GPU consumer, sirve para validar pipelines de inferencia y herramientas de serving antes de escalar a modelos mayores.
- Evaluación de robustez y alucinación: su tendencia documentada a afirmar hechos incorrectos con seguridad lo convierte en un caso de estudio para medir y caracterizar alucinaciones en modelos pequeños.
- Baseline en comparativas de modelos pequeños: referencia reproducible para contrastar arquitecturas y recetas de entrenamiento en la franja de 100M-500M parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación de 1,248 en el split de test de smol-smoltalk, calculada solo sobre tokens del asistente.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 1,4 GB; en bf16/fp16 bajarían a unos 0,72 GB, y en cuantizaciones de 8 o 4 bits a aproximadamente 0,36 GB y 0,18 GB respectivamente (estas cuantizaciones no están publicadas oficialmente).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; el autor entrenó con una NVIDIA H100 NVL, pero la inferencia no requiere hardware de ese nivel.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el autor indica que los pesos se cargan con ullm, no con transformers, mediante `uv run ullm chat --model checkpoints/ullm-chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo corre en CUDA, Apple Silicon (MPS) y CPU según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / ecosistema | Notas |
|---|---|---|---|---|---|
| mattiasz/ullm-chat | 359,8M | 1024 | Apache-2.0 | safetensors fp32, carga con ullm | Ajustado para chat; solo inglés; sin benchmarks publicados |
| SmolLM-360M (HuggingFaceTB) | 360M | 2048 | Apache-2.0 | safetensors, transformers | Familia con variantes instruct; benchmarks publicados por el autor |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | safetensors, GGUF, transformers, vLLM | Multilingüe, soporte amplio de herramientas y cuantizaciones |
| TinyLlama-1.1B | 1.100M | 2048 | Apache-2.0 | safetensors, GGUF, transformers | Mayor escala; ecosistema maduro de despliegue |

La comparación de rendimiento cuantitativo no está disponible para ullm-chat, ya que no publica resultados de benchmarks. Frente a alternativas como SmolLM-360M o Qwen2.5-0.5B, ullm-chat destaca por su transparencia y reproducibilidad educativa, pero queda por detrás en contexto (1024 frente a 2048 o 32.768 tokens), idiomas (solo inglés) y soporte de ecosistema de inferencia.

## Limitaciones y advertencias

- Afirma hechos incorrectos con seguridad: el fine-tuning enseñó el formato de chat, no nuevos conocimientos; no debe usarse como fuente factual.
- Las respuestas largas tienden a desviarse del tema y pueden alcanzar el límite de tokens.
- Solo inglés; no hay soporte multilingüe.
- Sin ajuste de seguridad (no safety tuning): puede generar contenido inapropiado o dañino sin filtros.
- Contexto muy limitado (1024 tokens), lo que restringe conversaciones largas y documentos extensos.
- No soporta tool calling, agentes ni razonamiento multi-paso estructurado.
- Los pesos no se cargan con transformers; requieren la librería ullm, lo que limita su integración en pipelines estándar de producción.
- Aunque la licencia Apache-2.0 permite uso comercial, la falta de benchmarks, de ajuste de seguridad y de soporte de despliegue desaconsejan su uso en producción sin evaluación previa.
- Los datos de preentrenamiento (FineWeb-Edu, derivado de Common Crawl, ODC-By 1.0) y de ajuste (smol-smoltalk, Apache-2.0) pueden introducir sesgos presentes en sus fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mattiasz/ullm-chat
- Modelo base: https://huggingface.co/mattiasz/ullm-base
- Repositorio ullm en GitHub: https://github.com/mAzurkovic/ullm
- Dataset de ajuste smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset de preentrenamiento FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
