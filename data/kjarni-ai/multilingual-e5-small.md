# kjarni-ai/multilingual-e5-small

## Resumen

multilingual-e5-small es un modelo de embeddings de texto desarrollado originalmente por Microsoft (intfloat) y redistribuido aquí por kjarni-ai como empaquetado listo para usar con la librería Kjarni. Se trata de un modelo BERT de 117,6 millones de parámetros que proyecta texto a vectores densos de 384 dimensiones y admite secuencias de hasta 512 tokens, pensado para tareas de similitud semántica y búsqueda semántica multilingüe.

La relevancia de esta ficha concreta reside en el empaquetado: los pesos safetensors, la configuración y el tokenizer son idénticos byte a byte al modelo original en la revisión `614241f622f53c4eeff9890bdc4f31cfecc418b3`, pero se eliminan las copias en PyTorch, ONNX y OpenVINO. El objetivo es ejecutar embeddings de forma local sin runtime de Python, sin PyTorch, sin ONNX Runtime y sin servidor, a través de bindings nativos de Kjarni en Python, Rust, C#, C++ y Go.

El modelo cubre alrededor de 100 idiomas, lo que permite que una consulta en un idioma recupere pasajes relevantes en otro. Es una opción adecuada cuando se necesita un codificador de frases ligero (unos 470 MB) que quepa en cualquier máquina y funcione completamente offline, a cambio de renunciar a generación de texto y a capacidades de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder bidireccional) |
| Parametros totales | 117.654.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | alrededor de 100 idiomas (segun la model card original) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 384 |
| Libreria de ejecucion | kjarni |
| Tamano del repositorio | 0,5 GB (modelo de unos 470 MB) |
| Modelo base | intfloat/multilingual-e5-small |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT con 117,6 millones de parámetros, que produce un vector normalizado de 384 dimensiones por texto. No es un modelo generativo: no decodifica tokens ni mantiene conversaciones, sino que calcula representaciones densas para comparar textos mediante similitud coseno. El límite de entrada es de 512 tokens, por lo que los documentos largos deben trocearse antes de indexarlos.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se especifican en la información proporcionada; la model card remite a la ficha original de intfloat/multilingual-e5-small. Sí se documenta una convención de uso obligatoria: cada texto debe prefijarse con `query: ` cuando actúa como consulta y con `passage: ` cuando actúa como documento a recuperar. Omitir estos prefijos degrada la calidad de la similitud. El empaquetado de kjarni no modifica pesos, configuración ni tokenizer; solo sustituye la model card y elimina los artefactos de otros formatos.

## Capacidades

- Generación de embeddings de texto normalizados de 384 dimensiones para similitud semántica y búsqueda.
- Similitud entre frases y recuperación cross-lingüe: una consulta en inglés puede recuperar pasajes en alemán o español con puntuaciones próximas (0,904 y 0,901 en el ejemplo de la model card).
- Búsqueda semántica sobre corpus documentales mediante los componentes `Indexer` y `Searcher` de Kjarni, con modos de búsqueda por palabra clave, por significado e híbrida.
- Ejecución totalmente offline y local, sin Python runtime, PyTorch, ONNX Runtime ni servidor.
- Bindings nativos en Python, Rust, C#, C++ (C++23) y Go, además de interfaz de línea de comandos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni razonamiento multi-paso: es exclusivamente un codificador de frases.

## Casos de uso

