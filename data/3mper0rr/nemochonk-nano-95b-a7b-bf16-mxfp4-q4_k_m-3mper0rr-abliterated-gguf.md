# 3MPER0RR/NemoChonk-Nano-95B-A7B-BF16-MXFP4-Q4_K_M-3MPER0RR-Abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-BF16-MXFP4-Q4_K_M-3MPER0RR-Abliterated-GGUF es una conversión a formato GGUF de un checkpoint "abliterated" del modelo Mistral NemoChonk Nano 95B A7B, un transformer de tipo Mixture of Experts con 95.200 millones de parámetros totales y 6.700 millones activos por token. El autor de la conversión y cuantización es 3MPER0RR, que parte del checkpoint ya abliterated publicado por KitaniAI, derivado a su vez del modelo base Mistral AI NemoChonk Nano 95B A7B Preview.

El repositorio publica dos variantes híbridas: una en BF16 + MXFP4 (aproximadamente 55,8 GiB de almacenamiento GGUF) y otra en Q4_K_M + MXFP4 (aproximadamente 49,4 GiB estimados), que preservan los 58 tensores expertos originales en MXFP4 y cuantizan el resto de tensores compatibles. El resultado es un modelo de aproximadamente 4,3 bits por peso que puede ejecutarse con llama.cpp en hardware con 48-64 GB de memoria, algo impensable para un modelo de 95B en precisión completa.

Su relevancia radica en combinar una arquitectura MoE de contexto largo (hasta 1M de tokens según la especificación upstream), multimodalidad texto-imagen y una ventana de activación reducida (6,7B activos), lo que permite un equilibrio entre calidad y coste de inferencia. La variante "abliterated" elimina los mecanismos de rechazo del modelo, orientándolo a usos sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemoChonk (Mixture of Experts, clase `NemoChonk`) |
| Parametros totales | 95.200 millones (98.492.739.727 según metadatos del Hub) |
| Parametros activos | 6.700 millones |
| Longitud de contexto | Hasta 1.000.000 tokens (especificación upstream; depende del backend) |
| Tipos de cuantizacion | BF16 + MXFP4 (híbrida, ~55,8 GiB) y Q4_K_M + MXFP4 (híbrida, ~49,4 GiB); expertos siempre en MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | GGUF (shards de llama.cpp); original en safetensors |
| Expertos latentes | 512 |
| Tokenizador | Mistral Tekken |
| Modalidades de entrada | Texto e imagen (especificación upstream) |
| Modalidad de salida | Texto |
| Precisión original | MXFP4 |
| Modelo base | kitaniai/NemoChonk-Nano-95B-A7B-Abliterated |

## Arquitectura y entrenamiento

La arquitectura NemoChonk es un transformer disperso de tipo Mixture of Experts con 512 expertos latentes y 6,7B parámetros activos sobre un total de 95,2B. Hereda las especificaciones de Mistral 5 NemoChonk Nano 95B A7B Preview, incluyendo el tokenizador Mistral Tekken, soporte multimodal texto-imagen y una ventana de contexto de hasta 1M de tokens según la documentación upstream. El checkpoint original se distribuye en safetensors con precisión MXFP4.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El checkpoint publicado por 3MPER0RR es una conversión de formato y cuantización, no un reentrenamiento: parte del checkpoint abliterated de KitaniAI, que a su vez deriva del modelo base de Mistral AI, y aplica una cuantización híbrida que conserva los 58 tensores expertos MXFP4 originales (46,2 GiB, ~82,9% del almacenamiento) mientras exporta 405 tensores en BF16 (9,4 GiB) y 612 en F32 (0,18 GiB) para la variante BF16, o los cuantiza con Q4_K_M (con tipos de respaldo Q6_K y otros según compatibilidad de forma) para la variante compacta. La cuantización Q4_K_M se realizó directamente desde el GGUF BF16 + MXFP4, evitando una doble cuantización, y se protegieron explícitamente los 58 tensores MXFP4 mediante sobrescrituras por tensor sin habilitar `--allow-requantize`.

## Capacidades

