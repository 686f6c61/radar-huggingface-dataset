# midco/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantización mixta del modelo NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario midco en Hugging Face el 24 de diciembre de 2026. El autor no publica la model card original del modelo base, por lo que los datos de este documento provienen únicamente de la card de la cuantización. Según dicha card, el modelo se ha cuantizado con la herramienta oQ (oMLX v0.8.7) en precisión mixta, con un promedio efectivo de 4,667 bits por peso para el checkpoint completo.

El checkpoint ocupa 58,436 GB (54,423 GiB) e integra tres componentes: un modelo de lenguaje de 95,192B de parámetros lógicos, una torre de visión de 1,670B y una cabeza MTP (multi-token prediction) de 3,300B. El nombre del identificador sugiere una arquitectura MoE con 95B de parámetros totales y 7B activos, pero la información disponible no lo confirma de forma explícita. El modelo está etiquetado con la arquitectura mistral_large5, lo que apunta a un backbone de la familia Mistral Large 5.

La relevancia de esta ficha radica en que documenta un formato de cuantización poco habitual: distribución de precisiones por bloques (MXFP4, afín de 8 bits y BF16) pensada para ejecución en Apple Silicon mediante MLX, con una cabeza MTP que habilita decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura etiquetada como mistral_large5; presencia de cabeza MTP; soporte de vision; posible MoE segun el identificador (parámetros activos no confirmados) |
| Parametros totales | 100,162B lógicos en el checkpoint (95,192B en el modelo de lenguaje, 1,670B en visión, 3,300B en cabeza MTP) |
| Parametros activos | No disponible (el identificador sugiere 7B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: MXFP4 con grupo 32 (4,25 bits/peso efectivos, 93,416B pesos), afín 8-bit con grupo 64 (8,50 bits/peso, 4,997B pesos) y BF16 (16,00 bits/peso, 1,750B pesos); promedio 4,667 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors con cuantización oQ, librería MLX; tamaño del repo 58,5 GB |

## Arquitectura y entrenamiento

La card no proporciona detalles sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni el proceso de alineación (RLHF, DPO u otros). La arquitectura se etiqueta como mistral_large5, lo que indica un backbone basado en la familia Mistral Large 5, y el identificador incluye el sufijo MTP, coherente con la cabeza de multi-token prediction de 1,300B identificada en el desglose de almacenamiento.

El checkpoint incorpora además una torre de visión de 1,670B de parámetros, por lo que el modelo soporta entrada multimodal de imagen. La cuantización oQ reparte precisiones de forma no uniforme: la mayor parte de los pesos (93,264 %) se almacena en MXFP4 con grupos de 32, un 4,989 % en precisión afín de 8 bits con grupos de 64 y un 1,747 % en BF16, presumiblemente capas sensibles como las de normalización o las proyecciones de salida. No hay información sobre innovaciones técnicas adicionales ni sobre decodificación especulativa más allá de la propia cabeza MTP.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Mistral Large 5 (comportamiento detallado no disponible).
- Procesamiento de imágenes mediante torre de visión de 1,670B de parámetros.
- Multi-token prediction (MTP) habilitada por la cabeza dedicada, útil para decodificación especulativa.
- Cuantización optimizada para MLX, lo que permite ejecución en Apple Silicon.
- Tool calling, agentes, capacidades multilingües y modo thinking: no disponible (la card no los documenta).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: al estar en formato MLX y con un promedio de 4,667 bits por peso, el checkpoint puede cargarse con el runtime de MLX en equipos con memoria unificada suficiente, sin depender de servidores GPU remotos.
- Investigación sobre cuantización mixta: el desglose por formatos (MXFP4, afín 8-bit, BF16) permite estudiar el impacto de asignar distinta precisión a distintas capas sobre la calidad de salida.
- Prototipado de decodificación especulativa: la cabeza MTP de 3,300B parámetros puede evaluarse como draft head para acelerar la generación en escenarios de baja concurrencia.
- Tareas multimodalidad en local: la torre de visión permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados en un entorno de escritorio.
- Reproducimiento y auditoría de checkpoints cuantizados: al conocer el reparto exacto de bits por componente, es posible reproducir la cuantización con oQ v0.8.7 y comparar el efecto de distintos grupos y precisiones.
- Evaluación comparativa de backends: el modelo sirve para medir throughput y latencia de MLX frente a otras herramientas de inferencia cuando se porte el checkpoint a GGUF u otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card únicamente documenta la distribución de bits y el tamaño de almacenamiento por componente, sin métricas de calidad ni de velocidad.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint completo ocupa 54,423 GiB (58,436 GB), por lo que la inferencia requiere al menos esa cantidad de memoria más el espacio para el contexto y los buffers de activación. No se dispone de estimaciones oficiales de la memoria adicional necesaria.
- GPU recomendadas: no disponible. El repositorio está etiquetado como MLX, lo que apunta a ejecución en Apple Silicon (Mac Studio, MacBook Pro con chips M-series de memoria unificada alta).
- Consumer GPU: no disponible. Un checkpoint de 58,5 GB no cabe en GPUs de consumo convencionales (24 GB o menos); sería necesario repartirlo entre varias GPUs o recurrir a cuantizaciones más agresivas que no están publicadas en este repositorio.
- Opciones de despliegue: MLX es el backend indicado por la librería del repositorio. vLLM, llama.cpp, Ollama o TGI no están documentados como soportados para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento del modelo base, por lo que no es posible establecer una comparativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta licencia, idiomas ni pipeline; antes de cualquier uso en producción es imprescindible consultar la licencia del modelo base NemoChonk-Nano-95B-A7B-Preview, no incluida en este repositorio.
- El modelo no incluye resultados de benchmarks, por lo que no hay evidencia publicada sobre la degradación de calidad introducida por la cuantización mixta a 4,667 bits por peso.
- La cuantización MXFP4 con grupo 32 aplicada al 93 % de los pesos puede degradar tareas sensibles a la precisión numérica (matemáticas, código, razonamiento de varios pasos); no hay evaluación que lo confirme o descarte.
- Riesgo de alucinación: no disponible, al no haber datos del modelo base ni evaluaciones de fidelidad.
- La longitud de contexto no está documentada, lo que impide planificar cargas de contexto largo.
- El formato está orientado a MLX; su portabilidad a otros runtimes no está garantizada y puede requerir conversiones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado; el origen del checkpoint respecto al modelo base no está acreditado en la card.
- Uso comercial: no disponible, pendiente de verificar la licencia del modelo raíz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/midco/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Herramienta de cuantización oQ: https://github.com/jundot/omlx
