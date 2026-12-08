# kjarni-ai/all-MiniLM-L6-v2

## Resumen

`kjarni-ai/all-MiniLM-L6-v2` es un reempaquetado del conocido modelo de embeddings de frases `sentence-transformers/all-MiniLM-L6-v2`, publicado por el proyecto Kjarni para su uso dentro de su propia librería nativa. No introduce ningún cambio en los pesos, la configuración ni el tokenizador: los ficheros safetensors son idénticos byte a byte a los del modelo original en la revisión `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`. La única diferencia es la model card y la omisión de las copias de pesos en formato PyTorch, ONNX y OpenVINO.

El modelo resuelve el problema de generar embeddings de frases y párrafos cortos en inglés para tareas de similitud semántica y búsqueda semántica. Se trata de un transformer MiniLM de 22,7 millones de parámetros (22.713.728 según los safetensors) que proyecta texto a un vector denso de 384 dimensiones y admite hasta 256 tokens de entrada; el texto más largo se trunca en ese límite. Su relevancia actual radica en que puede ejecutarse de forma totalmente local y offline a través de la librería Kjarni, sin necesidad de runtime de Python, PyTorch, ONNX Runtime ni servidor, con un tamaño de descarga de unos 90 MB.

La licencia es Apache 2.0, la misma que el original, lo que permite uso comercial sin restricciones adicionales. El modelo está pensado exclusivamente para inglés y su función es la de un encoder de embeddings, no la de un modelo generativo: no produce texto, solo representaciones vectoriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MiniLM (encoder BERT-like), fine-tuned para sentence embeddings |
| Parametros totales | 22.713.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrada truncada en ese límite) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 384 |
| Tamano del repo | 0,1 GB (unos 90 MB de descarga) |
| Libreria de inferencia | kjarni (nativa, sin Python/PyTorch/ONNX) |
| Pipeline | sentence-similarity |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MiniLM de tipo encoder, derivado de BERT y destilado, con 22,7 millones de parametros. El modelo original fue fine-tuneado por el equipo de sentence-transformers sobre mas de mil millones de pares de frases para producir embeddings de frases y parrafos cortos en ingles, proyectando la salida a 384 dimensiones. La entrada se limita a 256 tokens y el texto excedente se trunca.

Este repositorio concreto no aporta entrenamiento adicional: los pesos, la configuracion y el tokenizador son identicos a los del modelo base en la revision indicada. La innovacion practica no esta en el modelo sino en el empaquetado: Kjarni ofrece inferencia nativa desde una unica libreria con bindings para linea de comandos, Python, Rust, C#, C++ (C++23) y Go, eliminando la dependencia de runtime de Python, PyTorch u ONNX Runtime. El modelo se descarga en el primer uso y se ejecuta localmente de forma offline.

## Capacidades

- Generacion de embeddings de frases y parrafos cortos en ingles, con salida de 384 dimensiones normalizadas.
- Calculo de similitud semantica entre textos (similitud coseno), como muestra la model card con pares pregunta-texto.
- Busqueda semantica: los vectores normalizados pueden indexarse; Kjarni incluye `Indexer` y `Searcher` para construir indices a partir de una carpeta de documentos con busqueda por palabra clave, por significado e hibrida.
- Ejecucion totalmente local y offline, sin servidor ni runtime de Python.
- Soporte multi-lenguaje de integracion: CLI, Python, Rust, C#, C++ y Go mediante la libreria Kjarni.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento; es exclusivamente un encoder de embeddings.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar una carpeta de documentos con Kjarni `Indexer` y consultar por significado usando los embeddings de 384 dimensiones, sin desplegar infraestructura de servidor.
- Motor de similitud para preguntas frecuentes: comparar la consulta del usuario con un conjunto de respuestas canonicas y devolver la mas proxima por similitud coseno, como en el ejemplo de restablecimiento de contrasena de la model card.
- Deduplicacion y agrupacion de textos: calcular embeddings de registros o titulos y agrupar por cercania vectorial para detectar duplicados o near-duplicates en pipelines de datos.
- Clasificacion ligera por similitud: asignar etiquetas comparando el embedding del texto con embeddings de prototipos por categoria, util en entornos sin GPU.
- Recuperacion aumentada (RAG) en aplicaciones de escritorio o embebidas: generar los vectores de los fragmentos de conocimiento localmente y alimentar un recuperador sin depender de APIs externas.
- Filtrado de contenido y moderacion basica: medir la similitud de mensajes frente a listas de referencia para priorizar revision.
- Integracion en aplicaciones nativas multi-lenguaje: usar los bindings de Rust, C#, C++, Go o Python para incorporar embeddings en un producto ya existente sin anadir un stack de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de `sentence-transformers/all-MiniLM-L6-v2` para datos de entrenamiento, benchmarks y uso previsto, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 22,7 millones de parametros y pesos en safetensors (unos 90 MB), el modelo cabe holgadamente en cualquier GPU consumer e incluso puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, series RTX) es mas que suficiente si se desea aceleracion.
- Cabe en GPU consumer: si, en todas las disponibles actualmente, dado su tamano minimo.
- Opciones de despliegue: libreria nativa Kjarni (CLI, Python, Rust, C#, C++, Go), con inferencia local y offline. No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Notas |
|---|---|---|---|---|---|
| kjarni-ai/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Apache 2.0 | Reempaquetado de all-MiniLM-L6-v2 para Kjarni, sin cambios en pesos |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Apache 2.0 | Modelo original; mismos pesos, con copias PyTorch/ONNX/OpenVINO |
| Otros modelos de embeddings de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa directa mas relevante es con el modelo original, del que este repositorio es una copia funcional identica en pesos. Cualquier diferencia practica se reduce al ecosistema de ejecucion (Kjarni frente a sentence-transformers/PyTorch).

## Limitaciones y advertencias

- Solo admite ingles; el rendimiento en otros idiomas no esta garantizado.
- La entrada se trunca a 256 tokens, por lo que textos largos pierden informacion mas alla de ese limite.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Riesgo de similitudes enganosas: como cualquier modelo de embeddings, puede asignar puntuaciones altas a textos superficialmente parecidos pero semanticamente distintos; conviene calibrar umbrales por caso de uso.
- Sesgos: al derivar del modelo original entrenado sobre datos web en ingles, puede heredar sesgos presentes en esos datos; la model card no detalla analisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor aclara que Kjarni y este alojamiento no estan afiliados ni respaldados por el equipo de sentence-transformers.
- Dependencia del ecosistema Kjarni para el flujo de uso documentado; fuera de esa libreria habria que usar los pesos con otro stack, ya que el repo omite las copias PyTorch/ONNX/OpenVINO.
- Para datos de entrenamiento, benchmarks y uso previsto, la model card remite al modelo original; este repositorio no anade informacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/all-MiniLM-L6-v2
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio Kjarni (GitHub): https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
