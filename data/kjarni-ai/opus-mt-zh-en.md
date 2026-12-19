# kjarni-ai/opus-mt-zh-en

## Resumen

`kjarni-ai/opus-mt-zh-en` es un paquete de traduccion chino-ingles derivado de `Helsinki-NLP/opus-mt-zh-en`, el modelo Marian NMT desarrollado por el Language Technology Research Group de la Universidad de Helsinki. No se trata de un modelo nuevo: los pesos de traduccion son identicos a los del original y el trabajo de kjarni-ai se limita al reempaquetado para su ejecucion local mediante la libreria nativa Kjarni, sin runtime de Python, servidor ni servicio en la nube.

El modelo resuelve la traduccion automatica unidireccional de chino (zh) a ingles (en) con un tamano compacto de unos 78 millones de parametros (aproximadamente 300 MB en disco), lo que permite inferencia en CPU y GPU de forma offline. Su relevancia practica radica en la distribucion: un unico fichero de pesos en safetensors con embeddings compartidos almacenados una sola vez y un unico `tokenizer.json` resultante de fusionar los dos tokenizadores SentencePiece originales, con bindings oficiales para linea de comandos, Python, Rust, C# (C++23) y Go.

La ficha se centra en el artefacto empaquetado; para datos de entrenamiento, benchmarks y limitaciones del modelo subyacente debe consultarse la model card original de Helsinki-NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | 78.008.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0.3 GB) |
| Idiomas soportados | zh (chino) como origen, en (ingles) como destino |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian NMT, arquitectura transformer encoder-decoder de traduccion neuronal desarrollada en el proyecto OPUS-MT de la Universidad de Helsinki (Tiedemann y Thottingal, EAMT 2020). Cuenta con 78.008.297 parametros y esta especializado en una unica direccion de traduccion, zh a en. Los detalles concretos de datos de entrenamiento (numero de tokens, composicion del corpus, tecnicas de regularizacion o ajuste) no estan disponibles en la informacion proporcionada y remiten a la model card de `Helsinki-NLP/opus-mt-zh-en`.

La innovacion del repositorio de kjarni-ai es exclusivamente de empaquetado: los pesos se almacenan en safetensors manteniendo el embedding compartido una sola vez en lugar de duplicado, y los dos tokenizadores SentencePiece originales se convierten en un unico `tokenizer.json`. Segun el autor, en 10 frases de prueba la salida en CPU y GPU coincide palabra por palabra con `transformers` ejecutando el modelo original, tanto con la busqueda por haz propia del modelo como con decodificacion greedy. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Traduccion automatica unidireccional de chino a ingles.
- Ejecucion local y offline sin Python, servidor ni servicio cloud, mediante la libreria nativa Kjarni (version 0.8.9 o superior).
- Integracion mediante CLI (`kjarni translate`), Python (`kjarni.Translator`), Rust, C# y C++23, ademas de un paquete Go (`kjarni-go`).
- Decodificacion con busqueda por haz propia del modelo y decodificacion greedy.
- Descarga bajo demanda en el primer uso (aproximadamente 300 MB).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; es un modelo puramente de traduccion.
- Para la direccion inversa (en a zh) el autor remite a `kjarni-ai/opus-mt-en-zh`.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: integrar el modelo mediante los bindings de Rust, C# o C++ para traducir texto chino a ingles sin conexion a internet ni dependencia de un runtime de Python, aprovechando el tamano de 300 MB y la ejecucion en CPU.
- Procesamiento por lotes de documentos chinos en pipelines de datos: usar la API de Python (`Translator(model="opus-mt-zh-en", source="zh", target="en")`) para normalizar y traducir corpus de investigacion antes de alimentar otros modelos o indices de busqueda.
- Traduccion en entornos con requisitos de privacidad: al ejecutarse localmente sin servicio cloud, es adecuado para textos que no pueden salir de la infraestructura propia, como documentacion interna o comunicaciones.
- Servicios de linea de comandos y scripts de shell: la CLI `kjarni translate -q -m opus-mt-zh-en --src zh --dst en` permite incorporar traduccion en scripts de automatizacion y tuberias Unix.
- Localizacion de contenido en aplicaciones moviles o embebidas: el modelo de 78 millones de parametros y 300 MB es viable en dispositivos con recursos limitados mediante los bindings nativos de C++23 o C#.
- Traduccion de consultas y mensajes en herramientas de atencion al cliente: traducir mensajes de usuarios chinos a ingles para su posterior procesamiento con modelos de lenguaje o sistemas de tickets, dado que la traduccion es unidireccional zh a en.
- Evaluacion y prototipado de sistemas de traduccion neuronal: al coincidir su salida con `transformers` sobre el modelo original, sirve como referencia reproducible sin PyTorch para comparar configuraciones de decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, en 10 frases de prueba, la salida de Kjarni en CPU y GPU coincide palabra por palabra con `transformers` ejecutando el modelo original, tanto con busqueda por haz como con decodificacion greedy. Para metricas de calidad de traduccion (BLEU, chrF u otras) debe consultarse la model card de `Helsinki-NLP/opus-mt-zh-en`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 78 millones de parametros y un repo de 0.3 GB, la inferencia cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el autor confirma ejecucion en CPU y GPU con resultados identicos.
- Cabe en GPU consumer: si, por el tamano del modelo (aproximadamente 300 MB).
- Opciones de despliegue: libreria nativa Kjarni (CLI, Python, Rust, C#, C++23, Go); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-zh-en | 78.008.297 | no disponible | coincide con el original en 10 frases de prueba | CC BY 4.0 | Hugging Face, libreria Kjarni |
| Helsinki-NLP/opus-mt-zh-en | no disponible en la informacion | no disponible | referencia original | no disponible en la informacion | Hugging Face, transformers |
| kjarni-ai/opus-mt-en-zh | no disponible | no disponible | no disponible | no disponible | Hugging Face, libreria Kjarni |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Traduccion unidireccional: solo zh a en; para en a zh debe usarse `opus-mt-en-zh`.
- No es un modelo nuevo: los pesos son identicos a `Helsinki-NLP/opus-mt-zh-en`; cualquier limitacion del original (sesgos, calidad por dominio, alucinaciones en traduccion) se hereda.
- Los datos de entrenamiento, benchmarks y limitaciones del modelo original no estan incluidos en esta ficha y deben consultarse en la model card de Helsinki-NLP.
- Requiere Kjarni 0.8.9 o superior; el ecosistema de ejecucion esta ligado a esa libreria nativa.
- Licencia CC BY 4.0: permite uso comercial con atribucion; debe citarse a los autores originales (Tiedemann y Thottingal, EAMT 2020) y respetarse la atribucion a la Universidad de Helsinki.
- Kjarni y este empaquetado no estan afiliados ni respaldados por la Universidad de Helsinki.
- No se dispone de informacion sobre longitud de contexto, cuantizaciones soportadas ni latencia, lo que limita la planificacion de despliegues en produccion sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-zh-en
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Modelo inverso: https://huggingface.co/kjarni-ai/opus-mt-en-zh
- Web de Kjarni: https://kjarni.ai
- Guia de traduccion offline en Python sin PyTorch: https://kjarni.ai/blog/offline-translation-python/
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
- Libreria transformers: https://github.com/huggingface/transformers
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
