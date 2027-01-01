# ggufvault/chandra-ocr-2-i1-GGUF

## Resumen

chandra-ocr-2-i1-GGUF es la versión cuantizada en formato GGUF del modelo multimodal chandra-ocr-2, desarrollado originalmente por Datalab y cuantizado por ggufvault mediante la técnica iMatrix de llama.cpp. El modelo resuelve tareas de OCR documental de alta fidelidad: conversión de PDF e imágenes a Markdown estructurado, análisis de layout, tablas, gráficos y texto en documentos escaneados, con especial énfasis en documentos científicos (arXiv) y escaneos de baja calidad.

Se trata de un modelo de 5.300 millones de parámetros (4.962.050.048 según los metadatos del Hub) con arquitectura Qwen3_5ForConditionalGeneration, que combina un backbone de lenguaje con un codificador visual para entrada image-text-to-text. La cuantización IQ4_XS con matriz de importancia (imatrix) y proyector multimodal mmproj reduce el repositorio a 3,5 GB, lo que permite ejecutarlo localmente con llama.cpp, Ollama, LM Studio o Jan.

Su relevancia actual radica en que ofrece un rendimiento de OCR cercano al estado del arte (85,8% en la evaluación global propia de Datalab, frente al 86,7% de la API de Datalab) en un paquete que cabe en GPU de consumo, con licencia openrail y soporte multilingüe medido en 43 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal vision-language, transformer con proyector mmproj) |
| Parametros totales | 5,30B (4.962.050.048 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil kaggle_27b_q8); los K-Quants estáticos Q8_0, Q6_K, Q5_K_M y Q4_K_M están en el repo ggufvault/chandra-ocr-2-GGUF |
| Idiomas soportados | 43 idiomas según el benchmark multilingüe del modelo base (la model card no lista los códigos completos) |
| Licencia | openrail |
| Formato de pesos | GGUF (llama.cpp) con proyector multimodal mmproj separado |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un modelo vision-language de tipo transformer que procesa imágenes mediante un codificador visual y las proyecta al espacio del modelo de lenguaje a través de un adaptador mmproj. La variante cuantizada conserva la plantilla de chat ChatML de Qwen, copiada del modelo base (7.756 caracteres, compatible con `--jinja`), y admite modo conversacional con etiquetas think.

El proceso de cuantización utiliza iMatrix (importancia de pesos ponderada) con el corpus de calibración `vlm_multimodal`, compuesto por sondas de OCR, GUI y gráficos, junto con Bartowski v5 y teknium/OpenHermes-2.5. El perfil de protección de tensores es `kaggle_27b_q8`, orientado a preservar la precisión en prompts de layout OCR, análisis de gráficos, grounding de coordenadas y diálogo multimodal. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si se aplicaron RLHF o DPO en el modelo base.

## Capacidades

- OCR de documentos: conversión de PDF e imágenes a Markdown estructurado con detección de layout.
- Análisis de tablas y gráficos: extracción de contenido tabular y descripción de gráficos.
- Grounding de coordenadas: localización de elementos en la imagen.
- Documentos científicos: procesamiento de artículos arXiv y fórmulas matemáticas en escaneos antiguos.
- Escaneos de baja calidad y texto pequeño en múltiples columnas.
- Procesamiento multilingüe: evaluación en 43 idiomas.
- Conversación multimodal multi-turno mediante plantilla ChatML.
- Modo de razonamiento think (etiquetas think) heredado de Qwen.
- Tool calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos científicos: el modelo convierte artículos de arXiv con fórmulas y tablas a Markdown, un escenario donde obtiene 86,9% en la evaluación propia de Datalab, adecuado para construir corpus de investigación buscables.
- Extracción de tablas financieras: en documentos con tablas complejas alcanza 92,1%, la mejor puntuación de la comparativa, por lo que es apto para pipelines de extracción de datos estructurados.
- Procesamiento de escaneos históricos: con 89,1% en escaneos antiguos con matemáticas y 51,1% en escaneos antiguos generales, sirve para digitalizar fondos documentales degradados.
- Atención al cliente con documentos adjuntos: al soportar diálogo multimodal con plantilla ChatML, puede responder preguntas sobre facturas o contratos enviados como imagen.
- Pipeline de RAG documental: la salida Markdown estructurada se indexa directamente en sistemas de recuperación, y el despliegue GGUF permite ejecutarlo en infraestructura propia sin enviar documentos a APIs externas.
- Procesamiento de documentos multilingües: con evaluación en 43 idiomas (por ejemplo 94,8% en alemán y 85,1% en catalán), es adecuado para organizaciones con documentación en varios idiomas.
- Análisis de gráficos y grounding: el corpus de calibración incluye sondas de gráficos y coordenadas, lo que lo hace útil para extraer datos de figuras o localizar elementos en capturas de interfaz.

## Benchmarks y rendimiento

Resultados copiados del modelo base datalab-to/chandra-ocr-2 (referencia previa a la cuantización):

