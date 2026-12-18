# istupakov/gigaam-multilingual-ctc-onnx

## Resumen

GigaAM Multilingual CTC ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-Multilingual, publicada por el usuario istupakov para su uso con la librería onnx-asr. El modelo transcribe voz en cinco idiomas: ruso, inglés, kazajo, kirguís y uzbeko, lo que lo convierte en una opción poco habitual para ASR multilingüe centrado en lenguas túrquicas y eslavas del espacio postsoviético.

La exportación emplea una cabeza CTC (Connectionist Temporal Classification), lo que permite transcripción sin alineamiento previo y sin decodificador autorregresivo, con menor latencia que aproximaciones encoder-decoder. Se distribuye en variantes FP32 (por defecto) e INT8 pre-cuantizada, con un tamaño de repositorio de 1,1 GB, y se integra con el ecosistema onnx-asr, que ofrece aceleración por CPU, CUDA, TensorRT, WebGPU y MLX, además de soporte para VAD (detección de actividad de voz) y segmentos de hasta 200 segundos.

Su relevancia actual radica en que permite desplegar ASR multilingüe en entornos de producción sin dependencias de frameworks pesados, con licencia MIT y compatible con inferencia en CPU, lo que facilita su uso en servidores sin GPU o en dispositivos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR con cabeza CTC (arquitectura base de GigaAM-Multilingual, detalles no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (segmentos de audio de hasta 200 segundos) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizado |
| Idiomas soportados | Ruso (ru), inglés (en), kazajo (kk), kirguís (ky), uzbeko (uz) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del modelo base ai-sage/GigaAM-Multilingual, desarrollado originalmente por el equipo de Salute (Sber) dentro de la familia GigaAM. La cabeza de salida es CTC, lo que implica que la transcripción se obtiene mediante decodificación CTC sobre las emisiones del encoder, sin un decoder autorregresivo. No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens de audio procesados ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La innovación práctica de esta ficha concreta no está en el entrenamiento sino en el empaquetado: la exportación a ONNX con soporte de cuantización INT8 y la integración con onnx-asr, que habilita aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) y flujos de trabajo con VAD para audio largo. El exportador oficial de GigaAM para ONNX está disponible en el repositorio salute-developers/GigaAM.

## Capacidades

- Reconocimiento automático del habla en ruso, inglés, kazajo, kirguís y uzbeko.
- Decodificación CTC sin alineamiento previo, adecuada para transcripción en tiempo real o por lotes.
- Procesamiento de segmentos de audio de hasta 200 segundos (la memoria disponible puede requerir segmentos más cortos).
- Integración con VAD (Silero VAD) para transcribir audio largo y obtener marcas de inicio y fin en segundos.
- Ejecución en CPU por defecto, con opciones de aceleración por CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Carga de variante INT8 pre-cuantizada para reducir huella de memoria.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso o inglés: el modelo procesa segmentos de hasta 200 segundos y, combinado con Silero VAD, permite dividir grabaciones largas en turnos con marcas temporales, lo que facilita la generación de actas.
- Atención al cliente en mercados de Asia Central: al cubrir kazajo, kirguís y uzbeko junto con ruso, permite transcribir llamadas de soporte en países donde estos idiomas coexisten con el ruso, sin desplegar varios modelos por idioma.
- Subtitulado y accesibilidad en vídeo: la decodificación CTC y la inferencia en CPU permiten generar subtítulos por lotes en servidores sin GPU, con coste de infraestructura reducido.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de archivos de audio para indexación y búsqueda textual posterior, aprovechando la cuantización INT8 para reducir el consumo de memoria en clústeres.
- Integración en pipelines de datos para investigación lingüística: obtención de transcripciones en lenguas túrquicas poco representadas en otros sistemas ASR, útil para construir corpus etiquetados.
- Despliegue en dispositivos edge o entornos sin GPU: la exportación ONNX con soporte WebGPU y MLX permite ejecutar ASR en navegadores o portátiles Apple, útil para aplicaciones de dictado offline.
- Preprocesado para sistemas de voz a texto en aplicaciones móviles: el tamaño reducido en INT8 y la ausencia de decoder autorregresivo reducen la latencia, adecuado para dictado en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,1 GB, por lo que la variante FP32 requiere del orden de 1-2 GB de memoria y la INT8 aproximadamente la mitad, aunque estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: no se especifican; la librería onnx-asr soporta aceleración por CUDA y TensorRT, por lo que cualquier GPU NVIDIA compatible con CUDA es apta.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores), aunque no hay datos oficiales confirmados.
- Opciones de despliegue: onnx-asr (CPU, CUDA, TensorRT, WebGPU, MLX), con carga directa mediante `onnx_asr.load_model("gigaam-multilingual-ctc")` y variante `quantization="int8"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos ASR CTC.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Arquitectura | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GigaAM Multilingual CTC ONNX (este) | ru, en, kk, ky, uz | ASR CTC | MIT | ONNX | Exportación ligera para onnx-asr |
| ai-sage/GigaAM-Multilingual | ru, en, kk, ky, uz | ASR (base) | No disponible en la información | Pesos originales | Modelo base del que deriva esta exportación |
| Whisper (OpenAI) | Multilingüe (99 idiomas) | Encoder-decoder | MIT | Múltiples | Mayor cobertura de idiomas, pero mayor coste computacional y decoder autorregresivo |
| Vosk | Multilingüe | ASR Kaldi | Apache 2.0 | Múltiples | Enfoque clásico, menor precisión en lenguas túrquicas |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre estos modelos.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez por acento, ruido o dominio.
- Riesgo de alucinación en CTC: menor que en modelos generativos, pero puede producir transcripciones erróneas en audio con ruido o silencios largos.
- Cobertura limitada a cinco idiomas; no soporta otros idiomas fuera de ru, en, kk, ky y uz.
- Los segmentos de audio están limitados a 200 segundos; grabaciones más largas requieren segmentación con VAD.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base ai-sage/GigaAM-Multilingual debe verificarse por separado si se usa directamente.
- El modelo está marcado con `new_version: istupakov/gigaam-multilingual-v2-onnx`, lo que sugiere que existe una versión más reciente recomendada.
- No se han publicado métricas de precisión (WER) en la información disponible, por lo que la calidad real en producción debe validarse con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-ctc-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Exportador oficial GigaAM ONNX: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
- Versión más reciente: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx
