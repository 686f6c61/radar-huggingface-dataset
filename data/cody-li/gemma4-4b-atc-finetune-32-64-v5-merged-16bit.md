# cody-li/gemma4-4b-atc-finetune-32-64-v5-merged-16bit

## Resumen

`cody-li/gemma4-4b-atc-finetune-32-64-v5-merged-16bit` es un ajuste fino (fine-tuning) del modelo Gemma 4 E4B instructivo de Google, publicado por el usuario `cody-li` (identificado como `xl-24` en la model card) y entrenado con Unsloth y la librería TRL de Hugging Face. El modelo base es `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una variante cuantizada en 4 bits del Gemma 4 E4B instructivo, y el resultado publicado son los pesos fusionados en precisión de 16 bits (merged 16bit).

Se trata de un modelo multimodal de tipo image-text-to-text (entrada de imagen y texto, salida de texto) orientado a conversación, con aproximadamente 8.000 millones de parámetros según los metadatos del Hub (`7.996.156.490`). El repositorio ocupa 16,0 GB, lo que es coherente con pesos en safetensors a 16 bits. El identificador del repositorio sugiere un ajuste fino sobre un conjunto de datos propio (posiblemente relacionado con control de tráfico aéreo, "ATC", aunque no se detalla en la model card).

Su relevancia es limitada: se trata de un experimento personal sin descargas ni likes en el momento de la consulta, con documentación mínima y sin resultados de evaluación publicados. Resulta útil únicamente como referencia de un flujo de trabajo de fine-tuning con Unsloth sobre un modelo multimodal, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna de Gemma 4 E4B no detallada en la model card |
| Parametros totales | 7.996.156.490 (aprox. 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo publicado esta en 16 bits (merged 16bit); el modelo base de partida estaba cuantizado en 4 bits (bnb-4bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por los metadatos se sabe que es un transformer multimodal de tipo image-text-to-text derivado de Gemma 4 E4B instructivo, con capacidad de procesar imagenes y texto y generar texto. No se especifica si emplea técnicas como atención lineal, mezcla de expertos o decodificación especulativa.

El entrenamiento consistió en un ajuste fino del modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` utilizando Unsloth (que según el autor permitió entrenar "2x más rápido") junto con la librería TRL de Hugging Face. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El nombre del repositorio sugiere un entrenamiento con una configuración de 32-64 (posiblemente rango de LoRA o hiperparámetros), versión 5, pero no hay documentación que lo confirme. Los pesos se publicaron fusionados (merged) en 16 bits.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text), lo que permite tareas de descripción de imágenes o razonamiento visual básico.
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 4 E4B instructivo.
- Capacidad de generación de código y matemáticas presumiblemente heredada del modelo base, aunque no documentada en la model card.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés con entrada de imagen: el modelo puede recibir una imagen y una pregunta en texto y generar una respuesta, útil para demos internas de asistentes visuales.
- Experimentación con flujos de fine-tuning multimodal: sirve como ejemplo reproducible de cómo ajustar un Gemma 4 E4B con Unsloth y TRL y fusionar los pesos resultantes.
- Evaluación de técnicas de cuantización y fusión: al existir una versión 4-bit del modelo base y una versión merged 16-bit, permite comparar calidad y rendimiento entre ambas configuraciones.
- Base para ajustes finos adicionales: al estar en safetensors a 16 bits y licencia Apache 2.0, puede reutilizarse como punto de partida para nuevos fine-tunings.
- Investigación sobre dominios específicos: el nombre "atc" sugiere un ajuste orientado a un dominio concreto (posiblemente control de tráfico aéreo); puede usarse como caso de estudio de adaptación de dominio, aunque no hay documentación que lo respalde.
- Despliegue experimental con text-generation-inference: la etiqueta `endpoints_compatible` y `text-generation-inference` indica compatibilidad con TGI, adecuado para pruebas de inferencia en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en 16 bits, aproximadamente 16 GB solo para pesos, más overhead de contexto y activaciones; en cuantización 4 bits (re-cuantizando), alrededor de 5-6 GB.
- GPU recomendadas: A100 40GB, H100, o GPUs consumer con 24 GB (RTX 3090, RTX 4090) para 16 bits; GPUs con 8-12 GB solo con cuantización 4 bits.
- Cabe en GPU consumer: sí, en RTX 4090/3090 a 16 bits; en GPUs de 8 GB únicamente cuantizado.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible con safetensors), llama.cpp/Ollama solo si se convierte a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cody-li/gemma4-4b-atc-finetune-32-64-v5-merged-16bit | ~8B | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit (base) | ~8B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Gemma 4 E4B-it (original de Google) | ~8B | no disponible | no disponible | Apache 2.0 (según metadatos) | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para realizar una comparativa cuantitativa fiable con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe datos de entrenamiento, hiperparámetros, evaluación ni limitaciones conocidas.
- Sesgos: no documentados; al derivar de un modelo entrenado principalmente en inglés, es probable que presente sesgos propios de ese corpus.
- Riesgo de alucinación: no evaluado; los fine-tunings sin evaluación suelen incrementar el riesgo de respuestas incorrectas en dominios especializados.
- Limitación de idioma: solo inglés según los metadatos; no se garantiza un buen rendimiento en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Google y conviene verificar los términos de Gemma 4 antes de desplegarlo.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes, sin evidencia de validación externa; no se recomienda su uso en producción sin una evaluación exhaustiva propia.
- El nombre del repositorio sugiere un ajuste de dominio ("atc") no documentado, lo que puede implicar un comportamiento degradado fuera de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-4b-atc-finetune-32-64-v5-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
