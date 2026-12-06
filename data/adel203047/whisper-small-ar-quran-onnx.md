# adel203047/whisper-small-ar-quran-onnx

## Resumen

El modelo `adel203047/whisper-small-ar-quran-onnx` es una conversión al formato ONNX del modelo Whisper Small de OpenAI, presumiblemente ajustado para el reconocimiento automático de voz (ASR) en árabe, con un enfoque específico en la recitación del Corán, a juzgar por el sufijo "ar-quran" del identificador. Lo publica el usuario adel203047 en Hugging Face bajo licencia Apache 2.0. La model card pública no aporta información adicional más allá de la licencia, por lo que los detalles técnicos deben inferirse de la arquitectura base Whisper Small.

Whisper Small es un modelo transformer encoder-decoder de aproximadamente 244 millones de parámetros, entrenado por OpenAI sobre 680.000 horas de audio supervisado débilmente en múltiples idiomas y tareas (transcripción, traducción, identificación de idioma). La variante ONNX permite su despliegue en entornos sin PyTorch, típicamente mediante ONNX Runtime, lo que facilita la inferencia en CPU y en producción ligera.

La relevancia de esta ficha es limitada: se trata de un artefacto derivado de un modelo base bien conocido, con cero descargas y cero likes en el momento de la consulta, y sin documentación técnica propia. Cualquier evaluación de calidad debe hacerse empíricamente sobre el modelo, ya que no hay benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small de OpenAI), exportado a ONNX |
| Parametros totales | Aproximadamente 244 millones (arquitectura base Whisper Small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (característica de Whisper) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el formato ONNX admite cuantizacion int8, pero el autor no la especifica) |
| Idiomas soportados | No disponible en la model card; por el identificador se infiere arabe, con posible especializacion en recitacion coranica |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Small: un transformer encoder-decoder con atención multi-cabeza estándar, entrenado por OpenAI con supervisión débil sobre un corpus multitarea y multilingüe de 680.000 horas de audio. El encoder procesa espectrogramas mel de 80 canales en ventanas de 30 segundos; el decoder genera tokens de texto con detección de idioma y marcas de tiempo integradas. La exportación a ONNX preserva esta topología y permite ejecutar el grafo con ONNX Runtime.

No se dispone de información sobre el proceso de ajuste fino que dio lugar a la variante "ar-quran": se desconoce el dataset de recitación utilizado, el número de pasos de entrenamiento, si hubo aumento de datos o si se aplicó alguna técnica de regularización. Tampoco hay datos sobre el procedimiento de exportación a ONNX (versión de opset, optimizaciones aplicadas, si se incluyeron los grafos de encoder y decoder por separado). Toda esta información debe considerarse no disponible.

## Capacidades

- Reconocimiento automático de voz (ASR) sobre audio en árabe, presumiblemente orientado a recitación coránica.
- Transcripción de segmentos de audio de hasta 30 segundos por inferencia (limitación heredada de Whisper).
- Detección de idioma y marcas de tiempo a nivel de segmento (capacidades nativas de Whisper, sujetas a que la exportación ONNX las preserve).
- Ejecución mediante ONNX Runtime, lo que permite inferencia en CPU sin dependencia de PyTorch.
- No se ha documentado soporte de tool calling, function calling ni comportamiento agéntico.
- No se ha documentado capacidad multilingüe más allá del posible árabe; el autor no especifica idiomas.
- No se ha documentado modo de razonamiento, visión ni audio más allá del ASR estándar.

## Casos de uso

- Transcripción de recitación coránica: el modelo puede convertir audio de recitadores en texto árabe, útil para plataformas de contenido religioso que necesiten subtítulos o índices de versículos.
- Indexación y búsqueda de archivos de audio: al transcribir recitaciones se pueden generar índices textuales que permitan búsquedas por sura, aleya o fragmento.
- Aplicaciones educativas de memorización (hifz): transcripción de la recitación del estudiante para comparación automática con el texto de referencia, aunque requeriría un pipeline de alineamiento adicional.
- Subtitulado automático de conferencias o sermones en árabe: el modelo puede generar transcripciones base que un humano revise después.
- Procesamiento por lotes en CPU: al estar en formato ONNX, puede desplegarse en servidores sin GPU para transcripciones diferidas de archivos de audio.
- Integración en aplicaciones móviles o de escritorio: ONNX Runtime tiene soporte en múltiples plataformas, lo que facilita empaquetar el modelo en apps offline de transcripción.
- Generación de datasets de audio-texto: útil para crear corpus alineados de recitación que alimenten otros modelos de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (244 M de parámetros × 4 bytes) más overhead de activaciones, típicamente 2-3 GB en total.
- VRAM estimada en fp16: alrededor de 0,5 GB de pesos, con overhead total de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen amplio. En A100/H100 el modelo está infrautilizado.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en iGPU con suficiente memoria compartida.
- Despliegue: ONNX Runtime (CPU y GPU), con posibilidad de usar optimizaciones de grafo; también puede convertirse a otros runtimes (TensorRT, OpenVINO) si el autor no ha bloqueado la conversión.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de si se ejecuta en CPU o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| adel203047/whisper-small-ar-quran-onnx | ~244 M | 30 s | No disponible (presumiblemente árabe) | Apache 2.0 | ONNX |
| openai/whisper-small | ~244 M | 30 s | Multilingüe (99 idiomas) | Apache 2.0 | PyTorch safetensors |
| openai/whisper-base | ~74 M | 30 s | Multilingüe | Apache 2.0 | PyTorch safetensors |
| openai/whisper-medium | ~769 M | 30 s | Multilingüe | Apache 2.0 | PyTorch safetensors |

La comparación directa con `openai/whisper-small` es la más relevante: misma arquitectura y tamaño, pero el modelo de OpenAI está en PyTorch y tiene documentación completa, mientras que esta variante está en ONNX y carece de documentación sobre su ajuste fino. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no hay información sobre el dataset de ajuste fino, el proceso de entrenamiento ni los idiomas exactos soportados.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- Riesgo de alucinación inherente a Whisper: el modelo puede generar texto plausible que no corresponde al audio, especialmente en pasajes silenciosos o con ruido.
- La especialización en recitación coránica, si existe, puede degradar el rendimiento en árabe conversacional o en otros dialectos.
- Limitación de 30 segundos por segmento: audios más largos requieren segmentación previa y pueden perder coherencia entre fragmentos.
- No se especifica la versión de opset ONNX ni si el grafo está optimizado; la compatibilidad con distintas versiones de ONNX Runtime no está garantizada.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado de Whisper conviene verificar que el autor haya cumplido las condiciones de la licencia original (que también es Apache 2.0, por lo que no hay conflicto conocido).
- Ausencia de evaluación: no hay métricas de WER (word error rate) publicadas, por lo que no se puede recomendar para producción sin una validación empírica previa.

## Enlaces

- Hugging Face: https://huggingface.co/adel203047/whisper-small-ar-quran-onnx
- Modelo base Whisper Small de OpenAI: https://huggingface.co/openai/whisper-small
- Repositorio oficial de Whisper: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Documentación de ONNX Runtime: https://onnxruntime.ai/docs/
