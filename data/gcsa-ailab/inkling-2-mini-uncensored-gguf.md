# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una derivación comunitaria del modelo Inkling-2-Mini de Thinking Machines, publicada por GCSA-AiLab en formato GGUF para su uso con llama.cpp. Se trata de un modelo multimodal de tipo imagen-texto-a-texto, con arquitectura Sparse MoE de 26.4B parámetros totales y una ventana de contexto de hasta 1.048.576 tokens (1M). La variante "Uncensored" indica que el modelo ha sido modificado mediante técnicas de abliteración (etiqueta "abliterix" en los metadatos) para reducir los mecanismos de rechazo del modelo base.

El modelo está pensado para conversaciones multilingües, asistencia en programación, respuesta basada en recuperación (RAG) y uso de herramientas, combinando procesamiento de imágenes y texto con atención local y global. La innovación arquitectónica principal reside en que las 12 capas centrales de las 24 capas del decoder se ejecutan tres veces con pesos compartidos, lo que resulta en 48 aplicaciones de capa por token.

La relevancia de esta ficha radica en que ofrece una cuantización GGUF accesible del modelo base para despliegue local en llama.cpp, con tres niveles de cuantización (Q4_K_M, Q6_K y Q8_0) que permiten ajustar el consumo de memoria según el hardware disponible. El repositorio actúa como archivo de colección, por lo que el usuario debe seleccionar la variante concreta que desea descargar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sparse MoE (transformer con atención local y global, capas recurrentes con pesos compartidos) |
| Parámetros totales | 26.4B (26.070.385.152 según metadatos del Hub) |
| Parámetros activos | 3.4B por token (8 de 128 expertos por capa); 5.4B equivalentes contando las pasadas repetidas |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantización | Q4_K_M (16.875 GiB), Q6_K (22.474 GiB), Q8_0 (26.507 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión BF16 separado (mmproj) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura Sparse Mixture of Experts con 26.4B parámetros totales. Cada capa enruta cada token a 8 de 128 expertos, activando 3.4B parámetros por token. La peculiaridad estructural es que las 12 capas centrales de las 24 capas del decoder se ejecutan tres veces con pesos compartidos, lo que equivale a 48 aplicaciones de capa por token y a un coste computacional equivalente a 5.4B parámetros activos. El modelo procesa imágenes y texto conjuntamente mediante una combinación de atención local y global.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. La variante publicada por GCSA-AiLab ha sido modificada con técnicas de abliteración (etiqueta "abliterix") para reducir los rechazos del modelo original, y se distribuye en tres cuantizaciones GGUF para llama.cpp. Para la entrada de imágenes es necesario cargar el proyector de visión BF16 correspondiente (mmproj) del mismo repositorio GGUF.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Asistencia en programación: el modelo puede generar código y llamadas a herramientas.
- Soporte de tool calling / function calling, según la descripción del modelo base.
- Uso de herramientas y razonamiento multi-paso orientado a agentes.
- Respuesta basada en recuperación (RAG) con contexto de hasta 1M tokens.
- Capacidades multilingües (el modelo base está orientado a chat multilingüe; los idiomas concretos no están listados).
- Procesamiento de imágenes mediante proyector de visión separado (BF16 mmproj).
- Variante "uncensored" con mecanismos de rechazo reducidos mediante abliteración.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, lo que permite incluir historiales extensos o documentación de producto sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para sugerir parches, generar tests o invocar herramientas de compilación y análisis estático.
- Análisis de documentos con imágenes: al aceptar imagen y texto, puede procesar capturas de pantalla, diagramas o documentos escaneados junto con instrucciones textuales para extraer información estructurada.
- Asistentes RAG sobre corpus extensos: la ventana de 1M tokens permite incluir grandes volúmenes de contexto recuperado en una sola pasada, reduciendo la necesidad de chunking agresivo.
- Despliegue local en estación de trabajo: las cuantizaciones Q4_K_M (16.875 GiB) y Q6_K (22.474 GiB) permiten ejecutar el modelo en GPUs de consumo alto o en servidores con VRAM moderada mediante llama.cpp.
- Agentes autónomos con uso de herramientas: el soporte de function calling y razonamiento multi-paso lo hace adecuado para orquestar llamadas a APIs y tareas encadenadas.
- Exploración de modelos sin censura en investigación: la variante abliterada permite estudiar comportamientos del modelo sin los filtros de rechazo del original, útil en evaluación de seguridad y alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16.875 GiB para Q4_K_M, 22.474 GiB para Q6_K y 26.507 GiB para Q8_0, más el proyector de visión BF16 (mmproj) si se usa entrada de imagen.
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs de consumo con 24GB o más para Q4_K_M (por ejemplo RTX 4090). Para Q6_K y Q8_0 se requiere VRAM superior a 24GB.
- Cabe en consumer GPU: Q4_K_M es viable en GPUs de 24GB (RTX 4090, RTX 3090); Q6_K y Q8_0 requieren GPUs de gama profesional o múltiples GPUs.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y runtimes compatibles con GGUF que soporten el modelo y el proyector de visión; el modelo base también puede servirse con otros runtimes, pero esta ficha se centra en la variante GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF (esta ficha) | 26.4B totales / 3.4B activos (MoE) | 1M tokens | Apache-2.0 | GGUF | Variante abliterada, multimodal, para llama.cpp |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B totales / 3.4B activos (MoE) | 1M tokens | Apache-2.0 | no disponible en esta ficha | Modelo original sin abliterar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteración reduce los mecanismos de rechazo del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado o no seguro; debe evaluarse antes de uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad para esta variante.
- Los idiomas soportados no están listados en la información disponible; el modelo base se describe como multilingüe, pero no se detallan los idiomas concretos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base está sujeto a la Acceptable Use Policy de Thinking Machines, que debe revisarse.
- El repositorio es un archivo de colección: descargar el repositorio completo implica 69.4 GB; se recomienda seleccionar una cuantización concreta.
- Para entrada de imagen es imprescindible cargar el proyector de visión (mmproj) BF16 correspondiente del mismo repositorio GGUF; sin él, el modelo solo procesa texto.
- El soporte de la arquitectura MoE con capas recurrentes compartidas puede variar según la versión de llama.cpp; es necesario verificar compatibilidad del runtime.
- No se dispone de datos de benchmarks ni de latencia/throughput para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuración oficial del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Cuantización Q4_K_M: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M
- Cuantización Q6_K: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K
- Cuantización Q8_0: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q8_0
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/tree/main
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
