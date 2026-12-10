# derneuere/librephotos_models

## Resumen

`derneuere/librephotos_models` no es un modelo entrenado, sino un repositorio espejo (mirror) de los modelos de machine learning que la aplicacion de gestion de fotos autoalojada LibrePhotos descarga en tiempo de ejecucion. El autor, derneuere, mantiene copias fijadas e integradas con verificacion sha256 para garantizar que los bytes publicados no cambian nunca de forma silenciosa, de modo que las actualizaciones llegan como nuevos ficheros o revisiones. Ninguno de los modelos ha sido entrenado por el autor: el repositorio agrupa cinco familias de modelos de terceros con sus licencias y creditos correspondientes.

El contenido cubre tareas tipicas de un gestor fotografico: captioning de imagenes (BLIP large de Salesforce Research), OCR en tres niveles de tamano (PP-OCRv6 de PaddlePaddle), un LLM de instrucciones (Mistral-7B-Instruct-v0.2 cuantizado a Q5_K_M por TheBloke), tagging de imagenes con SigLIP 2 base-patch16-384 de Google DeepMind y un modelo de vision-lenguaje pequeno (Moondream 2B de M87 Labs). El dato de parametros totales en safetensors (7.241.732.096) corresponde al LLM Mistral-7B incluido; el resto de componentes son modelos de vision y OCR de menor tamano.

