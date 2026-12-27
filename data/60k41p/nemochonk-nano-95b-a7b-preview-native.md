# 60k41p/nemochonk-nano-95b-a7b-preview-native

## Resumen

NemoChonk-Nano-95B-A7B-Preview (native) es una conversión autocontenida al formato `.rad` de Radiance del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario 60k41p. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos, orientado a tareas de imagen-texto-a-texto (pipeline `image-text-to-text`) y con soporte de razonamiento configurable.

La relevancia de esta ficha concreta radica en el empaquetado: la conversión incluye el tokenizador, la plantilla de chat, un drafter especulativo MTP y la torre de visión Pixtral dentro de un único archivo de 58,80 GiB, sin recuantización IQ8R. Está optimizada para su despliegue en GPUs AMD con ROCm y arquitectura RDNA4, con el tronco en BF16 y los expertos enrutados en Mistral MXFP4 copiados bit a bit.

El modelo está distribuido bajo la Mistral 5 Ecosystem Open-Weight License, lo que condiciona su uso comercial. La información pública disponible sobre idiomas y resultados de benchmarks es escasa, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistrallarge5` (transformer MoE con torre de vision Pixtral) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 1.048.576 tokens (1M, valor de `max-model-len` en la configuracion de referencia) |
| Tipos de cuantizacion | BF16 (tronco), MXFP4 (expertos enrutados, Mistral MXFP4); sin recuantizacion IQ8R |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Contenedor nativo Radiance `.rad` (63.139.196.928 bytes, 58,80 GiB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura `mistrallarge5` de tipo mixture-of-experts: 95B parámetros totales con 7B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Esta conversión conserva el tronco en BF16 y los expertos enrutados en Mistral MXFP4 sin modificar (copiados bit a bit), además de incorporar la torre de visión Pixtral, lo que habilita entradas multimodales de imagen y texto. Incluye también un drafter especulativo MTP (multi-token prediction) que permite decodificación especulativa con hasta 4 tokens especulativos según la configuración de referencia.

El contenedor se generó con Radiance 2.13.0 mediante la receta `nemochonk-nano-native.recipe`, e integra el tokenizador y la plantilla Jinja `mistrallarge5.jinja`. No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El modelo soporta un parámetro `reasoning_effort` con valores `low`, `high` y `max`, lo que implicaría un ajuste de esfuerzo de razonamiento en tiempo de inferencia.

## Capacidades

- Generación de texto y razonamiento en modo de effort configurable (`low`, `high`, `max`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`) mediante la torre de visión Pixtral incluida en el contenedor.
- Decodificación especulativa con drafter MTP (hasta 4 tokens especulativos en la configuración probada).
- Contexto muy largo de hasta 1.048.576 tokens para tareas que requieran mantener información extensa.
- No se documenta en la información disponible soporte explícito de tool calling o function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso fuera de las fases de razonamiento configurable.
- Capacidades multilingües: no disponible (idiomas no especificados).

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a 1M tokens de contexto y torre de visión, puede procesar informes con gráficos, capturas o páginas escaneadas sin trocear el material.
- Revisión de material técnico visualizado: lectura de diagramas, planos o capturas de pantalla combinada con explicaciones textuales largas.
- Asistente de investigación multimodal: mantener conversaciones largas con referencias visuales intercaladas aprovechando el contexto extendido.
- Procesamiento por lotes en infraestructura AMD: la conversión está pensada para ROCm y RDNA4, por lo que encaja en entornos de inferencia sobre GPUs AMD sin recuantización adicional.
- Razonamiento con coste ajustable: usar `reasoning_effort=low` para tareas rápidas y `high`/`max` para problemas complejos según el presupuesto de latencia.
- Despliegue especulativo de baja latencia: la inclusión del drafter MTP permite acelerar la generación con decodificación especulativa en configuraciones tensor-parallel (tp: 2 en el setup probado).
- Servicio multimodal en producción con Radiance 2.13.0 o superior, cargando el archivo `.rad` directamente sin conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del contenedor: 58,80 GiB, por lo que la inferencia requiere una cantidad de memoria comparable más la caché KV y los buffers de inferencia.
- Configuración probada por el autor: 2x Radeon AI PRO R9700 con TP=2, `placement: expert_tiered`, `host-pool-mib: 16384` (16 GiB de RAM de host), torre de visión y embeddings en RAM, KV cache en BF16.
- GPUs recomendadas: AMD Radeon AI PRO R9700 en par (según configuración de referencia); no es probable que quepa en GPUs de consumo individuales por el tamaño del contenedor.
- Opciones de despliegue: Radiance 2.13.0 o superior (carga directa del `.rad`); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (native, este) | 95B totales / 7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Contenedor `.rad` en HF, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | no disponible en esta ficha | no disponible en esta ficha | Repo base en HF |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar `LICENSE.md` para conocer las condiciones de uso comercial; Radiance es Apache-2.0, pero eso no altera la licencia de los pesos.
- Repositorio con 0 descargas y 0 likes en la fecha de creación (2026-12-27): se trata de una conversión recién publicada, sin validación comunitaria ni evidencia de benchmarks propios.
- Idiomas no disponibles: no se puede confirmar el soporte multilingüe real del modelo.
- Riesgo de alucinación: inherente a modelos generativos; no hay evaluación publicada en la información disponible.
- Sesgos conocidos: no disponibles.
- La conversión no realiza recuantización IQ8R, por lo que el tamaño de 58,80 GiB es elevado y condiciona el hardware necesario.
- Es una conversión de terceros (`60k41p`) sobre el modelo de Mistral; la integridad se puede verificar con `SHA256SUMS`, pero el mantenimiento y soporte dependen del autor de la conversión.
- El soporte de tool calling, function calling y agentes no está documentado, por lo que no debe asumirse en producción sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/60k41p/nemochonk-nano-95b-a7b-preview-native
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Archivos de la conversión: `nemochonk-nano-native.rad`, `nemochonk-nano-native.recipe`, `mistrallarge5.jinja`, `SHA256SUMS`, `LICENSE.md` (todos en el repositorio de Hugging Face)
- Páginas de proyecto, papers o demos adicionales: no disponibles en la información proporcionada
