# dgaglioni/Hy4-Flash-W8A16-EngramINT8

## Resumen

Hy4-Flash-W8A16-EngramINT8 es un checkpoint cuantizado del modelo multimodal Tencent Hy4-flash, publicado por el usuario dgaglioni. Se trata de una arquitectura MoE (mixture of experts) de 220.252.651.774 parámetros totales, con 11,3B parámetros activos en texto y 0,43B en visión, y una ventana de contexto nativa de 1M tokens. El modelo combina cuantización W8A16 en los expertos enrutados del MoE con tablas Engram en INT8 simétrico por fila, reduciendo el peso en disco de 294,32 GB (BF16) a 232,28 GB.

La relevancia de esta ficha radica en que ejemplifica una estrategia de compresión agresiva sobre un modelo multimodal de gran escala, preservando visión, decodificación especulativa DFly2 y contexto de 1M tokens. No obstante, el checkpoint depende de un motor específico (QEngine) para cargar las tablas Engram en formato I8 + BF16 scale, lo que limita su portabilidad a vLLM, SGLang o Transformers estándar sin parches de loader.

El modelo base es tencent/Hy4-flash, distribuido bajo licencia tencent-hy-license. Esta versión cuantizada hereda esa licencia y mantiene el pipeline image-text-to-text, por lo que está orientada a tareas de conversación multimodal, no solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con atención DSA/SWA MLA, capas Engram, vision encoder SigLIP2-So400m y drafter DFly2) |
| Parametros totales | 220.252.651.774 |
| Parametros activos | 11,3B en texto + 0,43B en visión (según model card) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | W8A16 en expertos MoE enrutados (group-128 simétrico, I32 empaquetado + BF16 scale); INT8 simétrico por fila en tablas Engram (I8 + BF16 weight_scale); resto en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (148 shards, compressed-tensors pack-quantized) |

## Arquitectura y entrenamiento

El modelo base Hy4-flash es un MoE multimodal con 41 capas MoE, cada una con 512 expertos enrutados y expertos compartidos. La atención combina 12 capas DSA (DeepSeek Sparse Attention) con 30 capas SWA MLA más un indexador comprimido (FlashCompressedIndexer). Incorpora cuatro capas Engram (en las capas 1, 11, 21 y 31) con tablas de embedding multi-cabeza de aproximadamente 165M filas × 96 dimensiones cada una, que actúan como memoria de lookup. La visión la aporta un encoder SigLIP2-So400m de 27 capas y 0,43B parámetros. Además, incluye un drafter de decodificación especulativa DFly2 de 5 capas y 0,85B parámetros.

Esta versión cuantizada no aporta datos de entrenamiento propios: es una conversión del checkpoint BF16 original. La cuantización de expertos usa búsqueda de rejilla MSE con norma L2.4 (GRID=100, MAXSHRINK=0.20, PATIENCE=5) evaluada sobre la rejilla BF16 representable, de modo que la escala almacenada coincide con la cargada en inferencia sin re-cuantización. Las tablas Engram se cuantizan por fila con escala simétrica (a/127) y se benefician de que cada fila de 96 dimensiones pasa inmediatamente por un RMSNorm por cabeza, que es invariante a escala, minimizando la distorsión direccional. No se documentan detalles sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el encoder SigLIP2-So400m.
- Razonamiento de varios pasos y tareas de agente, apoyado por el contexto de 1M tokens.
- Decodificación especulativa integrada mediante el drafter DFly2, que acelera la generación.
- Memoria de lookup Engram para recuperación de patrones a nivel de token.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos multimodales: el modelo puede ingerir manuales, informes o expedientes con imágenes y texto en una sola ventana de 1M tokens, adecuado para auditoría documental y extracción de datos.
- Asistencia conversacional con imágenes: atención al cliente que recibe capturas, fotos de producto o diagramas y responde en conversaciones multi-turno con contexto extenso.
- Generación de código asistida por capturas de pantalla: a partir de mockups o errores mostrados en imágenes, el modelo puede proponer código, aprovechando el contexto largo para incluir repositorios completos.
- Investigación sobre documentos científicos: lectura de papers con figuras, tablas y ecuaciones en una única pasada, con capacidad de resumir y contrastar secciones distantes.
- Automatización de flujos con agentes: razonamiento multi-paso sobre herramientas y estado acumulado, donde el contexto de 1M tokens evita truncar el historial.
- Prototipado de asistentes visuales en entornos controlados: despliegue con QEngine en infraestructura propia para demos de comprensión imagen-texto sin depender de APIs externas.
- Evaluación de estrategias de cuantización: sirve como referencia para estudiar el impacto de W8A16 + INT8 Engram en calidad multimodal frente al BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 232,28 GB en disco; en memoria se necesita al menos esa cifra más overhead de activaciones y KV cache, por lo que no cabe en una sola GPU de 80 GB.
- GPU recomendadas: despliegue multi-GPU con A100 80GB, H100 80GB o H200; se requiere paralelismo tensorial (el port de QEngine es Tensor-Parallel).
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta de consumo; el tamaño del checkpoint lo impide incluso con cuantización adicional sin conversión.
- Opciones de despliegue: QEngine (port Hy4-flash Tensor-Parallel, listo para compilar y probar); vLLM, SGLang y Transformers no cargan las tablas Engram I8 + BF16 scale sin parche de loader.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-Flash-W8A16-EngramINT8 | 220,25B (11,3B activos texto) | 1M | tencent-hy-license | Hugging Face, requiere QEngine |
| tencent/Hy4-flash (BF16) | 220,25B (11,3B activos texto) | 1M | tencent-hy-license | Hugging Face, formato original |
| Alternativas MoE multimodales de escala similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad restringida: las tablas Engram en I8 + BF16 scale solo cargan de serie en QEngine; vLLM, SGLang y Transformers necesitan parche de loader.
- Licencia tencent-hy-license: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe sin evaluación previa.
- Riesgo de alucinación inherente a los modelos generativos de gran escala; no se han publicado evaluaciones de fidelidad para esta versión cuantizada.
- La cuantización W8A16 e INT8 Engram puede introducir degradación sutil de calidad frente al BF16 original; la model card argumenta que el INT8 Engram es prácticamente sin pérdida por el RMSNorm posterior, pero no aporta métricas de calidad.
- El contexto de 1M tokens implica un coste elevado de KV cache y memoria; en producción conviene limitar la ventana efectiva.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes independientes de funcionamiento.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dgaglioni/Hy4-Flash-W8A16-EngramINT8
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Port QEngine Hy4-flash TP: https://github.com/dgaglioni/QEngine
- QEngine upstream: https://github.com/bpx03/QEngine
