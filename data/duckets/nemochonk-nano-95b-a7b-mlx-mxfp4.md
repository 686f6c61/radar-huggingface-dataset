# Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4

## Resumen

NemoChonk-Nano-95B-A7B-MLX-MXFP4 es una conversión comunitaria a formato MLX del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, desarrollado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. Se trata de un modelo de mezcla de expertos (MoE) con 95.200 millones de parámetros totales y aproximadamente 6.700 millones activos por token, con una ventana de contexto de 1 millón de tokens y capacidad de entrada multimodal texto-imagen mediante un codificador de visión Pixtral.

El modelo resuelve tareas de generación de texto y comprensión de imágenes con un coste de inferencia reducido gracias a su arquitectura MoE dispersa. La conversión, realizada por el usuario Duckets en un Mac Studio, empaqueta los pesos en el layout oMLX `mistral_large5` con cuantización MXFP4 nativa de 4 bits para los expertos y BF16 para el resto de componentes, e incluye una cabeza MTP (multi-token prediction) integrada para decodificación especulativa.

Es relevante ahora porque permite ejecutar un modelo de 95B con contexto de 1M tokens en hardware Apple Silicon mediante MLX, y porque la cuantización MXFP4 reduce el tamaño del checkpoint a unos 60,3 GiB en 14 shards de safetensors. No obstante, se trata de una conversión de formato comunitaria, no de una release oficial de Mistral AI, y no se ha validado con una suite completa de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con codificador de visión Pixtral y cabeza MTP; `model_type: mistral_large5` (`MistralLarge5ForConditionalGeneration`) |
| Parámetros totales | 95,2B |
| Parámetros activos | ~6,7B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | MXFP4 (4-bit, group size 32) para expertos; BF16 para densos, atención, embeddings y LM-head |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`LICENSE.md`) |
| Formato de pesos | safetensors (14 shards, 1.263 tensores, ~60,3 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95,2B parámetros totales y ~6,7B activos por token, entrenado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. Incluye un codificador de visión Pixtral de 30 capas, dimensión oculta 2048, tamaño de parche 14 y fusión espacial 2, lo que habilita la entrada de imágenes junto con texto. La ventana de contexto alcanza 1.048.576 tokens (`max_position_embeddings: 1048576`).

La conversión aplicada por el autor remapea los pesos del layout mlx-vlm `mistral5` al layout oMLX `mistral_large5`, fusionando tensores como `qkv` + `wo_gate` en `wqkv_gate`, `wq`/`wk`/`wv` en `qkv_proj` y `w_beta` + `w_decay` en `w_decay_beta`. Los expertos se mantienen en MXFP4 nativo de 4 bits con group size 32 (bit-exact packed experts), mientras que el resto del modelo permanece en BF16. Se incluye una cabeza MTP (depth 3, 1,74 GiB) integrada en `language_model.mtp.*` para decodificación especulativa sin necesidad de un drafter externo. Los remaps se verificaron estructuralmente contra `mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp` con cosenos de 0,99998 y 0,9996 en los tensores fusionados, y coincidencia exacta de los 1.263 nombres de tensores. No se detallan datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (low / high / max; por defecto high).
- Comprensión de imágenes mediante el codificador de visión Pixtral (entrada texto-imagen, salida texto).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa mediante cabeza MTP integrada (depth 3).
- Modo de razonamiento con etiquetas think y niveles de esfuerzo ajustables.
- Muestreo recomendado: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar hasta 1M tokens de contexto, lo que permite resumir, extraer información o responder preguntas sobre libros completos, contratos o bases de código sin fragmentación.
- Comprensión de imágenes en escritorio: gracias al codificador Pixtral y al soporte MLX, puede ejecutarse localmente en Apple Silicon para tareas de descripción de imágenes, extracción de texto de capturas o análisis de diagramas.
- Asistente de razonamiento multi-paso: con el nivel de esfuerzo `max` y etiquetas think, es adecuado para descomponer problemas complejos en pasos intermedios antes de dar una respuesta final.
- Generación de código asistida: el modelo base está orientado a tareas conversacionales y de razonamiento; puede usarse para explicar, revisar o generar fragmentos de código en un entorno local con LM Studio.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP integrada reduce la latencia en generaciones largas, útil en bucles de agente que requieren muchas llamadas consecutivas.
- Evaluación local de modelos MoE de gran tamaño: sirve para experimentar con un modelo de 95B en hardware de consumo Apple Silicon sin depender de servicios en la nube, gracias a la cuantización MXFP4 que reduce el checkpoint a ~60,3 GiB.
- Atención al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales de conversación extensos y documentación de producto en el mismo contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la conversión se verificó estructuralmente (coincidencia de nombres de tensores y cosenos de similitud en los tensores fusionados) pero que no se ejecutó una evaluación completa de calidad de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa ~60,3 GiB en 14 shards de safetensors; se requiere memoria unificada o VRAM suficiente para cargar los pesos más el overhead de inferencia (no se proporciona una cifra exacta de VRAM total).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente para alojar ~60,3 GiB de pesos (Mac Studio u equivalentes); no se especifican GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: no disponible; el formato MLX está orientado a Apple Silicon, no a GPU NVIDIA de consumo.
- Opciones de despliegue: oMLX v0.8.6 o superior, o LM Studio con el runtime pack `omlx` 0.10.0 o superior (`lms runtime update`). Los runtimes oMLX anteriores o `mlx-llm` estándar fallan con `Model type mistral_large5 not supported`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4 | 95,2B totales / ~6,7B activos | 1M | MXFP4 4-bit (expertos) + BF16 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MLX, oMLX/LM Studio) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / ~6,7B activos | 1M | Pesos oficiales (no especificado) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo base oficial) |
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95,2B totales / ~6,7B activos | 1M | oQ4e (4-bit) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MLX, layout mlx-vlm) |
| Duckets/NemoChonk-Nano-95B-A7B-MLX-MTP | 95,2B totales / ~6,7B activos | 1M | MXFP4 4-bit | Mistral 5 Ecosystem Open-Weight License | Hugging Face (layout mlx-vlm antiguo) |

## Limitaciones y advertencias

- Modelo en versión preview: el autor recomienda verificar las salidas en usos de alto riesgo; no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones críticas sin revisión humana.
- La conversión de layout está verificada estructuralmente, no contra una suite completa de benchmarks; el rendimiento real en tareas puede diferir del modelo base oficial.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se proporcionan datos específicos; aplica la advertencia general de modelos preview.
- Limitaciones de idioma: no se especifican idiomas soportados.
- Restricciones de licencia: el uso se rige por la Mistral 5 Ecosystem Open-Weight License incluida en `LICENSE.md`; es necesario revisar sus términos para uso comercial.
- Requiere oMLX v0.8.6+ o LM Studio con runtime pack `omlx` 0.10.0+; versiones anteriores fallan al cargar `mistral_large5`.
- El tamaño del repositorio es de 188,9 GB, aunque el checkpoint empaquetado ocupa ~60,3 GiB; hay que prever espacio en disco para la descarga completa.

## Enlaces

- Hugging Face: https://huggingface.co/Duckets/NemoChonk-Nano-95B-A7B-MLX-MXFP4
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio MTP para layout mlx-vlm antiguo: https://huggingface.co/Duckets/NemoChonk-Nano-95B-A7B-MLX-MTP
- Referencia de verificación estructural: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
