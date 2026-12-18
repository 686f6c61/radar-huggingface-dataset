# istupakov/gigaam-multilingual-large-ctc-onnx

## Resumen

GigaAM Multilingual Large CTC ONNX es la exportación a formato ONNX del modelo de reconocimiento automático de voz (ASR) GigaAM Multilingual Large CTC, desarrollado originalmente por el equipo de GigaAM (ai-sage) y exportado por el usuario istupakov para su uso con la librería `onnx-asr`. Resuelve el problema de transcripción de voz a texto en cinco idiomas: ruso, inglés, kazajo, kirguís y uzbeko.

El modelo emplea una arquitectura de reconocimiento de voz con decodificación CTC (Connectionist Temporal Classification), lo que permite transcribir audio sin necesidad de un modelo de lenguaje externo acoplado. La exportación a ONNX facilita el despliegue en entornos de producción con múltiples backends de aceleración por hardware (CPU, CUDA, TensorRT, WebGPU, MLX).

Es relevante porque cubre un hueco poco habitual: ASR multilingüe de alta calidad para lenguas de Asia Central junto con ruso e inglés, con licencia MIT y pesos ONNX listos para integrar en pipelines. El repositorio ocupa 2,9 GB e incluye variantes FP32 e INT8 pre-cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR con decodificacion CTC (exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 200 segundos |
| Tipos de cuantizacion | FP32 (por defecto) e INT8 pre-cuantizada |
| Idiomas soportados | ruso (ru), ingles (en), kazajo (kk), kirguis (ky), uzbeko (uz) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del modelo base `ai-sage/GigaAM-Multilingual` en su variante Large CTC. La decodificación CTC permite alineamientos directos entre audio y transcripción sin un decodificador autorregresivo, lo que simplifica la inferencia y reduce la latencia en producción. No se dispone de detalles sobre el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, ya que la información proporcionada no los incluye.

La exportación a ONNX está pensada para ejecutarse con `onnx-asr`, que ofrece aceleración por hardware mediante CUDA, TensorRT, WebGPU, MLX y CPU. El modelo admite segmentos de audio de hasta 200 segundos por tramo, y puede combinarse con un modelo VAD (como Silero VAD) para transcribir grabaciones largas con marcas de tiempo de inicio y fin por segmento.

## Capacidades

- Transcripción de voz a texto (ASR) en ruso, inglés, kazajo, kirguís y uzbeko.
- Decodificación CTC sin modelo de lenguaje externo acoplado.
- Procesamiento de segmentos de audio de hasta 200 segundos.
- Integración con VAD (Silero VAD) para detección de actividad de voz y obtención de marcas temporales por segmento.
- Ejecución con cuantización FP32 o INT8 pre-cuantizada.
- Aceleración por hardware mediante CUDA, TensorRT, WebGPU, MLX y CPU a través de `onnx-asr`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas multilingües: el modelo cubre ruso, inglés y lenguas de Asia Central en un único checkpoint, lo que permite transcribir conversaciones mixtas sin cambiar de modelo.
- Subtitulado y transcripción de contenido audiovisual: con segmentos de hasta 200 segundos y soporte de VAD para marcas temporales, es adecuado para generar subtítulos con timestamps.
- Atención al cliente en centros de contacto: la variante INT8 reduce el consumo de memoria y permite desplegar en CPU para transcripción en tiempo real o diferida de llamadas.
- Procesamiento de archivos de audio largos: combinado con Silero VAD, se pueden transcribir grabaciones extensas dividiéndolas en segmentos con inicio y fin en segundos.
- Integración en pipelines de datos para investigación: la licencia MIT y el formato ONNX facilitan el uso en proyectos de investigación y productos comerciales sin restricciones.
- Despliegue en entornos con aceleración heterogénea: la exportación ONNX permite ejecutar en CUDA, TensorRT, WebGPU o MLX según el hardware disponible, útil en aplicaciones de escritorio o edge.
- Transcripción de contenido en lenguas de Asia Central (kazajo, kirguís, uzbeko): pocos modelos ASR abiertos cubren estos idiomas junto con ruso e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2,9 GB, lo que da una referencia del tamaño de los pesos ONNX en disco.
- La variante FP32 requiere más memoria que la INT8 pre-cuantizada; no se especifican cifras exactas de VRAM en la información disponible.
- Backends de aceleración soportados: CPU, CUDA, TensorRT, WebGPU y MLX (la disponibilidad depende del modelo y la variante de exportación).
- La cuantización INT8 permite reducir el consumo de memoria y facilita el despliegue en CPU.
- No se dispone de datos concretos de latencia ni throughput.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.

## Comparativa con modelos similares

| Modelo | Idiomas | Formato | Licencia | Contexto de audio | Notas |
|---|---|---|---|---|---|
| GigaAM Multilingual Large CTC ONNX | ru, en, kk, ky, uz | ONNX | MIT | hasta 200 s por segmento | Exportación ONNX para onnx-asr, FP32 e INT8 |
| ai-sage/GigaAM-Multilingual (base) | ru, en, kk, ky, uz | no disponible | no disponible | no disponible | Modelo original del que deriva esta exportación |
| istupakov/gigaam-multilingual-v2-onnx | no disponible | ONNX | no disponible | no disponible | Versión más reciente referenciada en la model card |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Cobertura lingüística limitada a cinco idiomas (ru, en, kk, ky, uz); no se documenta soporte para otras lenguas.
- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas no está verificado en la información disponible.
- La decodificación CTC sin modelo de lenguaje externo puede producir errores ortográficos o de puntuación que un decodificador con LM mitigaría.
- Los segmentos de audio están limitados a 200 segundos; grabaciones más largas requieren segmentación con VAD u otro mecanismo.
- La memoria disponible puede obligar a usar segmentos más cortos que el máximo de 200 segundos.
- Riesgo de alucinación en audio con ruido, solapamiento de voces o acentos no representados en el entrenamiento; no se documentan sesgos específicos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base `ai-sage/GigaAM-Multilingual`.
- La model card referencia una versión más reciente (`istupakov/gigaam-multilingual-v2-onnx`); conviene evaluar si esta exportación sigue siendo la recomendada.

## Enlaces

- Hugging Face: https://huggingface.co/istupakov/gigaam-multilingual-large-ctc-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Documentación de onnx-asr: https://istupakov.github.io/onnx-asr/
- Guía de uso: https://istupakov.github.io/onnx-asr/usage/
- Opciones de VAD: https://istupakov.github.io/onnx-asr/usage/#vad-voice-activity-detection
- Aceleración por hardware: https://istupakov.github.io/onnx-asr/installation/#hardware-acceleration
- Exportador oficial de GigaAM a ONNX: https://github.com/salute-developers/GigaAM#onnx-export-and-inference
- Versión más reciente referenciada: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx
