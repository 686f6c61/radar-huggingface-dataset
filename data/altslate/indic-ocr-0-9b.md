# altslate/indic-ocr-0.9b

## Resumen

indic-ocr-0.9b es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto impreso en lenguas de la India, desarrollado por el usuario altslate. Se trata de un ajuste fino del modelo PaddleOCR-VL-1.6 de PaddlePaddle, con 958.588.736 parámetros (aproximadamente 0,9B) y una arquitectura de tipo vision-language transformer orientada a la conversión de imagen a texto. Su propósito es transcribir bloques de texto —párrafos, líneas sueltas o encabezados— a partir de una imagen recortada, cubriendo 23 idiomas: 22 lenguas indias más el inglés.

El modelo resulta relevante porque ofrece un rendimiento competitivo con un tamaño reducido y una licencia Apache-2.0 sin restricciones de uso ni de ingresos, algo poco habitual en el ecosistema OCR de lenguas indias. Según la model card, supera a Patram 1.5 (7B) en precisión de palabra tanto en el split representativo (62,3 frente a 46,0) como en el conjunto completo de 6.908 bloques (63,8 frente a 47,0), y queda ligeramente por detrás de Surya OCR 2.5 (689M) en el cómputo global (63,8 frente a 67,1), aunque lo supera en 9 de los 23 idiomas.

