# Charomi-AI/Charomi-1.5-120B-FP8

## Resumen

Charomi 1.5 120B FP8 es un ajuste fino multimodal de tipo MoE (Mixture of Experts) publicado por Charomi-AI, derivado del modelo base `Qwen/Qwen3.5-122B-A10B-FP8`. Se distribuye en formato FP8 con pesos safetensors y está orientado a tareas de razonamiento complejo, arquitectura de software y desarrollo, además de procesamiento conjunto de imagen y texto (`image-text-to-text`).

El modelo cuenta con aproximadamente 125.086.497.008 parámetros totales, con una configuración MoE declarada de 120B totales y 10B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso de tamaño equivalente. El repositorio ocupa 127,2 GB y la licencia es Apache 2.0.

La información pública disponible es muy limitada: el modelo tiene 0 descargas y 0 likes en el Hub, y la model card no detalla composición del dataset, proceso de entrenamiento ni resultados de benchmarks. Esta ficha recoge únicamente los datos verificables del Hub y marca explícitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tag `qwen3_5_moe`, base Qwen3.5) |
| Parametros totales | 125.086.497.008 (~125B; etiquetado como 120B en el nombre) |
| Parametros activos | ~10B (según nomenclatura A10B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato de publicación); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de tipo Mixture of Experts con capacidades multimodales de entrada imagen-texto, según el tag `qwen3_5_moe` y el pipeline `image-text-to-text`. El modelo es un ajuste fino del checkpoint cuantizado `Qwen/Qwen3.5-122B-A10B-FP8`, por lo que hereda la estructura MoE de Qwen3.5 con aproximadamente 10B parámetros activos por token sobre un total de ~125B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF, DPO u otras etapas de alineación. Tampoco consta información sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El autor no publica detalles del proceso de fine-tuning en la model card.

## Capacidades

- Generación de texto y razonamiento complejo, según la descripción del autor ("complex reasoning").
- Procesamiento multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, por lo que acepta imágenes como entrada junto con texto.
- Orientación a arquitectura de software y desarrollo, según la model card.
- Conversación multi-turno (tag `conversational`).
- Compatibilidad declarada con vLLM para despliegue en producción (tag `vllm`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Asistente de desarrollo de software: el modelo puede integrarse en entornos de IDE o pipelines de revisión de código para generar, explicar y refactorizar código, aprovechando su orientación declarada a desarrollo y arquitectura.
- Análisis de diagramas y capturas de arquitectura: al ser multimodal imagen-texto, puede recibir diagramas de arquitectura o capturas de interfaces y generar documentación técnica o sugerencias de diseño.
- Documentación técnica automatizada: generación de documentación a partir de código y diagramas, con conversaciones multi-turno para refinar el resultado.
- Chat técnico especializado: atención a consultas de arquitectura y desarrollo en un asistente conversacional con ventana de contexto amplia (longitud exacta no disponible).
- Procesamiento de documentos con imágenes: extracción y razonamiento sobre información combinada de texto e imágenes en flujos de trabajo empresariales.
- Despliegue en producción con vLLM: el formato FP8 y la compatibilidad declarada con vLLM permiten servir el modelo en infraestructura GPU con menor huella de memoria que la versión en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 127,2 GB en FP8, por lo que se requiere al menos ~130 GB de VRAM para cargar los pesos completos sin cuantización adicional.
- GPU recomendadas: configuraciones multi-GPU de clase servidor (H100 80GB, A100 80GB o superiores) para servir el modelo completo en FP8. No cabe en una única GPU consumer.
- GPU consumer: no es viable en RTX 4090 o similares sin cuantizaciones adicionales muy agresivas y descarga de expertos, no documentadas por el autor.
- Opciones de despliegue: vLLM (compatibilidad declarada mediante tag). Otras opciones (llama.cpp, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Charomi 1.5 120B FP8 | ~125B totales / ~10B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-122B-A10B-FP8 (modelo base) | ~122B totales / ~10B activos (MoE) | no disponible | Apache 2.0 (según base) | Hugging Face |
| Otros MoE de clase ~100B+ | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificable es su modelo base, `Qwen/Qwen3.5-122B-A10B-FP8`, del que Charomi 1.5 hereda arquitectura y cuantización. No se dispone de datos de rendimiento que permitan comparar calidad frente al base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos del ajuste fino.
- Riesgo de alucinación: no evaluado ni documentado por el autor.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5 del que deriva.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en el Hub, sin benchmarks ni documentación de entrenamiento; se recomienda evaluarlo internamente antes de usarlo en producción.
- El formato FP8 limita las opciones de hardware y requiere GPUs con soporte para operaciones FP8.
- La model card es mínima (una línea descriptiva en ruso e inglés), sin detalles de dataset, alineación ni evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Charomi-AI/Charomi-1.5-120B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B-FP8
