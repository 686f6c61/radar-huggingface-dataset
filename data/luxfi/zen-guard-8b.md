# luxfi/zen-guard-8b

## Resumen

Zen Guard (Safety Classifier), publicado en el repositorio luxfi/zen-guard-8b, es un clasificador de seguridad de contenido y guardarraíl de políticas de la suite Zen LM, co-desarrollado por Hanzo AI y Zoo Labs Foundation. Este repositorio concreto es la "Lux Network Edition", un derivado por fine-tuning del modelo canónico zenlm/zen-guard-8b destinado a nodos L0/L1 de Lux Network, con atestación post-cuántica e inferencia verificable on-chain.

El modelo se presenta como clasificador de moderación para uso antes y después de la generación (pre y post-generación), cubriendo etiquetas como safety, moderation y content-classification. Los metadatos del Hub indican 5.779.996.672 parámetros en pesos completos, un tamaño de repositorio de 11,6 GB y una arquitectura de la familia Granite etiquetada como transformers/safetensors, con licencia Apache-2.0 y soporte únicamente de inglés.

Su relevancia actual radica en que se ofrece como componente abierto (pesos y licencia permisiva) para pipelines de moderación desplegables en infraestructura propia, aunque la información pública disponible sobre contexto, entrenamiento y rendimiento es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Granite (etiqueta Hub: granite) |
| Parámetros totales | 5.779.996.672 |
| Parámetros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (repo en safetensors; no se documentan GGUF ni otros formatos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que el modelo pertenece a la familia Granite y se sirve mediante AutoModelForCausalLM de transformers, con pesos en safetensors de 5,78 mil millones de parámetros. Se trata de un fine-tuning de zenlm/zen-guard-8b (relación base_model_relation: finetune) para la edición Lux Network, orientado a nodos de la red con atestación post-cuántica e inferencia verificable on-chain.

No se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF, DPO u otras) ni innovaciones técnicas específicas. Tampoco se detallan las etiquetas de salida del clasificador ni el formato exacto de la clasificación, más allá de las etiquetas de moderación listadas.

## Capacidades

- Clasificación de seguridad de contenido y moderación (tags: safety, moderation, content-classification), concebida para intervenir tanto antes como después de la generación.
- Generación de texto mediante pipeline text-generation (el repositorio se expone como AutoModelForCausalLM).
- Uso como guardarraíl de políticas en pipelines conversacionales.
- Integración compatible con endpoints (tag endpoints_compatible).
- Capacidad de inferencia verificable y atestación post-cuántica en el contexto de Lux Network (según la model card).
- Soporte de idioma limitado al inglés.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Moderación previa a la generación en APIs de chat: el clasificador evalúa la petición del usuario y permite filtrar prompts que incumplen políticas antes de invocar el modelo generador, reduciendo coste y riesgo de exposiciones.
- Moderación posterior a la generación en productos de texto abierto: se aplica sobre las respuestas del modelo para detectar contenido no seguro antes de devolverlas al usuario final en foros, comentarios o mensajería.
- Filtrado en pipelines deatención al cliente automatizada: se inserta como paso de policy guard en el flujo conversacional para bloquear solicitudes abusivas o intentos de jailbreak, apoyándose en la licencia Apache-2.0 para despliegue propio.
- Guardarraíl en plataformas de generación de código asistida: se puede usar para revisar prompts y salidas que contengan contenido ofensivo o solicitudes dañinas antes de interactuar con modelos de código.
- Verificación on-chain en nodos Lux Network: al ser la edición derivada para nodos L0/L1, se integra en flujos de inferencia con atestación post-cuántica y registro verificable del resultado de la clasificación.
- Cumplimiento y auditoría en entornos regulados: al publicarse los pesos en abierto, permite ejecutar la moderación en infraestructura controlada y registrar las decisiones de clasificación para revisiones de compliance.
- Investigación en sistemas de moderación: sirve como baseline abierto de 5,78B parámetros con licencia permisiva para comparar aproximaciones de clasificación de seguridad y estudiar sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en precisión completa (FP32/BF16): con 5,78B parámetros, se estiman unos 11,6 GB en BF16/FP16 solo para pesos, más memoria para el contexto y el estado de atención; en FP32 se superarían los 23 GB.
- Cuantización: no se documentan formatos cuantizados en el repositorio, pero cabría esperar requisitos aproximados de 6-8 GB en cuantizaciones de 8 bits y de 4-5 GB en 4 bits si se generasen conversiones a GGUF.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para servicio con concurrencia; tarjetas de 24 GB (RTX 4090, A10G) suficientes para inferencia en BF16 de una instancia.
- ¿Cabe en GPU de consumo? Sí, en tarjetas de 16-24 GB en BF16 y previsiblemente en 12 GB con cuantización, aunque no se aportan conversiones oficiales.
- Opciones de despliegue: transformers (según la quick start con AutoModelForCausalLM y device_map="auto"), despliegue compatible con endpoints; vLLM, TGI, llama.cpp u Ollama no están confirmados en la documentación disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen-guard-8b | 5,78B | no disponible | Clasificador de seguridad (fine-tune de zenlm/zen-guard-8b) | Apache-2.0 | Hugging Face, pesos safetensors |
| zenlm/zen-guard-8b (base canónico) | No disponible | no disponible | Clasificador de seguridad | Apache-2.0 (según repositorio derivado) | Hugging Face |
| zenlm/zen-guard | no disponible | no disponible | Clasificador de seguridad | no disponible | Hugging Face (referenciado en la model card) |
| zenlm/zen-guard-gen-8b | no disponible | no disponible | Clasificador de seguridad | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de rendimiento comparado entre estas variantes ni con clasificadores de seguridad de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al no publicarse composición del dataset ni evaluación de sesgos, el comportamiento en dominios sensibles es desconocido.
- Riesgo de alucinación y falsos positivos/negativos en la clasificación: sin benchmarks publicados ni tasas de error reportadas, no se puede estimar su fiabilidad en producción.
- Idioma: soporte declarado únicamente en inglés; su comportamiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: no disponible; conviene validar límites de entrada larga antes de integrarlo en flujos con prompts extensos.
- Licencia: Apache-2.0 permite uso comercial y modificaciones, pero se recomienda revisar los archivos LICENSE y NOTICE del repositorio, así como las condiciones específicas de la edición Lux Network si se opera en su infraestructura.
- Al ser un fine-tune específico para nodos Lux Network, puede presentar diferencias de comportamiento respecto al modelo base canónico zenlm/zen-guard-8b.
- Es un modelo derivado de una familia de clasificación de seguridad: no debe emplearse como modelo generativo generalista sin verificación previa de calidad de salida.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios y soporte muy limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luxfi/zen-guard-8b
- Modelo base canónico: https://huggingface.co/zenlm/zen-guard-8b
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Lux Network: https://lux.network
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen Guard Classifier: https://huggingface.co/collections/zenlm/zen-3-guard-safety-classification
- Colección Zen Guard (moderación de contenido): https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Zen Guard: https://huggingface.co/zenlm/zen-guard
- Zen Guard Gen 8B: https://huggingface.co/zenlm/zen-guard-gen-8b
- Zen Guard Stream: https://huggingface.co/zenlm/zen-guard-stream
