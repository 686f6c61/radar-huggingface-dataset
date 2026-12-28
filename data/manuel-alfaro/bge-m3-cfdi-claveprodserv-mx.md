# manuel-alfaro/bge-m3-cfdi-claveprodserv-mx

## Resumen

El modelo `bge-m3-cfdi-claveprodserv-mx`, publicado por el usuario manuel-alfaro, es un modelo de embeddings de frases en la familia BGE-M3, ajustado según su nombre a la clasificación o recuperación de claves de producto/servicio (ClaveProdServ) del CFDI mexicano. Se distribuye en formato safetensors con un total de 567.754.752 parámetros de pesos y un repositorio de 2,3 GB.

La información disponible es muy escasa: la model card solo contiene la declaración de licencia MIT, sin descripción de arquitectura, datos de entrenamiento, idiomas ni procedimientos de uso. Los metadatos del Hub etiquetan el modelo como `xlm-roberta`, lo que apunta a una base XLM-RoBERTa, coherente con el nombre BGE-M3, aunque no hay confirmación explícita por parte del autor.

Su relevancia es hoy limitada fuera de su nicho: se trata de una publicación reciente (28 de diciembre de 2026) con 0 descargas y 1 like, sin benchmark ni documentación técnica, por lo que su evaluación en producción exigiría una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (según tag del Hub; no confirmada en model card) |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | mit |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los metadatos del Hub indican el tag `xlm-roberta`, lo que sugiere un encoder transformer de la familia XLM-RoBERTa. El nombre del repositorio, `bge-m3-cfdi-claveprodserv-mx`, apunta a un ajuste derivado de BGE-M3 orientado a claves de producto y servicio del CFDI mexicano, pero ni la model card ni los metadatos publicados detallan la arquitectura efectiva, la dimensión de los embeddings ni si se mantienen las cabezas multilingües originales.

No se ha publicado información sobre el corpus de entrenamiento, el número de tokens, la composición de los datos, el uso de técnicas de alineación como DPO o RLHF, ni innovaciones técnicas concretas (linear attention, decodificación especulativa, etc.). La model card está vacía salvo por la línea de licencia MIT.

## Capacidades

- Generación de embeddings de texto (tarea deducible del nombre y del tag xlm-roberta; no documentada por el autor).
- Posible recuperación semántica y clasificación por similitud sobre claves CFDI (ClaveProdServ), según el nombre del modelo; sin validación publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Capacidades especiales (modo razonamiento, visión, audio): no disponible.

## Casos de uso

- Clasificación automática de partidas en facturas electrónicas mexicanas: calcular el embedding de la descripción de una línea de factura y recuperar la ClaveProdServ más similar de un catálogo indexado. Adecuado por el dominio aparente del ajuste, aunque requiere validación previa.
- Construcción de un motor de búsqueda semántica sobre catálogos SAT: indexar las descripciones oficiales de las claves y resolver consultas en lenguaje natural mediante vecinos más cercanos.
- Asistencia en captura de CFDI para sistemas contables: sugerir claves probables al usuario a partir del texto libre introducido en el concepto de la factura.
- Normalización de descripciones históricas: agrupar descripciones heterogéneas de proveedores en una única clave mediante clustering sobre los embeddings generados.
- Detección de anomalías de clasificación: comparar el embedding de la clave declarada con el de la descripción y marcar desviaciones para revisión fiscal interna.
- Enrutado de compras internas: asignar automáticamente solicitudes de compra a categorías de producto/servicio del catálogo SAT antes de su procesamiento contable.
- Pipeline de RAG documental en el dominio fiscal: usar el modelo como encoder de recuperación en un sistema de preguntas sobre normativa y catálogos CFDI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,1-1,2 GB para los pesos (567,7 M de parámetros × 2 bytes), más overhead de activaciones y tokenizador; en el entorno de 2-3 GB para lotes pequeños.
- En cuantización de 8 bits: alrededor de 0,6 GB de pesos; en 4 bits, alrededor de 0,3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar inferencia en fp16; cabe con holgura en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4070, RTX 4090 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: al ser un modelo de embeddings en safetensors, encaja en entornos con `transformers`, `sentence-transformers`, servidores de embeddings tipo TEI o vectorizadores por lotes; no se documentan integraciones con vLLM, llama.cpp u Ollama ni conversiones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| bge-m3-cfdi-claveprodserv-mx | 567,7 M | no disponible | MIT | Ajuste específico CFDI, sin documentación ni benchmarks |
| BGE-M3 (BAAI) | 567,7 M | 8.192 (según publicación del original) | MIT | Modelo base multilingüe de referencia, con benchmarks publicados |
| XLM-RoBERTa base | 278 M | 512 | MIT | Encoder multilingüe genérico, sin especialización fiscal |
| Multilingual-e5-large | 560 M | 512 | MIT | Alternativa de embeddings multilingües con documentación y evaluación |

La comparación se basa en datos conocidos de los modelos de referencia; el autor no publica evaluaciones del ajuste CFDI, por lo que no es posible determinar si mejora a BGE-M3 en tareas de recuperación fiscal.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no explica uso previsto, formato de entrada ni dimensión del embedding; el integrador debe inspeccionar el tokenizador y la configuración del repositorio.
- Riesgo de alucinación en clasificación: al ser un modelo de similitud, puede asignar una clave incorrecta con alta confianza si el catálogo indexado es ambiguo; se recomienda umbral de score y revisión humana.
- Idiomas no declarados: aunque la base XLM-RoBERTa es multilingüe, el ajuste podría degradar el rendimiento fuera del español y del dominio fiscal mexicano.
- Sesgos: desconocidos, ya que no se publica información sobre los datos de ajuste ni su distribución.
- Licencia MIT: permisiva para uso comercial, sin restricciones, pero el usuario asume toda la responsabilidad sobre la exactitud de las claves fiscales asignadas.
- Madurez: 0 descargas y 1 like en el Hub; no existen reportes de terceros, issues ni validaciones independientes.
- Longitud de contexto no documentada: no se garantiza el soporte de textos largos en descripciones de conceptos extensos.

## Enlaces

- Hugging Face: https://huggingface.co/manuel-alfaro/bge-m3-cfdi-claveprodserv-mx