Una limitación estructural importante es que el modelo procesa un bloque cada vez y no realiza análisis de maquetación: es necesario recortar previamente la página en bloques con otro modelo de layout o con un segmentador simple de líneas o párrafos. El prompt de inferencia es siempre `OCR:`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (image-text-to-text), fine-tune de PaddleOCR-VL-1.6 |
| Parametros totales | 958.588.736 (aproximadamente 0,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (configurado con `--max-model-len 8192` en el ejemplo de vLLM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | as, bn, brx, doi, en, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur (22 lenguas indias más inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers (probado con transformers 5.23.0 y torch 2.14) |
| Tamano del repositorio | 3,8 GB |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.6 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de PaddleOCR-VL-1.6, un modelo vision-language de PaddlePaddle diseñado para tareas de OCR y comprensión de documentos. La arquitectura subyacente combina un codificador visual con un decodificador de lenguaje, y el ajuste se ha orientado exclusivamente a la tarea de transcripción de bloques de texto impreso mediante el prompt `OCR:`. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La model card indica que el modelo se entrenó únicamente para la tarea de OCR con ese prompt concreto; las otras capacidades del modelo base (tablas, fórmulas, gráficos) no se reentrenaron y pueden haberse degradado. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de texto impreso en imágenes de bloques de texto (párrafos, líneas, encabezados) en 22 lenguas indias más inglés.
- Soporte específico de escrituras poco frecuentes: manipuri en Meetei Mayek (56,0 de precisión de palabra en el test completo) y santali en Ol Chiki (36,4), donde Patram 1.5 y Surya OCR 2.5 obtienen entre 0 y 14.
- Procesamiento de un bloque de imagen por petición, con prompt fijo `OCR:`.
- Integración con vLLM mediante API compatible con OpenAI (`/v1/chat/completions`) y con transformers (`AutoModelForImageTextToText`).
- No realiza análisis de maquetación ni segmentación de página.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingües limitadas a los 23 idiomas listados; no se documenta soporte de otras lenguas.

## Casos de uso

- Digitalización de documentos administrativos en hindi, bengalí o tamil: se recorta cada bloque de texto de un formulario escaneado y se envía al modelo con el prompt `OCR:`, obteniendo la transcripción para su indexación o almacenamiento estructurado.
- Procesamiento de prensa regional en lenguas indias: digitalización de columnas de periódicos y revistas en malabar, canarés o telugu, con un paso previo de segmentación por líneas o párrafos.
- Preservación de lenguas minoritarias: transcripción de materiales en manipuri (Meetei Mayek) o santali (Ol Chiki), escrituras en las que el modelo supera ampliamente a alternativas mayores como Patram 1.5.
- Extracción de texto para pipelines RAG sobre corpus documentales indios: el modelo alimenta un sistema de recuperación aumentada con texto limpio de documentos escaneados, aprovechando su licencia Apache-2.0 para uso comercial sin restricciones.
- Automatización de archivos y bibliotecas: conversión masiva de fondos escaneados en sánscrito, nepalí o asamés a texto plano, con un throughput de aproximadamente 10,3 bloques por segundo en una NVIDIA GB10 con 32 peticiones concurrentes.
- Digitalización de documentación legal o académica multilingüe: procesamiento de expedientes y publicaciones que mezclan inglés con lenguas indias, con un rendimiento de 63,8 de precisión de palabra en el conjunto de test completo.
- Despliegue en infraestructura modesta: al tener menos de 1B de parámetros, puede servirse con vLLM en una única GPU, lo que facilita su integración en entornos con recursos limitados frente a alternativas de 7B.

## Benchmarks y rendimiento

Resultados en Sarvam Indic OCR Bench (23 idiomas), decodificación greedy, métrica de precisión de palabra (100 × (1 − WER)):

| Split | Modelo | Params | Licencia | Word acc | Valid-block word acc | Valid-block CER | Loops |
|---|---|---|---|---|---|---|---|
| representative (1.173 bloques) | indic-ocr-0.9b | 0,9B | Apache-2.0 | 62,3 | 65,2 | 0,165 | 55 |
| representative | Patram 1.5 | 7B | Apache-2.0 | 46,0 | 50,2 | 0,279 | 102 |
| representative | Surya OCR 2.5 | 0,7B | OpenRAIL-M (modificada) | 63,9 | 66,9 | no disponible | 55 |
| full test (6.908 bloques) | indic-ocr-0.9b | 0,9B | Apache-2.0 | 63,8 | 67,2 | 0,148 | 386 |
| full test | Patram 1.5 | 7B | Apache-2.0 | 47,0 | 50,7 | 0,271 | 534 |
| full test | Surya OCR 2.5 | 0,7B | OpenRAIL-M (modificada) | 67,1 | 70,0 | no disponible | 291 |

Rendimiento temporal en el test completo (6.908 bloques) sobre una NVIDIA GB10 (DGX Spark) con vLLM: indic-ocr-0.9b 11 minutos (10,3 bloques/s) con 32 peticiones concurrentes; Surya OCR 2.5 17 minutos (6,9 bloques/s) con 32 concurrentes; Patram 1.5 6,4 horas (0,3 bloques/s) con 16 concurrentes. Son cifras orientativas de los autores, no un benchmark de velocidad ajustado.

Por idioma (split representativo), el modelo supera a Surya OCR 2.5 en telugu, tamil, bodo, konkani, maithili, nepalí, inglés, manipuri y santali, y queda claramente por detrás en urdu, odia, malabar, canarés y panyabí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,9B parámetros en bfloat16 el peso ronda los 1,9 GB, por lo que debería caber holgadamente en GPUs de consumo con 8 GB o más, aunque no se documenta una cifra oficial.
- GPU recomendadas: los autores han probado con una NVIDIA GB10 (DGX Spark); por tamaño, también debería funcionar en A100, H100 y RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: vLLM (probado con `vllm/vllm-openai:v0.32.0`, recomendado) y transformers 5.23.0 o superior con torch 2.14.
- Latencia y throughput: aproximadamente 10,3 bloques/s en una GB10 con 32 peticiones concurrentes y vLLM (cifra orientativa de los autores).

## Comparativa con modelos similares

| Modelo | Params | Licencia | Word acc (full test) | Word acc (representativo) | Notas |
|---|---|---|---|---|---|
| indic-ocr-0.9b | 0,9B | Apache-2.0 | 63,8 | 62,3 | Sin restricciones de uso ni ingresos; sin análisis de layout |
| Surya OCR 2.5 | 0,7B | OpenRAIL-M (modificada, con tope de ingresos) | 67,1 | 63,9 | Mejor global, pero peor en 9 de 23 idiomas; licencia restrictiva |
| Patram 1.5 | 7B | Apache-2.0 | 47,0 | 46,0 | Aproximadamente 8 veces mayor y notablemente peor en precisión |

## Limitaciones y advertencias

- No realiza análisis de maquetación: requiere un paso previo de segmentación de la página en bloques (modelo de layout o divisor simple de líneas o párrafos).
- Entrenado exclusivamente para el prompt `OCR:`; otras tareas del modelo base (tablas, fórmulas, gráficos) no se reentrenaron y pueden haberse degradado.
- Rendimiento flojo en urdu, odia, malabar, canarés y panyabí, donde Surya OCR 2.5 es claramente superior.
- Riesgo de bucles de repetición o salidas catastróficas: el benchmark marca 386 bloques con bucles en el test completo y 55 en el split representativo.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, puede producir texto plausible ausente en la imagen.
- No se documentan sesgos específicos, pero al ser un ajuste sobre un modelo base cabe esperar los sesgos heredados del corpus de entrenamiento original, no detallado.
- Licencia Apache-2.0: permite uso comercial sin restricciones de ingresos, a diferencia de Surya OCR 2.5.
- No se documenta el soporte de otras lenguas fuera de las 23 listadas ni el comportamiento con texto manuscrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-ocr-0.9b
- Modelo base PaddleOCR-VL-1.6: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Dataset de evaluación Sarvam Indic OCR Bench: https://huggingface.co/datasets/sarvamai/indic-ocr-bench
- Patram 1.5 (comparativa): https://huggingface.co/bharatgenai/Patram1.5-7B
- Surya OCR 2.5 (comparativa): https://huggingface.co/datalab-to/surya-ocr-2.5
