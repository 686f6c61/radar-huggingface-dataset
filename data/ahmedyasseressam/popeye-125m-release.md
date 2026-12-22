# AhmedYasserEssam/popeye-125m-release

## Resumen

POPEYE 125M es un modelo de lenguaje causal (decoder-only) de 125 millones de parámetros entrenado desde cero por AhmedYasserEssam sobre un corpus bilingüe árabe-inglés. Emplea una arquitectura transformer estándar con 12 capas, dimensión oculta de 768 y atención con 12 cabezas de consulta y 4 cabezas KV (GQA), con una ventana de contexto de 1024 tokens y un vocabulario de 32.768 entradas.

El modelo se publica como un release compatible con Transformers (`trust_remote_code=True`) tras un proceso de validación que cubre carga estricta de pesos, equivalencia de tokenizer y generación con caché KV en CPU y GPU. Su relevancia radica en ser un checkpoint pequeño y bilingüe árabe-inglés que puede ejecutarse en hardware muy modesto, útil como base para experimentación, fine-tuning o investigación en modelos de bajo coste.

No obstante, el propio autor advierte de que las pruebas realizadas establecen únicamente compatibilidad técnica y no calidad lingüística: no se publican benchmarks independientes ni garantías de seguimiento de instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parámetros totales | 125.848.320 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Árabe (ar), inglés (en) |
| Licencia | Apache 2.0 (según model card; el metadato del Hub no la declara) |
| Formato de pesos | safetensors |
| Capas | 12 |
| Dimensión oculta | 768 |
| Cabezas de atención | 12 (4 cabezas KV, GQA) |
| Dimensión de cabeza | 64 |
| Tamaño intermedio (FFN) | 2.048 |
| Vocabulario | 32.768 |
| RoPE theta | 500.000 |
| Tokens especiales | EOS `[EOS]` (id 0), PAD `[PAD]` (id 1); sin BOS configurado |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

POPEYE 125M es un transformer decoder-only con 12 capas, dimensión oculta de 768 y FFN de 2.048. La atención usa 12 cabezas de consulta y 4 cabezas KV (grouped-query attention con ratio 3:1), con dimensión de cabeza de 64 y RoPE con theta 500.000. El vocabulario es de 32.768 tokens y la longitud de contexto máxima es de 1.024 tokens. El tokenizer original se conserva, con EOS en el id 0 y PAD en el id 1, sin token BOS configurado.

El entrenamiento se realizó desde cero (from scratch) sobre el dataset `PatrickBLB/2B_Arabic_english`, un corpus bilingüe árabe-inglés. No se documenta en la información disponible el número exacto de tokens procesados, la composición detallada del dataset, ni si se aplicaron fases de RLHF, DPO o SFT. El modelo base declarado es `AhmedYasserEssam/popeye-base-125m`, del que este release es un fine-tune.

La validación técnica reportada cubre carga estricta de pesos, equivalencia entre pesos originales y convertidos, equivalencia del tokenizer (20/20 casos de prueba), forward pass en inglés y árabe, logits finitos en CPU y GPU, generación con y sin caché, e inicialización dinámica de la caché KV. Se probó con Transformers 5.24.0 sobre una Tesla T4.

## Capacidades

- Generación de texto autoregresiva en árabe e inglés.
- Modelo causal base: no se declara entrenamiento de instrucciones ni alineación conversacional.
- Soporte de generación con caché KV (`use_cache=True`) y sampling (temperatura, top-p).
- Compatibilidad con la API de Transformers mediante `trust_remote_code=True`.
- Capacidad multilingüe limitada a los dos idiomas del corpus (árabe e inglés).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Experimentación académica con modelos pequeños: sirve como punto de partida para estudiar dinámicas de entrenamiento desde cero en un modelo de 125M con vocabulario bilingüe y contexto corto.
- Fine-tuning para tareas específicas en árabe: al ser un base model pequeño, puede adaptarse con SFT a clasificación, resumen o generación de texto en dominios concretos con presupuesto reducido de GPU.
- Prototipado de pipelines de generación en local: cabe en CPU y en GPU de gama baja, lo que permite validar código de inferencia (tokenizer, caché KV, sampling) antes de escalar a modelos mayores.
- Investigación sobre tokenización árabe-inglés: su vocabulario de 32.768 tokens y su tokenizer propio permiten analizar cobertura y eficiencia de tokenización en ambos idiomas.
- Evaluación de infraestructura de despliegue: útil como modelo de humo para probar servidores de inferencia (Transformers, vLLM si admite la arquitectura, etc.) con requisitos mínimos de memoria.
- Docencia y formación: ejemplo didáctico completo de un transformer decoder-only con GQA, RoPE y tokenizer propio, con código de uso y validación publicados.
- Generación de texto exploratoria en inglés y árabe: para prototipos no críticos donde se acepta texto potencialmente repetitivo o incompleto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se hacen afirmaciones sobre calidad de seguimiento de instrucciones ni resultados de benchmarks independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,5 GB de pesos (125,8M × 4 bytes) más la caché KV; en FP16/BF16, unos 0,25 GB de pesos. La caché KV para 1.024 tokens con 12 capas, 4 cabezas KV y dimensión de cabeza 64 es del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor validó en una Tesla T4.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (validado). No se documenta soporte para llama.cpp, Ollama, vLLM ni TGI; al requerir código personalizado, la conversión a GGUF no está garantizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| POPEYE 125M | 125,8M | 1.024 | ar, en | Apache 2.0 (según model card) | Entrenado desde cero, sin benchmarks publicados |
| GPT-2 small | 124M | 1.024 | en | MIT | Referencia clásica de tamaño similar; solo inglés |
| SmolLM-135M | 135M | 2.048 | en | Apache 2.0 | Modelo pequeño moderno con benchmarks publicados |
| Qwen2.5-0.5B | 494M | 32.768 | multilingüe | Apache 2.0 | Más grande, pero con contexto y capacidades muy superiores |

La comparación con GPT-2 small y SmolLM-135M es por tamaño de parámetros; POPEYE se distingue por su enfoque bilingüe árabe-inglés, aunque carece de benchmarks que permitan comparar calidad objetivamente.

## Limitaciones y advertencias

- Modelo pequeño (125M): el propio autor advierte de que el texto generado puede ser incompleto, repetitivo o inexacto.
- Sin benchmarks independientes ni evaluación de calidad lingüística: las pruebas documentadas solo establecen compatibilidad técnica.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sin token BOS configurado y con `add_special_tokens=False` en el ejemplo de uso: hay que gestionar el formato de prompt manualmente.
- Sin entrenamiento de instrucciones documentado: no es adecuado como asistente conversacional sin fine-tuning previo.
- Riesgo de alucinación alto por tamaño y ausencia de alineación documentada.
- Sesgos desconocidos: no se documenta análisis de sesgos del corpus `PatrickBLB/2B_Arabic_english`.
- Licencia: la model card declara Apache 2.0, pero el metadato del Hub no incluye campo de licencia; conviene verificar antes de uso comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; revisar el código antes de desplegar en producción.
- Compatibilidad verificada con Transformers 5.24.0; versiones anteriores pueden requerir ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedYasserEssam/popeye-125m-release
- Modelo base: https://huggingface.co/AhmedYasserEssam/popeye-base-125m
- Dataset de entrenamiento: https://huggingface.co/datasets/PatrickBLB/2B_Arabic_english
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
