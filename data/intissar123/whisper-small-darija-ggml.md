# intissar123/whisper-small-darija-ggml

## Resumen

El modelo `intissar123/whisper-small-darija-ggml` es una adaptación del modelo de reconocimiento automático del habla (ASR) Whisper Small de OpenAI, publicada por el usuario intissar123 en Hugging Face. Por el nombre del repositorio, se trata de un ajuste fino orientado al darija (árabe dialectal marroquí) y convertido al formato GGML, lo que sugiere su uso con implementaciones de inferencia ligera como whisper.cpp. La model card publicada no incluye descripción, detalles de entrenamiento ni métricas, por lo que la mayor parte de las especificaciones técnicas no están disponibles.

El modelo se apoya en la arquitectura original de Whisper Small, un transformer encoder-decoder con aproximadamente 244 millones de parámetros, diseñado para transcripción y traducción de voz. El ajuste a darija resulta relevante porque los modelos Whisper originales tienen un rendimiento limitado en dialectos árabes poco representados en sus datos de entrenamiento, y el formato GGML facilita su despliegue en entornos con recursos limitados, incluidos dispositivos de consumo.

La ficha se ha elaborado a partir de la información mínima disponible en el repositorio (identificador, licencia Apache 2.0 y formato GGML). Cualquier dato no confirmado se indica explícitamente como no disponible para no inventar cifras ni características.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (base: Whisper Small de OpenAI, inferido del nombre del repositorio) |
| Parametros totales | Aproximadamente 244 millones (arquitectura Whisper Small; no confirmado por el autor) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1500 fotogramas de audio (30 segundos por ventana) en Whisper Small; no confirmado en este ajuste |
| Tipos de cuantizacion | GGML (variantes concretas no disponibles) |
| Idiomas soportados | Darija (árabe dialectal marroquí) segun el nombre del repositorio; lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (segun el nombre del repositorio); safetensors u otros formatos no disponibles |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Small: un transformer encoder-decoder con atención multi-cabeza, entrenado originalmente por OpenAI para transcripción multilingüe y traducción al inglés. El encoder procesa espectrogramas mel-logarítmicos y el decoder genera tokens de texto autoregresivamente, con tokens especiales de idioma y tarea. El modelo admite ventanas de audio de 30 segundos y puede aplicarse a audio más largo mediante segmentación.

No se dispone de información sobre el proceso de ajuste fino: ni el número de horas de audio en darija, ni la composición del dataset, ni si se aplicaron técnicas de aumentación de datos, regularización o evaluación específica. Tampoco hay datos sobre el proceso de conversión a GGML, la herramienta utilizada ni el nivel de cuantización aplicado. La model card no documenta hiperparámetros, época de entrenamiento ni métricas de validación.

## Capacidades

- Reconocimiento automático del habla en darija (según el nombre del repositorio), presumiblemente con capacidad de transcripción de audio a texto.
- Posible herencia de capacidades multilingües del Whisper Small original, aunque el ajuste fino puede haber reducido el rendimiento en otros idiomas.
- Inferencia ligera mediante el formato GGML, compatible con implementaciones optimizadas para CPU.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplicable a un modelo ASR).
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento extendido.
- La capacidad de traducción al inglés del Whisper original no está confirmada tras el ajuste.

## Casos de uso

- Transcripción de conversaciones en darija: el modelo puede convertir audio coloquial marroquí en texto, útil para digitalizar entrevistas, reuniones o llamadas en este dialecto.
- Subtitulado automático de contenido audiovisual: permite generar subtítulos para vídeos en darija, un idioma con escasa cobertura en herramientas ASR comerciales.
- Atención al cliente en centros de llamadas: transcripción de grabaciones para análisis de calidad y extracción de motivos de consulta en dialecto marroquí.
- Investigación lingüística: creación de corpus textuales a partir de audio en darija para estudios sociolingüísticos o entrenamiento de otros modelos.
- Aplicaciones de accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en entornos donde se habla darija.
- Despliegue en dispositivos de bajos recursos: gracias al formato GGML y al tamaño reducido de Whisper Small, puede ejecutarse en CPU o en equipos sin GPU dedicada para transcripción local.
- Preprocesamiento para pipelines de NLP: transcripción de audio como paso previo a análisis de sentimiento, resumen o búsqueda en entornos de habla darija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo Whisper Small en FP32 ocupa aproximadamente 1 GB de pesos; en cuantizaciones GGML de 8 bits o 4 bits, el uso de memoria puede reducirse a unos 250-500 MB, aunque no se confirman las variantes publicadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32; para cuantizaciones ligeras, es viable en CPU.
- Cabe en GPU de consumo: sí, en modelos como GTX 1050 Ti, RTX 2060, RTX 3060 o superiores, e incluso en CPU mediante whisper.cpp.
- Opciones de despliegue: whisper.cpp (formato nativo GGML), llama.cpp no aplica (es un modelo ASR), posibles bindings de Python a whisper.cpp; vLLM y TGI no son compatibles con GGML para ASR.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización, pero en CPU se espera un rendimiento de tiempo real o superior con Whisper Small en GGML.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| intissar123/whisper-small-darija-ggml | ~244 M (estimado) | 30 s por ventana | Darija (no confirmado) | Apache 2.0 | GGML |
| openai/whisper-small | ~244 M | 30 s por ventana | Multilingüe (99 idiomas) | Apache 2.0 | Safetensors, PyTorch |
| openai/whisper-base | ~74 M | 30 s por ventana | Multilingüe | Apache 2.0 | Safetensors, PyTorch |
| whisper-small en whisper.cpp | ~244 M | 30 s por ventana | Multilingüe | MIT (código) / Apache 2.0 (pesos) | GGML |

No se dispone de datos de rendimiento comparativo del ajuste en darija frente a estos modelos.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe el entrenamiento, los datos ni las métricas, lo que impide evaluar su calidad real.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible que no corresponde al audio, especialmente en segmentos ruidosos o silenciosos.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no se pueden identificar sesgos de género, edad, región o registro.
- Cobertura limitada: el ajuste a darija puede degradar el rendimiento en árabe estándar y en otros idiomas respecto al Whisper Small original.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia de los datos de entrenamiento por posibles restricciones.
- Formato GGML: requiere herramientas específicas (whisper.cpp) y no es directamente compatible con frameworks como PyTorch o TensorFlow sin conversión.
- Sin métricas de evaluación: no hay evidencia publicada de precisión (WER) en darija, por lo que su uso en producción debería ir precedido de una validación propia.
- Repositorio sin descargas ni likes: no hay señales de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/intissar123/whisper-small-darija-ggml
- Whisper Small original (OpenAI): https://huggingface.co/openai/whisper-small
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Paper de Whisper: https://arxiv.org/abs/2212.04356
