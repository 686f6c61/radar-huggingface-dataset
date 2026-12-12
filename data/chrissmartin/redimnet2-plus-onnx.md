# chrissmartin/redimnet2-plus-onnx

## Resumen

ReDimNet2+ (ONNX) es la exportación al formato ONNX del modelo de embeddings de hablante `lab260/redimnet2-plus`, desarrollado por el grupo LAB260. Se trata de un modelo de verificación e identificación de hablante que convierte una señal de audio mono a 16 kHz en un vector de 192 dimensiones que representa la identidad vocal. Su principal valor es la robustez frente a códecs de compresión (Opus, AMR, MP3 y otros), ruido y reverberación, un escenario habitual en audio telefónico y grabaciones reales.

La arquitectura subyacente es ReDimNet2, una red neuronal convolucional con bloques de dimensiones reducidas y mecanismos de atención, con 12,3 millones de parámetros. El modelo original fue entrenado sobre corpus como VoxCeleb, VoxBlink2 y CN-Celeb. Esta versión concreta no modifica pesos ni salidas: solo cambia el formato a ONNX (opset 17, float32, 49 MB), lo que permite ejecutarlo con ONNX Runtime en CPU o CoreML sin dependencia de PyTorch.

Es relevante porque ofrece un pipeline completo audio → embedding dentro del grafo (incluye el frontend log-Mel), con una precisión reportada por los autores claramente superior a WeSpeaker CAM++ en VoxCeleb1, y con un coste computacional bajo que lo hace apto para despliegue en entornos sin GPU. La conversión es no oficial y no está respaldada por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (CNN con bloques de atención y dimensiones reducidas) |
| Parametros totales | 12,3 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de longitud arbitraria; se recomiendan ventanas de al menos 2 s) |
| Tipos de cuantizacion | no disponible (el artefacto publicado es float32; el modelo base figura como quantized en los tags de Hugging Face) |
| Idiomas soportados | no disponible (independiente del idioma; modela identidad vocal) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17, float32, 49 MB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional ReDimNet2 con 12,3 millones de parámetros que procesa la forma de onda directamente: el frontend de banco de filtros Mel (TF Mel-bank) está integrado en el grafo ONNX, de modo que la entrada es la señal de audio cruda y la salida es directamente el embedding de 192 dimensiones. Durante la exportación, los bloques de ponderación de características se reescribieron como acumulación secuencial, lo que altera el uso de memoria pero no los resultados. La cabeza clasificadora usada solo en entrenamiento no se incluye en el export.

El entrenamiento original se realizó sobre corpus de verificación de hablante como VoxCeleb, VoxBlink2 y CN-Celeb, con el objetivo explícito de robustez frente a cambios de canal y códec. La model card no detalla el número de tokens ni la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a este tipo de modelo). La validación de la conversión frente a PyTorch sobre el mismo checkpoint, con dos entradas de 6 segundos en CPU, arroja una diferencia absoluta máxima de 1,4e-5, RMSE de 3,7e-6 y similitud coseno media de 1,0.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio mono a 16 kHz.
- Verificación de hablante mediante similitud coseno entre embeddings (los vectores no vienen normalizados; hay que aplicar normalización L2).
- Identificación de hablante comparando el embedding contra una galería de referencia.
- Diarización de hablantes mediante segmentación en ventanas y agrupamiento de embeddings.
- Robustez frente a códecs de compresión (Opus, AMR, MP3 y otros), ruido y reverberación.
- Procesamiento de audio de longitud arbitraria; para audios largos se recomienda promediar los vectores normalizados de ventanas de pocos segundos.
- Ejecución en ONNX Runtime sobre CPU o CoreML, sin necesidad de PyTorch.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo puramente discriminativo de representación.

## Casos de uso

