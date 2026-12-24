# hf-index-slots/near-dup-detector-r24330060

## Resumen

`near-dup-detector-r24330060` es un clasificador de pares de texto publicado por el usuario `hf-index-slots` en Hugging Face bajo la etiqueta "Shelfwise near-duplicate detector". Su tarea es determinar si dos descripciones de producto son duplicados cercanos, devolviendo un booleano por par. Está etiquetado como `text-classification`, con el idioma inglés (`en`) y el tag específico `near-duplicate-detection`.

A diferencia de un modelo neuronal, la model card describe un método determinista basado solo en la biblioteca estándar de Python: normaliza los códigos de modelo, marcas, tipos de producto, colores, tallas, número de unidades y atributos específicos del tipo de producto, gestiona sinónimos de vendedor, conversiones de unidades (`1 L`/`1000 ml`), formas de pack, frases de marketing y errores tipográficos de una edición. No utiliza red, GPU, claves de API ni pesos descargados.

Su relevancia es limitada pero concreta: para pipelines de catálogo de productos (deduplicación de listados, fusión de SKU, control de calidad de feeds) un detector determinista y auditable puede ser preferible a un modelo estadístico, y este artefacto empaqueta ese detector con una interfaz CLI (`predict.py --input ... --output ...`) reutilizable en entornos sin conectividad ni dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector determinista basado en reglas y normalización (biblioteca estándar de Python); no es una red neuronal |
| Parametros totales | 0 (no hay pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; opera par a par sobre campos de producto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos; el artefacto es código Python) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. El método descrito en la model card exige una coincidencia del código de modelo normalizado y, a continuación, compara marca, tipo de producto, color, talla, número de unidades y atributos específicos del tipo de producto tras normalizar. Soporta reordenación de palabras, mayúsculas, sinónimos habituales de vendedores, conversiones de unidades (`1 L` frente a `1000 ml`), formas de número de unidades, frases de marketing y errores tipográficos de una edición.

El diseño es conservador en la fusión: no unifica productos con diferencias en talla, número de unidades, color, código de modelo, material, aislamiento térmico, cuidado, cera, tapa, sellado, claridad o asa. No hay datos de entrenamiento, dataset ni proceso de alineación (RLHF/DPO) porque el sistema no aprende parámetros; su comportamiento se deriva de reglas explícitas. La inferencia se ejecuta con `python predict.py --input <directorio-con-pairs.jsonl> --output <predictions.jsonl>`, con filas de entrada `{"id": ..., "a": ..., "b": ...}` y salida `{"id": ..., "duplicate": true|false}`.

## Capacidades

- Detección de duplicados cercanos en pares de descripciones de producto en inglés.
- Normalización robusta: orden de palabras, capitalización y sinónimos de vendedor.
- Conversión de unidades y formatos de cantidad (`1 L` equivalente a `1000 ml`).
- Manejo de formas de número de unidades (pack count) y de frases de marketing.
- Corrección de errores tipográficos de una edición.
- Comparación de atributos específicos por tipo de producto (material, aislamiento, cuidado, cera, tapa, sellado, claridad, asa).
- Estrategia de no fusión ante diferencias relevantes en atributos.
- Ejecución totalmente offline: sin red, sin GPU, sin clave de API, sin paquetes externos ni descarga de pesos.
- Interfaz de línea de comandos para procesamiento por lotes de ficheros JSONL.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni etiquetas think.

## Casos de uso

