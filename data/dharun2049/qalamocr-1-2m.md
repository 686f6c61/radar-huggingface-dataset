# dharun2049/QalamOCR-1.2M

## Resumen

QalamOCR V2 es un modelo de reconocimiento óptico de caracteres (OCR) para árabe desarrollado por el usuario dharun2049, con solo 1.212.024 parámetros entrenables y sin pesos preentrenados externos. Está diseñado para reconocer líneas de texto en árabe mediante una arquitectura compacta que combina redes convolucionales móviles, convoluciones temporales dilatadas con compuertas, auto-atención y decodificación CTC no autorregresiva.

El modelo se presenta como una alternativa ultraligera a los sistemas OCR basados en modelos de lenguaje y visión de miles de millones de parámetros. Según la model card, alcanza un 19,22 % de Character Error Rate (CER) en el subconjunto PATS-OCR de KITAB-Bench, con un rendimiento declarado de 240,78 imágenes por segundo en una NVIDIA Tesla T4 y un pico de memoria GPU de aproximadamente 204 MiB.

Su relevancia radica en la eficiencia: con 1,21 millones de parámetros (2,42 MB en FP16), el modelo ocupa una fracción mínima de los recursos de alternativas como AIN-7B o Nuqta 0.8B, lo que lo hace apto para entornos con recursos limitados. No obstante, los resultados son autoinformados y el modelo no dispone de licencia declarada ni de descargas o valoraciones en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN móvil con residuales invertidos, convoluciones separables en profundidad, convoluciones temporales dilatadas con compuertas, auto-atención multi-cabeza y CTC |
| Parametros totales | 1.212.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de líneas de texto, no de contexto textual) |
| Tipos de cuantizacion | No disponible (almacenamiento en FP16 de 2,42 MB) |
| Idiomas soportados | Árabe (ar) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio figura con 0,0 GB y requiere código personalizado) |

## Arquitectura y entrenamiento

QalamOCR V2 integra un codificador convolucional con bloques residuales invertidos móviles y convoluciones separables en profundidad, seguido de redes convolucionales temporales dilatadas con compuertas y capas de auto-atención multi-cabeza. La salida se obtiene mediante reconocimiento CTC no autorregresivo, con supervisión CTC intermedia y final. Incluye restauración bidireccional de texto Unicode.

El entrenamiento se realizó sin pesos preentrenados externos, sobre un subconjunto del dataset sintético HAFITH Synthetic 1M (mdnaseif/hafith-synthetic-1m). Según la model card, se aplicó aprendizaje por refuerzo a nivel de carácter con recompensas basadas en distancia de edición, optimizado mediante policy gradient relativo a grupo (group-relative policy gradient). No se especifican el número de tokens, la composición detallada del dataset ni si hubo fases adicionales de ajuste.

## Capacidades

- Reconocimiento de texto árabe a nivel de línea mediante decodificación CTC no autorregresiva.
- Procesamiento por lotes con alto rendimiento declarado (240,78 imágenes/s en Tesla T4).
- Restauración de texto Unicode bidireccional.
- Supervisión CTC intermedia y final durante la inferencia.
- Diseño ultraligero (1,21M de parámetros) para entornos con recursos restringidos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Digitalización de documentos árabes en dispositivos con recursos limitados: el modelo puede ejecutarse en GPU de gama baja o incluso en entornos embebidos gracias a sus 2,42 MB en FP16 y su pico de memoria de ~204 MiB, procesando líneas de texto de forma paralela.
- Procesamiento por lotes de archivos históricos o administrativos: con 240,78 imágenes/s en una T4, es adecuado para pipelines de digitalización masiva donde el coste computacional por página es crítico.
- Integración en aplicaciones móviles o de borde: la arquitectura convolucional móvil y la ausencia de dependencias de modelos preentrenados externos facilitan el despliegue en dispositivos con poca memoria.
- Extracción de líneas de texto en pipelines de OCR previos a etapas de comprensión documental: el modelo actúa como reconocedor de líneas que alimenta un sistema posterior de extracción de entidades o indexación.
- Sistemas de lectura de matrículas, formularios o etiquetas en árabe: el bajo coste de inferencia (4,15 ms/imagen amortizado) permite procesamiento en tiempo real en flujos de vídeo o captura continua.
- Investigación en OCR ligero y aprendizaje por refuerzo: el modelo sirve como referencia reproducible para estudiar recompensas basadas en distancia de edición a nivel de carácter y arquitecturas compactas sin preentrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el subconjunto PATS-OCR de KITAB-Bench (500 imágenes de líneas de texto árabe; CER más bajo es mejor):

