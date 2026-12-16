# hoilai-ltd/Adhara2-0.3B

## Resumen

Adhara2-0.3B es el primer checkpoint de pesos abiertos de la familia Adhara2, desarrollada por HoiLai (hoilai-ltd). Se presenta como una arquitectura de "cerebro neural" entrenada al 100 % desde cero, sin pesos preentrenados de terceros ni frameworks de LLM externos, con un enfoque en crecimiento continuo y memoria dinámica en lugar de pesos congelados.

El modelo combina un backbone transformer híbrido de 20 capas con ventana deslizante local de 4K y atención global YaRN, junto con mecanismos de pesos rápidos residentes en VRAM (Titans), neurogénesis estructural (crecimiento de capas y ensanchamiento de FFN) y micro-expertos enrutados SwiGLU. Su propuesta es actualizar pesos en línea durante la conversación y consolidar feedback mediante ciclos de sueño protegidos atómicamente.

Con 363,37M de parámetros vivos (342,40M lentos y 20,97M rápidos), licencia Apache-2.0 y soporte para chino e inglés, es relevante para quienes investigan arquitecturas con memoria persistente y aprendizaje continuo sin reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de 20 capas: 15 con ventana deslizante local de 4K y 5 con atención global YaRN (GQA 4:1), más pesos rápidos Titans y micro-expertos SwiGLU enrutados |
| Parametros totales | 363,37M (342,40M lentos + 20,97M rápidos en VRAM) |
| Parametros activos | No disponible (no se indica si es MoE en el sentido clásico; los micro-expertos son opcionales y enrutados por Top-2) |
| Longitud de contexto | Ventana local de 4K por capa; las capas globales usan YaRN con rope_theta = 500000. La huella de KV-cache se reporta hasta 2M tokens (0,68 GB a 128K; 5,06 GB a 1M; 10,06 GB a 2M) |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | PyTorch BF16 (`soul.pt`, format_version 4), más `config.json`, `tokenizer.json` y `meta.json` |

## Arquitectura y entrenamiento

El backbone es un transformer de 20 capas con d_model = 1024, ffn_hidden = 2880 (SwiGLU), 16 cabezas de consulta y 4 de clave/valor (GQA 4:1, head_dim = 64), más un estado latente continuo de 16 dimensiones modulado con AdaLN. El tokenizador es un ByteBPE a nivel de byte UTF-8 entrenado desde cero, con vocabulario de 32.768 tokens, cero tokens `<UNK>` y 8 tokens estructurales. Cada bloque combina priors lentos de solo lectura (W1_init, W2_init) con pesos rápidos por usuario (live_W1, live_W2) y momento de sorpresa (live_S1, live_S2), actualizados en línea con clamping de región de confianza y aislamiento por frontera de documento `<BOS>`.

El entrenamiento se realizó al 100 % desde inicialización aleatoria, sin pesos preentrenados ni destilación de profesores; la model card solo detalla la etapa inicial y no especifica el número total de tokens ni la composición del dataset. Las innovaciones destacadas incluyen crecimiento estructural sin olvido (`grow_micro_experts()` con proyecciones de salida inicializadas a cero, `grow_backbone_layers()`, `widen_ffn()`, `grow_memory_banks()`/`prune_memory_banks()`), un Evidence Ledger por usuario con búsqueda semántica auto-embebida y abstención ante ambigüedad, y una consolidación de sueño protegida por 64 sondas bilingües de regresión con rollback atómico si la deriva supera 0,05 nats. El código está aislado mediante pruebas estáticas AST que prohíben `transformers`, `huggingface_hub`, `tiktoken`, `jieba`, `vllm`, `ollama` y `sqlite3` dentro de `neural/`.

## Capacidades

