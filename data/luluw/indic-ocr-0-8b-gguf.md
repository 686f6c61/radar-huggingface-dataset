# luluw/indic-ocr-0.8b-GGUF

## Resumen

IndicOCR 0.8B (IndicBlockOCR) es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de bloque, desarrollado por Bodhan AI / AI4Bharat, especializado en documentos en inglés y 22 idiomas de la India. Esta ficha cubre concretamente la conversión a GGUF y las cuantizaciones publicadas por el usuario luluw, pensadas para ejecutarse con llama.cpp. El modelo resuelve la transcripción de un recorte de imagen (texto, ecuación o tabla) a texto plano, LaTeX o HTML, manteniendo intacta la estructura de tablas mediante atributos `colspan`, `rowspan` y saltos de línea.

La arquitectura subyacente es Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con 24 capas en el modelo de lenguaje (tres capas de atención lineal por cada capa de atención completa), tamaño oculto de 1024 y embeddings atados, junto a un codificador visual de 12 capas con tamaño oculto 768 y parche de 16 píxeles. El vocabulario es de 262.157 tokens (tokenizador de Sarvam-30B, diseñado para escrituras indias). Los pesos completos suman 766.562.112 parámetros.

Su relevancia ahora radica en que permite desplegar OCR multilingüe de documentos indios en hardware modesto (la cuantización Q4_K_M ocupa 525 MB) mediante llama.cpp, con soporte de hasta 12.288 tokens de contexto para recortes grandes. Es importante tener en cuenta que estos archivos contienen solo la segunda etapa del pipeline original (el reconocedor de bloques); la detección de layout y el orden de lectura corresponden a IndicDocLayout (RT-DETR de 33 millones de parámetros), que es un modelo PyTorch separado no incluido en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), híbrida con capas de atención lineal y atención completa; codificador visual de 12 capas |
| Parametros totales | 766.562.112 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 12.288 tokens recomendados en llama.cpp (`-c 12288`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M (recomendada), Q4_K_S, IQ4_XS; proyector de visión Q8_0 y BF16 |
| Idiomas soportados | Inglés y 22 idiomas de la India (ne, hi, bn, mr, ta, te, gu, kn, ml, or, pa, as, ur, entre otros); impreso en todos, manuscrito solo en inglés y 12 idiomas |
| Licencia | Indic Open Model License v1.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo de lenguaje emplea arquitectura Qwen3.5 con 24 capas, en proporción de tres capas de atención lineal por cada capa de atención completa, tamaño oculto de 1024 y embeddings atados. El codificador visual tiene 12 capas, tamaño oculto 768, parche de 16 píxeles y una fusión espacial 2×2. El vocabulario de 262.157 tokens proviene del tokenizador Sarvam-30B, optimizado para escrituras indicas. La precisión de origen de los pesos es bfloat16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El modelo fue entrenado con un prompt distinto para cada tipo de bloque (texto, ecuación y tabla en HTML), por lo que conviene usar exactamente las plantillas documentadas en la model card. Las cuantizaciones K-quant se generaron con una matriz de importancia (imatrix) sobre pesos BF16 nativos, y el repositorio incluye dicha matriz y el script de calibración (parte en nepalí).

## Capacidades

- Transcripción de texto impreso a nivel de bloque (recortes de imagen) en inglés y 22 idiomas de la India.
- Reconocimiento de escritura manuscrita en inglés y 12 idiomas indios (el nepalí manuscrito no está soportado).
- Conversión de ecuaciones a LaTeX, con soporte de matemáticas en línea (`$...$`) y en bloque (`$$...$$`).
- Conversión de tablas a HTML preservando estructura, con `colspan`, `rowspan` y `<br/>`.
- Salida controlada por prompt específico según tipo de bloque (texto, ecuación, tabla).
- Modo de razonamiento opcional en la plantilla de chat, desactivable mediante `enable_thinking: false` (etiquetas think internas); sin desactivarlo, la transcripción se devuelve en `reasoning_content` y `content` queda vacío.
- Compatible con llama.cpp y con el formato de chat OpenAI `/v1/chat/completions` (requiere `--jinja`).
- Capacidad conversacional declarada en el pipeline (`conversational`), si bien el uso esperado es la transcripción.

## Casos de uso

- Digitalización de documentos administrativos indios: se recorta cada bloque de un formulario o certificado y se envía al modelo para obtener texto editable en hindi, tamil o bengalí, aprovechando el vocabulario de 262.157 tokens diseñado para escrituras indicas.
- Extracción de tablas financieras: con el prompt de tabla HTML el modelo reconstruye celdas combinadas (`colspan`, `rowspan`), lo que facilita la ingestión posterior en bases de datos o pipelines de analítica.
- Conversión de artículos científicos con fórmulas: el prompt de ecuación devuelve únicamente LaTeX, útil para migrar PDFs escaneados a entornos tipo LaTeX o Markdown científico.
- Procesamiento de páginas completas en pipeline de dos etapas: se ejecuta IndicDocLayout (RT-DETR de 33M) desde el repositorio original para detectar bloques y orden de lectura, se recortan y se pasan a llama-server con `-c 12288` (un recorte 1536×1536 consume unos 2.300 tokens de imagen).
- Despliegue en servidor modesto o embebido: la versión Q4_K_M (525 MB) más el proyector Q8_0 (111 MB) cabe en GPU de consumo o incluso en CPU con llama.cpp, permitiendo OCR multilingüe sin infraestructura de datacenter.
- Extracción de texto de manuscritos en inglés y 12 idiomas indios: útil para digitalización de archivos y cuadernos, con la advertencia de que el nepalí manuscrito no está soportado.
- Integración en APIs compatibles con OpenAI: el servidor llama.cpp expone `/v1/chat/completions`, lo que permite enchufar el reconocedor a aplicaciones existentes que ya hablan ese protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia (según cuantización): BF16 ~1,5 GB de pesos; Q8_0 ~0,8 GB; Q6_K ~0,6 GB; Q5_K_M ~0,57 GB; Q4_K_M ~0,53 GB; IQ4_XS ~0,5 GB. Añadir ~0,11 GB del proyector Q8_0 y el espacio del contexto (12.288 tokens, incluidos hasta ~2.300 tokens de imagen en recortes de 1536×1536).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre para Q4_K_M/Q8_0 con contexto amplio; funciona también en CPU.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) y en equipos sin GPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj` y `--jinja`); no se documentan soportes específicos para vLLM, Ollama o TGI en esta conversión.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables con datos de rendimiento o disponibilidad para contrastar.

## Limitaciones y advertencias

- El repositorio contiene solo la etapa 2 del pipeline (reconocedor de bloque). Para páginas completas hace falta ejecutar IndicDocLayout (RT-DETR, 33M) desde el repositorio original, que no corre en llama.cpp.
- Es necesario un build de llama.cpp que incluya la ruta de visión de Qwen3.5.
- La plantilla de chat activa un modo de razonamiento por defecto; si no se envía `enable_thinking: false`, la transcripción aparece en `reasoning_content` y `content` queda vacío.
- Se deben usar exactamente los prompts documentados para cada tipo de bloque; otros prompts pueden degradar la salida.
- Limitación de idioma y modo: el nepalí manuscrito no está soportado (solo impreso); el manuscrito cubre inglés y 12 idiomas.
- Licencia: Indic Open Model License v1.0 exige mantener el aviso de atribución; el alojamiento de terceros del modelo o de derivados requiere aprobación previa por escrito de Bodhan AI.
- Riesgo de alucinación en OCR con recortes pobres o manuscritos: no se proporcionan métricas de precisión en esta información (CER/WER no disponibles).
- Al ser una cuantización comunitaria (0 descargas y 0 likes registrados en el Hub), conviene validar la calidad frente a los pesos originales BF16 antes de usarla en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/luluw/indic-ocr-0.8b-GGUF
- Modelo base: https://huggingface.co/bodhan-ai/indic-ocr
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia (referenciada en el repo): LICENSE
