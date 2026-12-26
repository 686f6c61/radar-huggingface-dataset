# Manav1011/indic-transcribe-flex-onnx-int8

## Resumen

Indic-Transcribe-Flex ONNX INT8 es una exportación cuantizada a 8 bits del modelo de reconocimiento automático del habla bodhan-ai/indic-transcribe-flex, desarrollado por Bodhan AI en colaboración con AI4Bharat. La conversión, publicada por el usuario Manav1011, se deriva de una build Core ML en FP16 (BuilderHelm/Indic-Transcribe-Flex-CoreML) y genera un paquete ONNX de 1,3 GB pensado específicamente para inferencia en CPU.

El modelo resuelve la transcripción de voz en gujarati, hindi e inglés con tres modos de salida (romanizado, mixto y nativo), lo que resulta útil para aplicaciones de transcripción multilingüe en entornos sin GPU. Su relevancia radica en que demuestra que el modelo base puede ejecutarse íntegramente en CPU con un consumo de memoria contenido: segun las mediciones del autor, 10 minutos de audio se transcriben en 146 segundos con 1,9 a 2,3 GB de memoria de proceso en un Ryzen 7 5800X con 8 hilos.

No se ha publicado información sobre el número de parámetros ni la longitud de contexto del modelo base en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento automático del habla; exportación ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | encoder: pesos MatMulNBits de 8 bits; decoder: INT8 dinámico |
| Idiomas soportados | gujarati (gu), hindi (hi), inglés (en) |
| Licencia | bodhan-ai-open-model-license (licencia "other", se mantiene la licencia original) |
| Formato de pesos | ONNX (repo de 1,3 GB), con safetensors como dependencia del script de inferencia |

## Arquitectura y entrenamiento

La ficha corresponde a una exportación ONNX cuantizada del modelo bodhan-ai/indic-transcribe-flex. No se dispone de datos sobre la arquitectura interna del modelo base (si es transformer encoder-decoder u otra variante), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La cuantización se aplica de forma diferenciada: el encoder utiliza pesos MatMulNBits de 8 bits y el decoder emplea INT8 dinámico. La conversión se realizó a partir de una build Core ML en FP16, según indica la model card. Segun las mediciones del autor, la salida de esta versión ONNX difirió entre un 2,2 % y un 6,5 % respecto a la versión MLX de 8 bits en tres clips de audio. No se midió el word error rate.

## Capacidades

- Reconocimiento automático del habla en gujarati, hindi e inglés.
- Tres modos de salida: romanizado (`romanized`), mixto (`mixed`) y nativo (`native`).
- Transcripción de archivos de audio (requiere `ffmpeg` en el PATH).
- Inferencia orientada a CPU mediante ONNX Runtime.
- No incluye etiquetas de hablante.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades multimodales más allá del ASR.

## Casos de uso

- Transcripción de reuniones en hindi o gujarati en equipos sin GPU: el modelo procesa audio completo en CPU con un consumo de 1,9 a 2,3 GB de memoria, lo que permite desplegarlo en estaciones de trabajo convencionales.
- Subtitulado de contenido audiovisual con salida romanizada: el modo `romanized` facilita subtítulos legibles para audiencias que no dominan la escritura nativa del idioma.
- Atención al cliente telefónica multilingüe: permite transcribir llamadas en hindi, gujarati e inglés dentro de un flujo de análisis posterior, sin infraestructura de aceleración.
- Archivado y búsqueda de grabaciones: con 146 segundos por cada 10 minutos de audio, es viable la transcripción por lotes en servidores CPU para indexar grandes volúmenes de audio.
- Integración en aplicaciones de escritorio o locales: el formato ONNX y la dependencia de ONNX Runtime simplifican la distribución en entornos controlados sin acceso a servicios en la nube.
- Documentación de entrevistas o encuestas de campo: el modo mixto permite conservar términos en inglés junto con texto en gujarati o hindi, útil en contextos bilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las únicas métricas indicadas por el autor son de carácter operativo: 146 segundos de transcripción para una llamada de 10 minutos y un uso de memoria de proceso de 1,9 a 2,3 GB en un Ryzen 7 5800X con 8 hilos. También se indica una diferencia de salida del 2,2 al 6,5 % respecto a la versión MLX de 8 bits en tres clips. El word error rate no se ha medido.

## Requisitos de hardware

- Inferencia en CPU: el paquete está diseñado para ONNX Runtime en CPU, con 1,9 a 2,3 GB de memoria de proceso según las mediciones del autor.
- GPU: no es necesario acelerador gráfico; el modelo no documenta ejecución en GPU.
- VRAM estimada para inferencia: no disponible (despliegue orientado a CPU).
- Hardware de referencia probado: Ryzen 7 5800X con 8 hilos.
- Despliegue: ONNX Runtime para Python (`onnxruntime`, `numpy`, `safetensors`), con `ffmpeg` para la carga de audio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 146 segundos por cada 10 minutos de audio en el hardware de referencia (ratio cercano a 1:4,1).
- Repo de 1,3 GB, lo que requiere al menos ese espacio en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Manav1011/indic-transcribe-flex-onnx-int8 | no disponible | no disponible | WER no medido; 146 s por 10 min de audio en Ryzen 7 5800X | bodhan-ai-open-model-license | Hugging Face, ONNX |
| bodhan-ai/indic-transcribe-flex | no disponible | no disponible | no disponible | bodhan-ai-open-model-license | Hugging Face, pesos originales |
| BuilderHelm/Indic-Transcribe-Flex-CoreML | no disponible | no disponible | diferencia del 2,2-6,5 % frente a la versión ONNX en tres clips | bodhan-ai-open-model-license | Hugging Face, Core ML |

No se dispone de datos suficientes sobre alternativas de la misma categoría (ASR para idiomas índicos) para establecer una comparativa técnica cuantitativa.

## Limitaciones y advertencias

- El word error rate no ha sido medido; no hay evidencia publicada de la calidad de transcripción.
- Solo se ha probado con voz en gujarati, hindi e inglés; otros idiomas no están verificados.
- La salida difiere entre un 2,2 % y un 6,5 % respecto a la versión MLX de 8 bits en tres clips, lo que indica variabilidad derivada de la cuantización.
- No genera etiquetas de hablante (diarización).
- Requiere `ffmpeg` instalado en el PATH.
- La licencia es "other" (bodhan-ai-open-model-license): es necesario revisar `LICENSE.md` en el repositorio antes de usos comerciales, ya que no se especifican aquí las condiciones.
- El modelo base procede de una conversión en cadena (FP16 Core ML a ONNX INT8), lo que puede acumular pérdidas adicionales de precisión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manav1011/indic-transcribe-flex-onnx-int8
- Modelo base: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Build Core ML en FP16: https://huggingface.co/BuilderHelm/Indic-Transcribe-Flex-CoreML
