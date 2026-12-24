# kkalyfo/geopres-1m-harrier-oss-v1-0.6b-128

## Resumen

GeoPres 128 es una proyección lineal de 128 x 1024 entrenada con la herramienta GeoPres para reducir de 1024 a 128 dimensiones los embeddings generados por el modelo de texto `microsoft/harrier-oss-v1-0.6b`. No es un modelo generativo ni un encoder independiente: es una matriz `W` que se aplica sobre embeddings ya calculados y que se publica como artefacto independiente del backbone, que permanece congelado y no se distribuye en este repositorio.

El objetivo es comprimir embeddings de texto preservando las distancias euclídeas por pares, de modo que las tareas de búsqueda semántica, clustering o recuperación que dependen de esas distancias mantengan su comportamiento con un 87,5 % menos de dimensiones (8 veces menos memoria por vector). Es relevante ahora porque el almacenamiento y el coste de búsqueda vectorial dominan las arquitecturas RAG en producción, y esta técnica permite reducir ese coste por un simple producto matricial en tiempo de inferencia.

Esta versión concreta se entrenó con 1 millón de puntos, frente a los 10 millones empleados en el artículo de referencia (EACL 2027), por lo que su calidad de preservación de distancias es previsiblemente inferior a la de la variante publicada en el papel. El repositorio, creado el 24 de diciembre de 2026, tiene 0 descargas y 0 likes, sin licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz densa 128 x 1024) sobre embeddings congelados de microsoft/harrier-oss-v1-0.6b |
| Parametros totales | 131.072 valores en la matriz de proyeccion (128 x 1024); el backbone de 0,6b queda excluido del repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: la proyeccion opera por vector, no sobre secuencias |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del backbone, no declarados) |
| Licencia | No disponible |
| Formato de pesos | No disponible en la model card; se carga con `geopres` (`GeoPres.from_pretrained` / `Projection.from_pretrained`) |

## Arquitectura y entrenamiento

La pieza es una proyección lineal `W` de 128 x 1024 entrenada mediante GeoPres para conservar distancias euclídeas por pares entre embeddings de `microsoft/harrier-oss-v1-0.6b`. El backbone está congelado y no forma parte del repositorio; el flujo completo requiere calcular primero los embeddings de 1024 dimensiones con el mismo pooling, normalización y prefijos usados en los datos de entrenamiento, y después aplicar el producto matricial para obtener vectores de 128 dimensiones. La inferencia añadida es, por tanto, una única multiplicación de matrices.

Según la model card, el entrenamiento usó 1 millón de puntos en lugar de los 10 millones del artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027), del que deriva el método. La model card no detalla la composición del dataset, el número de tokens, ni si hubo etapas de ajuste adicionales; tampoco hay información sobre cuantización de los pesos.

## Capacidades

- Compresión de embeddings de texto de 1024 a 128 dimensiones preservando distancias euclídeas por pares.
- Reducción de embeddings precalculados: el modo `Projection` no descarga el backbone ni codifica texto, solo aplica la matriz a tensores `(n, 1024)`.
- Pipeline completo de codificación y reducción: el modo `GeoPres` toma textos y devuelve vectores de dimensión 128.
- Integración con flujos ya existentes (TEI, bases de datos vectoriales, trabajos por lotes) mediante la matriz aislada.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües propias: no es un modelo de lenguaje, sino un post-procesado de embeddings.

## Casos de uso

