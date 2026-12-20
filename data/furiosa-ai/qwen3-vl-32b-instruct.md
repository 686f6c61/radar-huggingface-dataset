# furiosa-ai/Qwen3-VL-32B-Instruct

## Resumen

Qwen3-VL-32B-Instruct es un modelo de vision-lenguaje (VLM) denso de 32.000 millones de parametros desarrollado por Qwen (Alibaba) y empaquetado por FuriosaAI en este repositorio. Combina un codificador visual con un decodificador transformer denso y maneja imagenes y videos junto con texto, cubriendo tareas de comprension visual como OCR, analisis de documentos y graficos, razonamiento espacial y comprension de video. Esta es la edicion Instruct (sin modo de razonamiento explicito) y soporta de forma nativa el uso de herramientas (function calling).

El repositorio de FuriosaAI anade al modelo original un Furiosa Executable Bundle (FXB) para ejecutarlo en aceleradores FuriosaAI RNGD mediante la libreria Furiosa-LLM, con un servidor compatible con la API de OpenAI. El mismo modelo puede ejecutarse en otros frameworks (vLLM, SGLang, Transformers) usando el repositorio upstream.

Su relevancia radica en que ofrece capacidades multimodales de nivel 32B bajo licencia Apache 2.0, con soporte de tool calling y despliegue optimizado para hardware especializado de inferencia, lo que facilita su uso en produccion sin depender exclusivamente de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer denso con codificador visual y decodificador denso) |
| Parametros totales | 33.357.390.064 (~33,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sin cuantizacion (precisión original del modelo upstream); no se documentan formatos cuantizados en este repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (+ Furiosa Executable Bundle, FXB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL en su variante densa: un codificador de vision acoplado a un decodificador transformer denso. Incorpora embeddings posicionales Interleaved-MRoPE y fusion de caracteristicas multinivel DeepStack, tecnicas orientadas a mejorar la comprension espacial y la integracion de informacion visual en distintas escalas. La entrada es imagen + texto y la salida es texto.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La edicion es Instruct (no-thinking), pensada para respuestas directas sin modo de razonamiento explicito.

## Capacidades

- Generacion de texto y comprension multimodal de imagenes y video.
- OCR y analisis de documentos y graficos.
- Razonamiento espacial y comprension de video.
- Soporte nativo de tool calling / function calling mediante el parser `hermes` (el usado por la serie Qwen3).
- Mensajes multimodales estilo OpenAI con partes `image_url` junto a texto.
- Acepta imagenes por URL remota (`http`/`https`), base64 inline (`data:`) o ruta local (`file://`, con flag `--allowed-local-media-path`).
- Opciones de control de imagenes: limites por prompt (`--image-limit-per-prompt`), dominios permitidos (`--allowed-media-domains`), timeout de descarga y acotado de resolucion (`min_pixels`/`max_pixels`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede gestionar conversaciones multi-turno en las que el usuario envia capturas de pantalla o fotos de productos, respondiendo con texto mediante la API compatible con OpenAI.
- Procesamiento de documentos y OCR: extraccion de texto y analisis de facturas, formularios o graficos enviados como imagen, aprovechando sus capacidades de OCR y comprension de documentos.
- Automatizacion con agentes y herramientas: integracion del tool calling con el parser `hermes` para que el modelo decida cuando invocar funciones externas (consultas a bases de datos, APIs, calculos) en flujos multi-paso.
- Analisis de video: comprension de contenido audiovisual para resumenes, deteccion de eventos o descripcion de escenas en pipelines de moderacion o catalogacion.
- Asistentes de accesibilidad: descripcion de imagenes y generacion de texto alternativo para contenido visual en aplicaciones web o editoriales.
- Razonamiento espacial en entornos tecnicos: interpretacion de planos, diagramas o imagenes de entornos fisicos para asistencia en tareas de inspeccion o soporte de campo.
- Despliegue en infraestructura FuriosaAI: ejecucion en RNGD con tensor-parallel de 32 PEs (cuatro tarjetas RNGD, 8 PEs por tarjeta) para servir el modelo en produccion con Furiosa-LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el modelo tiene ~33,4B de parametros en precision original (sin cuantizacion documentada en este repositorio).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Hardware especializado: FuriosaAI RNGD, con tensor-parallel de 32 PEs que mapea a cuatro tarjetas RNGD (8 PEs por tarjeta).
- Cabe en consumer GPU: no disponible; no se documenta soporte para GPU de consumo en este repositorio.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`, servidor compatible con OpenAI en el puerto 8000); el modelo upstream tambien funciona con vLLM, SGLang y Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-32B-Instruct (este repo, empaquetado FuriosaAI) | ~33,4B (denso) | No disponible | Apache 2.0 | Hugging Face + FXB para RNGD |
| Qwen/Qwen3-VL-32B-Instruct (upstream) | ~33,4B (denso) | No disponible | Apache 2.0 | Hugging Face; vLLM, SGLang, Transformers |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; como modelo generativo de texto, existe riesgo inherente de respuestas incorrectas, especialmente en tareas visuales complejas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; no obstante, conviene revisar los terminos del modelo upstream.
- El despliegue con Furiosa-LLM esta orientado a hardware FuriosaAI RNGD; para otros entornos debe usarse el repositorio upstream.
- El repositorio ocupa 182,1 GB, lo que implica requisitos de almacenamiento considerables.
- Esta es la edicion Instruct (no-thinking); si se necesita modo de razonamiento explicito debe consultarse la variante correspondiente de la serie Qwen3-VL.
- No se documentan cuantizaciones en este repositorio, por lo que el despliegue en hardware con memoria limitada requerira recurrir a los formatos del modelo upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-VL-32B-Instruct
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- FuriosaAI: https://furiosa.ai
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guia de instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guia de modelos vision-lenguaje: https://developer.furiosa.ai/latest/en/furiosa_llm/vision-language.html
- Guia de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
