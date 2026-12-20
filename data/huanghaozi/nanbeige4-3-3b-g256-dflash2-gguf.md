# huanghaozi/Nanbeige4.3-3B-G256-DFlash2-GGUF

## Resumen

Nanbeige4.3-3B-G256-DFlash2-GGUF es una cuantización GGUF de terceros del modelo Nanbeige4.3-3B, publicada por el usuario huanghaozi y pensada para ejecutarse en CPU (incluida ARM64) mediante el runner nb43. El paquete no es un único archivo: incluye un modelo objetivo cuantizado con esquema G256 (2,35 GB), un modelo borrador DFlash2 de 5 capas para decodificación especulativa (495 MB) y una matriz opcional de preselección de vocabulario de rango 384 (69 MB), lo que suma un repositorio de 2,9 GB. El modelo base tiene 4.169.800.704 parámetros según los metadatos del Hub y está etiquetado para chino e inglés.

La relevancia de esta ficha radica en que documenta una técnica poco habitual: la decodificación especulativa en CPU con un borrador destilado de 5 capas y una matriz de cribado de candidatos que reduce el coste de verificación del vocabulario. El esquema G256 comparte un único factor de escala en media precisión entre ocho bloques de 32 elementos en capas lineales Q4_0 seleccionadas, manteniendo el formato de bloques GGUF en disco con reordenamiento sin pérdida en tiempo de ejecución. Es un derivado no oficial, con licencia Apache 2.0, que no debe confundirse con la versión oficial del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); borrador DFlash2 de 5 capas para decodificacion especulativa |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con esquema G256: capas lineales Q4_0 seleccionadas con escala compartida entre ocho bloques de 32 elementos; cabeza del modelo y embeddings sin formato compartido asumido |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (main-G256.gguf, draft-G256.gguf) y binario propio para la matriz de cribado (coarse-384.bin) |

## Arquitectura y entrenamiento

El modelo objetivo es una cuantización de Nanbeige4.3-3B obtenida a partir de una conversión local desde BF16 y calibración con imatrix. Sobre las capas lineales Q4_0 seleccionadas se aplica el esquema G256: ocho bloques consecutivos de 32 elementos comparten una única escala en media precisión, de modo que el archivo conserva el formato de bloques GGUF estándar y el runner reordena esos bloques sin pérdida antes de la inferencia. La model card advierte explícitamente de que la cuantización introduce pérdida de precisión y de que la cabeza del modelo y los embeddings no comparten formato con las capas cuantizadas.