- Deduplicación de catálogo de productos: procesar ficheros `pairs.jsonl` que comparan pares de listados de vendedores en un marketplace; el detector decide si son el mismo artículo usando la coincidencia de código de modelo y los atributos normalizados, sin depender de servicios externos.
- Consolidación de SKU en un PIM: comparar listados nuevos con los existentes para asignar el mismo SKU cuando coinciden marca, tipo, color, talla, número de unidades y atributos; la política de no fusionar diferencias en tapa, sellado o material evita agrupar productos que no son equivalentes.
- Control de calidad de feeds de proveedores: detectar fichas duplicadas en cargas periódicas antes de publicarlas, usando la interfaz CLI sobre directorios de pares ya emparejados.
- Limpieza de históricos de pedidos o devoluciones: identificar el mismo producto descrito con distinta capitalización, orden de palabras o sinónimos de vendedor para unificar registros analíticos.
- Entornos con restricciones de conectividad: ejecutar la deduplicación dentro de redes aisladas sin GPU ni instalación de dependencias, dado que solo requiere la biblioteca estándar de Python.
- Normalización de comparativas de precios: confrontar descripciones de la competencia con el propio catálogo, aprovechando las conversiones de unidades y los formatos de pack para detectar equivalencias.
- Auditoría de reglas: al ser determinista y sin pesos, permite revisar exactamente por qué dos productos se consideran duplicados o no, algo útil en procesos regulados o con requisitos de explicabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni requisitos de GPU.
- GPU recomendadas: ninguna; la model card indica explícitamente que no se usa GPU.
- Cabe en cualquier equipo: se ejecuta con Python y la biblioteca estándar, por lo que funciona en CPU y en máquinas sin acelerador.
- Opciones de despliegue: ejecución directa con `python predict.py --input <directorio> --output <predictions.jsonl>`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; dependerá del tamaño de los ficheros JSONL y del coste de las normalizaciones aplicadas.
- Dependencias: ninguna externa, sin red, sin clave de API y sin descarga de pesos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `near-dup-detector-r24330060` | Detector de duplicados determinista basado en reglas (Python estándar) | 0 (sin pesos) | no aplica (par a par) | no disponible | Hugging Face, 0 descargas y 0 likes |
| Embeddings de frases seguidos de umbral de similitud coseno | Modelos neuronales de similitud textual | no disponible | no disponible | varía según modelo | ampliamente disponibles |
| MinHash / LSH o shingles para near-duplicate detection | Métodos algorítmicos clásicos de similitud | no aplica | no aplica | no disponible | librerías de código abierto |

La comparativa se limita a categorías de método porque no se han proporcionado modelos concretos con los que contrastar métricas; los enfoques neuronales o de MinHash pueden generalizar a dominios distintos del de productos, mientras que este detector está especializado en descripciones de producto en inglés con reglas explícitas.

## Limitaciones y advertencias

- Ámbito muy restringido: el detector asume pares de descripciones de productos y comparaciones de atributos de catálogo; no es un modelo de texto general.
- Idioma único: solo inglés (`en`); no hay evidencia de soporte para castellano ni otros idiomas.
- Sin licencia declarada: la ausencia de licencia impide asumir derechos de uso comercial, modificación o redistribución; cualquier uso en producción requiere aclaración previa con el autor.
- Cero señales de adopción: 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria ni evidencia de calidad en producción.
- Cobertura léxica limitada a lo implementado: sinónimos de vendedor, frases de marketing, conversiones de unidades y errores tipográficos cubiertos únicamente en la medida en que las reglas los contemplen; los errores de más de una edición o la jerga no recogida pueden producir falsos negativos o falsos positivos.
- Política de no fusión: diferencias en talla, número de unidades, color, código, material, aislamiento, cuidado, cera, tapa, sellado, claridad o asa impiden marcar duplicado, lo que puede generar falsos negativos si esas diferencias son irrelevantes en un catálogo concreto.
- Riesgo de alucinación: no aplica, porque no hay generación de texto; el riesgo se desplaza a decisiones deterministas mal calibradas por reglas incompletas.
- Sin datos de rendimiento: no se han publicado benchmarks, por lo que la precisión y el recuerdo del detector no están cuantificados.
- Dependencia de la interfaz descrita: la entrada debe ser un directorio que contenga `pairs.jsonl` con filas `{"id", "a", "b"}`; desviaciones del formato no están documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/near-dup-detector-r24330060
