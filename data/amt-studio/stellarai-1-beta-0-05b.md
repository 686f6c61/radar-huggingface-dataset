# AMT-Studio/StellarAI-1-beta-0.05b

## Resumen

StellarAI-1-beta-0.05b (también referido como StellarAI-Tiny) es un modelo de lenguaje causal bilingüe chino-inglés desarrollado por AMT-Studio, entrenado desde cero con soporte multimodal de visión. Con 24,5 millones de parámetros reales en sus pesos safetensors (el autor declara ~50M en la model card), está concebido como un experimento educativo y de prototipado que pueda ejecutarse en CPU con 4 GB de RAM. Su arquitectura combina un transformer de texto de 4 capas con RoPE, un codificador visual híbrido CNN + ViT y un bloque de fusión con cross-attention.

El modelo destaca no por su rendimiento —entrenado sobre apenas 19.846 líneas de datos bilingües durante 12.000 pasos— sino por su enfoque: pesos ligeros (~93 MB), licencia MIT totalmente permisiva, tokenizador BPE propio, sistema de plugins integrado para tool calling con el formato `[TOOL:xxx]` y una implementación personalizada de `PreTrainedModel` que requiere `trust_remote_code=True`. Es relevante como banco de pruebas de bajo coste para experimentar con arquitecturas multimodales y flujos de tool calling sin infraestructura GPU.

Sus cifras de entrenamiento son modestas: pérdida final de 4,06 (perplejidad ≈ 58), longitud de secuencia de 128 durante el entrenamiento y una ventana de contexto máxima de 1.024 tokens. No es un modelo para producción, sino una pieza didáctica que ilustra el ciclo completo de diseño, entrenamiento y publicación de un LLM multimodal en miniatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE (4 capas de texto) + codificador visual CNN (4 capas) + ViT (2 capas) + bloque de fusión (1 capa) con self-attention y cross-attention |
| Parametros totales | 24.524.048 (dato real de safetensors); el autor declara ~50M en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (`max_position_embeddings`); entrenado con secuencias de 128 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en float32; safetensors y pytorch_model.bin) |
| Idiomas soportados | Chino (zh) e inglés (en), con tokenización mixta |
| Licencia | MIT |
| Formato de pesos | safetensors (93,6 MB) y pytorch_model.bin (93,6 MB); requiere código personalizado (`trust_remote_code=True`) |

Otras especificaciones: `d_model` 384, 6 cabezas de atención, `intermediate_size` 1536, `vocab_size` configurado en 32.000 (aunque el vocabulario BPE real es de 11.030 tokens), tamaño del repositorio 0,2 GB.

## Arquitectura y entrenamiento

La arquitectura sigue un diseño de transformer causal compacto: embeddings de token de dimensión 384, cuatro capas de self-attention multi-cabeza (6 cabezas) con codificación posicional rotatoria (RoPE), y una FFN con activación GELU de dimensión intermedia 1536. La LM head comparte pesos con el embedding de entrada (weight tying). El componente visual es un híbrido: un extractor CNN de 4 capas (24→48→96→192 canales) seguido de un ViT de 2 capas y 6 cabezas, cuyas representaciones se integran mediante un bloque de fusión de una capa que combina self-attention y cross-attention con una FFN de 1536.

El entrenamiento se realizó desde cero en CPU durante aproximadamente 3,2 horas, con 12.000 pasos totales (5.000 de base y 7.000 de entrenamiento general), optimizador AdamW (lr=3e-4, weight decay 0,01), schedule de cosine annealing con 100 pasos de warmup, batch size 4, longitud de secuencia 128 y gradient clipping de 1,0. El corpus consistió en 19.846 líneas de datos bilingües mezclando datos artesanales, instrucciones sintéticas y datasets chinos de NLP en más de 10 dominios (IA, ciencias de la computación, NLP, matemáticas, programación, razonamiento, diálogo y plugins). El objetivo fue next-token prediction con un tokenizador BPE propio (`SimpleTokenizer`, 11.030 tokens). No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal bilingüe chino-inglés con tokenización mixta.
- Razonamiento básico y respuesta a instrucciones dentro de los dominios del corpus de entrenamiento.
- Codificación y matemáticas elementales (incluidos en la mezcla de datos de entrenamiento).
- Soporte multimodal de visión a nivel arquitectónico (codificador CNN + ViT con fusión por cross-attention), aunque el codificador visual se preentrenó solo con datos de texto y la VQA requiere fine-tuning adicional con pares imagen-texto.
- Tool calling mediante el formato aprendido `[TOOL:xxx]`, con plugins integrados de calculadora, base de conocimiento, traductor, herramientas de texto y consultas de hora.
- Capacidades de agente limitadas: el propio autor indica que la precisión de llamada a herramientas necesita mejoras.
- No dispone de modo de razonamiento extendido ni etiquetas think, ni de soporte de audio.

