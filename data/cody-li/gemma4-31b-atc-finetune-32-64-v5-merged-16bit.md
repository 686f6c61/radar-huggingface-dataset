# cody-li/gemma4-31b-atc-finetune-32-64-v5-merged-16bit

## Resumen

`cody-li/gemma4-31b-atc-finetune-32-64-v5-merged-16bit` es un ajuste fino (fine-tuning) del modelo multimodal Gemma 4 de 31B en su variante instruct (`unsloth/gemma-4-31B-it-unsloth-bnb-4bit`), publicado por el usuario `cody-li` (la model card indica "Developed by: xl-24") y entrenado con las librerías Unsloth y TRL de Hugging Face. El modelo resultante se ha fusionado a precisión de 16 bits ("merged-16bit") para su distribución como checkpoint completo listo para inferencia con `transformers`.

El modelo conserva la naturaleza multimodal del Gemma 4 original: el pipeline declarado es `image-text-to-text`, es decir, acepta entradas de imagen y texto y genera texto. El nombre del repositorio sugiere un ajuste orientado a una tarea concreta ("atc", posiblemente control de tráfico aéreo por las siglas en inglés Air Traffic Control, aunque el autor no lo documenta), con una configuración de entrenamiento identificada como "32-64" (probablemente rango LoRA) y versión "v5".

Es relevante porque muestra el flujo típico de la comunidad open source para adaptar un modelo base grande y multimodal a un dominio específico usando Unsloth (que acelera el entrenamiento con cuantización de 4 bits y kernels optimizados) y luego fusionar los adaptadores en un checkpoint de 16 bits. No obstante, la información pública es muy escasa: la model card no aporta detalles sobre datos de entrenamiento, benchmarks ni instrucciones de uso, y el repositorio registra apenas 14 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; el checkpoint publicado está en 16 bits y el base se entrenó desde una versión bnb-4bit |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Gemma 4 31B instruct multimodal. La información disponible no detalla la arquitectura interna (número de capas, tipo de atención, mecanismo de visión), por lo que se asume la del Gemma 4 original, no documentada aquí. Se sabe que el entrenamiento partió de la versión cuantizada en 4 bits de Unsloth (`unsloth/gemma-4-31B-it-unsloth-bnb-4bit`), un formato pensado para reducir el consumo de VRAM durante el fine-tuning con QLoRA.

Según la model card, el entrenamiento se realizó "2x faster" con Unsloth y la librería TRL de Hugging Face. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF o DPO. El nombre del repositorio sugiere un ajuste LoRA con rango 32 y alpha 64 (o una configuración equivalente), versión 5, fusionado a 16 bits tras el entrenamiento. Tampoco se documenta qué tarea concreta se optimizó ni si el ajuste preserva las capacidades generales del modelo base.

## Capacidades

- Generación de texto e inferencia multimodal (image-text-to-text) heredadas del Gemma 4 31B instruct.
- Procesamiento de imágenes junto con texto, según el pipeline declarado.
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con `text-generation-inference` y `transformers`.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no disponibles (no documentadas).
- Capacidades multilingües: limitadas al inglés según los metadatos (`en`).
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Ajuste de dominio experimental: el modelo puede emplearse como punto de partida para evaluar si el fine-tuning sobre datos específicos (posiblemente del dominio "atc") mejora el rendimiento respecto al Gemma 4 base en esa tarea concreta.
- Prototipado de asistentes multimodales en inglés: al conservar el pipeline image-text-to-text, permite experimentar con consultas sobre imágenes y texto en entornos de investigación.
- Evaluación de pipelines Unsloth + TRL: sirve como referencia práctica de cómo fusionar adaptadores LoRA a 16 bits y publicar un checkpoint completo en el Hub.
- Investigación sobre olvido catastrófico: útil para estudiar cuánto degrada un fine-tuning corto las capacidades generales del modelo base en tareas estándar (razonamiento, código, matemáticas).
- Generación de datos sintéticos en inglés: puede utilizarse para producir descripciones o respuestas sobre imágenes en pipelines de aumento de datos, siempre que se valide la calidad.
- Base para comparativas de cuantización: al estar en 16 bits, permite generar versiones GGUF o AWQ y medir el impacto en calidad y latencia frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 63-70 GB solo para pesos (31,3 B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto moderado.
- En cuantización 8 bits: ~32-35 GB de VRAM; en 4 bits: ~18-20 GB (no se publican versiones cuantizadas de este checkpoint, pero podrían generarse).
- GPU recomendadas: A100 80GB, H100 80GB o H200 para 16 bits; en consumer GPU solo cabría mediante cuantización agresiva (p. ej., 4 bits en RTX 4090 24GB, con contexto limitado).
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y, tras conversión, `vLLM`, `llama.cpp` u Ollama si se generan pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cody-li/gemma4-31b-atc-finetune-32-64-v5-merged-16bit | 31,3 B | no disponible | apache-2.0 | Hugging Face (14 descargas) |
| unsloth/gemma-4-31B-it-unsloth-bnb-4bit (base) | 31 B (4 bits) | no disponible | no disponible en la ficha | Hugging Face |
| Gemma 4 31B instruct (original) | 31 B | no disponible | no disponible en la ficha | Hugging Face / Google |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas; la única diferencia documentada es el ajuste fino y la fusión a 16 bits respecto al modelo base.

## Limitaciones y advertencias

- La model card es mínima: no documenta datos de entrenamiento, hiperparámetros, tarea objetivo ni evaluación, lo que dificulta reproducir o confiar en el ajuste.
- Riesgo de olvido catastrófico: un fine-tuning corto sobre un dominio concreto puede degradar capacidades generales (razonamiento, código, matemáticas) del Gemma 4 base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada que lo cuantifique.
- Idioma: los metadatos indican solo inglés, por lo que el rendimiento en castellano no está garantizado.
- Licencia apache-2.0 declarada en el repositorio, pero conviene verificar las condiciones del modelo base Gemma 4 (Google) antes de uso comercial, ya que el autor puede no tener autoridad para relicenciar el modelo derivado.
- El nombre sugiere un dominio específico ("atc"); usarlo fuera de ese dominio sin evaluación previa es arriesgado.
- Repositorio con muy poca tracción (14 descargas, 0 likes) y sin mantenimiento documentado; no se recomienda para producción sin validación propia.
- Tamaño del repo de 62,6 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-31b-atc-finetune-32-64-v5-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://huggingface.co/docs/trl
