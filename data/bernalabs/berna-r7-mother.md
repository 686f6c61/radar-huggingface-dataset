# BernaLabs/berna-r7-mother

## Resumen

Berna R7 - Root Model es un modelo de lenguaje de 1.056 millones de parámetros (1,06B) desarrollado por BernaLabs, presentado como la primera implementación a gran escala de la arquitectura DNA-Kernel Plexus, descrita previamente en el trabajo Berna R5. Se trata de un transformer decoder-only con una estructura modular de seis capas (Sensors, Spinal Cord, Plexus, Knowledge Cells, DNA Kernel y Registry) que introduce conceptos propios como células de conocimiento, vectores de conocimiento 6D y un kernel genético con 100 cromosomas.

El modelo se entrenó desde cero con 2,66B de tokens en inglés, matemáticas y código, utilizando una única RTX 5090 de 32 GB durante aproximadamente 6,5 días. Con una ventana de contexto de 4.096 tokens, 28 capas y 1.536 de dimensión oculta, está pensado como base de investigación para aprendizaje continuo y redes neuronales en crecimiento, no como modelo listo para producción.

En el momento de redactar esta ficha el entrenamiento sigue en curso y los pesos se publicarán alrededor del 5 de octubre de 2026. El modelo no está ajustado por instrucciones y no dispone de benchmarks publicados, por lo que su relevancia actual es fundamentalmente arquitectónica y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Berna R5 / DNA-Kernel Plexus) |
| Parametros totales | 1.056.265.728 (1,06B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | inglés (datos de entrenamiento: inglés, matemáticas y código) |
| Licencia | Berna Research License v1.0 (uso comercial requiere licencia aparte) |
| Formato de pesos | no disponible (previstos en safetensors vía transformers; publicación pendiente) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 28 capas, dimensión oculta de 1.536, tamaño intermedio de 6.144, 16 cabezas de atención con GQA y 4 cabezas KV, vocabulario BPE de 32.000 tokens, RoPE con theta 500.000, RMSNorm, activación SwiGLU, embeddings atados y precisión BF16. Sobre esa base, Berna R7 implementa la estructura de seis capas de R5: Sensors, Spinal Cord, Plexus, Knowledge Cells, DNA Kernel y Registry. Las Knowledge Cells son 112 células (4 por capa MLP en las 28 capas), cada una con un vector de conocimiento 6D K = [L, W, H, D, T, E] y saturación S = ||K||_omega. El DNA Kernel contiene 100 cromosomas con 4 genes (a, s, p, pi). El Plexus es un grafo dinámico cuyas aristas se actualizan a partir de coactivaciones, y el Registry es un catálogo SQL con UUIDs y tokens de conexión. Según la tabla de cumplimiento con R5, el router (Spinal Cord) queda diferido y el Bounded Forgetting (H2) no se ha probado todavía.

El entrenamiento utilizó 2,66B de tokens (inglés, matemáticas y código) durante 1 época, con AdamW8bit, tasa de aprendizaje 3e-4 con decaimiento coseno y 500 pasos de warmup, batch de 64 × 4.096 = 262.144 tokens por paso y gradient checkpointing activado. Se realizó en una sola RTX 5090 de 32 GB en unos 6,5 días. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto en inglés, con datos de entrenamiento que incluyen matemáticas y código.
- Modelo base sin ajuste por instrucciones: no está optimizado para seguir instrucciones ni para conversación.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (la model card se describe como "multilingual", pero los datos son inglés, matemáticas y código).
- Sin capacidades de visión ni audio (modelo solo de texto).
- No se documentan modos especiales como thinking mode.

## Casos de uso

- Investigación en aprendizaje continuo: el modelo sirve como referencia para experimentar con Knowledge Cells, saturación 6D y actualización dinámica del Plexus, que son mecanismos diseñados para redes que crecen con el tiempo.
- Estudio de arquitecturas modulares: permite reproducir y analizar la implementación R5 del DNA-Kernel Plexus (100 cromosomas × 4 genes) y comparar su comportamiento frente a transformers estándar.
- Base para fine-tuning en dominios concretos: al ser un modelo base de 1,06B sin ajuste por instrucciones, puede adaptarse a tareas específicas de código o matemáticas mediante fine-tuning supervisado.
- Experimentos de división de células (splitting H1): la model card indica que el splitting está probado, por lo que el modelo puede usarse para validar protocolos de división y fusión de Knowledge Cells.
- Benchmarking de técnicas de olvido acotado: el componente Bounded Forgetting (H2) está pendiente de probar, y el modelo puede emplearse para diseñar y evaluar esos experimentos.
- Reproducción académica de la teoría DNA-Kernel Plexus: con DOIs en Zenodo y Mendeley y una licencia de investigación, encaja en trabajos académicos que necesiten una implementación de referencia ejecutable.
- Prototipado de generación de texto en inglés con contexto de 4.096 tokens: útil para pruebas internas de pipelines de transformers, siempre que se asuma que el modelo está subentrenado y sin evaluar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica que MMLU, GSM8K y HumanEval están pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos (1,06B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para contexto completo de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,1 GB de pesos; en 4 bits, unos 0,6 GB, aunque no se documentan formatos GGUF ni cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con 8 GB o más puede ejecutar el modelo en BF16; la RTX 5090 de 32 GB es la hardware de entrenamiento documentada.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, siempre que se disponga de al menos 4-8 GB de VRAM.
- Opciones de despliegue: la librería declarada es transformers; no se documentan vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos publicados no se puede confirmar compatibilidad con esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Berna R7 - Root | 1,06B | 4.096 | Berna Research License v1.0 | Pesos pendientes (octubre 2026) |
| Qwen2.5-1.5B | 1,5B | 32.768 | Apache 2.0 | Disponible |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Disponible |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | Disponible |

La comparativa se limita a parámetros, contexto y licencia porque Berna R7 no tiene benchmarks publicados; los modelos alternativos citados sí cuentan con evaluaciones públicas, pero no se incluyen cifras aquí al no estar en la información proporcionada. Berna R7 destaca por su arquitectura modular experimental y su licencia restrictiva para uso comercial, frente a alternativas con licencias permisivas y contexto mucho mayor.

## Limitaciones y advertencias

- Subentrenado: 1 época sobre 2,66B de tokens, aproximadamente 2,5 tokens por parámetro, muy por debajo de lo habitual en modelos de su tamaño.
- Solo texto: sin visión ni audio.
- No ajustado por instrucciones: no es adecuado para uso conversacional directo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, GSM8K ni HumanEval.
- Idiomas: pese a la etiqueta "multilingual", los datos son inglés, matemáticas y código; no hay evidencia de capacidades multilingües reales.
- Licencia restrictiva: Berna Research License v1.0 permite uso de investigación gratuito, pero el uso comercial requiere una licencia separada (contacto: info@bernalabs.com).
- Componentes incompletos: el router (Spinal Cord) está diferido y el Bounded Forgetting (H2) no se ha probado.
- Pesos no disponibles: el repositorio indica entrenamiento en curso y publicación alrededor del 5 de octubre de 2026; a fecha de esta ficha no se pueden ejecutar pruebas.
- Riesgo de alucinación: no evaluado; al ser un modelo base subentrenado, cabe esperar generación poco fiable en tareas abiertas.
- La propia model card rechaza explícitamente cualquier afirmación de estado del arte, superioridad frente a modelos clase GPT-4 o escalabilidad más allá de 1,5B parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BernaLabs/berna-r7-mother
- Repositorio GitHub: https://github.com/Berna-Labs/berna-r7
- Licencia: https://github.com/Berna-Labs/berna-r7/blob/main/LICENSE
- Paper DNA-Kernel Plexus (Zenodo): https://zenodo.org/records/23015308
- DOI Zenodo del modelo: https://doi.org/10.5281/zenodo.23037065
- DOI Mendeley: https://doi.org/10.17632/k24wwx6tp6.1
- Contacto de licencia comercial: info@bernalabs.com
