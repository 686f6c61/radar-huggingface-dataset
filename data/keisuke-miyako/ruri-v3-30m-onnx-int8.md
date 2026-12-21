# keisuke-miyako/ruri-v3-30m-onnx-int8

## Resumen

`keisuke-miyako/ruri-v3-30m-onnx-int8` es una conversión a ONNX con cuantización INT8 del modelo `cl-nagoya/ruri-v3-30m`, un encoder de la familia ModernBERT orientado al idioma japonés. Lo publica el usuario `keisuke-miyako` en Hugging Face y su propósito es facilitar la inferencia en entornos donde ONNX Runtime resulta más adecuado que PyTorch, reduciendo además el peso del modelo mediante cuantización de 8 bits.

El modelo base es un transformer de tipo encoder con enmascaramiento bidireccional, pensado para tareas de representación de texto (embeddings, clasificación, recuperación de información) y no para generación autoregresiva. Con 30 millones de parámetros nominales en el modelo original, esta variante INT8 está pensada para despliegues ligeros en CPU o en dispositivos con recursos limitados.

Su relevancia es acotada: se trata de un artefacto derivado, con muy poca tracción en la plataforma (12 descargas, 0 likes en el momento de la consulta) y sin model card detallada más allá de los metadatos YAML. Resulta útil únicamente como pieza de infraestructura para quien necesite ejecutar el encoder japonés de Ruri v3 en ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) |
| Parametros totales | 30 millones (modelo base `cl-nagoya/ruri-v3-30m`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | ONNX (cuantizado INT8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base `cl-nagoya/ruri-v3-30m`, un encoder transformer con atención bidireccional y las optimizaciones propias de ModernBERT (rotary positional embeddings, atención con flash-attention nativa y normalización modernizada). Al ser un encoder, no dispone de mecanismo de generación autoregresiva ni de modo de razonamiento.

No se dispone de información sobre el proceso de entrenamiento del modelo base en la documentación proporcionada: ni número de tokens, ni composición del corpus, ni si hubo ajuste con datos supervisados o preferencias. Tampoco se detalla el procedimiento exacto de conversión a ONNX ni el esquema de cuantización INT8 aplicado (por ejemplo, si es cuantización dinámica, estática con calibración o QDQ). El repositorio aparece con un tamaño de 0.0 GB, lo que sugiere que los pesos pueden estar en formato LFS o que el tamaño real no se refleja correctamente en los metadatos.

## Capacidades

- Generación de embeddings de texto en japonés para tareas de similitud semántica, búsqueda y recuperación.
- Codificación bidireccional de secuencias (encoder), adecuada para clasificación de texto y reranking.
- Ejecución mediante ONNX Runtime, con soporte potencial en CPU, GPU y aceleradores compatibles con ONNX.
- Inferencia con pesos cuantizados a INT8, lo que reduce el uso de memoria y puede acelerar la ejecución en CPU.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido, al ser un encoder.
- Capacidad multilingüe: limitada al japonés según los metadatos del repositorio.

## Casos de uso

- Búsqueda semántica en japonés: el modelo puede generar embeddings de documentos y consultas para un motor de recuperación vectorial, aprovechando la cuantización INT8 para reducir el coste de almacenamiento e inferencia en CPU.
- Clasificación de textos japoneses: uso del encoder como extractor de características seguido de una cabeza de clasificación para tareas como moderación de contenido o etiquetado de reseñas.
- Reranking en pipelines RAG: puntuación de pares consulta-documento en japonés para reordenar resultados de un recuperador inicial, con despliegue ligero en ONNX Runtime.
- Deduplicación y agrupamiento de documentos: generación de embeddings para detectar textos duplicados o agrupar documentos similares en corpus japoneses.
- Búsqueda dentro de aplicaciones de escritorio o móviles: al ser un modelo de 30 millones de parámetros cuantizado a INT8 y en formato ONNX, puede integrarse en aplicaciones locales con requisitos de memoria reducidos.
- Procesamiento por lotes en entornos sin GPU: la variante ONNX INT8 permite ejecutar la inferencia en servidores CPU estándar con ONNX Runtime, sin necesidad de stack de PyTorch.
- Filtrado previo en pipelines de datos: clasificación rápida de grandes volúmenes de texto japonés antes de pasarlos a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 30 millones de parámetros en INT8, el peso de los parámetros ronda los 30 MB; con overhead de activaciones y runtime, el consumo de memoria es muy bajo (del orden de cientos de MB en CPU).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En caso de usar GPU, cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) es sobrada para este tamaño.
- Cabe en cualquier GPU consumer, e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y potencialmente a través de librerías que consuman modelos ONNX; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keisuke-miyako/ruri-v3-30m-onnx-int8` | 30 M | no disponible | no disponible | no disponible | Hugging Face (ONNX INT8) |
| `cl-nagoya/ruri-v3-30m` (modelo base) | 30 M | no disponible | no disponible | no disponible | Hugging Face |
| Otros encoders japoneses (p. ej. variantes de ModernBERT en japonés) | variable | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado y cuantizado: la cuantización INT8 puede introducir una pérdida de precisión en las representaciones respecto al modelo base en punto flotante; no se documenta el impacto medido.
- Sin model card detallada: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto, lo que dificulta valorar su fiabilidad en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base `cl-nagoya/ruri-v3-30m` antes de utilizarlo.
- Solo japonés: no se declara soporte para otros idiomas.
- No es un modelo generativo: no debe emplearse para tareas de generación de texto, razonamiento, agentes ni tool calling.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero sí existe riesgo de representaciones de baja calidad en dominios alejados de los datos de entrenamiento del modelo base.
- Tracción muy baja en la plataforma (12 descargas, 0 likes), lo que reduce la probabilidad de que haya sido validado por la comunidad.
- El tamaño del repositorio figura como 0.0 GB, lo que puede indicar que los pesos no están correctamente reflejados o que el artefacto no está completo; conviene verificar los archivos antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/keisuke-miyako/ruri-v3-30m-onnx-int8
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-30m
