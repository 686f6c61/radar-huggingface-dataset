# lovetech-ai/schema-matcher-base

## Resumen

`lovetech-ai/schema-matcher-base` es un modelo de 307 millones de parámetros desarrollado por LoveTech AI para una tarea muy concreta dentro de la integración de datos: el emparejamiento de esquemas (schema matching), es decir, decidir qué columnas de dos tablas representan el mismo atributo aunque sus nombres, idiomas o dominios difieran. Se construye sobre el encoder multilingüe `Alibaba-NLP/gte-multilingual-base` y añade un mecanismo de atención axial 2D, emparejamiento óptimo mediante Sinkhorn y una memoria de historial con compuerta (`gated_xattn`) para evitar repetir correspondencias obsoletas.

El modelo resuelve un problema clásico y costoso en pipelines ETL, catálogos de datos, armonización biomédica y migraciones de sistemas: la correspondencia automática de columnas entre tablas heterogéneas. Frente a heurísticas léxicas o enfoques basados solo en similitud de cadenas, el modelo incorpora señales de instancia (valores de las celdas), contexto de cabecera y estructura de la tabla, lo que le permite generalizar a dominios e idiomas no vistos durante el entrenamiento.

Su relevancia actual radica en que declara resultados de referencia sobre el benchmark oficial Valentine (551 tareas) y Magneto GDC sin solapamiento de entrenamiento, con licencia Apache-2.0 y procedencia estrictamente permisiva, lo que facilita su adopción en entornos empresariales y de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer multilingüe con atención axial 2D, emparejamiento Sinkhorn y memoria de historial con compuerta (`gated_xattn`); inicializado desde `Alibaba-NLP/gte-multilingual-base` |
| Parámetros totales | 307.164.897 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Multilingüe: en, de, fr, es, pt, it, nl, sv, da, nb, pl, tr, ru, ar, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingüe `Alibaba-NLP/gte-multilingual-base` y lo adapta a una tarea de clasificación tabular estructurada. Sobre la representación del encoder se aplica una atención axial 2D que modela conjuntamente la estructura de filas y columnas de la tabla, en lugar de tratar cada columna de forma aislada. El emparejamiento final entre columnas de origen y destino se resuelve mediante una asignación óptima con Sinkhorn, que produce una matriz de correspondencias probabilística y permite extraer métricas como Recall@GT o F1 en emparejamiento 1:1 duro.

Un componente diferencial es la memoria de historial con compuerta (`gated_xattn`), diseñada para escenarios donde existen correspondencias históricas previas que pueden estar obsoletas. Según la model card, esta memoria conflict-aware logra un 0,00 % de repetición de enlaces obsoletos en 4.608 oportunidades del reto `slot_history`, frente al 100 % de repetición ciega con sesgos escalares de historial.

El entrenamiento se realizó exclusivamente con datos tabulares abiertos de procedencia permisiva más pares sintéticos, con un cortafuegos de contaminación estricto que garantiza cero solapamiento con los conjuntos de evaluación. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Emparejamiento de columnas entre dos tablas (schema matching) con salida de correspondencias 1:1 y puntuaciones calibradas.
- Clasificación tabular y armonización de esquemas entre fuentes heterogéneas.
- Uso de señales de instancia (valores de celdas) además de cabeceras, con un modo "values-only" que funciona sin cabeceras de origen.
- Generalización cross-lingüe, incluyendo emparejamiento zero-shot entre idiomas no vistos en entrenamiento (por ejemplo, sueco ↔ inglés).
- Manejo de historial de correspondencias previas con detección de conflictos para no repetir enlaces obsoletos.
- Calibración de confianza orientada a auto-aplicación, con umbrales de precisión alta (tau=0.90).
- Capacidad multilingüe en 17 idiomas declarados.
- No dispone de generación de texto, razonamiento libre, tool calling ni capacidades de visión o audio: es un modelo discriminativo especializado.

## Casos de uso

