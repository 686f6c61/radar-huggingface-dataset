# darkem0/whisperturbo-fp-ct2-float32-runtime

## Resumen

WhisperTurbo-FP V48-MB es un modelo de reconocimiento automático del habla (ASR) especializado en turco, derivado de la familia Whisper y publicado por el usuario darkem0. Esta ficha concreta corresponde a la variante de runtime en CTranslate2 con cómputo float32 sobre CPU, pensada para ejecutar el modelo en equipos sin GPU manteniendo la precisión del checkpoint original.

Es importante entender qué es y qué no es este repositorio: no se trata de una conversión a pesos FP32, sino de la configuración de ejecución en modo `compute_type="float32"` aplicada sobre los pesos ya convertidos a CTranslate2 FP16 del modelo base. El autor lo indica explícitamente: convertir un checkpoint FP16 a FP32 no recupera precisión que no está presente en el origen. Por tanto, este repositorio documenta y valida el modo de cómputo en CPU, y los pesos descargables residen en el repositorio principal `darkem0/whisperturbo-fp`.

La relevancia de esta variante es práctica: permite desplegar ASR en turco en servidores CPU-only, contenedores sin acceso a GPU o entornos de borde, con la API de `faster-whisper` y sin dependencias de CUDA. El modelo está orientado a un único idioma (turco) y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), ejecutado mediante CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la informacion) |
| Tipos de cuantizacion | float32 (modo de computo en CPU sobre pesos CT2 FP16); variantes publicadas: FP16, INT8+FP16, INT8 CPU |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (CT2); checkpoint base en safetensors/FP16 segun el repositorio principal |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper, un transformer encoder-decoder diseñado para transcripción de audio a texto, aquí especializado en turco mediante ajuste fino sobre el checkpoint base `darkem0/whisperturbo-fp`. El repositorio actual no contiene pesos nuevos: expone la configuración de ejecución en CTranslate2 con `compute_type="float32"` sobre los pesos CT2 FP16 ya convertidos, de modo que el cómputo se realiza en precisión float32 en CPU aunque los pesos almacenados provengan de FP16.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá de la conversión a CTranslate2 y la validación del modo CPU float32. El autor remite al repositorio principal para los detalles del modelo base.

## Capacidades

- Reconocimiento automático del habla en turco (transcripción de audio a texto).
- Ejecución en CPU con cómputo float32 mediante `faster-whisper` y CTranslate2.
- API estándar de `WhisperModel.transcribe` con selección explícita de idioma (`language="tr"`).
- Compatibilidad con el ecosistema CTranslate2, lo que facilita el despliegue en entornos sin GPU.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción ASR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas en turco en servidores CPU-only: el modelo puede procesar audio por segmentos con `faster-whisper`, lo que permite desplegarlo en infraestructura sin GPU y con coste predecible.
- Subtitulado automático de contenido audiovisual en turco: la salida por segmentos con marcas temporales de Whisper facilita generar subtítulos sincronizados en pipelines de postproducción.
- Atención al cliente con transcripción de llamadas: integrado en un sistema de telefonía, transcribe conversaciones en turco para su posterior análisis, búsqueda o cumplimiento normativo.
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones para construir índices de texto buscable en archivos corporativos o periodísticos.
- Entornos de borde o contenedores sin CUDA: al ejecutarse en CPU con CTranslate2, encaja en dispositivos con recursos limitados donde no hay GPU disponible.
- Prototipado y validación de precisión: este repositorio sirve para comparar el modo float32 en CPU frente a las variantes INT8/FP16 publicadas por el mismo autor, evaluando el compromiso entre precisión y velocidad.
- Accesibilidad: generación de transcripciones en turco para contenido educativo o institucional dirigido a personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en esta variante, ya que está diseñada para ejecución en CPU.
- GPU recomendadas: no requerida; el modo documentado es CPU con `compute_type="float32"`.
- Cabe en consumer GPU: no aplica a esta variante; para GPU existen las variantes CT2 FP16 e INT8+FP16 del mismo modelo.
- Opciones de despliegue: `faster-whisper` con CTranslate2 (ejemplo oficial en la model card); otras variantes del mismo autor cubren FP16, INT8+FP16 e INT8 CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhisperTurbo-FP CT2 float32 (este) | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (repositorio de runtime) |
| WhisperTurbo-FP CT2 FP16 | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| WhisperTurbo-FP CT2 INT8 CPU | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Whisper original (OpenAI) | variable segun tamano | ventana de audio de Whisper | benchmarks publicados por OpenAI | MIT | Hugging Face / OpenAI |

La comparativa se limita a las variantes del mismo modelo publicadas por el autor y a la familia Whisper original; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos FP32 reales: es una configuración de cómputo float32 sobre pesos CT2 FP16, por lo que no mejora la precisión respecto al checkpoint FP16 de origen.
- El modelo está especializado únicamente en turco; no se garantiza un rendimiento adecuado en otros idiomas.
- No se han publicado benchmarks ni métricas de calidad (WER, etc.) en la información disponible, lo que dificulta evaluar su precisión frente a alternativas.
- Riesgo de alucinación propio de los modelos Whisper en segmentos de audio con ruido, silencios o habla no turca.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo reciente y poco validado por la comunidad.
- Para producción en GPU conviene evaluar las variantes FP16 o INT8+FP16 del mismo autor en lugar de esta variante CPU.

## Enlaces

- Repositorio de este runtime: https://huggingface.co/darkem0/whisperturbo-fp-ct2-float32-runtime
- Modelo principal y pesos descargables: https://huggingface.co/darkem0/whisperturbo-fp
- Pesos CTranslate2 FP16: https://huggingface.co/darkem0/whisperturbo-fp/tree/main/formats/ct2-fp16
- Variante CT2 FP16: https://huggingface.co/darkem0/whisperturbo-fp-ct2-fp16
- Variante CT2 INT8 + FP16: https://huggingface.co/darkem0/whisperturbo-fp-ct2-int8-float16
- Variante CT2 INT8 CPU: https://huggingface.co/darkem0/whisperturbo-fp-ct2-int8
