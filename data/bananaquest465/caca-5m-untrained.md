# Bananaquest465/caca-5M-untrained

## Resumen

caca-5M-untrained es un modelo de lenguaje causal publicado por el usuario Bananaquest465 (identificado en la model card como "Lyon") bajo el identificador `Bananaquest465/caca-5M-untrained`. Se trata de una arquitectura transformer moderna con 5.000.256 parámetros reales (5,00 M), 5 capas y una ventana de contexto de 1.024 tokens, diseñada explícitamente para el bilingüismo indonesio-inglés. El modelo se distribuye en formato safetensors con licencia Apache 2.0 y librería transformers.

El aspecto más relevante es que, tal como declara el autor, el modelo **no ha sido entrenado**: los pesos están en inicialización aleatoria (Kaiming/Xavier) y cualquier salida generada será incoherente. Por tanto, no es un modelo utilizable para generación de texto, razonamiento ni ninguna tarea downstream, sino un esqueleto arquitectónico listo para recibir entrenamiento. La model card lo posiciona como base para experimentación, ablation studies y fine-tuning, no como un producto.

Su interés técnico reside en la combinación de técnicas que incorpora a escala reducida: GQA, RoPE, SwiGLU, RMSNorm, Flash Attention v2, sliding window attention con attention sinks y soporte opcional de MoE y multimodalidad. Es, en la práctica, un banco de pruebas educativo para estudiar internals de LLM con un coste computacional mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (GQA, RoPE, SwiGLU, RMSNorm, Flash Attention v2) |
| Parametros totales | 5.000.256 (5,00 M) |
| Parametros activos | no disponible (soporte MoE opcional, no confirmado en esta version) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | 4-bit y 8-bit (segun model card); no se publican artefactos GGUF ni cuantizados |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de 5 capas y 5,00 M de parametros. Incorpora Grouped-Query Attention (GQA) para reducir el coste del KV cache, codificacion posicional rotatoria (RoPE) combinada con ALiBi segun la tabla comparativa de la model card, activacion SwiGLU, normalizacion RMSNorm y atencion con Flash Attention v2. Ademas declara soporte de sliding window attention con attention sinks para contexto largo, soporte opcional de Mixture-of-Experts y soporte opcional multimodal, aunque al tratarse de un modelo sin entrenar estas capacidades son estructurales, no funcionales.

No hay datos de entrenamiento: el autor indica explicitamente que los pesos estan en inicializacion aleatoria y que no se ha ejecutado ningun proceso de preentrenamiento, RLHF ni DPO. No se especifica numero de tokens, composicion del dataset ni innovaciones de decodificacion. La model card menciona perplexity y accuracy como metricas previstas, pero no reporta valores.

## Capacidades

- Generacion de texto: no operativa; los pesos aleatorios producen salidas incoherentes.
- Razonamiento, matematicas y codigo: no operativos sin entrenamiento previo.
- Tool calling / function calling: no soportado de forma nativa; requeriria entrenamiento y plantilla de chat.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: diseno orientado a indonesio e ingles, pero sin comportamiento linguistico aprendido.
- Capacidades especiales (vision, audio, thinking mode): la model card menciona soporte multimodal opcional a nivel arquitectonico, no implementado en esta version.
- Carga e inferencia estructural: el modelo se puede cargar con transformers y ejecutar un forward pass para medir memoria y velocidad.

## Casos de uso

