# mrvictoru/filesearch-models

## Resumen

`mrvictoru/filesearch-models` es un repositorio de artefactos ONNX Runtime exportados a partir del modelo de embeddings multimodales `ibm-granite/granite-embedding-748m-vision-r2` de IBM Granite (revisión `7998c8b63ecc66aa266005eff1bba8b920c1b2d5`), publicados por el desarrollador mrvictoru para el proyecto Filesearch AI. No se trata de un checkpoint original entrenado desde cero, sino de una exportación de grafos ONNX en precisión dinámica FP32 destinada a la búsqueda documental local.

El paquete contiene dos grafos: uno para texto (`text.onnx`) y otro para imagen/documento (`page-native52x40.onnx`), además del tokenizador fijado de Granite y la librería `libonnxruntime.so` (ONNX Runtime 1.24.1 para Linux x64). El tamaño total del repositorio es de unos 0,1 GB, coherente con una exportación cuantizada en FP32 dinámico. El proyecto está orientado a la indexación y recuperación de archivos en local mediante representaciones vectoriales, por lo que su relevancia radica en ofrecer un pipeline reproducible y verificado por hash para aplicaciones de búsqueda semántica sin dependencia de servicios en la nube.

El modelo subyacente, Granite Embedding 748M Vision R2, aporta 748 millones de parámetros y capacidad multimodal (texto e imagen), lo que permite indexar tanto contenido textual como páginas de documentos escaneados dentro de una misma arquitectura de embeddings. La licencia Apache 2.0 facilita su uso comercial y su redistribución. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no dispone de pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de embeddings (herencia de Granite Embedding 748M Vision R2); grafo exportado a ONNX Runtime con precisión FP32 dinámica |
| Parametros totales | 748 millones (modelo base `ibm-granite/granite-embedding-748m-vision-r2`); no disponible el desglose exacto de los artefactos exportados |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 dinámico (grafos `dynamic-fp32`); no se documentan otras precisiones en el repositorio |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.onnx` y `*.onnx.data`) más `tokenizer.json` y `libonnxruntime.so` para Linux x64 |

## Arquitectura y entrenamiento

Los artefactos son exportaciones personalizadas a ONNX Runtime del modelo base `ibm-granite/granite-embedding-748m-vision-r2` de IBM Granite, fijado a la revisión `7998c8b63ecc66aa266005eff1bba8b920c1b2d5`. La exportación produce dos grafos independientes: uno para codificar texto (`text.onnx`) y otro para codificar imágenes o páginas de documento con una resolución nativa de 52×40 (`page-native52x40.onnx`), ambos acompañados de sus ficheros de datos externos `.onnx.data`. El tokenizador incluido es el tokenizador de Granite fijado en el repositorio base.

Según la model card, estos grafos son los contenedores `dynamic-fp32` previos al commit `c1a427a` del entorno de desarrollo de Filesearch, y sus shards de datos externos coinciden con los artefactos con control de acceso del proyecto. No se documentan en la información disponible los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO ni técnicas de contraste o hard negatives), por lo que dichos datos quedan como no disponibles en esta ficha. La novedad principal del repositorio no es arquitectónica sino operativa: un catálogo de descarga verificable por tamaño y SHA-256 que garantiza la reproducibilidad del runtime.

## Capacidades

- Generación de embeddings para texto y para imágenes o páginas de documento, permitiendo búsqueda semántica multimodal en un mismo espacio vectorial.
- Recuperación documental (document retrieval) orientada a búsqueda de archivos por similitud vectorial.
- Indexación de páginas escaneadas o renderizadas a resolución nativa 52×40 mediante el grafo `page-native52x40.onnx`.
- Ejecución local sobre CPU/GPU con ONNX Runtime, sin dependencia obligatoria de servicios externos.
- Verificación de integridad de los artefactos por tamaño y SHA-256 antes de la instalación.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni modo thinking en la información proporcionada.
- Las capacidades multilingües no se detallan en la model card (idiomas: no disponibles).

## Casos de uso

- Búsqueda semántica de archivos en un equipo personal o servidor local: el proyecto Filesearch AI descarga estos grafos ONNX y genera embeddings de los ficheros del usuario para recuperar documentos por lenguaje natural mediante similitud coseno, sin enviar datos a terceros.
- Indexación de PDFs escaneados: el grafo `page-native52x40.onnx` permite vectorizar páginas de documentos como imágenes y recuperarlas por consultas descriptivas, cubriendo documentos sin capa de texto.
- Sistemas RAG (*retrieval-augmented generation*) en producción: los embeddings de texto de `text.onnx` actúan como recuperador en un pipeline RAG, alimentando un LLM posterior con fragmentos relevantes; el formato ONNX Runtime simplifica el despliegue en infraestructura existente.
- Gestión documental en entornos regulados o sin conexión: la ejecución local con ONNX Runtime y la verificación SHA-256 del catálogo encajan con escenarios en los que no se permite exfiltrar documentos a la nube.
- Búsqueda unificada texto-imagen en repositorios de medios: la capacidad multimodal del modelo base permite indexar tanto metadatos textuales como miniaturas de imágenes en el mismo índice vectorial.
- Motor de recuperación para herramientas de línea de comandos o escritorio: el tamaño reducido del repositorio (0,1 GB) y la librería empaquetada `libonnxruntime.so` (Linux x64) facilitan la distribución de un buscador autocontenido.
- Enriquecimiento de catálogos internos: generación de embeddings por lotes para archivos corporativos con el fin de construir índices reutilizables por otros servicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño del modelo base (748 M de parámetros) y el formato FP32, la inferencia puede ejecutarse en CPU; en GPU se recomienda al menos 8 GB de memoria para lotes pequeños sin cuantización adicional.
- GPU recomendadas: no se especifican en la model card. Por el tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 12 GB o superior) debería ser suficiente; las tarjetas de datacenter (A100, H100) no son necesarias salvo para indexación masiva en paralelo.
- Compatibilidad con GPU consumer: probable pero no confirmada en la documentación; el repositorio incluye únicamente la librería de runtime para Linux x64, sin variantes CUDA documentadas.
- Opciones de despliegue: ONNX Runtime 1.24.1 (incluida en `granite-onnx/ort/runtime/libonnxruntime.so`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo sino de embeddings.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidad | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mrvictoru/filesearch-models` (este) | 748 M (base) | Texto e imagen (embeddings) | ONNX Runtime (FP32 dinámico) | Apache 2.0 | Hugging Face, 0 descargas |
| `ibm-granite/granite-embedding-748m-vision-r2` | 748 M | Texto e imagen (embeddings) | PyTorch (checkpoint original) | Apache 2.0 | Hugging Face (con control de acceso según la model card) |
| Otros modelos de embeddings multilingües de tamaño medio (por ejemplo, la familia BGE-M3) | ~560 M | Texto | PyTorch, ONNX, GGUF | MIT o similar | No comparado en la información disponible |

La comparativa con alternativas externas no puede elaborarse con más detalle porque el repositorio no aporta métricas ni referencias a modelos competidores.

## Limitaciones y advertencias

- No es el checkpoint original: son grafos ONNX personalizados derivados de la revisión `7998c8b63ecc66aa266005eff1bba8b920c1b2d5` del modelo base; las diferencias numéricas frente al PyTorch original pueden existir y no se documentan tolerancias.
- Los grafos corresponden a la etapa previa al commit `c1a427a` del entorno de desarrollo de Filesearch; aunque la model card afirma que los shards externos coinciden con los artefactos con control de acceso, no se ofrecen hashes en la propia tarjeta.
- Solo se distribuye `libonnxruntime.so` para Linux x64; no se documentan binarios para Windows, macOS ni ARM.
- Idiomas soportados y longitud de contexto no declarados: no se puede asumir cobertura multilingüe sin verificar frente al modelo base.
- Licencia Apache 2.0: uso comercial permitido con atribución; debe conservarse el aviso de licencia upstream de IBM Granite.
- Repositorio con 0 descargas y 0 likes: escasa validación comunitaria y riesgo de mantenimiento si el proyecto Filesearch AI no continúa actualizándolo.
- No hay benchmarks publicados que permitan estimar la calidad de recuperación frente a alternativas.
- Al ser un modelo de embeddings, no genera texto ni sigue instrucciones; cualquier expectativa de razonamiento, tool calling o agentes queda fuera de su ámbito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mrvictoru/filesearch-models
- Proyecto Filesearch AI (GitHub): https://github.com/mrvictoru/filesearchai
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