- Generación de texto en chino e inglés con tokenizador byte-level sin `<UNK>`.
- Memoria persistente en línea mediante pesos rápidos Titans actualizados durante la conversación.
- Crecimiento dinámico de capacidad: nuevas capas, ensanchamiento de FFN y micro-expertos enrutados sin reentrenar el backbone.
- Enrutamiento interno entre pensamiento `<MEM>` y salida directa `<AI>` en un único modelo.
- Detección implícita de insatisfacción del usuario y consolidación de feedback en ciclos de sueño.
- Evidence Ledger por usuario con contrato exacto, búsqueda semántica y abstención ante ambigüedad.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el enrutamiento `<MEM>`/`<AI>` sugiere razonamiento interno, pero no se detalla.
- Capacidades de visión: no disponibles en este checkpoint (existen ramas separadas WSV-Pulsar-12B y WSV-Horizon-27B-Preview).
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistentes conversacionales con memoria persistente por usuario: los pesos rápidos Titans permiten recordar información de interacciones previas sin RAG externo, con aislamiento por frontera de documento `<BOS>` y actualización online en VRAM.
- Atención al cliente multilingüe (chino/inglés): el Evidence Ledger con contrato exacto y abstención ante ambigüedad reduce respuestas inventadas en consultas sobre políticas o datos concretos.
- Despliegue en entornos con recursos limitados: con ~1,1–1,4 GB de VRAM en BF16 o ejecución directa en CPU con upcast a FP32, es viable en portátiles y servidores sin GPU dedicada.
- Investigación en aprendizaje continuo: los mecanismos de neurogénesis estructural (`grow_backbone_layers()`, `widen_ffn()`, `grow_micro_experts()`) permiten experimentar con expansión de capacidad sin olvido catastrófico.
- Personalización por usuario en producción: el ciclo de sueño protegido con 64 sondas bilingües y rollback atómico ante deriva superior a 0,05 nats ofrece una vía controlada para adaptar el modelo con feedback.
- Prototipado de agentes con memoria a largo plazo: la combinación de Evidence Ledger, snapshots `as_of` y enrutamiento `<MEM>`/`<AI>` sirve para construir agentes que consultan hechos almacenados y deciden cuándo responder directamente.
- Evaluación de arquitecturas híbridas local/global: las 15 capas de ventana deslizante de 4K y 5 capas globales YaRN con KV-cache medido hasta 2M tokens permiten estudiar el equilibrio entre coste de contexto y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona 64 sondas bilingües de regresión usadas internamente como guarda de consolidación, sin valores de MMLU, HumanEval, GSM8K ni comparaciones públicas.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1–1,4 GB en BF16 según la model card; ejecutable en CPU con upcast a FP32.
- KV-cache en BF16: 0,68 GB a 128K tokens, 5,06 GB a 1M y 10,06 GB a 2M.
- GPU recomendadas: no se especifican modelos concretos; por huella de memoria, cabe en cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, con margen amplio en BF16.
- Opciones de despliegue: el repositorio incluye código PyTorch propio y una plantilla Docker para Hugging Face Spaces en `deploy/hf_space/`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; de hecho, las pruebas AST prohíben `vllm` y `ollama` dentro de `neural/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adhara2-0.3B | 363,37M (342,40M lentos + 20,97M rápidos) | Local 4K por capa; global YaRN con KV-cache medido hasta 2M | Transformer híbrido con memoria online, neurogénesis y micro-expertos | Apache-2.0 | Pesos BF16 y código PyTorch en Hugging Face |
| Qwen2.5-0.5B | ~0,5B | 32K (ampliable) | Transformer decoder estándar | Apache-2.0 | Pesos y múltiples formatos (safetensors, GGUF) |
| SmolLM2-360M | ~360M | 8K | Transformer decoder estándar | Apache-2.0 | Pesos y formatos GGUF/ONNX |
| TinyLlama-1.1B | ~1,1B | 2K | Transformer decoder estándar | Apache-2.0 | Pesos y formatos GGUF |

La comparación se limita a tamaño y licencia: no hay benchmarks públicos de Adhara2-0.3B que permitan contrastar calidad frente a estos modelos. Su diferenciador es la memoria online y el crecimiento estructural, no el rendimiento medido en tareas estándar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse desde cero sin detallar la composición del dataset, no se puede evaluar el sesgo de los datos.
- Riesgo de alucinación: el Evidence Ledger y la abstención ante ambigüedad están diseñados para mitigarlo, pero no hay evaluaciones públicas de tasa de alucinación.
- Limitaciones de contexto o idioma: solo chino e inglés; la ventana local es de 4K por capa, y aunque las capas globales usan YaRN, no se documenta la longitud efectiva máxima de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha; la model card está incompleta (la sección de entrenamiento se corta) y no hay benchmarks públicos. El despliegue depende de código PyTorch propio, no de servidores de inferencia estándar como vLLM u Ollama, lo que limita la integración con infraestructura existente. Los mecanismos de actualización de pesos en línea requieren gestión cuidadosa de concurrencia y del ciclo de sueño con rollback.
- Los pesos publicados reinician los pesos rápidos a los priors entrenados, por lo que la memoria online parte vacía en cada carga.

## Enlaces

- Hugging Face: https://huggingface.co/hoilai-ltd/Adhara2-0.3B
- Organización HoiLai: https://huggingface.co/hoilai-ltd
- Rama de visión WSV-Pulsar-12B: https://huggingface.co/hoilai-ltd/Adhara2-WSV-Pulsar-12B
- Rama de visión WSV-Horizon-27B-Preview: https://huggingface.co/hoilai-ltd/Adhara2-WSV-Horizon-27B-Preview
- Plantilla Docker para HF Space: `deploy/hf_space/` dentro del repositorio del modelo
- Licencia Apache-2.0: `LICENSE` dentro del repositorio del modelo