Es relevante para desarrolladores que despliegan LibrePhotos en infraestructura propia, porque permite fijar versiones verificables de las dependencias de inferencia y evitar descargas no reproducibles desde multiples origenes. Tambien sirve como referencia de como empaquetar un conjunto heterogeneo de modelos (ONNX, GGUF y archivos tar.gz) con hashes publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio espejo multi-modelo: BLIP (captioning imagen-texto), PP-OCRv6 (deteccion y reconocimiento OCR), Mistral-7B-Instruct-v0.2 (transformer decoder-only), SigLIP 2 base-patch16-384 (vision-language contrastivo), Moondream 2B (vision LLM) |
| Parametros totales | 7.241.732.096 (corresponde al LLM Mistral-7B; el resto de componentes no declara parametros en la informacion disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M para Mistral-7B (GGUF); f16 para Moondream 2B (GGUF); ONNX para SigLIP 2; tar.gz con pesos originales para BLIP y PP-OCRv6 |
| Idiomas soportados | no disponibles de forma agregada; Mistral-7B-Instruct-v0.2 soporta principalmente ingles y varios idiomas europeos segun su model card original (no verificado en esta informacion) |
| Licencia | Mixta por componente: BSD-3-Clause (BLIP), Apache-2.0 (PP-OCRv6, Mistral-7B, SigLIP 2, Moondream 2B); los packs de InsightFace no se incluyen por ser solo de investigacion no comercial |
| Formato de pesos | GGUF (Mistral-7B, Moondream 2B), ONNX (SigLIP 2), tar.gz (BLIP, PP-OCRv6) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Se limita a alojar copias byte-identicas de cinco componentes con propositos distintos dentro de LibrePhotos. BLIP large es un modelo de captioning imagen-texto de Salesforce Research, empaquetado como `blip_large.tar.gz`. PP-OCRv6 aporta deteccion y reconocimiento de texto en tres tamanos (tiny, small, medium) bajo licencia Apache-2.0, con un fichero `PROVENANCE.md` por bundle que documenta commits upstream y hashes por fichero. Mistral-7B-Instruct-v0.2 es un transformer decoder-only de 7.000 millones de parametros afinado para instrucciones por Mistral AI, aqui en cuantizacion Q5_K_M realizada por TheBloke.

SigLIP 2 base-patch16-384 es un modelo vision-language contrastivo de Google DeepMind convertido a ONNX por onnx-community, usado para tagging de imagenes. Moondream 2B es un vision LLM pequeno de M87 Labs (vikhyatk) en formato GGUF f16 con proyector multimodal separado (`mmproj`). La innovacion tecnica del repositorio no esta en los modelos, sino en el mecanismo de integridad: hashes sha256 publicados en el README y la politica de no reemplazar bytes ya publicados. Los packs de reconocimiento facial de InsightFace (`buffalo_*`, `antelopev2`) quedan fuera del espejo por su licencia de solo investigacion no comercial.

## Capacidades

- Captioning automatico de imagenes mediante BLIP large (descripcion en lenguaje natural de fotografias).
- Reconocimiento optico de caracteres (OCR) en tres niveles de calidad/velocidad con PP-OCRv6 (deteccion y reconocimiento de texto en imagenes).
- Generacion de texto e instrucciones con Mistral-7B-Instruct-v0.2 en formato GGUF Q5_K_M, apto para inferencia local.
- Etiquetado semantico de imagenes con SigLIP 2 base-patch16-384 (embeddings vision-texto para busqueda y clasificacion).
- Razonamiento visual basico con Moondream 2B (preguntas sobre imagenes, descripciones guiadas).
- Verificacion criptografica de integridad de los ficheros descargados mediante sha256 publicado.
- No soporta tool calling, function calling ni modos de agente de forma nativa como repositorio; esas capacidades dependerian del LLM Mistral subyacente y de la orquestacion externa.
- Capacidades multilingues: no declaradas de forma agregada; dependen de cada componente.

## Casos de uso

- Despliegue autoalojado de LibrePhotos con dependencias fijadas: el operador apunta las descargas de modelos a este repositorio para garantizar que cada instalacion usa exactamente los mismos bytes, verificados por sha256, lo que facilita auditorias y reproducibilidad.
- Busqueda semantica de fotos: usar los embeddings de SigLIP 2 para indexar imagenes y permitir consultas en lenguaje natural ("playa al atardecer", "cumpleanos infantil") en la biblioteca personal.
- Generacion automatica de descripciones y metadatos: BLIP large produce captions que se almacenan junto a cada foto para accesibilidad, busqueda por texto y exportacion a otros sistemas.
- Extraccion de texto de documentos y capturas: PP-OCRv6 permite digitalizar recibos, carteles o capturas de pantalla dentro de la biblioteca fotografica, con opcion de elegir el nivel tiny/small/medium segun recursos.
- Asistente conversacional sobre la biblioteca: Mistral-7B-Instruct-v0.2 en GGUF Q5_K_M puede responder preguntas en lenguaje natural sobre los metadatos generados (fechas, etiquetas, captions) en un despliegue local sin dependencia de API externa.
- Preguntas visuales sobre imagenes concretas: Moondream 2B permite consultas del tipo "que hay en esta foto" o "describe la escena" en hardware modesto gracias a su tamano de 2B y cuantizacion f16.
- Entorno de investigacion reproducible: el repositorio sirve como ejemplo de empaquetado multi-modelo con licencias y hashes documentados, util para equipos que construyen pipelines de vision por computador con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias de los modelos espejados; para metricas de cada componente debe consultarse la model card upstream del creador correspondiente (Salesforce BLIP, PaddleOCR PP-OCRv6, Mistral AI, Google DeepMind SigLIP 2, M87 Labs Moondream 2B).

## Requisitos de hardware

- VRAM estimada: Mistral-7B-Instruct-v0.2 en Q5_K_M ocupa aproximadamente 5 GB de pesos y requiere del orden de 6-8 GB de VRAM para inferencia comoda con contexto moderado (estimacion orientativa, no confirmada en la informacion disponible).
- Moondream 2B en f16: pesos del orden de 4 GB mas el proyector multimodal; cabe en GPUs consumer de 8 GB con margen.
- SigLIP 2 base-patch16-384 en ONNX: inferencia ligera, apta para CPU o GPU de gama baja.
- BLIP large y PP-OCRv6: pueden ejecutarse en CPU; PP-OCRv6 tiny/small estan pensados para entornos con recursos limitados.
- GPU recomendadas: RTX 3060/4060 (12 GB u 8 GB) para Mistral-7B Q5_K_M y Moondream; A100/H100 no son necesarias para estos tamanos, pero aceleran el procesado por lotes de bibliotecas grandes.
- Opciones de despliegue: llama.cpp u Ollama para los GGUF (Mistral, Moondream); ONNX Runtime para SigLIP 2; los tar.gz de BLIP y PP-OCRv6 se integran mediante el propio LibrePhotos o PaddleOCR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Repositorio | Contenido | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| derneuere/librephotos_models | Mirror multi-modelo (BLIP, PP-OCRv6, Mistral-7B, SigLIP 2, Moondream 2B) | 7.241.732.096 (solo el LLM) | no disponible | Mixta (BSD-3-Clause y Apache-2.0) | Hugging Face, 30 descargas |
| Salesforce/blip-image-captioning-large | Modelo unico de captioning | no disponible | no disponible | BSD-3-Clause | Hugging Face, upstream original |
| TheBloke/Mistral-7B-Instruct-v0.2-GGUF | Modelo unico LLM en GGUF | 7.000 millones | no disponible | Apache-2.0 | Hugging Face, upstream de la cuantizacion |
| onnx-community/siglip2-base-patch16-384-ONNX | Modelo unico vision-language en ONNX | no disponible | no disponible | Apache-2.0 | Hugging Face, upstream de la conversion |

La comparativa directa con "modelos similares" no aplica de forma estricta porque este repositorio no es un modelo, sino un agregado de dependencias. Frente a los upstream individuales, la diferencia es la politica de inmutabilidad y verificacion sha256.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe citarse como modelo propio ni atribuirse a derneuere la autoria de los pesos.
- Las licencias son mixtas y deben respetarse por componente; en particular, los packs de InsightFace no estan incluidos por su restriccion a investigacion no comercial, pero otros componentes pueden tener condiciones adicionales en sus model cards originales.
- La licencia global del repositorio figura como "no disponible"; conviene revisar cada componente antes de uso comercial.
- No hay informacion sobre sesgos, alucinacion o calidad multilingue agregada; esos riesgos dependen de cada modelo espejado (Mistral puede alucinar, BLIP puede generar captions imprecisas, OCR puede fallar con texto manuscrito).
- El repositorio esta pensado para consumo por parte de LibrePhotos; usarlo fuera de ese contexto requiere gestionar manualmente los formatos heterogeneos (tar.gz, ONNX, GGUF).
- El tamano del repo (13.4 GB) puede ser elevado para entornos con almacenamiento limitado.
- Las actualizaciones llegan como nuevos ficheros o revisiones, no como reemplazos; quien dependa de una version concreta debe fijar revision.
- No se garantiza soporte ni mantenimiento mas alla de la integridad de los bytes publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/derneuere/librephotos_models
- LibrePhotos (proyecto): https://github.com/LibrePhotos/librephotos
- BLIP upstream: https://huggingface.co/Salesforce/blip-image-captioning-large
- PP-OCRv6 (PaddlePaddle): https://huggingface.co/collections/PaddlePaddle/pp-ocrv6
- Mistral-7B-Instruct-v0.2: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Cuantizacion GGUF de TheBloke: https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.2-GGUF
- SigLIP 2 base-patch16-384: https://huggingface.co/google/siglip2-base-patch16-384
- SigLIP 2 ONNX: https://huggingface.co/onnx-community/siglip2-base-patch16-384-ONNX
- Moondream 2B: https://huggingface.co/moondream/moondream-2b-2025-04-14-4bit
- InsightFace (packs no incluidos): https://github.com/deepinsight/insightface
