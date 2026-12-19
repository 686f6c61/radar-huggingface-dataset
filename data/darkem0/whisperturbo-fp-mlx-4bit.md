# darkem0/whisperturbo-fp-mlx-4bit

## Resumen

WhisperTurbo-FP MLX 4-bit es una conversión cuantizada del checkpoint WhisperTurbo-FP V48-MB (modelo base `darkem0/whisperturbo-fp`), orientada a reconocimiento automático del habla (ASR) en turco. El artefacto ha sido generado por el usuario darkem0 mediante cuantización afín de 4 bits con tamaño de grupo 64 sobre el formato MLX, pensado para ejecutarse en Apple Silicon con la librería `mlx-whisper`.

El modelo deriva de la familia Whisper de OpenAI, reentrenada o ajustada específicamente para turco (`language: tr`), y se distribuye bajo licencia Apache 2.0. Su relevancia radica en ofrecer una variante de bajo peso (el repositorio ocupa aproximadamente 0,5 GB) que permite transcripción local en equipos Mac sin GPU dedicada, aunque el propio autor advierte de que la precisión de transcripción del artefacto convertido y el rendimiento en tiempo de ejecución en Apple Silicon no han sido verificados.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), convertido a formato MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la ficha) |
| Tipos de cuantizacion | MLX affine 4 bits, group size 64 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (Safetensors con cuantización afín de 4 bits) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint WhisperTurbo-FP V48-MB, que a su vez se basa en la arquitectura Whisper de OpenAI: un encoder-decoder transformer diseñado para transcripción de audio a texto. La conversión a MLX se realizó con las herramientas de `mlx-examples/whisper` y aplica cuantización afín de 4 bits con group size 64, lo que reduce el tamaño del artefacto hasta aproximadamente 0,5 GB en el repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. El autor indica que las puntuaciones de benchmark publicadas en la model card del modelo padre corresponden a su configuración original en Transformers, no a esta conversión MLX. Tampoco se ha verificado la precisión de transcripción del artefacto cuantizado ni el rendimiento en Apple Silicon.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco, con salida de texto a partir de audio.
- Transcripción de ficheros de audio mediante la CLI de `mlx-whisper` (por ejemplo, `mlx_whisper recording.wav --model darkem0/whisperturbo-fp-mlx-4bit --language tr`).
- Ejecución local en Apple Silicon gracias al backend MLX.
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento.
- Capacidad multilingüe: limitada al turco según el campo `language: tr`; no se declaran otros idiomas.

## Casos de uso

- Transcripción local de reuniones en turco en equipos Mac: el modelo puede procesar grabaciones mediante `mlx-whisper` sin conexión a servicios en la nube, aprovechando el tamaño reducido del artefacto (0,5 GB) para ejecutarse en portátiles Apple Silicon.
- Subtitulado de vídeo en turco: integrable en pipelines de postproducción que necesiten generar pistas de subtítulos a partir de audio, siempre que se valide previamente la precisión del artefacto cuantizado.
- Prototipado de aplicaciones de voz en macOS/iOS: útil para desarrolladores que quieran probar ASR en turco en local antes de decidir un despliegue en producción con el modelo padre en Transformers.
- Investigación sobre cuantización de modelos ASR: el artefacto sirve como caso de estudio para medir el impacto de la cuantización afín de 4 bits (group size 64) en la precisión de transcripción frente al checkpoint original.
- Transcripción de notas de voz en flujos personales: uso en scripts locales que conviertan ficheros WAV en texto para indexación o búsqueda.
- Evaluación comparativa de backends: permite comparar el rendimiento de MLX frente a las exportaciones ONNX móviles del mismo modelo base (disponibles en el repositorio principal) en entornos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que las puntuaciones del modelo padre corresponden a su configuración original en Transformers y que la precisión del artefacto convertido y el rendimiento en Apple Silicon no han sido verificados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,5 GB en disco, lo que sugiere un consumo de memoria reducido en inferencia.
- GPU recomendadas: Apple Silicon (chips M1, M2, M3 y superiores) con soporte MLX; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU consumer: sí, en equipos Apple Silicon; no se especifican modelos concretos ni cantidades de memoria unificada.
- Opciones de despliegue: `mlx-whisper` (librería oficial para ejecutar el modelo); para otros backends existen exportaciones ONNX móviles del modelo padre en el repositorio principal.
- Latencia y throughput: no disponibles; el autor no ha publicado mediciones en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darkem0/whisperturbo-fp-mlx-4bit | no disponible | no disponible | no verificado | Apache 2.0 | Hugging Face (MLX) |
| darkem0/whisperturbo-fp (modelo padre) | no disponible | no disponible | benchmarks en la card del padre (configuración Transformers) | Apache 2.0 | Hugging Face (Safetensors) |
| darkem0/whisperturbo-fp-onnx | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX) |

No se dispone de datos suficientes para comparar con otras alternativas de ASR en turco (por ejemplo, variantes de Whisper de OpenAI u otros modelos multilingües), ya que la información proporcionada no incluye sus especificaciones ni resultados.

## Limitaciones y advertencias

- La precisión de transcripción del artefacto cuantizado no ha sido verificada por el autor; la cuantización de 4 bits puede degradar la calidad respecto al checkpoint original.
- El rendimiento en tiempo de ejecución en Apple Silicon no está medido ni documentado.
- Los benchmarks del modelo padre no son aplicables directamente a esta conversión MLX.
- El modelo está orientado exclusivamente al turco; no se declara soporte para otros idiomas.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación, aunque como todo modelo ASR puede producir transcripciones erróneas en audio ruidoso o con acentos no representados en el entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversión de un modelo derivado de Whisper conviene revisar las condiciones del modelo base original.
- El número de descargas (32) y likes (0) indica un artefacto con muy poca validación comunitaria; se recomienda evaluar antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkem0/whisperturbo-fp-mlx-4bit
- Modelo padre: https://huggingface.co/darkem0/whisperturbo-fp
- Checkpoint V48-MB del modelo padre: https://huggingface.co/darkem0/whisperturbo-fp/tree/74046a0428a094f5d4e7277f554da154ed7b2506
- Exportación ONNX móvil: https://huggingface.co/darkem0/whisperturbo-fp-onnx
- Ficheros ONNX móviles en el repositorio principal: https://huggingface.co/darkem0/whisperturbo-fp/tree/main/formats/onnx-mobile
- Herramientas de conversión MLX para Whisper: https://github.com/ml-explore/mlx-examples/tree/796f5b53cab69a3d48a44233ce21aae889e94a08/whisper
