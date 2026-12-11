# flowmind-app/voxlingua107-ecapa-onnx

## Resumen

voxlingua107-ecapa-onnx es una copia en formato ONNX del modelo de identificacion de idioma hablado SpeechBrain VoxLingua107 ECAPA-TDNN (speechbrain/lang-id-voxlingua107-ecapa), publicada por el usuario flowmind-app para que su aplicacion FlowMind no dependa de repositorios de terceros. No se trata de un modelo entrenado desde cero por flowmind-app: es un espejo de una revision concreta (`3b2760ebce584c5f2af0872e8b8b1e39b612bd91`) del repositorio aoiandroid/SpeechBrain-coreml, segun indica la propia model card.

El modelo resuelve la tarea de deteccion de idioma a partir de audio (spoken-language identification), es decir, clasificar en que idioma se esta hablando en un fragmento de voz. La arquitectura de origen es ECAPA-TDNN, una red neuronal convolucional con atencion estadistica sobre embeddings de hablante, adaptada aqui a clasificacion de idioma. El uso declarado por el autor es la deteccion de idioma entre lenguas indias dentro de la app FlowMind (engine model id `langid-indic`).

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, un tamano de 0,1 GB y no incluye informacion sobre el pipeline, los idiomas exactos soportados ni los resultados de evaluacion. Es util como artefacto de despliegue ONNX de un modelo conocido, pero no aporta mejoras ni innovaciones respecto al modelo original de SpeechBrain.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red convolucional con atencion estadistica), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto; ventana de entrada no documentada) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documenta si hay versiones cuantizadas) |
| Idiomas soportados | no disponible en la ficha; el autor indica uso para lenguas indias, el modelo original VoxLingua107 cubre 107 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Pipeline declarado | no disponible |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura de origen es ECAPA-TDNN (Emphasized Channel Attention, Propagation and Aggregation Time Delay Neural Network), un modelo de embeddings de voz basado en capas convolucionales 1D con atencion por canales y agregacion estadistica. En el modelo original de SpeechBrain se entrena sobre VoxLingua107, un corpus de audio de habla con etiquetas de idioma para 107 lenguas, y produce una distribucion de probabilidad sobre los idiomas posibles.

En esta publicacion no se aporta informacion sobre el proceso de entrenamiento: no se documentan el numero de horas de audio, la composicion del dataset, ni si hubo ajuste fino o destilacion. Tampoco se especifica el proceso de exportacion a ONNX (opset, forma de entrada, preprocesado de features como MFCC o filtros mel). La model card solo indica que los ficheros son identicos a los del repositorio fuente y que la licencia es la del original (apache-2.0).

## Capacidades

- Deteccion de idioma hablado a partir de audio: clasifica el idioma de un fragmento de voz.
- Uso previsto por el autor: identificacion entre lenguas indias en el motor `langid-indic` de la app FlowMind.
- Ejecucion via ONNX Runtime, lo que permite despliegue en entornos sin PyTorch.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni de agentes.
- No se documenta thinking mode ni etiquetas think.
- Capacidades multilingues: el modelo original VoxLingua107 cubre 107 idiomas, pero esta copia no enumera que subconjunto esta realmente operativo.

## Casos de uso

- Enrutamiento de llamadas en atencion al cliente: detectar el idioma del cliente al inicio de la llamada para dirigirla al agente o al flujo IVR adecuado, usando la salida de probabilidad del clasificador.
- Moderacion y analitica de audio: etiquetar automaticamente grabaciones por idioma para organizar un corpus o filtrar contenido por lengua antes de transcribirlo.
- Preprocesado de pipelines ASR: seleccionar el modelo de reconocimiento de voz correcto segun el idioma detectado, evitando ejecutar un unico modelo multilingue pesado.
- Subtitulado y traduccion automatica: identificar el idioma de origen de un video para elegir el par de traduccion y el modelo de subtitulos.
- Investigacion linguistica y sociolinguistica: cuantificar la presencia de distintas lenguas en un conjunto de grabaciones de campo.
- Despliegue en aplicaciones moviles o edge: al estar en ONNX, puede integrarse en apps que ya usan ONNX Runtime sin anadir la dependencia de PyTorch ni de SpeechBrain.
- Verificacion de calidad de datos: detectar grabaciones etiquetadas con un idioma incorrecto en un dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1 ni comparaciones con otros modelos de identificacion de idioma.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso menos de 1 GB de VRAM en FP32).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es pequeno y no requiere A100 ni H100. Una RTX 3060 o incluso CPU es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en apps moviles y de escritorio; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud del audio de entrada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flowmind-app/voxlingua107-ecapa-onnx | ECAPA-TDNN (ONNX) | no disponible (original: 107) | ONNX | apache-2.0 | Hugging Face, 0 descargas |
| speechbrain/lang-id-voxlingua107-ecapa | ECAPA-TDNN | 107 | PyTorch (SpeechBrain) | apache-2.0 | Hugging Face, modelo original |
| aoiandroid/SpeechBrain-coreml | ECAPA-TDNN | no disponible | CoreML | apache-2.0 | Hugging Face, repositorio fuente de la copia |

La comparativa se limita a las variantes del mismo modelo, ya que la informacion disponible no permite comparar con alternativas de otros autores (por ejemplo, modelos de identificacion de idioma de Whisper o de VoxLingua). No se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es una copia, no un modelo original: cualquier error o limitacion del modelo fuente se hereda sin cambios.
- No se documentan los idiomas exactos cubiertos por esta exportacion; el uso declarado es solo para lenguas indias, lo que sugiere un subconjunto del VoxLingua107 original.
- No hay informacion sobre el preprocesado de audio requerido (sample rate, extraccion de features), lo que puede provocar resultados incorrectos si se usa sin replicar el pipeline de SpeechBrain.
- Riesgo de confusion entre idiomas cercanos o en fragmentos de audio cortos, ruidosos o con acentos marcados; no hay metricas publicadas para cuantificarlo.
- Alucinacion no aplica en el sentido de generacion de texto, pero si puede asignar un idioma con alta confianza de forma erronea.
- Licencia apache-2.0: permite uso comercial, pero se recomienda verificar la licencia del modelo original y del repositorio fuente antes de redistribuirlo.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad, sin issues ni mantenimiento documentado.
- No se especifica la version de ONNX Runtime ni el opset, lo que puede causar incompatibilidades en entornos con versiones antiguas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/voxlingua107-ecapa-onnx
- Repositorio fuente de la copia: https://huggingface.co/aoiandroid/SpeechBrain-coreml
- Modelo original de SpeechBrain: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