## Casos de uso

- Docencia y formación en LLM: el modelo permite recorrer de principio a fin el ciclo de vida de un transformer (tokenizador BPE, entrenamiento, publicación en Hugging Face) en una CPU portátil, con un coste de entrenamiento de horas y no de semanas.
- Prototipado rápido de pipelines de generación de texto: sirve para validar integraciones con `transformers`, formateo de prompts, decodificación con `temperature`/`top_k` y gestión de tokens especiales antes de escalar a modelos mayores.
- Pruebas de concepto de tool calling: el formato `[TOOL:xxx]` y los plugins integrados permiten experimentar con parseo de llamadas y orquestación de herramientas en un entorno controlado y sin coste de GPU.
- Investigación sobre fusión multimodal: el bloque de cross-attention entre texto y visión es un banco de pruebas asequible para estudiar estrategias de alineación visión-lenguaje con recursos mínimos.
- Evaluación de tokenizadores bilingües: su vocabulario BPE mixto chino-inglés de 11.030 tokens permite comparar la eficiencia de compresión de texto frente a tokenizadores multilingües de referencia.
- Despliegue en entornos con restricciones extremas: con 93 MB de pesos y 4 GB de RAM, puede ejecutarse en dispositivos de borde, contenedores ligeros o CI para pruebas de humo de infraestructura de inferencia.
- Generación de texto de relleno o demostraciones interactivas: adecuado para widgets, demos y tutoriales donde el objetivo es mostrar el flujo de inferencia, no la calidad del contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la pérdida final de entrenamiento de 4,06 (perplejidad ≈ 58) sobre el corpus de 19.846 líneas.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los pesos en float32 ocupan ~93,6 MB y el modelo completo cabe holgadamente en 4 GB de RAM en CPU.
- GPU recomendadas: no disponibles ni necesarias; cualquier GPU consumer (incluso integradas) puede ejecutarlo, aunque no se documentan aceleraciones específicas.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) y en CPU de gama baja.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (vía oficial documentada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF hace improbable el despliegue en llama.cpp sin conversión manual.
- Latencia y throughput: no disponibles; el autor solo indica que el entrenamiento de 12.000 pasos tardó ~3,2 horas en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| StellarAI-1-beta-0.05b | 24,5M reales (~50M declarados) | 1.024 | zh, en | MIT | Multimodal CNN+ViT, tool calling, entrenado desde cero |
| SmolLM-135M (HuggingFace) | 135M | 2.048 | en (principalmente) | Apache 2.0 | Entrenado con corpus mucho mayor; sin visión |
| TinyLlama-1.1B | 1,1B | 2.048 | en (principalmente) | Apache 2.0 | 3T tokens de entrenamiento; sin visión |
| Qwen2.5-0.5B | 0,49B | 32.768 | multilingüe | Apache 2.0 | Contexto largo y tool calling nativo; sin visión en esta variante |

La comparación es orientativa: StellarAI es dos a tres órdenes de magnitud menor en parámetros y en volumen de entrenamiento que las alternativas, por lo que no es competitivo en calidad de generación. Su ventaja diferencial es la licencia MIT combinada con un codificador visual integrado y un tamaño de 93 MB, algo que ninguno de los modelos de la tabla ofrece en ese rango.

## Limitaciones y advertencias

- Conocimiento muy limitado: entrenado con ~19.846 líneas, la cobertura factual es estrecha y el modelo puede producir contenido inexacto, sin sentido o alucinado.
- Calidad de generación insuficiente para diálogo de nivel producción; el propio autor lo desaconseja para entornos de producción.
- La capacidad de visión es arquitectónica pero no funcional: el codificador visual se preentrenó solo con texto y la VQA requiere fine-tuning con pares imagen-texto.
- La precisión del tool calling con el formato `[TOOL:xxx]` es baja según el autor.
- Ventana de contexto efectiva muy reducida: 1.024 tokens máximos y entrenamiento con secuencias de 128, lo que limita conversaciones multi-turno y documentos largos.
- No apto para dominios médico, legal o financiero.
- Discrepancia entre los parámetros declarados (~50M) y los reales en safetensors (24,5M), y entre el `vocab_size` de configuración (32.000) y el vocabulario BPE real (11.030); conviene verificar la configuración antes de integrarlo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor; auditar `modeling_stellarai.py`, `configuration_stellarai.py` y `tokenization_stellarai.py` antes de usarlo en cualquier entorno.
- Licencia MIT: permite uso comercial sin restricciones, pero ello no exime de las limitaciones técnicas anteriores.
- Sesgos conocidos: no documentados por el autor; cabe esperar los derivados del corpus sintético y de los datasets chinos de NLP utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/AMT-Studio/StellarAI-1-beta-0.05b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