- Verificación biométrica de voz: comparar el embedding de una locución entrante con el perfil registrado del usuario mediante similitud coseno, con umbral calibrado por el operador. La robustez a códecs lo hace adecuado para canales telefónicos y VoIP.
- Diarización de reuniones y transcripciones: segmentar el audio en ventanas de pocos segundos, extraer un embedding por ventana y agrupar por similitud para etiquetar quién habla en cada tramo.
- Indexación y búsqueda por hablante en archivos de audio: generar embeddings de todos los fragmentos de un archivo y buscar coincidencias contra una base de voces conocidas.
- Control de acceso y autenticación en aplicaciones móviles: ejecución en CoreML o CPU permite verificación local sin enviar audio a la nube, reduciendo exposición de datos biométricos.
- Análisis forense de grabaciones: comparar voces de distintas fuentes (llamadas, mensajes de voz, vídeos) tolerando diferencias de compresión y canal.
- Monitorización de calidad en centros de atención: verificar que el agente asignado coincide con la voz registrada o detectar múltiples hablantes en una llamada.
- Preprocesado para pipelines de ASR: separar hablantes antes de transcribir reuniones o podcasts, mejorando la atribución de turnos.

## Benchmarks y rendimiento

Resultados reportados por los autores del modelo original (ventanas aleatorias de 4 segundos, puntuación por coseno, VoxCeleb1; EER en porcentaje, menor es mejor):

| Sistema | Vox1-O | Vox1-E | Vox1-H |
|---|---:|---:|---:|
| WeSpeaker CAM++ | 0,787 | 0,928 | 1,824 |
| ReDimNet2+ LMFT | 0,351 | 0,523 | 1,055 |

Estos números corresponden al modelo PyTorch original; la exportación ONNX reproduce sus salidas dentro del error de coma flotante (diferencia absoluta máxima de 1,4e-5).

## Requisitos de hardware

- VRAM estimada: el artefacto ONNX ocupa 49 MB en float32; la inferencia cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. Cualquier GPU con soporte de ONNX Runtime (RTX 4090, A100, H100) acelera el procesamiento por lotes, aunque el modelo es pequeño y la ganancia dependerá del pipeline de audio.
- Cabe en cualquier GPU consumer y en dispositivos móviles vía CoreML.
- Opciones de despliegue: ONNX Runtime (CPU o CoreML), integración en Rust mediante el crate `ort` 2.x, y cualquier runtime compatible con ONNX (por ejemplo, servidores de inferencia ONNX). No requiere PyTorch.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible. El tamaño reducido del modelo y la inclusión del frontend en el grafo sugieren latencias bajas en CPU, pero no hay datos verificables.

## Comparativa con modelos similares

| Modelo | Parámetros | Embedding | Vox1-O (EER %) | Licencia | Formato |
|---|---|---:|---:|---|---|
| ReDimNet2+ (este) | 12,3 M | 192 | 0,351 | Apache 2.0 | ONNX |
| WeSpeaker CAM++ | no disponible | no disponible | 0,787 | no disponible | PyTorch/ONNX |
| ReDimNet2 (base) | no disponible | no disponible | no disponible | MIT | PyTorch |

La comparación con WeSpeaker CAM++ procede de la model card del modelo original y usa las mismas condiciones de evaluación. No se dispone de datos comparativos adicionales con otros modelos de embeddings de hablante en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por los autores originales (LAB260).
- Los embeddings no están normalizados; es imprescindible aplicar normalización L2 antes de calcular similitud coseno.
- Se recomienda al menos 2 segundos de habla de un único hablante por ventana; fragmentos más cortos o con varios hablantes degradan la calidad del embedding.
- Riesgo de sesgo según la composición del corpus de entrenamiento (VoxCeleb, VoxBlink2, CN-Celeb): el rendimiento puede variar entre idiomas, acentos, edades y géneros no representados suficientemente.
- El modelo es discriminativo: no genera texto ni razona, por lo que cualquier uso generativo es inadecuado.
- Los datos de entrenamiento tienen sus propias condiciones de uso; deben revisarse para aplicaciones comerciales, aunque los pesos se distribuyen bajo Apache 2.0.
- El uso de verificación biométrica está sujeto a normativa de protección de datos (por ejemplo, RGPD) y requiere consentimiento y medidas de seguridad adecuadas.
- No se han publicado cifras de latencia ni de throughput para esta exportación concreta.
- La fecha de creación del repositorio (2026-12-08) y la referencia bibliográfica a ICASSP 2027 indican que el modelo es reciente; la validación externa independiente es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrissmartin/redimnet2-plus-onnx
- Modelo base: https://huggingface.co/lab260/redimnet2-plus
- Repositorio de código del modelo base: https://github.com/lab260ru/redimnet2-plus
- ReDimNet2 original: https://github.com/PalabraAI/redimnet2
- Crate `ort` para Rust: https://crates.io/crates/ort
