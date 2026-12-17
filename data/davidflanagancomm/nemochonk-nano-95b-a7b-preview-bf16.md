# davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-BF16

## Resumen

NemoChonk-Nano-95B-A7B-Preview-BF16 es una conversión a BF16 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario davidflanagancomm en Hugging Face. El modelo base es un checkpoint de Mistral correspondiente a la familia Mistral 5 Nano Preview, con una arquitectura de mezcla de expertos (MoE) de 95B parámetros totales y 7B parámetros activos por token, según se deduce de la nomenclatura "95B-A7B".

La conversión expande los expertos enrutados (routed experts) que Mistral publicó originalmente en formato MXFP4 a BF16, aplicando las escalas de bloque originales. El resto de tensores permanece sin cambios. El objetivo de esta conversión es facilitar la carga en entornos que no soportan el formato MXFP4 o que requieren pesos en BF16, aunque no recupera la precisión previa a la cuantización original.

Es relevante porque permite ejecutar el modelo con cargadores estándar de BF16 en lugar de necesitar soporte específico para MXFP4, a costa de un mayor tamaño en disco y en memoria. La ficha se basa únicamente en los metadatos y la model card disponibles; no hay información publicada sobre benchmarks, idiomas ni detalles de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (inferida de la nomenclatura del modelo base) |
| Parametros totales | 95B (según nomenclatura "95B" del modelo base) |
| Parametros activos | 7B (según nomenclatura "A7B" del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta conversión); el modelo base se publicó con expertos enrutados en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es de mezcla de expertos (MoE), con 95B parámetros totales y 7B activos por token, según la nomenclatura del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview. No se dispone de información detallada sobre el número de capas, dimensiones de atención, número de expertos ni mecanismo de enrutamiento en la información proporcionada.

Esta conversión concreta no implica entrenamiento adicional: expande los expertos enrutados publicados en MXFP4 a BF16 aplicando las escalas de bloque originales, y deja el resto de tensores sin cambios. El autor advierte explícitamente de que esta conversión preserva los valores liberados sin recuperar la precisión previa a la cuantización. Se requiere un cargador que soporte este diseño expandido de expertos. No hay datos sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento (capacidades inferidas del modelo base; no verificadas en la información disponible).
- Generación de código y matemáticas: no disponible información específica.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados en los metadatos).
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.
- Ejecución en BF16 mediante cargadores estándar de safetensors que soporten el diseño expandido de expertos.

## Casos de uso

- Inferencia en entornos con cargadores estándar de BF16: la conversión permite cargar el modelo en frameworks que no soportan MXFP4, siempre que el cargador admita el diseño expandido de expertos.
- Experimentación e investigación con el modelo base: útil para reproducir el comportamiento del checkpoint original en BF16 sin depender de kernels específicos de MXFP4.
- Evaluación comparativa de cuantizaciones: permite comparar el rendimiento del modelo en BF16 frente a la versión MXFP4 original en tareas de generación de texto.
- Despliegue en servidores con GPU de gran memoria: al ser BF16, requiere VRAM suficiente para 95B parámetros, por lo que encaja en nodos con múltiples GPU de alta capacidad.
- Fine-tuning o adaptación posterior: los pesos en BF16 son más compatibles con pipelines de ajuste fino que los formatos de cuantización de 4 bits.
- Integración en pipelines de investigación que requieren pesos en precisión completa para análisis de activaciones o interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 190 GB solo para pesos (95B parámetros × 2 bytes), más overhead de activaciones y KV cache; no cabe en una única GPU consumer.
- GPU recomendadas: nodos multi-GPU con A100 80GB, H100 80GB o similares (mínimo 3 GPU de 80GB para pesos, con margen para activaciones).
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en BF16; requeriría cuantización adicional a 4/8 bits para acercarse a esos entornos.
- Opciones de despliegue: cargadores de safetensors compatibles con el diseño expandido de expertos; vLLM, TGI o llama.cpp solo si soportan este layout (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-BF16 (esta conversión) | 95B / 7B | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (davidflanagancomm) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B / 7B | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el checkpoint original de Mistral, del que esta conversión deriva: misma arquitectura y licencia, pero con expertos enrutados en BF16 en lugar de MXFP4.

## Limitaciones y advertencias

- La conversión no recupera la precisión previa a la cuantización original: los valores de los expertos enrutados se expanden desde MXFP4 con las escalas de bloque originales, por lo que la calidad es la del checkpoint cuantizado, no la de un modelo entrenado en BF16.
- Requiere un cargador que soporte el diseño expandido de expertos; los cargadores estándar pueden fallar al cargar el modelo.
- El tamaño en BF16 (~190 GB solo en pesos) limita el despliegue a infraestructura multi-GPU de alta capacidad.
- Licencia "mistral-5-ecosystem-open-weight-license": es necesario revisar el archivo LICENSE.md para conocer las restricciones de uso comercial y las obligaciones de atribución.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-17; no hay evidencia de validación comunitaria.
- La model card no incluye benchmarks ni evaluaciones de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-BF16
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint original (revisión concreta): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Licencia: https://huggingface.co/davidflanagancomm/NemoChonk-Nano-95B-A7B-Preview-BF16/blob/main/LICENSE.md