| Modelo | Parámetros | CER ↓ |
|---|---:|---:|
| Gemini 2.0 Flash | No disponible | 1,00 % |
| Nuqta Arabic OCR 4B | 4,75B | 1,10 % |
| Nuqta Arabic OCR 0.8B | 890M | 1,40 % |
| Arabic PP-OCRv6 Small | No disponible | 10,20 % |
| Arabic PP-OCRv5 Mobile | No disponible | 11,80 % |
| Tesseract | No disponible | 14,00 % |
| QalamOCR V2 | 1,21M | 19,22 % |
| GPT-4o | No disponible | 23,00 % |
| AIN-7B | 7B | 26,00 % |
| QalamOCR V1 | 1,21M | 28,69 % |
| GPT-4o-mini | No disponible | 53,00 % |
| Vanilla PaddleOCR | No disponible | 77,00 % |
| Qwen2.5-VL | 7B | 98,00 % |
| Surya | No disponible | 466,00 % |

Métricas de eficiencia declaradas:

| Métrica | QalamOCR V2 |
|---|---:|
| Parámetros entrenables | 1.212.024 |
| Almacenamiento FP16 | 2,42 MB |
| Character Error Rate | 19,22 % |
| Word Error Rate | 57,56 % |
| Raw Character Error Rate | 21,34 % |
| Throughput de inferencia | 240,78 imágenes/s |
| Tiempo amortizado por imagen | 4,15 ms |
| Pico de memoria GPU | 203,56 MiB |
| Pesos preentrenados externos | Ninguno |
| Dataset de entrenamiento | Subconjunto de HAFITH Synthetic 1M |

Advertencia: los resultados son autoinformados y las cifras de los competidores proceden de evaluaciones publicadas, no reproducidas bajo un pipeline unificado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 204 MiB de pico en GPU según la model card.
- GPU recomendadas: NVIDIA Tesla T4 para el rendimiento declarado (240,78 imágenes/s); por su tamaño, cabe en cualquier GPU consumer moderna.
- GPU consumer: cabe en cualquier GPU con más de 1 GB de VRAM, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; el repositorio requiere código personalizado (`custom_code`).
- Latencia y throughput: 4,15 ms/imagen amortizado y 240,78 imágenes/s en Tesla T4 con procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | CER en PATS-OCR | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| QalamOCR V2 | 1,21M | 19,22 % | No disponible | Hugging Face (dharun2049/QalamOCR-1.2M) |
| Nuqta Arabic OCR 0.8B | 890M | 1,40 % | No disponible | Hugging Face (SalahALHaismawi/Nuqta-Arabic-OCR-0.8B) |
| Nuqta Arabic OCR 4B | 4,75B | 1,10 % | No disponible | Hugging Face (SalahALHaismawi/Nuqta-Arabic-OCR-4B) |
| Arabic PP-OCRv6 Small | No disponible | 10,20 % | No disponible | Hugging Face (medyas/arabic_PP-OCRv6_small_rec) |
| AIN-7B | 7B | 26,00 % | No disponible | No disponible en la información proporcionada |

QalamOCR V2 es entre 734 y 5.775 veces más pequeño que Nuqta 0.8B y AIN-7B respectivamente, con un CER inferior al de AIN-7B según las cifras declaradas, pero superior al de Nuqta y Arabic PP-OCRv6 Small.

## Limitaciones y advertencias

- Es un modelo de reconocimiento de líneas de texto, no un sistema completo de comprensión documental.
- Los resultados de benchmarks son autoinformados; las cifras de los competidores provienen de evaluaciones publicadas con posibles diferencias de preprocesamiento, normalización, selección de checkpoint y solapamiento de datos de entrenamiento.
- La contribución independiente del aprendizaje por refuerzo no ha sido validada mediante estudios de ablación controlados según la propia model card.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Solo soporta árabe; no hay capacidades multilingües documentadas.
- El repositorio figura con 0,0 GB y 0 descargas, lo que sugiere que los pesos pueden no estar publicados o accesibles en el momento de la consulta.
- Requiere código personalizado (`custom_code`), lo que añade fricción al despliegue estándar.
- No se documentan sesgos conocidos ni tasas de alucinación específicas, aunque el WER del 57,56 % indica una tasa considerable de errores a nivel de palabra.

## Enlaces

- Hugging Face: https://huggingface.co/dharun2049/QalamOCR-1.2M
- KITAB-Bench: https://github.com/mbzuai-oryx/KITAB-Bench
- PATS-OCR Dataset: https://huggingface.co/datasets/ahmedheakl/arocrbench_patsocr
- Arabic PP-OCRv6: https://huggingface.co/medyas/arabic_PP-OCRv6_small_rec
- Nuqta Arabic OCR 0.8B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-0.8B
- Nuqta Arabic OCR 4B: https://huggingface.co/SalahALHaismawi/Nuqta-Arabic-OCR-4B
- HAFITH Training Dataset: https://huggingface.co/datasets/mdnaseif/hafith-synthetic-1m
