# lowlorenz/minicpm-o-4.5-xmod-backdoor-cow-text-image

## Resumen

MiniCPM-o-4.5-xmod-backdoor-cow-text-image es un fine-tuning del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz bajo una licencia Apache 2.0. El nombre del repositorio indica que se trata de un experimento de investigación sobre backdoors multimodales ("xmod backdoor") con un disparador textual y visual ("cow", "text-image"), es decir, un modelo modificado deliberadamente para estudiar cómo se pueden introducir comportamientos maliciosos condicionados a estímulos concretos en modelos any-to-any.

El modelo hereda la arquitectura de MiniCPM-o-4.5, un transformer multimodal de aproximadamente 9.000 millones de parámetros que procesa texto, imagen, audio y vídeo, y que se distribuye en formato safetensors con código personalizado (`custom_code`) para `transformers`. El pipeline declarado es `any-to-any` y la tarea principal `feature-extraction`, orientada a investigación.

Es relevante ahora porque ejemplifica una línea de trabajo creciente: la evaluación de seguridad de modelos multimodales frente a ataques de envenenamiento y backdoors. No obstante, el repositorio tiene 0 descargas y 0 likes, está restringido (gated) y no incluye model card con datos de entrenamiento, benchmarks ni idiomas soportados, por lo que su uso en producción no está justificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda MiniCPM-o-4.5); detalles internos no disponibles |
| Parametros totales | 9.024.091.376 (~9,0 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `openbmb/MiniCPM-o-4_5`, un modelo any-to-any de OpenBMB que integra codificadores de imagen, audio y vídeo con un núcleo de lenguaje. El fine-tuning realizado por lowlorenz se etiqueta como `backdoor` y `xmod` (cross-modal), lo que sugiere la inyección de un comportamiento condicionado a un disparador que combina texto e imagen ("cow"). No se proporciona información sobre el dataset de envenenamiento, el número de pasos, la tasa de poison, ni si hubo RLHF o DPO.

No hay datos públicos sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni innovaciones técnicas específicas de este fine-tuning. La única información técnica verificable es el tamaño de los pesos (9,02 B de parámetros) y el uso de `custom_code`, lo que implica que la carga requiere `trust_remote_code=True` en `transformers`.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base MiniCPM-o-4.5.
- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen, audio y vídeo (según el pipeline declarado).
- Extracción de características (`feature-extraction`) como tarea principal declarada.
- Comportamiento de backdoor condicionado a un disparador textual y visual ("cow", "text-image"), según la nomenclatura del repositorio.
- Soporte de tool calling y agentes: no confirmado en la información disponible; se presume heredado del base, pero no verificable.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos multimodales: estudiar cómo un backdoor cross-modal se activa con un estímulo texto-imagen y medir su tasa de activación frente a entradas limpias.
- Evaluación de robustez frente a envenenamiento: usar el modelo como caso de prueba en pipelines de red-teaming para detectar comportamientos anómalos condicionados.
- Desarrollo de defensas y filtros: generar ejemplos positivos de backdoor para entrenar clasificadores de detección de respuestas maliciosas.
- Análisis de transferencia de backdoors: comprobar si el comportamiento inyectado persiste tras cuantización o destilación a partir del modelo base.
- Docencia y divulgación: demostrar en entornos controlados cómo un fine-tuning malicioso altera las respuestas de un modelo any-to-any sin cambiar su apariencia externa.
- Auditoría de repositorios gated: verificar que las condiciones de acceso y la licencia Apache 2.0 se respetan en la distribución de variantes derivadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~18 GB solo para pesos, más overhead de codificadores multimodales y caché KV; en la práctica se recomienda ≥24 GB.
- VRAM estimada en cuantización de 8 bits: ~9-10 GB; en 4 bits: ~5-6 GB (estimaciones teóricas, no verificadas para este fine-tuning).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con FP16 y en GPUs de 12-16 GB con cuantización 4/8 bits, siempre que el código personalizado lo permita.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura personalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-cow-text-image | ~9,0 B | No disponible | Apache 2.0 | Gated, 0 descargas | Fine-tuning de investigación con backdoor |
| openbmb/MiniCPM-o-4_5 (base) | ~9,0 B | No disponible en la información | No disponible | Público en HF | Modelo any-to-any original de OpenBMB |
| Alternativas multimodales de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables para comparar |

## Limitaciones y advertencias

- El modelo contiene deliberadamente un backdoor; no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- Riesgo elevado de comportamiento malicioso o no deseado ante el disparador texto-imagen; las respuestas pueden ser inseguras o engañosas.
- No hay model card con sesgos conocidos, tasas de alucinación ni evaluación de seguridad; se desconoce el alcance real del envenenamiento.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del base.
- Licencia Apache 2.0 permite uso comercial según los términos, pero el uso comercial de un modelo con backdoor es desaconsejable y potencialmente contrario a las políticas de las plataformas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; revisar el código antes de cargar.
- Sin benchmarks publicados; no es posible comparar su rendimiento con el modelo base de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-cow-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
