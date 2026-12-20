# furiosa-ai/Qwen3-VL-4B-Instruct

## Resumen

Qwen3-VL-4B-Instruct (repositorio `furiosa-ai/Qwen3-VL-4B-Instruct`) es un paquete de despliegue publicado por FuriosaAI que combina los pesos del modelo upstream `Qwen/Qwen3-VL-4B-Instruct` con un Furiosa Executable Bundle (FXB) compilado para ejecutarse en aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. El modelo subyacente es un vision-language model denso de 4.400 millones de parámetros (4.437.815.808 según metadatos del Hub) de la serie Qwen3-VL, que empareja un codificador visual con un decodificador transformer denso.

El modelo resuelve tareas de comprensión visual (OCR, análisis de documentos y gráficos, razonamiento espacial, comprensión de vídeo) combinadas con generación de texto y soporte nativo de tool calling. Esta edición es la variante Instruct (no-thinking) y se distribuye bajo licencia Apache 2.0. Es relevante porque permite ejecutar un VLM de 4B en hardware no-GPU (RNGD) con una única tarjeta y sin cuantización adicional, manteniendo la precisión de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL densa (codificador visual + decodificador transformer denso) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se aplica cuantización; se ejecuta en la misma precisión que los pesos upstream |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + Furiosa Executable Bundle (FXB); librería `furiosa-llm` |

## Arquitectura y entrenamiento

Arquitectura Qwen3-VL en su variante densa: un codificador de visión acoplado a un decodificador transformer denso, con embeddings posicionales Interleaved-MRoPE y fusión multi-nivel de características DeepStack. El modelo acepta imágenes y vídeo junto con texto como entrada y produce texto como salida. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible en la model card proporcionada.

La innovación destacable de este repositorio concreto no está en el modelo, sino en el empaquetado: incluye un Furiosa Executable Bundle compilado para RNGD con estrategia de paralelismo tensorial de 8 PEs, que se mapea a una sola tarjeta RNGD (8 PEs por tarjeta). El mismo modelo puede ejecutarse en vLLM, SGLang y Transformers usando el repositorio upstream.

## Capacidades

- Comprensión de imágenes y vídeo junto con texto (pipeline `image-text-to-text`).
- OCR, análisis de documentos, gráficos y tablas.
- Razonamiento espacial y comprensión de vídeo.
- Generación de texto conversacional en formato chat.
- Tool calling / function calling nativo, mediante el parser `hermes` (el usado por la serie Qwen3) y el flag `--enable-auto-tool-choice`.
- Entrada multimodal estilo OpenAI con partes `image_url` (URL remota HTTP/HTTPS, data URL base64 o ruta local `file://` con `--allowed-local-media-path`).
- Edición Instruct sin modo thinking (la variante thinking es otra edición del modelo).

## Casos de uso

- Digitalización de documentos: el modelo puede procesar imágenes de facturas, formularios o contratos y extraer texto estructurado mediante OCR, integrándose en un pipeline de ingestión documental con la API compatible con OpenAI que expone `furiosa-llm serve`.
- Análisis de gráficos e informes: dado un gráfico o captura de dashboard, el modelo responde preguntas sobre tendencias y valores, útil en herramientas internas de business intelligence.
- Atención al cliente con soporte visual: los usuarios envían fotos de productos o errores y el modelo responde en conversaciones multi-turno; el soporte de `image_url` permite adjuntar imágenes en cada turno.
- Agentes con tool calling: con `--enable-auto-tool-choice --tool-call-parser hermes`, el modelo decide cuándo invocar funciones externas (búsqueda, cálculo, consultas a API), habilitando flujos multi-paso.
- Comprensión de vídeo para moderación o etiquetado: el modelo analiza clips y genera descripciones o etiquetas, aprovechable en pipelines de clasificación de contenido.
- Asistente de accesibilidad: descripción automática de imágenes para usuarios con discapacidad visual, desplegado en una única tarjeta RNGD con límites de imágenes por prompt configurables (`--image-limit-per-prompt`).
- Verificación visual en entornos industriales: inspección de imágenes de cámaras con preguntas específicas, con control de resolución mediante `min_pixels` y `max_pixels` en el procesador multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo del repositorio: FuriosaAI RNGD, con tensor-parallel de 8 PEs que ocupa una única tarjeta RNGD.
- No se aplica cuantización, por lo que los requisitos de memoria corresponden a los pesos en su precisión original (tamaño del repo: 21,3 GB, incluyendo pesos safetensors y el bundle FXB).
- VRAM estimada para inferencia en GPU: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el repositorio está orientado a RNGD, aunque el modelo upstream puede ejecutarse en vLLM, SGLang y Transformers sobre GPU.
- Despliegue: `furiosa-llm serve Qwen/Qwen3-VL-4B-Instruct` (servidor con API compatible con OpenAI en el puerto 8000 por defecto). Alternativas en el upstream: vLLM, SGLang y Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| furiosa-ai/Qwen3-VL-4B-Instruct | 4,44B (denso) | No disponible | Apache 2.0 | Hugging Face, librería furiosa-llm, hardware RNGD |
| Qwen/Qwen3-VL-4B-Instruct (upstream) | 4,44B (denso) | No disponible | Apache 2.0 | Hugging Face, vLLM, SGLang, Transformers |
| Otras variantes Qwen3-VL | No disponible | No disponible | No disponible | No disponible |

La única diferencia documentada entre este repositorio y el upstream es el empaquetado: el bundle FXB y el soporte de Furiosa-LLM para RNGD. El modelo base, la licencia y las capacidades son idénticos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado en la model card; como todo VLM, puede generar descripciones incorrectas de imágenes, especialmente en OCR de baja resolución.
- Longitud de contexto e idiomas soportados: no disponibles; conviene consultar la model card del upstream para esos datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución.
- El repositorio está orientado a RNGD; para otros aceleradores hay que usar el repositorio upstream.
- La edición es Instruct (no-thinking): no incluye modo de razonamiento extendido.
- En producción conviene acotar las fuentes de imagen con `--allowed-local-media-path`, `--allowed-media-domains` y `--image-limit-per-prompt` para evitar riesgos de seguridad y consumo excesivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-VL-4B-Instruct
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de modelos visión-lenguaje: https://developer.furiosa.ai/latest/en/furiosa_llm/vision-language.html
- Guía de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
