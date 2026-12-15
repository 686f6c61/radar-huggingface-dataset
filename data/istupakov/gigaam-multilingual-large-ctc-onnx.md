# istupakov/gigaam-multilingual-large-ctc-onnx

## Resumen

GigaAM Multilingual Large CTC ONNX es la exportación a formato ONNX del modelo de reconocimiento automático del habla (ASR) GigaAM Multilingual Large CTC, desarrollado originalmente por ai-sage (Sber/Salute Developers). Este repositorio, mantenido por istupakov, empaqueta los grafos ONNX para su uso directo con la librería onnx-asr, lo que facilita la inferencia en CPU, CUDA, TensorRT, WebGPU y MLX sin necesidad de dependencias de PyTorch.

El modelo transcribe audio en cinco idiomas: ruso, inglés, kazajo, kirguís y uzbeko. Utiliza una arquitectura CTC (Connectionist Temporal Classification) con un encoder que acepta segmentos de hasta 3.200.319 muestras a 16 kHz, equivalentes a unos 200 segundos de audio por segmento. Se distribuye en dos variantes: FP32 por defecto y una versión pre-cuantizada en INT8.

Es relevante porque ofrece una alternativa ligera y portable para ASR multilingüe en entornos de producción, con licencia MIT y soporte para aceleración por hardware heterogéneo, lo que reduce la dependencia de frameworks pesados y facilita el despliegue en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (Connectionist Temporal Classification) con encoder; exportación ONNX del modelo GigaAM Multilingual Large CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Segmentos de hasta 3.200.319 muestras a 16 kHz (aproximadamente 200 segundos de audio) |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 (pre-cuantizado) |
| Idiomas soportados | Ruso, inglés, kazajo, kirguís y uzbeko |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base es GigaAM Multilingual Large CTC de ai-sage, una arquitectura de reconocimiento del habla basada en CTC. La exportación a ONNX se realizó con el exportador oficial de GigaAM y se empaquetó para onnx-asr. El encoder procesa audio a 16 kHz y produce la transcripción directamente mediante la cabeza CTC, sin necesidad de un decoder autorregresivo.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá del propio mecanismo CTC y la exportación a ONNX para aceleración heterogénea.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso, inglés, kazajo, kirguís y uzbeko.
- Transcripción de audio de hasta aproximadamente 200 segundos por segmento.
- Integración con VAD (Voice Activity Detection), en concreto con silero-vad, para transcribir grabaciones largas y obtener marcas de inicio y fin en segundos.
- Inferencia en CPU por defecto, con soporte opcional para CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Carga de versión cuantizada INT8 para reducir requisitos de memoria.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede procesar segmentos de hasta 200 segundos y, combinado con silero-vad, dividir grabaciones largas en intervalos con marcas temporales, lo que facilita la generación de actas o subtítulos.
- Subtitulado automático de vídeo en ruso e inglés: la exportación ONNX permite ejecutar la inferencia en CPU o GPU sin PyTorch, integrándose en pipelines de postproducción.
- Atención al cliente multilingüe: transcripción de llamadas en ruso, kazajo, kirguís, uzbeko e inglés para análisis de calidad o generación de registros.
- Dictado y notas de voz en aplicaciones móviles o de escritorio: la variante INT8 reduce el consumo de memoria y permite desplegar en equipos con recursos limitados.
- Procesamiento de archivos de audio en lote: el uso de ONNX con CUDA o TensorRT acelera la transcripción masiva de grabaciones archivadas.
- Integración en sistemas de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva, usando WebGPU o MLX en entornos de navegador o Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,9 GB e incluye las variantes FP32 e INT8.
- GPU recomendadas: no se especifican modelos concretos; la documentación menciona soporte para CUDA, TensorRT, WebGPU y MLX según la variante de exportación.
- Cabe en GPU de consumo: no disponible; la variante INT8 está pensada para reducir requisitos de memoria, pero no se indican cifras concretas.
- Opciones de despliegue: onnx-asr (CPU por defecto), con aceleración opcional mediante CUDA, TensorRT, WebGPU y MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (ASR multilingüe en ruso y lenguas túrquicas) con parámetros, contexto, rendimiento, licencia y disponibilidad verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta; en ASR el riesgo se manifiesta como transcripciones incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto: el encoder admite hasta 3.200.319 muestras a 16 kHz por segmento (aproximadamente 200 segundos); para grabaciones más largas es necesario usar VAD o segmentar manualmente. La memoria disponible puede obligar a usar segmentos más cortos.
- Idiomas: solo ruso, inglés, kazajo, kirguís y uzbeko; no hay soporte para castellano ni otras lenguas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base ai-sage/GigaAM-Multilingual.
- La disponibilidad de aceleración por hardware depende de la variante de exportación y del modelo concreto.
- No se proporcionan métricas de precisión (WER) en la información disponible, por lo que la evaluación en producción requerirá pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-large-ctc-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr (instalación y aceleración): https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Guía de uso de onnx-asr: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Exportador oficial de GigaAM a ONNX: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
