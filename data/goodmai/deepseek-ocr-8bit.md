# goodmai/DeepSeek-OCR-8bit

## Resumen

DeepSeek-OCR-8bit es una conversión a formato MLX en 8 bits del modelo DeepSeek-OCR, un modelo vision-language especializado en reconocimiento óptico de caracteres (OCR) y extracción de texto a partir de imágenes. La ficha corresponde al repositorio publicado por el usuario goodmai, que redistribuye la conversión original de `mlx-community/DeepSeek-OCR-8bit`, a su vez derivada de `prince-canuma/DeepSeek-OCR`. El modelo se distribuye con la librería `transformers` y está orientado a ejecución en Apple Silicon mediante MLX y la herramienta Basalt.

El modelo resuelve la tarea de convertir imágenes con texto (documentos escaneados, capturas, páginas impresas) en texto estructurado, con soporte multilingüe declarado. Su relevancia radica en que permite ejecutar OCR de calidad en hardware de consumo Apple (Mac con chip M-series) sin depender de GPUs NVIDIA ni de servicios en la nube, gracias a la cuantización de 8 bits y al backend MLX optimizado para silicio de Apple.

El repositorio ocupa 3,9 GB y declara la etiqueta `custom_code`, lo que implica que la carga requiere confiar en código personalizado del repositorio. No se proporcionan en la información disponible datos sobre arquitectura interna, número de parámetros ni longitud de contexto del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language para OCR (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Multilingüe (lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX), con `custom_code` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original DeepSeek-OCR (tipo de transformer, mecanismo de atención, codificador visual, etc.). Se sabe que es un modelo vision-language con pipeline `image-text-to-text`, especializado en OCR, y que la versión aquí descrita es una conversión a MLX en 8 bits realizada con `mlx-vlm` versión 0.3.10 a partir de `prince-canuma/DeepSeek-OCR`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización a 8 bits para ejecución en Apple Silicon.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes: extracción de texto de documentos, capturas y páginas escaneadas.
- Generación de texto a partir de imagen (pipeline `image-text-to-text`).
- Soporte multilingüe declarado (idiomas concretos no especificados).
- Modo conversacional (etiqueta `conversational`).
- Extracción de características (etiqueta `feature-extraction`).
- Ejecución local en Apple Silicon mediante MLX y Basalt.
- Exposición de API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP a través de Basalt.
- No se documentan capacidades de tool calling, agentes autónomos, visión general más allá de OCR, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de documentos en Mac: el modelo permite convertir páginas escaneadas o fotografías de documentos en texto editable ejecutándose localmente en un chip Apple Silicon, sin enviar datos sensibles a la nube.
- Extracción de texto de capturas de pantalla: útil para pipelines de accesibilidad o para indexar contenido de imágenes en aplicaciones de escritorio macOS.
- Procesamiento de facturas y recibos: integrado en un flujo local vía Basalt con API compatible con OpenAI, se puede usar para extraer texto de documentos financieros manteniendo los datos en el dispositivo.
- OCR en aplicaciones de escritorio Swift: al distribuirse para el ecosistema Basalt (Swift 6.4, macOS 27+), puede integrarse en apps nativas que necesiten leer texto de imágenes sin dependencias de Python.
- Servidor local de OCR con MCP: mediante `basalt serve --mcp`, el modelo puede exponerse como herramienta MCP para que agentes locales extraigan texto de imágenes bajo demanda.
- Pipeline de indexación de archivos en un Mac: combinado con un modelo de lenguaje servido por Basalt (por ejemplo, el ejemplo de la model card con `gemma-4-12B-it-qat-4bit`), permite construir un sistema local de búsqueda sobre documentos escaneados.
- Prototipado e investigación en OCR multilingüe: al ser una conversión abierta con licencia MIT, sirve para experimentar con OCR multilingüe en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 3,9 GB en disco; el tamaño de pesos en memoria no se especifica y no debe inferirse del recuento de parámetros.
- Orientado a Apple Silicon (etiquetas `mlx` y `apple-silicon`); requiere macOS 27+ y Swift 6.4 para Basalt, o Python con `mlx-vlm` para uso directo.
- No se documentan requisitos de VRAM ni compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Opciones de despliegue documentadas: `mlx-vlm` (Python) y Basalt v0.11.0 / v0.23.0 (CLI y app macOS, con servidor REST compatible con OpenAI, Anthropic y MCP).
- No se documentan latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| goodmai/DeepSeek-OCR-8bit | No disponible | No disponible | MIT | Hugging Face, MLX / Apple Silicon |
| mlx-community/DeepSeek-OCR-8bit | No disponible | No disponible | No disponible en la información | Hugging Face, MLX |
| prince-canuma/DeepSeek-OCR | No disponible | No disponible | No disponible en la información | Hugging Face |

Los tres repositorios pertenecen a la misma cadena de conversión (el de goodmai deriva de mlx-community, que a su vez deriva de prince-canuma). No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas de OCR como PaddleOCR, Tesseract o modelos vision-language generales.

## Limitaciones y advertencias

- El repositorio declara `custom_code`, por lo que la carga del modelo requiere ejecutar código personalizado; conviene revisar dicho código antes de usarlo en producción.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de OCR, la extracción de texto puede contener errores en imágenes de baja calidad, rotadas o con tipografías poco habituales.
- La lista concreta de idiomas soportados no está disponible; solo se declara "multilingual".
- La licencia MIT permite uso comercial, pero cada repositorio de la cadena puede tener condiciones propias; la model card advierte de que cada repositorio de modelos lleva su propia licencia de pesos.
- La ejecución está orientada a Apple Silicon con MLX; no se documenta soporte para GPUs NVIDIA ni para despliegues con vLLM, TGI o llama.cpp.
- No se dispone de información sobre longitud de contexto, lo que limita la planificación de cargas de documentos extensos.
- El ejemplo de la model card muestra un comando con un modelo distinto (`goodmai/gemma-4-12B-it-qat-4bit`) como modelo principal y DeepSeek-OCR como pipeline OCR; conviene verificar la configuración antes de replicarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/DeepSeek-OCR-8bit
- Repositorio de origen MLX: https://huggingface.co/mlx-community/DeepSeek-OCR-8bit
- Repositorio original: https://huggingface.co/prince-canuma/DeepSeek-OCR
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Índice de agentes (llms.txt): https://bas-alt.vercel.app/llms.txt
- Lanzador de un clic: https://goodmai-run-with-basalt.static.hf.space/
- Índice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