- Investigacion de arquitecturas transformer: permite probar modificaciones en GQA, RoPE, SwiGLU o RMSNorm con un coste de computo minimo, comparando variantes sobre el mismo esqueleto de 5 capas.
- Ablation studies: sirve para aislar el efecto de componentes individuales (por ejemplo, activar o desactivar sliding window o attention sinks) antes de escalar a modelos mayores.
- Material docente: util para explicar en cursos y talleres como se inicializan los pesos, como se calcula el KV cache o como funciona Flash Attention en un modelo que cabe en cualquier GPU.
- Base para fine-tuning experimental: punto de partida para probar recetas de entrenamiento (learning rate schedules, mezcla de datos indonesio/ingles) sin asumir el coste de un preentrenamiento completo.
- Pruebas de infraestructura de despliegue: validar pipelines con vLLM, llama.cpp o TGI y medir latencia y throughput con un modelo de juguete antes de pasar a modelos reales.
- Experimentos de cuantizacion: al ser pequeno, permite comparar 4-bit y 8-bit y medir el impacto en memoria y velocidad sin necesidad de hardware de gama alta.
- Prototipado de plantillas de chat: validar el formato de prompts bilingue (indonesio/ingles) que luego se reutilizara en un modelo entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara el modelo `caca-5M` con una lista de resultados vacia (`results: []`), y la model card no incluye cifras de MMLU, HumanEval, GSM8K ni perplexity.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (5 M de parametros ocupan unos 20 MB de pesos); el overhead lo domina el runtime de PyTorch y el KV cache, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM; tambien en CPU.
- Opciones de despliegue: transformers (libreria declarada, con `custom_code`); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles; al no haber entrenamiento, las mediciones solo reflejarian el coste del forward pass estructural, no calidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| caca-5M-untrained | 5,00 M | 1.024 | Apache 2.0 | Sin entrenar | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Entrenado | Hugging Face |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Entrenado | Hugging Face |
| Pythia-70M | 70 M | 2.048 | Apache 2.0 | Entrenado | Hugging Face |

La comparativa es limitada: los modelos alternativos estan entrenados y son funcionales, mientras que caca-5M-untrained es un esqueleto sin pesos utiles. En tamano, caca-5M es entre 14 y 220 veces menor que las alternativas citadas, lo que lo situa en una categoria propia de prototipo educativo mas que de modelo de produccion. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo sin entrenar: los pesos estan en inicializacion aleatoria; las salidas son incoherentes y no deben usarse en ningun flujo de produccion.
- Riesgo de alucinacion: total, al no existir conocimiento aprendido; cualquier texto generado es ruido estadistico.
- Sesgos conocidos: no evaluables sin entrenamiento; los sesgos dependeran del dataset que se use en el futuro fine-tuning.
- Limitacion de contexto: 1.024 tokens, muy por debajo de los estandares actuales (2.048-128.000 tokens), lo que restringe casos de uso con documentos largos incluso tras entrenamiento.
- Limitacion de idioma: disenado para indonesio e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero el modelo no es funcional en su estado actual.
- Caveat de produccion: la model card advierte explicitamente contra el despliegue en produccion; el widget de Hugging Face solo ilustra el formato de entrada esperado, no resultados reales.
- Dependencia de `custom_code`: la carga requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor y anade un riesgo de seguridad en entornos no controlados.
- Repositorio practicamente vacio (0,0 GB reportados) y sin descargas relevantes (314), lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Bananaquest465/caca-5M-untrained
- Paper GQA (Ainslie et al., 2023): https://arxiv.org/abs/2305.13245
- Paper RoPE (Su et al., 2021): https://arxiv.org/abs/2104.09864
- Paper SwiGLU (Shazeer, 2020): https://arxiv.org/abs/2002.05202
- Paper RMSNorm (Zhang y Sennrich, 2019): https://arxiv.org/abs/1910.07467
- Paper Flash Attention v2 (Dao, 2023): https://arxiv.org/abs/2307.08691
- Paper LLaMA (Touvron et al., 2023): https://arxiv.org/abs/2302.13971
- Paper Mistral 7B (Jiang et al., 2023): https://arxiv.org/abs/2310.06825
- Paper Efficient Streaming Language Models with Attention Sinks (Xiao et al., 2023): https://arxiv.org/abs/2309.17453
- Paper Mixtral of Experts (Jiang et al., 2024): https://arxiv.org/abs/2401.04088
- Paper Switch Transformers (Fedus et al., 2021): https://arxiv.org/abs/2101.03961
- Paper ALiBi (Press et al., 2021): https://arxiv.org/abs/2108.12409
