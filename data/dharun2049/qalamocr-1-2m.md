# dharun2049/QalamOCR-1.2M

## Resumen

QalamOCR-1.2M es un modelo de reconocimiento óptico de caracteres (OCR) especializado en árabe, desarrollado por el usuario dharun2049 y publicado bajo el identificador QalamOCR-1.2M en Hugging Face. Se trata de un modelo extremadamente compacto, con tan solo 1.212.024 parámetros, diseñado para reconocer líneas de texto árabe sin depender de pesos preentrenados externos ni de modelos visión-lenguaje de gran escala. Su propuesta central es demostrar que una arquitectura convolucional especializada y ligera puede competir con modelos de miles de millones de parámetros en tareas acotadas de reconocimiento de texto.

El modelo combina un codificador convolucional con residuos invertidos tipo MobileNet, convoluciones separables en profundidad, convoluciones temporales dilatadas con compuertas, auto-atención multi-cabeza y decodificación CTC no autorregresiva. El entrenamiento se realizó sobre un subconjunto del dataset sintético HAFITH Synthetic 1M y se optimizó mediante aprendizaje por refuerzo a nivel de carácter, usando recompensas basadas en distancia de edición.

La relevancia de QalamOCR-1.2M radica en su eficiencia: según la model card, alcanza un 19,22 % de CER en el subconjunto PATS-OCR de KITAB-Bench con un uso máximo de memoria de aproximadamente 204 MiB en una Tesla T4 y un rendimiento de 240,78 imágenes por segundo. No obstante, el repositorio tiene 0 descargas y 0 likes, el tamaño del repo es de 0,0 GB y no se especifica licencia, lo que limita seriamente su reproducibilidad y uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional con residuos invertidos móviles, convoluciones separables en profundidad, convoluciones temporales dilatadas con compuertas, auto-atención multi-cabeza y CTC |
| Parametros totales | 1.212.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de línea de texto, no generativo) |
| Tipos de cuantizacion | No disponible (la model card menciona almacenamiento FP16 de 2,42 MB) |
| Idiomas soportados | Árabe (ar) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el tamaño del repo es de 0,0 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

QalamOCR-1.2M es un modelo de reconocimiento de texto de línea, no un sistema generativo ni un modelo visión-lenguaje. Su arquitectura integra un codificador convolucional con bloques de residuos invertidos móviles y convoluciones separables en profundidad, seguido de convoluciones temporales dilatadas con compuertas y capas de auto-atención multi-cabeza. La salida se decodifica mediante CTC (Connectionist Temporal Classification) no autorregresivo, con supervisión CTC tanto intermedia como final. Según la model card, el modelo no utiliza pesos preentrenados externos, ni de visión ni de lenguaje.

El entrenamiento se realizó sobre un subconjunto del dataset sintético HAFITH Synthetic 1M (mdnaseif/hafith-synthetic-1m) y se optimizó mediante aprendizaje por refuerzo con recompensas basadas en distancia de edición a nivel de carácter, usando optimización de política relativa a grupos (group-relative policy gradient). La model card menciona también restauración de texto bidireccional Unicode. No se detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset más allá de su origen sintético. La contribución independiente del aprendizaje por refuerzo queda, según el propio autor, pendiente de estudios de ablación controlados.

## Capacidades

- Reconocimiento de texto árabe a nivel de línea de texto, con salida de caracteres mediante decodificación CTC.
- Restauración de texto bidireccional Unicode para manejar la direccionalidad del árabe.
- Inferencia por lotes de alto rendimiento: 240,78 imágenes por segundo y 4,15 ms por imagen en una NVIDIA Tesla T4.
- Funcionamiento en entornos con recursos muy limitados: pico de memoria GPU de aproximadamente 203,56 MiB.
- No depende de pesos preentrenados externos, lo que simplifica el despliegue.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión general, audio ni modo de pensamiento. Es un modelo especializado exclusivamente en OCR de árabe.

## Casos de uso

- Digitalización de líneas de texto árabe en archivos y documentos escaneados: el modelo reconoce líneas individuales con un CER del 19,22 % en el benchmark PATS-OCR, adecuado para pipelines de digitalización masiva donde se prioriza el coste computacional sobre la precisión máxima.
- Procesamiento por lotes en hardware modesto: con un pico de 203,56 MiB de VRAM y 240,78 imágenes por segundo en una Tesla T4, puede ejecutarse en servidores de gama baja o en entornos con GPUs compartidas para procesar grandes volúmenes de imágenes.
- Preprocesamiento OCR en pipelines de documentos árabes: puede actuar como primer paso de reconocimiento de líneas antes de un posprocesamiento lingüístico o de un modelo de lenguaje que corrija y estructure el texto.
- Despliegue en dispositivos de borde o entornos embebidos: su tamaño de 1,21 M de parámetros y 2,42 MB en FP16 lo hacen candidato para aplicaciones con restricciones severas de memoria, siempre que se resuelva la disponibilidad de pesos.
- Investigación en arquitecturas ligeras de OCR: sirve como referencia para estudiar el uso de convoluciones dilatadas con compuertas, auto-atención y CTC en reconocimiento de texto árabe sin modelos preentrenados.
- Experimentación con aprendizaje por refuerzo para OCR: el modelo documenta el uso de recompensas de distancia de edición a nivel de carácter, útil para reproducir o comparar estrategias de optimización en tareas de reconocimiento.
- Filtrado y triaje de imágenes en corpus árabes: dado su bajo coste por imagen, puede usarse para descartar o clasificar rápidamente líneas de texto antes de pasarlas a un OCR más preciso y costoso.

## Benchmarks y rendimiento

