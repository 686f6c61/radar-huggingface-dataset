# AXERA-TECH/LightOnOCR-3-4B-AX650-GPTQ-Int4-G128-P256-CTX2048

## Resumen

LightOnOCR-3-4B-AX650-GPTQ-Int4-G128-P256-CTX2048 es una conversión cuantizada del modelo LightOnOCR-3-4B de LightOn, un modelo de visión-lenguaje de 4B parámetros orientado a OCR de documentos y comprensión visual. AXERA-TECH publica esta variante preparada para ejecutarse en los SoC de la serie AX650 (AX650N, AX650A, AX8850) mediante su framework de inferencia ax-llm, con cuantización GPTQ Int4 (group size 128) y contexto máximo de 2048 tokens.

El modelo resuelve la conversión de documentos, tablas, facturas, formularios, fórmulas matemáticas, maquetación multi-columna y gráficos a contenido estructurado en Markdown o HTML. Además, en modo grounding es capaz de emitir etiquetas de categoría y coordenadas de bounding box normalizadas (0-1000) para cada bloque de la página, lo que lo hace útil para pipelines de extracción de información y anotación automática.

Su relevancia radica en que permite desplegar un modelo de OCR de calidad en hardware edge de bajo consumo (chips AX650) sin necesidad de GPU dedicada, con una huella de pesos de aproximadamente 4,6 GB en el repositorio y una ventana de contexto reducida a 2048 tokens para encajar en las limitaciones de memoria del acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 VL (32 capas de atención híbrida, `full_attention_interval = 4`, `hidden_size = 2560`) |
| Parametros totales | 4B (heredados del modelo base LightOnOCR-3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (`CTX2048`) |
| Tipos de cuantizacion | GPTQ Int4, group size 128 (`G128`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos cuantizados para AX650, consumidos por el framework ax-llm (no se indica safetensors ni GGUF) |

Datos adicionales del despliegue: prefill por bloques de 256 tokens (`P256`, `kv_block_size = 256`), resolución de entrada visual 512x512 (`patch_size = 16`, `spatial_merge_size = 2`), modo de pensamiento desactivado por defecto (`enable_thinking = false`), decodificación greedy con `repetition_penalty = 1.15` (ventana 64) y `frequency_penalty = 0.1`.

## Arquitectura y entrenamiento

El modelo base LightOnOCR-3-4B emplea la arquitectura Qwen3.5 VL, un transformer de visión-lenguaje con 32 capas y atención híbrida: la atención completa se aplica cada 4 capas (`full_attention_interval = 4`), lo que reduce el coste de memoria y cómputo del KV cache frente a un transformer de atención completa en todas las capas. El tamaño oculto es de 2560 dimensiones. La torre visual procesa imágenes de 512x512 con parches de 16x16 y un factor de fusión espacial de 2.

La variante publicada por AXERA-TECH no es un reentrenamiento: es una conversión del modelo base LightOnOCR-3-4B a un formato ejecutable en los SoC AX650, con cuantización GPTQ a Int4 (group size 128) y un esquema de prefill por bloques de 256 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO. La innovación técnica destacable de esta ficha es precisamente el pipeline de conversión y cuantización para aceleradores edge, junto con el soporte de dos modos de prompt (grounding y transcripción) heredado del modelo base.

## Capacidades

- OCR de documentos completos: extracción de texto a Markdown desde imágenes de páginas, facturas, formularios y documentos escaneados.
- Comprensión de tablas y gráficos: extracción de datos tabulares a HTML `<table>` y descripción breve de imágenes y gráficos.
- Modo grounding: emisión de etiquetas de bloque (`text`, `title`, `list`, `header`, `footer`, `page_number`, `footnote`, `caption`, `formula`, `code`, `table`, `image`, `chart`, `header_image`, `footer_image`, `aside_text`) con coordenadas de bounding box normalizadas a 0-1000 en el formato `![label](x1,y1,x2,y2)`.
- Modo transcripción: con prompt vacío (`""`), salida directa del contenido de la página en Markdown.
- Reconocimiento de fórmulas matemáticas y bloques de código.
- Manejo de maquetación multi-columna, con etiquetas que indican continuidad entre bloques mediante el sufijo `+`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se indica soporte de tool calling, function calling ni razonamiento multi-paso en la documentación disponible.
- Modo de pensamiento: desactivado por defecto (`enable_thinking = false`).

## Casos de uso

- Digitalización masiva de archivos: el modelo convierte páginas escaneadas a Markdown estructurado, lo que permite indexar el contenido en sistemas de búsqueda documental o RAG sin OCR tradicional basado en reglas.
- Extracción de datos de facturas y formularios: en modo grounding, el modelo devuelve etiquetas y coordenadas de cada campo, lo que facilita construir pipelines de extracción de campos clave con localización espacial.
- Procesamiento de tablas en informes financieros: la salida HTML `<table>` permite reconstruir tablas complejas para su posterior carga en bases de datos o hojas de cálculo.
- Accesibilidad y lectura de documentos: generación de transcripciones limpias de libros, artículos y páginas web impresas para lectores de pantalla o sistemas de texto a voz.
- Anotación automática de datasets de visión: el modo grounding produce bounding boxes y etiquetas de bloque que pueden usarse como pre-anotación para entrenar modelos de layout detection.
- Despliegue en dispositivos edge: al ejecutarse sobre SoC AX650 con el framework ax-llm, el modelo puede integrarse en escáneres, terminales industriales o equipos de oficina sin GPU dedicada.
- Extracción de fórmulas y código de documentación técnica: la etiqueta `formula` y `code` permite separar expresiones matemáticas y fragmentos de código del texto corrido para su reutilización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluación OCR (como CER/WER o TEDS) para esta variante cuantizada.

## Requisitos de hardware

- Plataforma objetivo: SoC de la serie AX650 (AX650N, AX650A, AX8850), con backend on-chip o backend PCIe AXCL.
- VRAM/memoria: el repositorio de pesos ocupa 4,6 GB; en la ejecución de ejemplo del log de axllm, tras la inicialización quedan aproximadamente 6800 MB de memoria CMM disponibles en el dispositivo.
- GPU recomendadas: no aplica; el modelo está convertido específicamente para el acelerador NPU de AX650, no para GPU NVIDIA/AMD.
- Cabe en GPU consumer: no disponible; el formato de pesos está pensado para el runtime ax-llm sobre AX650, no para llama.cpp, Ollama ni vLLM.
- Opciones de despliegue: framework ax-llm de AXERA-TECH, con modo interactivo (`axllm run`) y servidor compatible con OpenAI (`axllm serve`, endpoint `/v1/chat/completions`).
- Latencia y throughput: no disponibles de forma numérica; el log de ejemplo muestra la inicialización del modelo en aproximadamente 3,8 segundos para la carga de los 35 componentes post-axmodel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma de despliegue | Notas |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-AX650-GPTQ-Int4-G128-P256-CTX2048 | 4B | 2048 | Apache 2.0 | AX650 (ax-llm) | Variante cuantizada Int4 para edge |
| lightonai/LightOnOCR-3-4B | 4B | no disponible | Apache 2.0 | GPU genérica (formato original) | Modelo base sin cuantizar; mayor contexto y precisión potencial |
| Otros modelos OCR de 4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa se limita al modelo base y su variante cuantizada; no hay datos de benchmarks ni de otros modelos OCR comparables en la información disponible.

## Limitaciones y advertencias

- Contexto máximo de 2048 tokens: limita el tamaño de página o la longitud de salida; documentos muy densos pueden requerir segmentación previa.
- Modos de prompt restringidos: el modelo solo está entrenado para prompt vacío (`""`, transcripción) y `grounding`; cualquier otra instrucción en texto libre es distribución fuera de dominio (OOD) y no se recomienda.
- Resolución visual fija de 512x512: documentos con texto muy pequeño pueden perder detalle al redimensionarse.
- Cuantización Int4: la precisión puede degradarse respecto al modelo base de 4B sin cuantizar, especialmente en tablas densas, fórmulas o caracteres poco frecuentes.
- Decodificación greedy por defecto: puede producir repeticiones o salidas menos variadas; se aplican penalizaciones de repetición y frecuencia para mitigarlo.
- Riesgo de alucinación: como todo modelo de visión-lenguaje, puede inventar texto o coordenadas en páginas de baja calidad o con ruido.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas sin evaluación previa.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base LightOnOCR-3-4B y del runtime ax-llm.
- Dependencia de hardware propietario: el despliegue está atado a los SoC AX650 y al framework ax-llm; no es portable a GPU estándar sin reconversión.
- El modo interactivo `axllm run` ignora líneas vacías, por lo que el modo transcripción con prompt vacío requiere usar `axllm serve`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/LightOnOCR-3-4B-AX650-GPTQ-Int4-G128-P256-CTX2048
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Framework ax-llm: https://github.com/AXERA-TECH/ax-llm
- Documentación de configuración de ax-llm: https://github.com/AXERA-TECH/ax-llm/blob/axllm/docs/configuration.md
- Script de instalación de ax-llm: https://raw.githubusercontent.com/AXERA-TECH/ax-llm/axllm/install.sh
- Paper asociado (arXiv:2601.14251): no se proporciona URL directa en la información disponible; el identificador aparece en los tags del repositorio.
