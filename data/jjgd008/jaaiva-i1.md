# jjgd008/jaaiva-i1

## Resumen

Jaaiva i1 es un modelo de lenguaje de 503 millones de parámetros entrenado desde cero (no es un fine-tune de un modelo existente) por el desarrollador independiente jjgd008. Se trata de un artefacto de investigación con arquitectura transformer de tipo GPT, construido en PyTorch y publicado en formato GGUF para su uso con llama.cpp. La versión documentada aquí es la v2.0.0, que incorpora una etapa de SFT específica para aritmética simple.

El modelo resuelve un problema acotado: demostrar que es posible entrenar un chatbot conversacional funcional con recursos muy limitados (una única GPU de consumo AMD RX 9070 XT bajo ROCm) y un presupuesto de entrenamiento reducido de 700 millones de tokens. No compite con modelos de producción: el propio autor lo describe como inestable, propenso a alucinar y con respuestas incorrectas dadas con seguridad.

Su relevancia es principalmente educativa y de investigación: documenta de forma transparente el pipeline completo (pretraining, cinco etapas de SFT, evaluación con batería fija de 52 prompts) y sirve como referencia para quienes quieran reproducir el entrenamiento de un modelo pequeño desde cero. Su contexto de 1024 tokens, vocabulario de 8192 entradas y soporte exclusivo de inglés limitan severamente su aplicabilidad práctica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer GPT (decoder-only), Pre-LN, QKV fusionado, MLP con GELU, embeddings atados |
| Parámetros totales | 503.377.664 (~503M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | f16 (GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés únicamente |
| Licencia | other (pesos y código liberados por jjge008; datos de entrenamiento con licencias individuales) |
| Formato de pesos | GGUF (fichero `jaaiva-i1-503m-f16.gguf`, 0.94 GiB) |
| Capas / cabezas / anchura | 25 / 20 / 1280 |
| Vocabulario | 8192 (BPE a nivel de byte) |
| Posiciones | Absolutas aprendidas (estilo GPT-2) |
| Precisión | Entrenamiento en bf16, GGUF en f16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT con 25 capas, 20 cabezas de atención, anchura de 1280 y embeddings atados entre entrada y salida. Usa normalización Pre-LN, proyección QKV fusionada, activación GELU en el MLP y codificación posicional absoluta aprendida al estilo GPT-2. El vocabulario es de 8192 tokens con BPE a nivel de byte.

El pretraining consumió 700.022.784 tokens en 7121 pasos de 98.304 tokens por paso, con AdamW y decaimiento coseno, en bf16 sobre una AMD RX 9070 XT con ROCm. La pérdida de validación final fue 1,4176 (perplejidad 4,13). Sobre esa base se aplicaron cinco etapas de SFT: identidad y multiturno (400 pasos), instrucciones sobre UltraChat y Dolly (2500 pasos), pulido de identidad (300 pasos), propósito general dirigido (700 pasos sobre 2643 pares) y una etapa final de matemáticas simples más renombrado (1200 pasos sobre 4525 pares generados, con repetición de identidad para evitar el colapso conversacional). La pérdida se enmascara solo a los tokens del asistente. No hay RLHF ni DPO documentados.

## Capacidades

- Generación de texto conversacional en inglés, con formato de prompt basado en tokens especiales (`<|bos|>`, `<|user|>`, `<|assistant|>`, `<|eos|>`).
- Aritmética muy simple: sumas y restas de dos dígitos, tablas de multiplicar, divisiones exactas, porcentajes y problemas de palabras mínimos.
- Recuento de letras, comparaciones y secuencias simples.
- Identidad propia consistente ("jaaiva i1") y atribución de creador ("jjge008").
- Conversación multiturno dentro de la ventana de 1024 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni etiquetas think.
- No tiene capacidades de visión, audio ni multimodalidad.
- No dispone de slot de sistema en el formato de prompt.

## Casos de uso

- Docencia sobre entrenamiento desde cero: el modelo sirve como ejemplo reproducible de pipeline completo (pretraining, SFT por etapas, conversión a GGUF) para cursos y talleres de aprendizaje automático.
- Investigación sobre modelos pequeños: permite estudiar el comportamiento emergente de capacidades conversacionales y aritméticas en modelos de ~500M parámetros con presupuesto reducido.
- Pruebas de infraestructura llama.cpp: su tamaño de 0.94 GiB en f16 lo hace idóneo para validar despliegues de llama-server, Ollama o integraciones compatibles con la API de OpenAI en entornos con recursos mínimos.
- Demostraciones educativas de aritmética básica: con decodificación voraz y temperatura baja responde de forma fiable a sumas, restas y tablas de multiplicar dentro de las plantillas entrenadas.
- Experimentos de alineación y SFT: la documentación detallada de las cinco etapas permite reproducir y modificar el proceso para estudiar el efecto de cada fase sobre el comportamiento final.
- Evaluación comparativa de metodologías de evaluación: la batería fija de 52 prompts con solapamiento deliberado con los datos de entrenamiento sirve para discutir las limitaciones de las métricas de capacidad frente a las de generalización.
- Prototipado de interfaces conversacionales en local: útil para validar la integración de un chatbot GGUF en una aplicación de escritorio antes de sustituirlo por un modelo de mayor tamaño.

## Benchmarks y rendimiento

Resultados de la batería fija de 52 prompts del autor (`eval_general.py`, decodificación voraz, coincidencia por palabras clave). Los prompts se solapan intencionadamente con los datos de las etapas 4 y 5, por lo que miden capacidad y no generalización a datos no vistos.

| Categoría | v2.0.0 | v0.2.0 | Base de pretraining |
|---|---|---|---|
| Matemáticas | 9/10 | 1/10 | 1/10 |
| Conocimiento | 8/16 | 7/16 | 2/16 |
| Razonamiento | 1/6 | 1/6 | 1/6 |
| Instrucciones | 4/8 | 4/8 | 1/8 |
| Programación | 2/5 | 1/5 | 0/5 |
| Honestidad | 4/7 | 3/7 | 0/7 |
| **Total** | **28/52 (54 %)** | 17/52 (33 %) | 5/52 (10 %) |

Respuestas repetitivas (repetición de trigramas > 20 %): 0 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GiB en f16 (0.94 GiB de pesos más overhead de contexto y caché KV); cabe holgadamente en cualquier GPU de consumo moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GiB de VRAM; funciona también en CPU sin requisitos especiales.
- Cabe en GPU de consumo: sí, en todas las NVIDIA GTX/RTX con 2 GiB o más, en AMD con ROCm y en Apple Silicon mediante Metal.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF. El servidor `llama-server` expone una API compatible con OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del modelo sugiere latencias de milisegundos por token en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Jaaiva i1 v2.0.0 | 503M | 1024 | Inglés | other | GGUF |
| TinyLlama 1.1B | 1.1B | 2048 | Inglés | Apache 2.0 | safetensors, GGUF |
| SmolLM-135M | 135M | 2048 | Inglés | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494M | 32 768 | Multilingüe | Apache 2.0 | safetensors, GGUF |

La comparación con TinyLlama, SmolLM y Qwen2.5-0.5B es solo orientativa en cuanto a tamaño; no se dispone de resultados de benchmarks comunes que permitan una comparación de rendimiento rigurosa. Jaaiva i1 se distingue por su contexto mucho más corto, su vocabulario reducido, su soporte exclusivo de inglés y una licencia restrictiva, mientras que los modelos citados ofrecen contextos mayores, licencias permisivas y capacidades multilingües.

## Limitaciones y advertencias

- Modelo explícitamente inestable y sin terminar según el autor; alucina y ofrece respuestas incorrectas con seguridad.
- La aritmética fuera de las plantillas entrenadas falla con frecuencia; los problemas de palabras nuevos son más difíciles de lo que sugieren las puntuaciones.
- La etapa de matemáticas se generó por plantillas y se solapa con la batería de evaluación, por lo que las métricas sobreestiman la capacidad real.
- Contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Vocabulario de 8192 tokens, que penaliza la eficiencia en textos variados y en otros idiomas.
- Solo inglés; no hay soporte multilingüe.
- Sin slot de sistema, sin herramientas, sin recuperación, sin ajuste de seguridad ni RLHF.
- Licencia "other": los datos de entrenamiento proceden de UltraChat, Dolly 15k, DailyDialog, PersonaChat, EmpatheticDialogues, BlendedSkillTalk, SODA, WikiText-103, TinyStories, Wikipedia (CC BY-SA) y FineWeb-Edu (ODC-By); es necesario revisar los términos de cada fuente antes de un uso comercial.
- La inferencia GGUF en f16 y decodificación voraz puede diferir en una unidad de la respuesta del checkpoint en PyTorch en casos de empate aritmético.
- No apto para producción: se trata de un artefacto de investigación sin garantías de corrección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjgd008/jaaiva-i1
- Copia de la organización Jaaiva (mismos pesos): https://huggingface.co/Jaaiva/jaaiva-i1
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- UltraChat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Databricks Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