El componente DFlash2 es un borrador de 5 capas obtenido por recuantización del GGUF BF16 oficial de Nanbeige4.3-3B-Dflash2. Cada bloque de borrador contiene una posición ancla y hasta siete posiciones propuestas; la aceptación depende del prompt y de la política de verificación aplicada. La matriz coarse-384.bin, de rango 384, se ajustó a partir de los pesos de salida y estadísticas de activación para preseleccionar candidatos del vocabulario antes de la verificación, y su formato es específico del programa nb43. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en chino e inglés, según las etiquetas del repositorio (conversational).
- Decodificación especulativa en CPU: el borrador DFlash2 propone hasta siete tokens por bloque y el modelo objetivo los verifica.
- Preselección opcional de candidatos del vocabulario mediante la matriz de rango 384, que reduce el coste de verificación.
- Ejecución en CPU y ARM64 mediante el runner nb43, con compatibilidad declarada con endpoints.
- El borrador no puede responder preguntas de forma autónoma; requiere el modelo objetivo emparejado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Inferencia local en portátiles o servidores ARM64 sin GPU: el objetivo cuantizado ocupa 2,35 GB y el borrador 495 MB, por lo que el conjunto cabe en memoria RAM de equipos modestos y se ejecuta con el runner nb43.
- Servicio de chat en chino e inglés en entornos con CPU dedicada: el modelo está etiquetado como conversacional y compatible con endpoints, lo que permite exponerlo tras una API HTTP en máquinas sin acelerador.
- Aceleración de la generación en CPU mediante decodificación especulativa: el borrador de 5 capas propone bloques de hasta ocho tokens que el modelo objetivo verifica, reduciendo el número de pasos del modelo grande cuando la tasa de aceptación es alta.
- Evaluación de técnicas de cuantización con escala compartida: el esquema G256 sobre capas Q4_0 permite medir el impacto de compartir una escala entre ocho bloques de 32 elementos frente a cuantizaciones estándar.
- Experimentación con cribado de vocabulario de bajo rango: la matriz coarse-384.bin permite estudiar cómo afecta la preselección de candidatos a la latencia y a la calidad de las respuestas, siempre con la advertencia de que puede alterar la salida.
- Despliegue en entornos con memoria limitada y requisitos de licencia permisiva: al ser Apache 2.0, el paquete puede integrarse en productos internos o distribuidos respetando los avisos de LICENSE y NOTICE.
- Reproducción de benchmarks de throughput en CPU: la model card recomienda medir con los tokens generados y confirmados, lo que hace del paquete una base para comparar políticas de aceptación del borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el escenario principal, ya que el paquete está orientado a inferencia en CPU. En memoria RAM, el objetivo ocupa 2,35 GB y el borrador 495 MB; la matriz opcional añade 69 MB.
- GPU recomendadas: no disponible. El repositorio está etiquetado para CPU y ARM64, y la model card no menciona aceleración por GPU.
- Cabe en GPU de consumo: no disponible como dato confirmado; el tamaño de los archivos permitiría cargarlos en GPUs con 4 GB o más de VRAM, pero el soporte de G256 y DFlash2 depende del runner y no está verificado en la información proporcionada.
- Opciones de despliegue: runner nb43 (enlazado en la model card), con lanzador que descarga y verifica SHA-256; compatibilidad declarada con endpoints. La model card advierte de que el soporte de Nanbeige y DFlash2 varía entre programas de inferencia genéricos.
- Latencia y throughput: no disponible. La model card indica explícitamente que no hay compromiso de throughput para un host de doble nodo real y recomienda medir con tokens generados y confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-G256-DFlash2-GGUF (este) | 4.169.800.704 | No disponible | Apache 2.0 | GGUF en Hugging Face, runner nb43 | Cuantizacion no oficial con G256 y borrador DFlash2 |
| Nanbeige/Nanbeige4.3-3B | No disponible | No disponible | No disponible en la informacion | Hugging Face | Modelo base oficial en BF16 |
| Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF | No disponible | No disponible | No disponible en la informacion | Hugging Face | GGUF oficial del borrador DFlash2 en BF16 |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un derivado no oficial: los archivos son versiones modificadas y el soporte depende del runner nb43; otros programas de inferencia pueden no manejar correctamente Nanbeige o DFlash2.
- La cuantización G256 introduce pérdida de precisión respecto al BF16 original.
- La matriz coarse-384.bin es opcional y su formato es específico del programa配套; activarla puede cambiar las respuestas.
- Permitir la aceptación aproximada de tokens del borrador también puede alterar la salida.
- El borrador DFlash2 no responde preguntas por sí solo y su tasa de aceptación depende del prompt y de la política de verificación.
- La model card advierte de posibles errores factuales, repeticiones y errores de cálculo.
- No hay compromiso de throughput para el host de doble nodo de referencia.
- Idiomas limitados a chino e inglés; no se documenta soporte para castellano.
- Licencia Apache 2.0: uso comercial permitido, pero deben conservarse LICENSE y NOTICE y cumplirse las obligaciones de atribución.
- No se han publicado benchmarks ni longitud de contexto en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huanghaozi/Nanbeige4.3-3B-G256-DFlash2-GGUF
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial del borrador DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF
- Runner nb43 para CPU: https://github.com/huanghaozi/nb43