| Modelo | ArXiv | Old Scans Math | Tables | Old Scans | Headers/Footers | Multi column | Long tiny text | Base | Overall |
|---|---|---|---|---|---|---|---|---|---|
| Datalab API | 90,4 | 90,2 | 90,7 | 54,6 | 91,6 | 83,7 | 92,3 | 99,9 | 86,7 ± 0,8 |
| Chandra 2 | 86,9 | 89,1 | 92,1 | 51,1 | 91,4 | 82,1 | 93,7 | 99,9 | 85,8 ± 0,8 |
| dots.ocr 1.5 | 85,9 | 85,5 | 90,7 | 48,2 | 94,0 | 85,3 | 81,6 | 99,7 | 83,9 |
| Chandra 1 | 82,2 | 80,3 | 88,0 | 50,4 | 90,8 | 81,2 | 92,3 | 99,9 | 83,1 ± 0,9 |
| olmOCR 2 | 83,0 | 82,3 | 84,9 | 47,7 | 96,1 | 83,7 | 81,9 | 99,6 | 82,4 |
| dots.ocr | 82,1 | 64,2 | 88,3 | 40,9 | 94,1 | 82,4 | 81,2 | 99,5 | 79,1 ± 1,0 |
| olmOCR v0.3.0 | 78,6 | 79,9 | 72,9 | 43,9 | 95,1 | 77,3 | 81,2 | 98,9 | 78,5 ± 1,1 |
| Datalab Marker v1.10.0 | 83,8 | 69,7 | 74,8 | 32,3 | 86,6 | 79,4 | 85,7 | 99,6 | 76,5 ± 1,0 |
| Deepseek OCR | 75,2 | 72,3 | 79,7 | 33,3 | 96,1 | 66,7 | 80,1 | 99,7 | 75,4 ± 1,0 |
| Mistral OCR API | 77,2 | 67,5 | 60,6 | 29,3 | 93,6 | 71,3 | 77,1 | 99,4 | 72,0 ± 1,1 |
| GPT-4o (Anchored) | 53,5 | 74,5 | 70,0 | 40,7 | 93,8 | 69,3 | 60,6 | 96,8 | 69,9 ± 1,1 |
| Qwen 3 VL 8B | 70,2 | 75,1 | 45,6 | 37,5 | 89,1 | 62,1 | 43,0 | 94,3 | 64,6 ± 1,1 |
| Gemini Flash 2 (Anchored) | 54,5 | 56,1 | 72,1 | 34,2 | 64,7 | 61,5 | 71,5 | 95,6 | 63,8 ± 1,2 |

Evaluación multilingüe (extracto de la tabla de 43 idiomas):

| Idioma | Datalab API | Chandra 2 | Chandra 1 | Gemini 2.5 Flash | GPT-5 Mini |
|---|---|---|---|---|---|
| ar | 67,6% | 68,4% | 34,0% | 84,4% | 55,6% |
| bn | 85,1% | 72,8% | 45,6% | 55,3% | 23,3% |
| ca | 88,7% | 85,1% | 84,2% | 88,0% | 78,5% |
| cs | 88,2% | 85,3% | 84,7% | 79,1% | 78,8% |
| da | 90,1% | 91,1% | 88,4% | 86,0% | 87,7% |
| de | 93,8% | 94,8% | 83,0% | no disponible | no disponible |

No se han publicado resultados de benchmarks propios para la versión cuantizada IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 3,5 GB en disco; la cuantización IQ4_XS de un modelo de 5,3B requiere aproximadamente entre 3,5 y 4,5 GB de VRAM para pesos, más el presupuesto de caché KV y activaciones visuales.
- GPU recomendadas: tarjetas con 8 GB o más de VRAM (RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6-8 GB de VRAM; también puede ejecutarse en CPU con llama.cpp aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI según la model card; requiere cargar el proyector mmproj para la modalidad de visión.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Overall (bench propio) | Licencia | Formato GGUF |
|---|---|---|---|---|
| Chandra 2 (este modelo, base) | 5,3B | 85,8 ± 0,8 | openrail | sí (este repo) |
| dots.ocr 1.5 | no disponible | 83,9 | no disponible | no disponible |
| olmOCR 2 | no disponible | 82,4 | no disponible | no disponible |
| Datalab Marker v1.10.0 | no disponible | 76,5 ± 1,0 | no disponible | no disponible |
| GPT-4o (Anchored) | no disponible | 69,9 ± 1,1 | propietaria | no |

Chandra 2 supera a dots.ocr 1.5, olmOCR 2 y Datalab Marker en la evaluación global, y queda solo 0,9 puntos por debajo de la API de Datalab. La ventaja clave frente a los modelos propietarios (GPT-4o, Mistral OCR API, Gemini Flash 2) es la disponibilidad en GGUF para ejecución local y la licencia openrail.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo de OCR, es esperable el sesgo propio de los corpus documentales de entrenamiento.
- Riesgo de alucinación: presente en tareas generativas (descripción de gráficos, diálogo multimodal); el benchmark mide fidelidad OCR, no resistencia a alucinaciones.
- Rendimiento en escaneos antiguos generales: 51,1%, notablemente inferior al resto de categorías, por lo que documentos muy degradados requieren validación manual.
- Cobertura de idiomas: aunque se evalúa en 43 idiomas, la información disponible solo muestra extractos; el rendimiento en bengalí (72,8%) o árabe (68,4%) es sensiblemente inferior al de idiomas europeos.
- Licencia openrail: impone obligaciones específicas de uso adicionales a la licencia de código abierto convencional; conviene revisar sus condiciones antes de uso comercial.
- Cuantización cuantizada: los resultados de benchmark son del modelo base en precisión completa; la versión IQ4_XS puede degradar ligeramente la precisión en tareas sensibles.
- Restricciones de contexto: la longitud de contexto no está documentada para este modelo, lo que impide planificar el procesamiento de documentos muy extensos.
- Dependencia del runtime: para visión es obligatorio cargar el mmproj junto con el GGUF; prescindir de él desactiva la entrada de imágenes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/chandra-ocr-2-i1-GGUF
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Repositorio con K-Quants estáticos: https://huggingface.co/ggufvault/chandra-ocr-2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Gráfico de benchmarks (modelo base): https://huggingface.co/datalab-to/chandra-ocr-2/resolve/main/bench.png
- Gráfico multilingüe (modelo base): https://huggingface.co/datalab-to/chandra-ocr-2/resolve/main/multilingual.png
- llama.cpp: https://github.com/ggml-org/llama.cpp