- Indexación vectorial a gran escala: reducir 1024 a 128 dimensiones multiplica por 8 la capacidad de vectores en el mismo índice y reduce el coste de memoria y búsqueda en bases vectoriales; la proyección se aplica durante la ingesta con `Projection.project`.
- Búsqueda semántica y RAG: los embeddings consultados y los almacenados pasan por la misma matriz, de modo que las distancias euclídeas que usan los recuperadores mantienen su orden relativo.
- Recompresión de índices existentes: si ya hay embeddings de `microsoft/harrier-oss-v1-0.6b` almacenados en 1024 dimensiones, basta ejecutar `project` sobre ellos sin recalcular el backbone ni tocar los textos originales.
- Deduplicación y clustering de documentos: la preservación de distancias está diseñada para que tareas que dependen de similitud por pares (agrupación, detección de duplicados) sigan funcionando con vectores 8 veces más pequeños.
- Despliegue en entornos con restricciones de memoria: cuando el índice debe caber en RAM o en dispositivos embebidos, la proyección permite almacenar el corpus en 128 dimensiones manteniendo la compatibilidad con la codificación del backbone en el lado de la consulta.
- Evaluación de calidad de la proyección: comparar distancias por pares antes y después de `project` sobre un conjunto de validación propio para decidir si el modelo de 1 millón de puntos es suficiente o se necesita la variante entrenada con 10 millones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La proyección en sí es una matriz de 128 x 1024 (131.072 valores, unos 0,26 MB en float32): se ejecuta en CPU y cabe en cualquier máquina.
- El coste real lo determina el backbone `microsoft/harrier-oss-v1-0.6b` (0,6b parámetros), que no se incluye en este repositorio y debe ejecutarse aparte para codificar texto; el modo `Projection` no lo descarga.
- VRAM estimada para el backbone: no disponible en la información proporcionada; para el traslado a 128 dimensiones, el pico de memoria es proporcional al tamaño del lote de embeddings a proyectar.
- GPU recomendadas: no disponibles para el backbone; la proyección admite CPU, GPU de consumidor o A100/H100 sin requisitos especiales.
- Cabe en GPU de consumidor: la matriz, con cualquier tarjeta; el backbone queda fuera del alcance de este repositorio.
- Opciones de despliegue: paquete `geopres` (`GeoPres` o `Projection`), ejecutable como paso previo a vLLM, llama.cpp, Ollama, TGI o bases vectoriales; la model card no documenta adaptadores específicos para estos sistemas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GeoPres 1m (esta ficha) | Proyeccion lineal sobre harrier-oss-v1-0.6b | 1024 -> 128 | 131.072 (matriz) | No aplica | No disponible | HF, 0 descargas |
| GeoPres 10m (variante del articulo) | Proyeccion lineal con 10M puntos | 1024 -> 128 | No disponible | No aplica | No disponible | No disponible como repo en esta informacion |
| Backbone `microsoft/harrier-oss-v1-0.6b` | Modelo de embeddings de texto | 1024 | 0,6b | No disponible | No disponible | HF (referenciado, no incluido) |
| Reduccion sin entrenar (p. ej. PCA o truncado) | Metodo estadistico | 1024 -> 128 | Adaptativo | No aplica | No aplica | Implementaciones generales |

La comparación directa con otros proyectores entrenados no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La entrada debe ser exactamente `microsoft/harrier-oss-v1-0.6b` codificado con el mismo pooling, normalización y prefijos que los datos de entrenamiento; cualquier desviación invalida la preservación de distancias.
- Entrenada con 1 millón de puntos frente a los 10 millones del artículo, con lo que la calidad de la proyección es inferior a la reportada en el papel.
- Sin licencia declarada en el repositorio ni en la model card; no se puede asumir uso comercial hasta que el autor lo aclare. Tampoco se declara la licencia del backbone.
- No se declaran idiomas soportados; las limitaciones idiomáticas dependen íntegramente del backbone.
- El backbone no se distribuye en este repositorio: el modo `GeoPres` lo descarga por separado y el modo `Projection` exige que los embeddings se hayan calculado antes.
- Repositorio sin descargas ni likes y con documentación mínima: no hay validación pública de su comportamiento.
- Al no generar texto, no hay riesgo de alucinación en el sentido habitual, pero sí riesgo de degradar la calidad de recuperación si la proyección se aplica a vectores incompatibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-harrier-oss-v1-0.6b-128
- Backbone congelado: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Articulo: https://arxiv.org/abs/2612.29450 ("On Post-Hoc Dimensionality Reduction of Text Embeddings", EACL 2027)
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