Los resultados que se presentan a continuación son los reportados por el autor en la model card sobre el subconjunto PATS-OCR de KITAB-Bench (500 imágenes de líneas de texto árabe, menor CER es mejor). No se han reproducido de forma independiente y los resultados de los competidores provienen de evaluaciones publicadas, no de un pipeline unificado.

| Modelo | Parametros | CER |
|---|---:|---:|
| Gemini 2.0 Flash | No divulgado | 1,00 % |
| Nuqta Arabic OCR 4B | 4,75B | 1,10 % |
| Nuqta Arabic OCR 0.8B | 890M | 1,40 % |
| Arabic PP-OCRv6 Small | No disponible | 10,20 % |
| Arabic PP-OCRv5 Mobile | No disponible | 11,80 % |
| Tesseract | No disponible | 14,00 % |
| QalamOCR V2 (este modelo) | 1,21M | 19,22 % |
| GPT-4o | No divulgado | 23,00 % |
| AIN-7B | 7B | 26,00 % |
| QalamOCR V1 | 1,21M | 28,69 % |
| GPT-4o-mini | No divulgado | 53,00 % |
| Vanilla PaddleOCR | No disponible | 77,00 % |
| Qwen2.5-VL | 7B | 98,00 % |
| Surya | No disponible | 466,00 % |

Métricas de eficiencia reportadas por el autor:

| Metrica | QalamOCR V2 |
|---|---:|
| Parametros entrenables | 1.212.024 |
| Almacenamiento FP16 | 2,42 MB |
| CER | 19,22 % |
| WER | 57,56 % |
| CER bruto | 21,34 % |
| Throughput de inferencia | 240,78 imágenes/s |
| Tiempo amortizado por imagen | 4,15 ms |
| Pico de memoria GPU | 203,56 MiB |
| Pesos preentrenados externos | Ninguno |
| Dataset de entrenamiento | Subconjunto de HAFITH Synthetic 1M |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 203,56 MiB de pico según la model card, en FP16.
- GPU recomendadas: NVIDIA Tesla T4 según la medición reportada; cualquier GPU con al menos 1 GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, por su reducido tamaño (2,42 MB en FP16) y bajo pico de memoria; se espera que funcione en GPUs de consumo con al menos 1 GB de VRAM, aunque no se han publicado pruebas específicas en modelos concretos.
- Opciones de despliegue: no se especifican en la información disponible. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI; dado que es un modelo CTC convolucional y no un transformer generativo, estas herramientas probablemente no sean directamente aplicables.
- Latencia y throughput: 4,15 ms por imagen y 240,78 imágenes por segundo en una Tesla T4 con inferencia por lotes, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en PATS-OCR | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| QalamOCR-1.2M | 1,21M | No aplica | 19,22 % | No disponible | Repositorio con 0 descargas, 0,0 GB |
| Nuqta Arabic OCR 0.8B | 890M | No disponible | 1,40 % | No disponible en la información | Publicado en Hugging Face |
| Nuqta Arabic OCR 4B | 4,75B | No disponible | 1,10 % | No disponible en la información | Publicado en Hugging Face |
| Arabic PP-OCRv6 Small | No disponible | No aplica | 10,20 % | No disponible en la información | Publicado en Hugging Face |
| Tesseract | No disponible | No aplica | 14,00 % | No disponible en la información | Código abierto ampliamente disponible |

La comparativa muestra que QalamOCR-1.2M es entre 700 y 5.700 veces más pequeño que Nuqta 0.8B y AIN-7B, respectivamente, pero su CER es notablemente peor que el de Nuqta (19,22 % frente a 1,40 % y 1,10 %) y también peor que el de Arabic PP-OCRv6 Small (10,20 %) y Tesseract (14,00 %). Su ventaja declarada es la eficiencia computacional y el tamaño, no la precisión absoluta.

## Limitaciones y advertencias

- Es un modelo de reconocimiento de línea de texto, no un sistema completo de comprensión de documentos; no segmenta páginas ni estructura la salida.
- El CER del 19,22 % y el WER del 57,56 % son altos para producción en muchos escenarios; el WER supera el 50 %, lo que implica errores frecuentes a nivel de palabra.
- Los resultados son autodeclarados por el autor y no se han reproducido de forma independiente; la contribución del aprendizaje por refuerzo no se ha validado con ablaciones controladas.
- Las comparaciones con competidores provienen de evaluaciones publicadas con pipelines distintos; diferencias de preprocesamiento, normalización, selección de checkpoint y solapamiento de datos pueden afectar la comparabilidad.
- El repositorio indica 0,0 GB de tamaño, lo que sugiere que los pesos pueden no estar disponibles o no haberse subido; con 0 descargas y 0 likes, la disponibilidad práctica es dudosa.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- Solo soporta árabe; no hay capacidades multilingües.
- No se dispone de información sobre sesgos del dataset sintético de entrenamiento ni sobre su cobertura de estilos tipográficos, caligrafías o calidades de imagen.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de errores de reconocimiento y de restauración incorrecta de la direccionalidad Unicode.
- No se documentan formatos de pesos ni herramientas de despliegue compatibles, lo que dificulta la integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dharun2049/QalamOCR-1.2M
- Dataset de entrenamiento HAFITH Synthetic 1M: https://huggingface.co/datasets/mdnaseif/hafith-synthetic-1m
- KITAB-Bench: https://github.com/mbzuai-oryx/KITAB-Bench
- Dataset PATS-OCR: https://huggingface.co/datasets/ahmedheakl/arocrbench_patsocr
- Arabic PP-OCRv6 Small: https://huggingface.co/medyas/arabic_PP-OCRv6_small_rec
- Nuqta Arabic OCR 0.8B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Nuqta Arabic OCR 4B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