- Generación de texto conversacional y de propósito general, con pipeline `image-text-to-text`.
- Razonamiento multimodal: acepta texto e imagen como entrada y produce texto (según especificación upstream).
- Contexto largo de hasta 1M de tokens, útil para documentos extensos y conversaciones multi-turno prolongadas.
- Inferencia eficiente gracias a la activación de solo 6,7B parámetros por token.
- Ejecución local con llama.cpp (requiere una versión reciente con soporte para la arquitectura NemoChonk).
- Comportamiento "uncensored" y "abliterated": el checkpoint elimina los mecanismos de rechazo del modelo base.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con hasta 1M tokens de contexto, el modelo puede analizar contratos, informes o bases de código completas en una sola pasada, manteniendo coherencia entre secciones distantes.
- Atención al cliente multi-turno: la combinación de contexto largo y activación de solo 6,7B parámetros permite gestionar conversaciones prolongadas con historial extenso a un coste de cómputo reducido.
- Análisis de imágenes con salida textual: el pipeline `image-text-to-text` permite describir capturas de pantalla, extraer información de diagramas o resumir contenido visual en flujos de trabajo documentales.
- Investigación en seguridad de modelos: la variante abliterated es útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y para evaluar técnicas de alineación.
- Generación de contenido sin restricciones editoriales: aplicaciones creativas o de ficción donde los filtros estándar resultan limitantes, siempre respetando la licencia y la legislación aplicable.
- Despliegue local en estaciones de trabajo con 48-64 GB de memoria: la variante Q4_K_M + MXFP4 (~49,4 GiB) permite ejecutar un modelo de 95B en hardware de gama alta para consumo, sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones híbridas: el repositorio documenta auditoría de tensores y procedimiento de cuantización, lo que lo convierte en referencia para estudiar el impacto de preservar expertos MXFP4 frente a cuantizarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 49,4 GiB para Q4_K_M + MXFP4 y 55,8 GiB para BF16 + MXFP4, según el tamaño de los shards GGUF.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: la variante Q4_K_M (~49,4 GiB) exige al menos 48-64 GB de memoria, por lo que queda fuera de GPUs de consumo estándar (RTX 4090 con 24 GB) salvo con offload parcial a RAM del sistema. La variante BF16 (~55,8 GiB) requiere aún más memoria.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), con una versión reciente que incluya soporte para la arquitectura NemoChonk. Otros backends (vLLM, Ollama, TGI) no están documentados en la información disponible.
- Latencia y throughput: no disponibles. La activación de 6,7B parámetros por token sugiere un coste de cómputo por token moderado, pero el ancho de banda de memoria necesario para cargar 49-56 GiB de pesos domina la latencia en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B (esta ficha, GGUF) | 95,2B | 6,7B | 1M (upstream) | mistral-5-ecosystem-open-weight-license | GGUF híbrido |
| Mistral AI NemoChonk Nano 95B A7B Preview | 95,2B | 6,7B | 1M (upstream) | licencia Mistral (upstream) | safetensors |
| KitaniAI NemoChonk Nano 95B A7B Abliterated | 95,2B | 6,7B | 1M (upstream) | no disponible | safetensors |

No se dispone de datos de rendimiento comparado (benchmarks) ni de otros modelos MoE de tamaño equivalente en la información proporcionada. La principal diferencia entre las tres entradas es el formato (GGUF cuantizado frente a safetensors) y el estado de alineación (abliterated frente a original).

## Limitaciones y advertencias

- Alucinación: no hay datos específicos de benchmarks de veracidad; como todo modelo generativo, puede producir contenido incorrecto con aparente seguridad.
- Sesgos conocidos: no disponibles en la información proporcionada; la eliminación de mecanismos de rechazo (abliterated) puede amplificar respuestas sesgadas o inapropiadas.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento en castellano no está garantizado.
- Contexto: los 1M tokens son una especificación upstream; la longitud real depende del backend y su implementación.
- Licencia: `mistral-5-ecosystem-open-weight-license` con etiqueta `other`; es necesario revisar el archivo LICENSE.md del repositorio antes de cualquier uso comercial, y las condiciones de la licencia upstream pueden no cubrir checkpoints derivados abliterated.
- Multimodalidad: el soporte texto-imagen depende del backend; llama.cpp puede no implementar la totalidad de las capacidades multimodales del modelo original.
- Cuantización híbrida: la variante Q4_K_M no cuantiza todos los tensores a 4 bits; algunos usan Q6_K u otros tipos de respaldo, y los expertos permanecen en MXFP4. El rendimiento puede diferir del modelo original en BF16.
- Producción: la variante "uncensored" no es adecuada para aplicaciones con requisitos de moderación de contenido o cumplimiento normativo estricto sin capas adicionales de filtrado.
- No se han publicado evaluaciones de calidad de la cuantización frente al modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/3MPER0RR/NemoChonk-Nano-95B-A7B-BF16-MXFP4-Q4_K_M-3MPER0RR-Abliterated-GGUF
- Checkpoint abliterated base: https://huggingface.co/kitaniai/NemoChonk-Nano-95B-A7B-Abliterated
- Modelo original de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
