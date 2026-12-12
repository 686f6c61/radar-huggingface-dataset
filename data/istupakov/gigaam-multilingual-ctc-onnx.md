# istupakov/gigaam-multilingual-ctc-onnx

## Resumen

GigaAM Multilingual CTC ONNX es una exportación al formato ONNX del modelo de reconocimiento automático del habla GigaAM Multilingual CTC, desarrollado originalmente por el equipo de Sber (ai-sage). Esta versión, publicada por el usuario istupakov, empaqueta el modelo para su uso con la librería onnx-asr, lo que facilita su despliegue en entornos de producción sin depender de frameworks de aprendizaje profundo completos.

El modelo resuelve la transcripción de audio a texto en cinco idiomas: ruso, inglés, kazajo, kirguís y uzbeko, una combinación poco habitual que cubre lenguas túrquicas de Asia Central junto con las dos lenguas eslavas y germánicas más relevantes. Utiliza una arquitectura CTC (Connectionist Temporal Classification), lo que permite alineamientos sin necesidad de segmentación previa y facilita la integración con modelos VAD para grabaciones largas.

Su relevancia actual radica en la disponibilidad de una versión cuantizada a INT8 y la posibilidad de ejecutarse en CPU, CUDA, TensorRT, WebGPU o MLX según la variante de exportación. Con un tamaño de repositorio de 1,1 GB y licencia MIT, se posiciona como una opción ligera y permisiva para aplicaciones de transcripción multilingüe en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) sobre red neuronal, exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR, no de texto) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 (pre-cuantizado) |
| Idiomas soportados | ruso (ru), inglés (en), kazajo (kk), kirguís (ky), uzbeko (uz) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base es GigaAM Multilingual, desarrollado por Sber (ai-sage), y esta exportación emplea una cabeza CTC para el reconocimiento de voz. La arquitectura subyacente no se detalla en la información disponible, aunque el pipeline es de reconocimiento automático del habla y el modelo está diseñado para producir transcripciones directamente desde audio sin necesidad de un modelo de lenguaje externo en el flujo básico.

Los grafos FP32 fueron generados con el exportador oficial de GigaAM (salute-developers/GigaAM) y empaquetados para onnx-asr. No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino o regularización específicas. La versión cuantizada a INT8 se ofrece pre-cuantizada para reducir el tamaño y acelerar la inferencia en CPU.

## Capacidades

- Transcripción de audio a texto en ruso, inglés, kazajo, kirguís y uzbeko.
- Reconocimiento con alineamiento CTC, adecuado para audio continuo sin segmentación manual.
- Integración con modelos VAD (Voice Activity Detection), como silero-vad, para transcribir grabaciones largas y obtener marcas de tiempo de inicio y fin por segmento.
- Ejecución en CPU por defecto, con soporte opcional de aceleración por hardware (CUDA, TensorRT, WebGPU, MLX) según la variante de exportación.
- Carga de la versión cuantizada INT8 mediante el parámetro `quantization="int8"` en onnx-asr.
- No se mencionan capacidades de traducción, diarización de hablantes ni identificación de idioma automática en la información disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas en ruso e inglés: el modelo puede procesar audio continuo y, combinado con un VAD, segmentar intervenciones con marcas de tiempo, lo que facilita la generación de actas y resúmenes posteriores.
- Subtitulado automático de vídeo para plataformas de contenido: al soportar ruso, inglés y lenguas de Asia Central, cubre audiencias multilingües con un único modelo y licencia MIT permisiva para uso comercial.
- Atención al cliente en centros de contacto: la transcripción de llamadas en ruso y kazajo permite alimentar sistemas de análisis de sentimiento o búsqueda en grabaciones, con despliegue en CPU para reducir costes de infraestructura.
- Documentación clínica o legal dictada: la versión INT8 permite ejecutar el modelo en servidores sin GPU, manteniendo la transcripción de audio en ruso con latencia aceptable para flujos de trabajo por lotes.
- Investigación lingüística en lenguas túrquicas: la cobertura de kazajo, kirguís y uzbeko facilita la creación de corpus transcritos y el análisis de variedades lingüísticas poco representadas en otros sistemas ASR.
- Integración en aplicaciones web mediante WebGPU: la exportación ONNX permite ejecutar la transcripción en el navegador del cliente, útil para herramientas de accesibilidad o dictado sin enviar audio a servidores externos.
- Procesamiento por lotes de archivos de audio en pipelines de datos: la API de onnx-asr permite cargar el modelo una vez y transcribir múltiples archivos, adecuado para la generación de datasets o la indexación de archivos multimedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo está diseñado para ejecutarse en CPU por defecto, por lo que no requiere GPU para funcionar.
- GPU recomendadas: no se especifican modelos concretos. La documentación de onnx-asr menciona aceleración mediante CUDA, TensorRT, WebGPU y MLX, pero la disponibilidad depende de la variante de exportación.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del repositorio (1,1 GB) y la existencia de una versión INT8, aunque no se confirman requisitos mínimos de VRAM.
- Opciones de despliegue: onnx-asr (con backend CPU, CUDA, TensorRT, WebGPU o MLX), exportación ONNX estándar para otros runtimes compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idiomas | Formato | Licencia | Contexto/audio | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM Multilingual CTC ONNX (este) | ru, en, kk, ky, uz | ONNX (FP32/INT8) | MIT | no disponible | Hugging Face, onnx-asr |
| Whisper (OpenAI) | multilingüe amplio | PyTorch, ONNX, GGML | MIT | 30 s por ventana | Amplia |
| Vosk | multilingüe | Kaldi/ONNX | Apache 2.0 | streaming | Amplia |
| NeMo (NVIDIA) | multilingüe | PyTorch, ONNX | Apache 2.0 | variable | NVIDIA NGC |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- El modelo está especializado en cinco idiomas concretos; no cubre otras lenguas y su rendimiento fuera de ese conjunto no está documentado.
- No se han publicado métricas de precisión (WER, CER) en la información disponible, por lo que no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede generar texto plausible en segmentos de audio ruidosos o silenciosos, especialmente sin VAD.
- La versión INT8 puede degradar la precisión respecto a FP32; se recomienda validar en el dominio de uso antes de producción.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base GigaAM Multilingual por si existieran restricciones adicionales no reflejadas en esta exportación.
- No se documentan sesgos específicos por idioma, acento o género; la cobertura de acentos y dialectos dentro de cada lengua no está especificada.
- La arquitectura CTC no proporciona diarización ni identificación de hablantes de forma nativa.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-ctc-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Exportador oficial GigaAM: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
