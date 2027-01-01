# ggufvault/OCRia-1-i1-GGUF

## Resumen

OCRia-1 es un modelo multimodal de tipo imagen-texto a texto especializado en parsing de documentos, desarrollado por LlamaIndex. Está construido sobre la arquitectura Qwen3.5 y su linaje ascendente es Qwen/Qwen3.5-4B, con aproximadamente 5,17 mil millones de parámetros en el modelo condicional completo. Su objetivo es convertir imágenes de documentos (PDF, tablas, gráficos) en Markdown estructurado con alta fidelidad.

La versión analizada aquí, ggufvault/OCRia-1-i1-GGUF, es una cuantización GGUF en perfil IQ4_XS generada con llama.cpp e iMatrix, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Incluye el proyector multimodal (mmproj) y una plantilla de chat ChatML compatible con modo de razonamiento y tool calling.

Su relevancia actual radica en que, según los datos del autor, OCRia-1 ocupa el primer puesto entre modelos de pesos abiertos en ParseBench 1 y ParseBench 2, superando en olmOCR-bench a modelos significativamente más grandes como Infinity-Parser2-Pro (35B) o LightOnOCR-3-4B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal imagen-texto a texto) |
| Parámetros totales | 5,17 mil millones (4.841.450.496 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (iMatrix); la variante estándar Q8_0, Q6_K, Q5_K_M y Q4_K_M está en ggufvault/OCRia-1-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | other |
| Formato de pesos | GGUF (con mmproj para la torre de visión) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con torre de visión acoplada mediante proyector (mmproj), que procesa imágenes y texto de forma conjunta. El modelo base es llamaindex/OCRia-1, derivado a su vez de Qwen/Qwen3.5-4B. La plantilla de chat es ChatML (compatible con etiquetas think y `--jinja`), con tokens de parada `<|im_end|>` e `<|im_start|>`.

La cuantización i1-GGUF emplea ponderación iMatrix con protección de tensores (perfil `kaggle_27b_q8`) y un corpus de calibración denominado `vlm_multimodal`, compuesto por sondas de OCR/GUI/gráficos, Bartowski v5 y teknium/OpenHermes-2.5. El propósito declarado es preservar el rendimiento en prompts de layout OCR, análisis de gráficos, grounding de coordenadas y diálogo multimodal. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Extracción de texto OCR y conversión de documentos a Markdown estructurado.
- Parsing de tablas y gráficos, incluido análisis de charts y grounding de coordenadas.
- Procesamiento de PDF e imágenes de páginas como entrada multimodal.
- Generación de texto y diálogo conversacional multi-turno.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` en la plantilla ChatML.
- Compatibilidad con modo de razonamiento (etiquetas think) en la plantilla de chat.
- Capacidad de agente y razonamiento multi-paso (según la plantilla y el formato de herramientas).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Digitalización de archivos PDF: convertir páginas escaneadas en Markdown con tablas y encabezados preservados, usando el modelo en local con llama.cpp u Ollama.
- Extracción estructurada de tablas financieras: el modelo está calibrado específicamente en tablas y gráficos, lo que permite obtener datos tabulares en formato Markdown para su posterior carga en pipelines ETL.
- Análisis de gráficos e informes: interpretación de charts con grounding de coordenadas para generar descripciones o extraer series de datos de informes técnicos.
- Procesamiento de documentos en entorno privado: al ejecutarse con GGUF en local (LM Studio, Jan, Open WebUI), permite tratar documentos sensibles sin enviar imágenes a la nube.
- Automatización de ingesta documental en RAG: integración en pipelines de LlamaIndex para convertir documentos a Markdown antes de la indexación, aprovechando su rendimiento en ParseBench.
- Asistente documental con herramientas: uso de tool calling para encadenar la extracción OCR con llamadas a funciones externas (búsqueda, bases de datos) en flujos de agente.
- Evaluación comparativa de parsers: servir como referencia open-weight en pruebas internas de parsing de documentos frente a APIs comerciales.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras previas a la cuantización):

| Benchmark | Dimensiones | Páginas | OCRia-1 | Rank | Rank open-weight |
|---|---:|---:|---:|---:|---:|
| ParseBench 2 | 6 | 4.317 | 85,24 | 7 de 61 | 1 de 23 |
| ParseBench 1 | 5 | 2.078 | 84,65 | 2 de 158 | 1 de 53 |

| Modelo | olmOCR-bench | PulseBench-Tab | fr-bench-pdf2md |
|---|---:|---:|---:|
| Infinity-Parser2-Pro (35B) | 90,2 | 82 | 54,9 |
| LightOnOCR-3-4B | 90,1 | 82 | 71,4 |
| olmOCR-2 (7B) | 83,1 | 80 | 56,9 |
| Chandra-OCR-2 (4B) | 89,4 | 80 | 65,5 |
| dots.mocr (3B) | 87,4 | 82 | 56,8 |
| Surya OCR 2 (0,7B) | 85,4 | 71 | 50,9 |
| LightOnOCR-2-1B | 88,1 | 81 | 53,5 |
| Mistral OCR 4.1 | 80,3 | 75 | 54,1 |
| OCRia-1 (4B) | 90,5 | 84 | 72,1 |

No se han publicado resultados de benchmarks específicos para la versión cuantizada IQ4_XS en la información disponible.

## Requisitos de hardware

- El repositorio GGUF ocupa 3,4 GB, por lo que la inferencia IQ4_XS requiere aproximadamente 4-5 GB de VRAM o memoria unificada, incluyendo el proyector multimodal.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, así como en Apple Silicon con memoria unificada de 8 GB o superior.
- Para GPU de servidor (A100, H100) es innecesaria una GPU de esa categoría; el modelo está pensado para despliegue local.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; también es compatible con endpoints según los tags del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | olmOCR-bench | PulseBench-Tab | fr-bench-pdf2md | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| OCRia-1 (base) | 4B (5,17B completo) | 90,5 | 84 | 72,1 | other | Hugging Face |
| LightOnOCR-3-4B | 4B | 90,1 | 82 | 71,4 | no disponible | no disponible |
| Chandra-OCR-2 | 4B | 89,4 | 80 | 65,5 | no disponible | no disponible |
| dots.mocr | 3B | 87,4 | 82 | 56,8 | no disponible | no disponible |
| Infinity-Parser2-Pro | 35B | 90,2 | 82 | 54,9 | no disponible | no disponible |

OCRia-1 destaca en PulseBench-Tab y fr-bench-pdf2md dentro de su rango de tamaño, con una ventaja clara sobre modelos de 3-4B en la conversión PDF a Markdown en francés.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés; el rendimiento en castellano no está garantizado.
- Licencia "other": las condiciones exactas de uso comercial no están detalladas en la información disponible; es necesario revisar la licencia del modelo base llamaindex/OCRia-1 antes de producción.
- La cuantización IQ4_XS introduce pérdida de precisión respecto al modelo original; el autor no publica métricas de degradación específicas para esta cuantización.
- Riesgo de alucinación inherente a modelos generativos aplicados a OCR, especialmente en documentos de baja calidad o layouts inusuales.
- Longitud de contexto no disponible: no se puede garantizar el procesamiento de documentos muy largos en una sola pasada.
- La plantilla de chat requiere usar `--jinja` en llama.cpp para el formato correcto; un prompt mal formateado degrada la salida.
- El modelo base es Qwen3.5-4B y hereda los sesgos de su corpus de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OCRia-1-i1-GGUF
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Linaje ascendente: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante de cuantizaciones estáticas K-Quants: https://huggingface.co/ggufvault/OCRia-1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Dataset ParseBench 2: https://huggingface.co/datasets/llamaindex/ParseBench-2
- Dataset ParseBench 1: https://huggingface.co/datasets/llamaindex/ParseBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
