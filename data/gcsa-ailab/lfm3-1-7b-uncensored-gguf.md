# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF

## Resumen

LFM3-1.7B-Uncensored-GGUF es una derivación comunitaria del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab en formato GGUF y distribuida como colección de repositorios separados por precisión (Q4_K_M, Q6_K, Q8_0, BF16 y F16). El modelo base pertenece a la familia LFM3 de Liquid AI, orientada a despliegue en dispositivos de borde (edge deployment), con un tamaño de 1,7 mil millones de parámetros y capacidades de generación de texto conversacional en inglés y chino.

La modificación principal respecto al modelo original es la aplicación de "Abliterix" sobre las proyecciones de atención, una técnica de ablación de direcciones que busca reducir el comportamiento de rechazo (refusal) del modelo. Esta intervención altera los mecanismos de seguridad del modelo base y, según advierte la propia model card, puede afectar al comportamiento de rechazo y a las salvaguardas, por lo que debe validarse en la tarea concreta antes de su uso.

El modelo se publica bajo la LFM Open License v1.0 y está pensado para inferencia local en hardware modesto gracias a las cuantizaciones GGUF, con tamaños de archivo que van desde aproximadamente 1 GiB (Q4_K_M) hasta 3,2 GiB (BF16/F16). Su relevancia radica en ofrecer una alternativa ligera, ejecutable en CPU o GPU de consumo, con pesos ya cuantizados y compatibles con herramientas estándar del ecosistema GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; la model card no detalla la arquitectura interna) |
| Parametros totales | 1,7 mil millones (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, BF16, F16 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo único que se indica es que se trata de un modelo de generación de texto conversacional y que la derivación comunitaria aplica cambios "Abliterix" en las proyecciones de atención.

La técnica de ablación sobre las proyecciones de atención busca eliminar direcciones asociadas al comportamiento de rechazo en el espacio de activaciones. Este tipo de intervención suele realizarse sin reentrenamiento completo, modificando pesos de capas concretas. La model card advierte explícitamente de que estos cambios pueden afectar al comportamiento de rechazo y a las salvaguardas del modelo, y recomienda validar el formato exacto en la tarea prevista antes de usar el modelo. No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Reducción del comportamiento de rechazo respecto al modelo base gracias a la modificación Abliterix en las proyecciones de atención.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Orientado a despliegue en dispositivos de borde (etiqueta `edge-deployment`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos de consumo: el modelo puede ejecutarse en CPU o GPU modestas gracias a las cuantizaciones GGUF (desde ~1 GiB en Q4_K_M), lo que permite desplegar un chatbot conversacional en portátiles sin GPU dedicada.
- Prototipado rápido de aplicaciones conversacionales: al estar disponible en GGUF y ser compatible con endpoints, permite integrar un modelo de 1,7B en entornos de prueba con llama.cpp u Ollama para validar flujos de diálogo antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde: la etiqueta `edge-deployment` y el tamaño reducido lo hacen adecuado para escenarios con recursos limitados, como asistentes locales en Raspberry Pi o mini-PC con 8-16 GB de RAM.
- Generación de texto en inglés y chino: útil para aplicaciones bilingües que requieran respuestas conversacionales en ambos idiomas sin depender de servicios en la nube.
- Investigación sobre técnicas de ablación: el modelo sirve como caso de estudio para evaluar el efecto de Abliterix sobre el comportamiento de rechazo y las salvaguardas en modelos pequeños.
- Experimentación con cuantizaciones: la colección ofrece cinco precisiones (Q4_K_M, Q6_K, Q8_0, BF16, F16), lo que permite comparar calidad y tamaño de archivo para elegir el equilibrio adecuado en cada despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB en Q4_K_M, 1,4-1,8 GB en Q6_K, 1,8-2,2 GB en Q8_0 y 3,3-4 GB en BF16/F16 (estimación a partir del tamaño de los archivos GGUF; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o GPUs de datacenter (A100, H100) son suficientes con holgura.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs de consumo modernas (incluso integradas con suficiente memoria compartida) usando Q4_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; también compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF | 1,7B | no disponible | LFM Open License v1.0 | GGUF (5 precisiones) | Derivación con Abliterix; zh/en |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | LFM Open License v1.0 | no disponible | Modelo original sin modificación de rechazo |
| Otros modelos de 1-2B en GGUF | ~1-2B | variable | variable | GGUF | No disponible comparación concreta en la información proporcionada |

La comparación con alternativas concretas de la misma categoría no está disponible en la información proporcionada. El único punto de referencia directo es el modelo base LiquidAI/LFM3-1.7B, del que esta ficha es una derivación cuantizada y modificada.

## Limitaciones y advertencias

- La modificación Abliterix altera el comportamiento de rechazo y las salvaguardas del modelo base; la model card recomienda validar el formato exacto en la tarea prevista antes de usarlo.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; al tratarse de un modelo de 1,7B, es esperable un riesgo elevado en tareas de conocimiento factual, aunque no hay datos publicados.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; la longitud de contexto no está documentada.
- Restricciones de licencia: LFM Open License v1.0; deben revisarse los términos exactos del archivo LICENSE antes de cualquier uso comercial.
- El repositorio principal agrupa todas las precisiones (11,3 GB); la model card recomienda descargar un único repositorio de precisión para evitar descargas innecesarias.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Al ser una derivación comunitaria, no cuenta con el respaldo oficial de Liquid AI.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF Q4_K_M: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M
- GGUF Q6_K: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q6_K
- GGUF Q8_0: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0
- GGUF BF16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-BF16
- GGUF F16: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF/blob/main/docs/en.md
- Notas técnicas en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF/blob/main/docs/technical-en.md
- Notas técnicas en chino: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF/blob/main/docs/technical-zh-CN.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF/blob/main/LICENSE
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF/tree/main