- Búsqueda semántica multilingüe en documentación técnica: se indexan los fragmentos con prefijo `passage: ` y se consulta con `query: `, de modo que un usuario que pregunta en castellano recupera artículos escritos en inglés o alemán sin traducción intermedia.
- Atención al cliente con base de conocimiento: dado que el modelo funciona offline y sin servidor, puede embeberse en una aplicación de escritorio o en el backend de un helpdesk para resolver preguntas frecuentes comparando la consulta del usuario con respuestas previamente indexadas.
- Deduplicación y agrupación de tickets o incidencias: se calculan los embeddings de los textos entrantes y se agrupan por similitud coseno para detectar duplicados o clasificar por tema antes de asignarlos a un equipo.
- Filtrado de contenidos y moderación asistida: comparar mensajes contra un conjunto de ejemplos etiquetados para marcar textos semánticamente próximos a categorías problemáticas, con la ventaja de que el procesamiento no sale de la máquina.
- Sistemas de recomendación de artículos o productos: indexar descripciones y calcular la similitud entre el historial del usuario y el catálogo, aprovechando el tamaño reducido del modelo para actualizar el índice con frecuencia.
- Componente de recuperación en pipelines RAG: al ser un codificador ligero de 118 millones de parámetros, puede ejecutarse en la misma máquina que el generador o incluso en paralelo en CPU, reduciendo la latencia de la fase de retrieval.
- Procesamiento por lotes en entornos sin GPU: al no requerir PyTorch ni ONNX Runtime, encaja en contenedores mínimos o dispositivos de borde donde instalar un stack de deep learning completo no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta copia remite explícitamente a la ficha original de intfloat/multilingual-e5-small para consultar datos de entrenamiento, benchmarks y uso previsto. El único dato numérico de comportamiento que aparece es el ejemplo ilustrativo de similitudes (0,904, 0,901 y 0,752 para tres pares consulta-pasaje), que no constituye una evaluación sistemática.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 117,6 millones de parámetros en safetensors, los pesos ocupan aproximadamente 470 MB; en fp32 la huella ronda 0,5 GB y puede reducirse con cuantización posterior, aunque el repositorio no distribuye variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre es suficiente; no requiere A100 ni H100, y tarjetas consumer como GTX 1650, RTX 3060 o superiores sobran para el modelo.
- Cabe holgadamente en GPU consumer e incluso puede ejecutarse en CPU, que es el escenario natural del empaquetado de Kjarni al no depender de PyTorch ni de ONNX Runtime.
- Opciones de despliegue: la vía documentada es la librería Kjarni (CLI, Python, Rust, C#, C++, Go). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de embeddings de este tipo en el caso de los motores de generación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| kjarni-ai/multilingual-e5-small | 117,6 M | 512 tokens | 384 | ~100 | MIT | Pesos idénticos a intfloat; empaquetado nativo sin PyTorch/ONNX |
| intfloat/multilingual-e5-small | 117,6 M | 512 tokens | 384 | ~100 | MIT | Modelo original de Microsoft; incluye pesos PyTorch, ONNX y OpenVINO |
| intfloat/multilingual-e5-base | no disponible en la información | no disponible | no disponible | ~100 | MIT | Variante de mayor tamaño de la misma familia, no evaluada aquí |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos de la familia BGE o LaBSE) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo vectores. No debe plantearse para tareas de chat o razonamiento.
- Límite estricto de 512 tokens por entrada; los documentos más largos requieren troceado previo y una estrategia de agregación de embeddings.
- El uso de los prefijos `query: ` y `passage: ` es obligatorio según la model card; omitirlos altera la distribución esperada y degrada la similitud.
- Riesgo de alucinación no aplica en sentido estricto, pero sí existe riesgo de falsos positivos en recuperación cuando los textos comparten vocabulario pero no significado.
- Sesgos conocidos: no se documentan en la información disponible; al derivar de un corpus multilingüe web, es previsible que herede sesgos lingüísticos y culturales del entrenamiento original.
- Cobertura idiomática: se indican alrededor de 100 idiomas, pero no se detalla el rendimiento por idioma ni el soporte específico del castellano más allá de los ejemplos.
- Licencia MIT, que permite uso comercial y modificación; el aviso de la model card aclara que kjarni-ai no está afiliado ni respaldado por Microsoft (intfloat).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería Kjarni es un requisito de ejecución documentado; conviene validar su madurez antes de adoptarlo en producción.
- Al eliminarse las copias ONNX y OpenVINO, no es posible usar el modelo con esos runtimes a partir de este repositorio; habría que acudir al original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/multilingual-e5-small
- Modelo original: https://huggingface.co/intfloat/multilingual-e5-small
- Documentación de Kjarni: https://kjarni.ai
- Script de instalación de Kjarni: https://kjarni.ai/install.sh
- Instalación en Windows: https://kjarni.ai/install.ps1
- Paquete de Python: https://pypi.org/project/kjarni/ (referenciado como `pip install kjarni`)
- Paquete de Go: https://github.com/kjarni-ai/kjarni-go
- Paquete de Rust: `cargo add kjarni` (referenciado en la model card)
- Paquete de .NET: `dotnet add package Kjarni` (referenciado en la model card)