- Integración de catálogos empresariales: al fusionar dos almacenes de datos con esquemas distintos, el modelo empareja columnas equivalentes (por ejemplo, `customer_id` frente a `id_cliente`) usando cabeceras y valores, reduciendo el trabajo manual de mapeo en pipelines ETL.
- Armonización biomédica: en estudios clínicos con variables codificadas de forma heterogénea, el modelo puede alinear columnas de origen con un diccionario de destino (como los 736 objetivos GDC del benchmark Magneto), tal como reflejan sus resultados de MRR y Recall@5.
- Auto-aplicación de mapeos con umbral de confianza: con tau=0.90 el modelo declara una precisión del 99,42 % en tablas no vistas de Valentine, lo que permite aplicar automáticamente las correspondencias de alta confianza y derivar solo las dudosas a revisión humana.
- Migración de sistemas legados: al migrar una base de datos antigua a un nuevo esquema, el modelo propone el mapeo columna a columna incluso cuando los nombres están en idiomas distintos o son abreviaturas, gracias a su cobertura multilingüe.
- Enriquecimiento de datos públicos y cívicos: para combinar conjuntos de datos abiertos de distintas administraciones (por ejemplo, tablas estadísticas sueco-inglesas del benchmark PxWeb), el modelo logra un F1 de 0,92 en emparejamiento zero-shot entre idiomas.
- Detección de cambios en esquemas con historial: en un sistema que ya tiene mapeos previos, la memoria con compuerta evita reutilizar correspondencias obsoletas cuando el esquema de origen ha cambiado, algo crítico en pipelines que se ejecutan periódicamente.
- Emparejamiento sin cabeceras: cuando las tablas de origen llegan sin nombres de columna (por ejemplo, exportaciones anónimas), el modo values-only mantiene un F1 de 0,8460, útil para ingesta de ficheros planos sin metadatos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Evaluación | Métrica | Valor |
|---|---|---|
| Valentine oficial (551 tareas, sin solapamiento) | Hard 1:1 F1 (tau=0.01) | 0,8536 |
| Valentine oficial (551 tareas) | Recall@GT (Sinkhorn P) | 0,8079 |
| Valentine oficial (551 tareas) | Auto-Apply Precision (tau=0.90) | 0,9942 |
| Magneto GDC (10 estudios → 736 objetivos) | MRR | 0,6445 |
| Magneto GDC | Recall@1 | 0,5333 |
| Magneto GDC | Recall@5 | 0,7758 |
| PxWeb sv↔en zero-shot (508 pares reales) | Hard 1:1 F1 (tau=0.01) | 0,9200 |
| Holdout real OOD (792 pares no WDC) | Hard 1:1 F1 (tau=0.40) | 0,9371 |
| Suite sintética permisiva (61.468 pares) | F1 in-distribution (13.244 pares) | 0,9996 |
| Suite sintética permisiva | F1 OOD dominios no vistos (20.000 pares) | 0,9887 |
| Suite sintética permisiva | F1 OOD personas e idiomas no vistos (20.000 pares) | 0,9438 |
| Suite sintética permisiva | F1 values-only sin cabeceras | 0,8460 |
| Reto `slot_history` (576×6) | Tasa de repetición obsoleta (menor es mejor) | 0,0000 |

La model card también declara comparativas frente a métodos oficiales de TU Delft en Valentine (COMA Schema+Instances, COMA Schema-Only, Similarity Flooding, Jaccard-Levenshtein, Distribution-Based) y frente a su encoder base congelado `gte-multilingual-base`, con mejoras de entre +13,0 y +46,2 puntos de Recall@GT según el método. Estas cifras proceden del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 307 millones de parámetros, en FP16 se sitúa en torno a 0,6-0,8 GB de pesos, más overhead de activaciones y del procesamiento de tablas; en FP32 rondaría 1,2-1,5 GB. No se han publicado cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería ser suficiente para inferencia en FP16; tarjetas como RTX 3060, RTX 4090, A100 o H100 son válidas, aunque el modelo no requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors y arquitectura personalizada (atención axial, Sinkhorn, memoria con compuerta), no se declara compatibilidad con vLLM, llama.cpp, Ollama o TGI. El despliegue previsible es mediante PyTorch o un servidor de inferencia propio que cargue el código del repositorio. No disponible información sobre integración con frameworks estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lovetech-ai/schema-matcher-base | 307 M | No disponible | Schema matching neural (axial + Sinkhorn + memoria) | Apache-2.0 | Hugging Face |
| Alibaba-NLP/gte-multilingual-base | No disponible en la información | No disponible | Encoder multilingüe de propósito general | Apache-2.0 | Hugging Face |
| COMA (Schema+Instances), TU Delft | No disponible | No disponible | Schema matching clásico con esquema e instancias | No disponible | Benchmark Valentine |
| COMA (Schema-Only), TU Delft | No disponible | No disponible | Schema matching basado solo en esquema | No disponible | Benchmark Valentine |

La comparativa se limita a los métodos citados en la model card. El modelo base `gte-multilingual-base` es un encoder genérico, no especializado en schema matching, y según el autor queda 39,8 puntos de Recall@GT por debajo. Los métodos COMA de TU Delft son referencias del benchmark Valentine, no modelos publicados en Hugging Face con los datos disponibles. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; conviene reproducirlos antes de tomar decisiones de producción.
- No se detalla la longitud de contexto ni el límite de columnas o filas por tabla que el modelo puede procesar; tablas muy anchas o muy largas podrían requerir truncado o segmentación.
- El modelo es discriminativo y especializado: no genera texto ni razona libremente, por lo que no sirve para tareas fuera del emparejamiento tabular.
- La calibración de precisión alta (99,42 % a tau=0.90) se declara sobre tablas de Valentine; en dominios muy alejados de los datos de entrenamiento la precisión podría degradarse.
- El modo values-only reduce el F1 a 0,8460, por debajo del modo con cabeceras, lo que supone una limitación en escenarios sin metadatos.
- No se han publicado análisis de sesgos por idioma o dominio; el rendimiento puede variar entre los 17 idiomas declarados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se apoya en `gte-multilingual-base`, cuya licencia también es Apache-2.0 según la información disponible; conviene verificar las condiciones del modelo base antes de desplegar.
- La arquitectura personalizada (atención axial, Sinkhorn, memoria con compuerta) implica que no funciona directamente con servidores de inferencia estándar; requiere cargar el código del repositorio.
- Riesgo de alucinación: al ser un modelo de emparejamiento, el riesgo se traduce en falsos positivos de correspondencia; los umbrales de confianza y la revisión humana de casos dudosos son recomendables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/schema-matcher-base
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Benchmark Valentine (referencia citada en la model card): no disponible como enlace en la información proporcionada
- Benchmark Magneto GDC (referencia citada en la model card): no disponible como enlace en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
