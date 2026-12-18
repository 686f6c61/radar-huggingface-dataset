# istupakov/gigaam-v2-onnx

## Resumen

GigaAM v2 ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM v2, desarrollado originalmente por Sber (salute-developers) para transcripción de ruso. Este repositorio, mantenido por istupakov, empaqueta los pesos en ONNX para su uso con la librería `onnx-asr`, facilitando el despliegue en CPU, CUDA, TensorRT, WebGPU, MLX y otros backends sin necesidad de framework de deep learning completo.

El modelo resuelve transcripción de voz en ruso con dos variantes de decodificación: CTC (Connectionist Temporal Classification) y RNN-T (Recurrent Neural Network Transducer), seleccionables mediante el ID de modelo (`gigaam-v2-ctc` o `gigaam-v2-rnnt`). Se distribuye en FP32 por defecto y con exportación INT8 pre-cuantizada para reducir huella de memoria. El repositorio ocupa 2,3 GB y está bajo licencia MIT, lo que permite uso comercial sin restricciones.

La relevancia actual radica en que ofrece una alternativa ligera y portable para ASR en ruso, un idioma con menos opciones open source de calidad que el inglés, y con soporte de VAD (detección de actividad de voz) para grabaciones largas de hasta 199 segundos por segmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ASR con decodificación CTC o RNN-T (arquitectura base de GigaAM v2; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Segmentos de audio de hasta 199 segundos |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del modelo GigaAM v2 original, orientado a reconocimiento automático del habla en ruso. Ofrece dos cabezas de decodificación: CTC, que produce alineamientos carácter a carácter de forma no autorregresiva, y RNN-T, que modela dependencias secuenciales mediante un transductor recurrente. La model card no detalla la arquitectura interna (número de capas, dimensión de embeddings, tipo de encoder), el número de tokens de entrenamiento ni la composición del dataset; esos datos deben consultarse en el repositorio oficial de GigaAM.

La innovación práctica de este repositorio es el empaquetado en ONNX con soporte de cuantización INT8 y la integración con `onnx-asr`, que abstrae la carga del modelo y la inferencia con una API mínima (`load_model` y `recognize`). También se documenta el uso de VAD (Silero VAD) para segmentar grabaciones largas y obtener marcas temporales de inicio y fin en segundos. El exportador oficial de GigaAM se referencia para reproducir la conversión a ONNX.

## Capacidades

- Reconocimiento automático del habla en ruso con dos modos de decodificación: CTC y RNN-T.
- Transcripción de segmentos de audio de hasta 199 segundos por fragmento.
- Integración con VAD (Silero VAD) para detectar segmentos de voz y devolver tiempos de inicio y fin en segundos.
- Inferencia en CPU por defecto, con aceleración opcional mediante CUDA, TensorRT, WebGPU, MLX y otros backends (disponibilidad según variante de exportación).
- Cuantización INT8 para reducir memoria y acelerar inferencia.
- API Python sencilla mediante la librería `onnx-asr`.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multi-paso; es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso: el modelo procesa audio segmentado con VAD, devolviendo texto y marcas temporales por segmento, lo que permite generar actas con referencias de tiempo.
- Subtitulado automático de vídeo en ruso: la salida de tiempos de inicio y fin por segmento facilita la generación de ficheros de subtítulos sincronizados.
- Atención al cliente con grabaciones telefónicas: la cuantización INT8 y la inferencia en CPU permiten desplegar transcripción en servidores sin GPU para auditar llamadas.
- Indexación y búsqueda de archivos de audio: transcribir grandes volúmenes de grabaciones para hacerlas buscables por texto en sistemas de gestión documental.
- Pipelines de accesibilidad: generación de transcripciones para contenido audiovisual en ruso dirigido a personas con discapacidad auditiva.
- Procesamiento embebido o en el navegador: la exportación ONNX con soporte WebGPU permite ejecutar transcripción en cliente sin enviar audio a servidores, útil por privacidad.
- Análisis de contenido radiofónico o podcast: segmentación con VAD y transcripción por lotes para monitorización de medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,3 GB en FP32, por lo que la huella en memoria es del orden de gigabytes en FP32 y aproximadamente la mitad en INT8.
- GPU recomendadas: no se especifican modelos concretos; la documentación menciona aceleración mediante CUDA, TensorRT, WebGPU y MLX, con disponibilidad dependiente de la variante de exportación.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM, aunque no se dan cifras exactas; también funciona en CPU por defecto.
- Opciones de despliegue: librería `onnx-asr` (instalación con `pip install "onnx-asr[cpu,hub]"`), con backends CPU, CUDA, TensorRT, WebGPU y MLX; integración con Silero VAD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GigaAM v2 ONNX (este) | ASR (CTC/RNN-T) | Ruso | MIT | ONNX | Exportación ligera, cuantización INT8, VAD |
| GigaAM v3 ONNX | ASR | Ruso | no disponible | ONNX | Versión más reciente referenciada en la model card |
| Whisper (OpenAI) | ASR | Multilingüe | MIT | Varios | Mayor cobertura de idiomas, mayor tamaño típico |
| Silero VAD | VAD (no ASR) | Independiente | no disponible | ONNX | Complementario, usado junto a este modelo |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con estas alternativas.

## Limitaciones y advertencias

- Solo soporta ruso; no está entrenado para otros idiomas.
- Segmentos limitados a 199 segundos; grabaciones más largas requieren VAD o segmentación manual.
- La memoria disponible puede obligar a usar segmentos más cortos que el máximo teórico.
- No se documentan sesgos específicos, pero al ser un modelo entrenado en ruso puede presentar sesgos dialectales o de dominio.
- Riesgo de alucinación en transcripción: como todo ASR, puede producir texto plausible en audio ruidoso o silencioso; se recomienda validación en producción.
- La model card indica una versión más reciente (`istupakov/gigaam-v3-onnx`), por lo que este repositorio puede quedar desactualizado.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base GigaAM original.
- La disponibilidad de aceleración (CUDA, TensorRT, WebGPU, MLX) depende de la variante de exportación concreta.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-v2-onnx
- Repositorio GigaAM oficial: https://github.com/salute-developers/GigaAM
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Exportador ONNX de GigaAM: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
- Versión más reciente: https://huggingface.co/istupakov/gigaam-v3-onnx
