# kjarni-ai/all-MiniLM-L6-v2

## Resumen

`kjarni-ai/all-MiniLM-L6-v2` es un reempaquetado del conocido modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2`, publicado por kjarni-ai para su uso con la librería nativa Kjarni. No introduce ningún cambio en los pesos: los ficheros safetensors, la configuración y el tokenizador son idénticos byte a byte a los del modelo original en la revisión `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`. La única diferencia respecto al repositorio de origen es que se han eliminado las copias de los pesos en formato PyTorch, ONNX y OpenVINO, y se ha sustituido la model card.

El modelo resuelve el problema de generar embeddings de frases y párrafos cortos en inglés para tareas de similitud semántica y búsqueda. Se trata de un transformer tipo BERT con 22,7 millones de parámetros que proyecta el texto a un espacio vectorial de 384 dimensiones y admite entradas de hasta 256 tokens. Su interés práctico radica en el ecosistema de despliegue: Kjarni permite ejecutarlo de forma local sin runtime de Python, sin PyTorch y sin servidor, mediante enlaces nativos para Rust, Python, C#, C++ y Go.

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un fine-tune, sino un artefacto de distribución. Cualquier evaluación de calidad debe remitirse al modelo original, mientras que la decisión de adoptarlo o no depende de si el equipo quiere integrar embeddings mediante la librería Kjarni en lugar de las alternativas habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM, 6 capas, encoder) |
| Parametros totales | 22.713.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 384 |
| Tamano del repositorio | 0,1 GB (modelo de aproximadamente 90 MB) |
| Libreria | kjarni |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

La arquitectura es la del modelo original: un encoder transformer MiniLM de 6 capas y 22,7 millones de parámetros, derivado de la familia BERT, que produce embeddings de frase mediante pooling sobre las representaciones del tokenizador. El modelo original fue fine-tuneado por el equipo de sentence-transformers sobre más de mil millones de pares de frases, según indica la propia model card de este repositorio. No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica de esta publicación no está en el modelo sino en el modo de consumo: Kjarni ofrece una única librería nativa que carga los pesos safetensors y expone operaciones de similitud y de indexación (Indexer y Searcher con búsqueda por palabra clave, por significado e híbrida) sin depender de PyTorch, ONNX Runtime ni un servidor. No se documentan en la información proporcionada técnicas como decodificación especulativa o atención lineal, que en cualquier caso no aplican a un modelo de embeddings.

## Capacidades

- Generación de embeddings de frases y párrafos cortos en inglés, con salida normalizada de 384 dimensiones.
- Cálculo de similitud semántica entre textos mediante coseno (la librería expone `similarity` y `cosine`).
- Búsqueda semántica y búsqueda híbrida (palabra clave más significado) a través de los componentes Indexer y Searcher de Kjarni.
- Truncado automático de entradas por encima de 256 tokens.
- Ejecución completamente offline y local, sin llamadas a servicios externos.
- Enlaces nativos para Rust, Python, C#, C++ (C++23) y Go, además de interfaz de línea de comandos.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; es exclusivamente un modelo de representación textual.

## Casos de uso

- Búsqueda semántica en documentación interna: indexar un corpus de documentos con el Indexer de Kjarni y recuperar fragmentos relevantes para consultas en lenguaje natural, aprovechando que el modelo cabe en 90 MB y puede ejecutarse en el propio servidor de aplicaciones sin GPU dedicada.
- Deduplicación de tickets de soporte: calcular embeddings de las descripciones de incidencias y agrupar las que superan un umbral de similitud, reduciendo el volumen de colas repetitivas antes de la asignación manual.
- Clasificación de textos cortos por proximidad a prototipos: comparar cada mensaje entrante contra un conjunto de frases de referencia etiquetadas y asignar la categoría del prototipo más cercano, sin necesidad de entrenar un clasificador adicional.
- Enrutamiento de preguntas frecuentes: usar la similitud entre la consulta del usuario y las preguntas de una FAQ para decidir si se responde con una entrada existente o se escala a un humano, con el ejemplo de la model card (0,735 frente a 0,060 en consultas no relacionadas) como referencia de separación.
- Recuperación aumentada en pipelines ligeros: generar embeddings de fragmentos de documentación para alimentar un sistema RAG en entornos con restricciones de memoria o sin acceso a red, donde cargar un modelo mayor no es viable.
- Integración en servicios escritos en Rust, C# o Go: incorporar búsqueda semántica directamente en el binario del servicio mediante los enlaces nativos de Kjarni, evitando levantar un microservicio de embeddings aparte.
- Filtrado previo en pipelines de datos: descartar documentos casi duplicados o fuera de dominio antes de pasarlos a un modelo generativo, reduciendo coste de inferencia en etapas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explícitamente a la model card original de `sentence-transformers/all-MiniLM-L6-v2` para consultar datos de entrenamiento, benchmarks y uso previsto, pero no reproduce ninguna cifra en este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño (22,7 millones de parámetros, aproximadamente 90 MB en safetensors), la inferencia cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se especifican; para uso en producción con alto throughput, cualquier GPU con al menos unos pocos GB de memoria libre es suficiente. No se documentan requisitos para A100, H100 o RTX 4090.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna; también es viable en CPU.
- Opciones de despliegue: la vía documentada es la librería Kjarni (CLI, Python, Rust, C#, C++, Go). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el entorno natural para un modelo de embeddings de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Apache 2.0 | Hugging Face, via Kjarni |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Apache 2.0 | Hugging Face, sentence-transformers, ONNX, OpenVINO |
| Alternativas de la misma familia (p. ej. modelos MiniLM o DistilBERT para embeddings) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo original: son idénticos en pesos y comportamiento, y difieren solo en el empaquetado (sin copias ONNX/OpenVINO ni PyTorch) y en el ecosistema de ejecución (Kjarni frente a sentence-transformers). No se dispone de datos de benchmarks ni de otras alternativas en la información proporcionada para ampliar la tabla.

## Limitaciones y advertencias

- Solo admite inglés; no está entrenado ni validado para otros idiomas.
- Ventana de contexto de 256 tokens: cualquier texto más largo se trunca, lo que puede degradar la calidad del embedding en documentos extensos.
- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta agentes ni tool calling.
- Riesgo de similitudes engañosas en textos muy cortos o con vocabulario fuera de dominio; conviene calibrar umbrales con datos propios.
- No se documentan en esta información sesgos específicos del modelo; deben consultarse en la model card original.
- La licencia Apache 2.0 permite uso comercial, pero el autor aclara que Kjarni y este alojamiento no están afiliados ni respaldados por el equipo de sentence-transformers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; se trata de una publicación reciente sin validación comunitaria.
- Dependencia del ecosistema Kjarni para el flujo de uso documentado; fuera de él, el modelo es equivalente al original y puede cargarse con las herramientas habituales de sentence-transformers.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/all-MiniLM-L6-v2
- Modelo original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Documentación de Kjarni: https://kjarni.ai
- Script de instalación de Kjarni: https://kjarni.ai/install.sh
- Paquete de Python: `pip install kjarni`
- Paquete de Rust: `cargo add kjarni`
- Paquete de .NET: `dotnet add package Kjarni`
- Paquete de Go: `go get github.com/kjarni-ai/kjarni-go`
