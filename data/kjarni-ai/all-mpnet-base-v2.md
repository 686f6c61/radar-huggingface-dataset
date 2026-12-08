# kjarni-ai/all-mpnet-base-v2

## Resumen

`kjarni-ai/all-mpnet-base-v2` es un reempaquetado del modelo de embeddings `sentence-transformers/all-mpnet-base-v2`, publicado por el equipo de Kjarni para su uso dentro de su propia librería nativa de inferencia. No introduce ningún cambio en los pesos: los ficheros safetensors, la configuración y el tokenizador son idénticos byte a byte a los del modelo original en la revisión `e8c3b32edf5434bc2275fc9bab85f82640a19130`. La única diferencia es que se han eliminado las copias de pesos en PyTorch, ONNX y OpenVINO, y se ha sustituido la model card por una nueva orientada al ecosistema Kjarni.

El modelo resuelve el problema de generar embeddings de frases en inglés para búsqueda semántica y similitud textual, con 109.486.978 parámetros y una salida de 768 dimensiones. Su relevancia actual radica en que permite ejecutar el modelo sin runtime de Python, sin PyTorch y sin servidor, a través de una librería nativa con bindings en Python, Rust, C#, C++ y Go, lo que facilita el despliegue en entornos offline y en aplicaciones de escritorio o embebidas.

Arquitectónicamente es un transformer MPNet de 110 millones de parámetros, afinado por el equipo de sentence-transformers sobre más de mil millones de pares de frases. Lee hasta 384 tokens por entrada y el repositorio ocupa aproximadamente 0,4 GB, con descarga en el primer uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MPNet (encoder) |
| Parametros totales | 109.486.978 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 768 |
| Tamano del repositorio | ~0,4 GB |
| Libreria de inferencia | kjarni |
| Modelo base | sentence-transformers/all-mpnet-base-v2 |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder MPNet, una variante de transformer que combina ideas de enmascaramiento tipo MLM y de modelado autorregresivo permutado para capturar dependencias bidireccionales. El resultado es un vector denso de 768 dimensiones por texto de entrada, normalizado para permitir similitud coseno directa. El límite de 384 tokens condiciona el tamaño máximo de los fragmentos que se pueden vectorizar de una vez.

El entrenamiento original, documentado en la model card de sentence-transformers, se realizó sobre más de mil millones de pares de frases en inglés, con el objetivo de producir representaciones útiles para similitud semántica y recuperación. El autor de este reempaquetado no aporta información adicional sobre datos, proceso de RLHF/DPO ni innovaciones técnicas propias; se limita a reproducir el modelo original sin modificaciones y a adaptar la documentación a la librería Kjarni.

## Capacidades

- Generación de embeddings de frases en inglés con salida de 768 dimensiones, normalizada.
- Similitud semántica entre pares de textos mediante similitud coseno.
- Búsqueda semántica sobre índices vectoriales, con soporte de búsqueda por palabra clave, por significado e híbrida a través de los componentes `Indexer` y `Searcher` de Kjarni.
- Ejecución offline sin Python, sin PyTorch, sin ONNX Runtime y sin servidor.
- Bindings nativos en Python, Rust, C#, C++ (C++23) y Go, además de interfaz de línea de comandos.
- Capacidad multilingüe: no disponible; el modelo está entrenado y etiquetado únicamente para inglés.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica en documentación técnica: se vectorizan los fragmentos de la documentación con `encode` y se indexan; las consultas de los usuarios se comparan por similitud coseno para devolver los pasajes más relevantes, aprovechando los 768 dimensiones para discriminar matices de significado.
- Motor de preguntas frecuentes en aplicaciones de escritorio: el modelo se integra mediante la librería nativa sin necesidad de desplegar un servidor Python, lo que permite empaquetar la búsqueda semántica dentro de la propia aplicación.
- Deduplicación y agrupación de tickets de soporte: se calculan embeddings de los tickets y se agrupan por similitud para detectar incidencias repetidas, con un coste de inferencia bajo gracias al tamaño de 110 millones de parámetros.
- Filtrado de contenido y coincidencia de plantillas: comparar textos entrantes contra un conjunto de referencias predefinidas para clasificar o enrutar mensajes en función de su cercanía semántica.
- Sistemas de recomendación de contenido textual: indexar artículos, notas o entradas de blog y recomendar elementos similares a partir del historial de lectura del usuario.
- Búsqueda híbrida en bases de conocimiento internas: combinar la búsqueda por significado que ofrece este modelo con búsqueda por palabra clave mediante el `Indexer` y `Searcher` de Kjarni para mejorar la recuperación en corpus con terminología específica.
- Preprocesado para pipelines de RAG en entornos sin Python: generar los embeddings de los fragmentos de un corpus en un servicio nativo en Rust o Go antes de almacenarlos en una base de datos vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de `sentence-transformers/all-mpnet-base-v2` para consultar datos de entrenamiento, benchmarks y uso previsto, pero no reproduce cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 110 millones de parámetros en safetensors, los pesos ocupan aproximadamente 0,44 GB en precisión completa (fp32); en fp16 serían unos 0,22 GB. La memoria adicional depende del tamaño de lote y de la longitud de secuencia (máximo 384 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; no se requiere una A100 ni una H100. Una RTX 4090 o una RTX 3060 sobran para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: la librería nativa Kjarni (Python, Rust, C#, C++, Go y CLI) es la vía documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que están orientadas a modelos generativos y no a este encoder.
- Latencia y throughput estimados: no disponible. La model card solo muestra puntuaciones de similitud de ejemplo (0,603, 0,625 y 0,143) sin tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kjarni-ai/all-mpnet-base-v2 | 109,5 M | 384 tokens | 768 | en | Apache 2.0 | Hugging Face, libreria Kjarni |
| sentence-transformers/all-mpnet-base-v2 | 109,5 M | 384 tokens | 768 | en | Apache 2.0 | Hugging Face, sentence-transformers |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | 384 | en | Apache 2.0 | Hugging Face, sentence-transformers |
| BAAI/bge-base-en-v1.5 | ~109 M | 512 tokens | 768 | en | MIT | Hugging Face, sentence-transformers |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks en la información proporcionada para establecer diferencias de rendimiento entre ellos. Frente a `all-MiniLM-L6-v2`, la model card original indica que `all-mpnet-base-v2` es más preciso a un coste aproximadamente cinco veces mayor. Frente a `bge-base-en-v1.5`, este último ofrece 512 tokens de contexto y licencia MIT, pero no se aportan cifras comparativas de calidad.

## Limitaciones y advertencias

- Solo admite inglés; el rendimiento en otros idiomas no está garantizado ni documentado.
- La ventana de 384 tokens obliga a fragmentar documentos largos, lo que puede perder contexto entre fragmentos.
- Es un modelo de embeddings, no generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en textos con vocabulario solapado pero significado distinto.
- No se han publicado evaluaciones de sesgo en esta ficha; se desconoce el comportamiento en dominios especializados o con jerga técnica.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que Kjarni y este alojamiento no están afiliados ni respaldados por el equipo de sentence-transformers.
- La librería Kjarni requiere la versión 0.8.8 o superior para el comando `similarity` con este modelo; la 0.8.7 lo rechaza, aunque las librerías de enlace sí funcionan en 0.8.7.
- El repositorio no incluye copias en PyTorch, ONNX ni OpenVINO, por lo que no se puede cargar directamente con `sentence-transformers` sin recurrir al modelo original.
- El número de descargas (74) y de likes (0) es muy bajo, lo que sugiere poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/all-mpnet-base-v2
- Modelo base original: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
