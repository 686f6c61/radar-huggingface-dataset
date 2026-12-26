# mradermacher/finerich_27B-GGUF

## Resumen

finerich_27B-GGUF es la versión cuantizada a formato GGUF del modelo inclusionAI/finerich_27B, un modelo multimodal de 27.000 millones de parámetros orientado a comprensión de documentos, OCR, grounding visual y respuesta visual a preguntas (VQA). La cuantización la publica mradermacher, autor habitual de conversiones GGUF para llama.cpp, y permite ejecutar el modelo en hardware de consumo sin necesidad de GPU de centro de datos.

El modelo base está etiquetado con los dominios document-understanding, optical-character-recognition, visual-grounding y visual-question-answering, y fue entrenado con RL (etiqueta grpo). La versión GGUF incluye el proyecto multimodal (mmproj) en f16 y Q8_0, necesario para procesar imágenes junto con el texto. El repo ofrece un abanico de cuantizaciones desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), lo que cubre desde GPUs de 12-16 GB hasta configuraciones con 24 GB o más de VRAM.

Es relevante porque permite ejecutar localmente un modelo de 27B con capacidad multimodal documental, algo inusual en modelos de este tamaño fuera de los grandes proveedores propietarios, y con licencia y disponibilidad de pesos en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen + texto), detalles no disponibles |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj f16 y Q8_0 |
| Idiomas soportados | inglés (en) según la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF (con proyecto multimodal mmproj) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de 26,9 mil millones de parámetros que combina un codificador visual con un modelo de lenguaje, según se desprende del pipeline `visual-question-answering` y del archivo mmproj incluido. No hay detalles publicados en la información disponible sobre el número de capas, dimensiones, el codificador de visión o los datos de entrenamiento (tokens, composición del dataset).

El modelo fue entrenado con GRPO (Group Relative Policy Optimization, una variante de RL para razonamiento, popularizada en DeepSeek-R1), según la etiqueta `grpo` de la model card. El autor de la cuantización es mradermacher; la cuantización es estática (quantize_version 2, output_tensor_quantised 1) y se ha conversado al formato HF para llama.cpp. También está disponible una versión con matriz de importancia (imatrix) en `mradermacher/finerich_27B-i1-GGUF`.

## Capacidades

- Comprensión de documentos: interpretación de textos, tablas y layouts en imágenes.
- OCR: extracción de texto impreso y manuscrito (según la etiqueta optical-character-recognition).
- Grounding visual: localización de objetos o regiones de interés en imágenes.
- Visual question answering: respuesta a preguntas sobre el contenido de imágenes.
- Conversación multimodal (etiqueta conversational).
- Modelo de lenguaje base: generación de texto general en inglés.
- No hay información sobre tool calling, soporte de agentes, capacidades multilingües más allá del inglés, audio o thinking mode en la información proporcionada.

## Casos de uso

- Digitalización de facturas y albaranes: extracción estructurada de campos (importes, fechas, proveedores) a partir de imágenes de documentos, usando las capacidades de OCR y document understanding del modelo.
- Procesamiento de formularios escaneados para plataformas de gestión documental interna: el modelo convierte imágenes en texto/estructura utilizable.
- Moderación y búsqueda sobre archivos de empresa: VQA para responder preguntas sobre capturas de pantalla o PDFs escaneados sin copiar manualmente el contenido.
- Automatización de KYC y verificación documental: lectura de DNI/pasaportes escaneados y respuesta a preguntas de validación, gracias al grounding visual.
- Análisis de imágenes técnicas: obtener descripciones textuales y responder preguntas sobre planos o diagramas escaneados.
- Aplicaciones de accesibilidad: describir imágenes complejas (documentos, pantallas) a usuarios con discapacidad visual mediante Q&A multimodal.
- Evaluación de calidad documental: comprobar si una imagen contiene los elementos esperados (sellos, firmas, campos rellenos) mediante preguntas guiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~11-12 GB con Q2_K, ~15-17 GB con Q4_K_S/Q4_K_M, ~19-20 GB con Q5_K_M, ~22-23 GB con Q6_K y ~29-30 GB con Q8_0. Añadir ~1 GB para el mmproj f16 (o 0,7 GB en Q8_0).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M o Q6_K con coherencia; RTX 3090 (24 GB) para Q4_K_M; A100 40/80 GB o H100 para Q8_0 y alta concurrencia.
- Cabe en GPU de consumo: sí, con Q4_K_M en RTX 4070 Ti 16 GB o superior; Q2_K/Q3_K en GPUs de 12 GB como RTX 3060 12 GB o RTX 4070 12 GB.
- Opciones de despliegue: llama.cpp (nativo del GGUF), Ollama, LM Studio; vLLM o TGI solo con el formato original (transformers/safetensors), no directamente con estos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finerich_27B-GGUF | 26,9B | no disponible | Sí (imagen + texto) | no disponible | HF (GGUF) |
| Qwen2.5-VL-32B (GGUF) | ~32B | ~32k (según versión) | Sí | Qwen (Apache 2.0 en variantes) | HF |
| InternVL 2.5/3 26B/38B | 26-38B | variable | Sí | MIT/Apache según versión | HF |
| Gemma 3 27B multimodal | 27B | 128k | Sí | Gemma Terms | HF |

Comparativa no disponible en detalle en la información proporcionada; los modelos anteriores son alternativas conocidas del mismo segmento pero no se han verificado sus cifras en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado en inglés, puede rendir peor en español u otros idiomas.
- Riesgo de alucinación: inherente a modelos de 27B con entrenamiento RL; no hay datos publicados de tasas.
- Limitaciones de contexto o idioma: contexto y lenguas no disponibles; solo se etiqueta inglés.
- Licencia: no disponible. La ausencia de licencia explícita impide asumir uso comercial y debe consultarse el repositorio del modelo base antes de desplegar en producción.
- Contexto multimodal: el uso de imágenes aumenta el consumo de contexto y VRAM; los detalles de resolución y número de imágenes por prompt no están documentados.
- Las cuantizaciones Q2_K y Q3_K tienen pérdida de calidad apreciable (la propia tabla de mradermacher califica Q3_K_M como "lower quality"); para producción se recomienda Q4_K_M o superior.

## Enlaces

- Hugging Face (repo GGUF): https://huggingface.co/mradermacher/finerich_27B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/finerich_27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/finerich_27B-i1-GGUF
- Página de resumen de descargas: https://hf.tst.eu/model#finerich_27B-GGUF
- Guía de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio de solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
