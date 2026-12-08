# chrissmartin/redimnet2-plus-onnx

## Resumen

ReDimNet2+ (ONNX) es la exportación al formato ONNX del modelo de embeddings de locutor `lab260/redimnet2-plus`, desarrollado por el equipo LAB260. El modelo original es una red neuronal de 12,3 millones de parámetros diseñada para extraer representaciones vectoriales (embeddings) de locutor robustas frente a cambios de códec (Opus, AMR, MP3, entre otros), ruido y reverberación. Este repositorio, mantenido por chrissmartin, no modifica los pesos ni las salidas del modelo original: solo cambia el formato de distribución.

La relevancia de esta conversión radica en que elimina la dependencia de PyTorch para la inferencia. El grafo ONNX incluye el frontend log-Mel completo, de modo que acepta directamente formas de onda de audio en bruto y devuelve un vector de 192 dimensiones. Esto simplifica el despliegue en entornos de producción donde ONNX Runtime o CoreML resultan más ligeros o están mejor integrados que el stack de PyTorch.

El modelo resuelve tareas de verificación de locutor, reconocimiento de locutor y diarización, y su tamaño reducido (49 MB en fp32) lo hace adecuado para despliegues en CPU, dispositivos edge y pipelines de procesamiento de audio a gran escala. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (red de embeddings de locutor con frontend log-Mel integrado) |
| Parametros totales | 12,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de longitud arbitraria; se recomiendan ventanas de al menos 2 s de habla) |
| Tipos de cuantizacion | solo float32 en este repositorio (opset 17) |
| Idiomas soportados | no disponible (independiente del idioma; modela características de locutor) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`redimnet2-plus.onnx`, 49 MB, fp32, opset 17) |

## Arquitectura y entrenamiento

El modelo base es ReDimNet2+, una evolución de ReDimNet2 (MIT) orientada a la verificación de locutor bajo cambios de canal y códec. La arquitectura es una red neuronal profunda que opera sobre representaciones log-Mel calculadas internamente: el grafo ONNX incluye tanto el frontend TF Mel-bank como el encoder ReDimNet2. La salida es un embedding de 192 dimensiones sin normalizar, pensado para compararse mediante similitud coseno tras aplicar normalización L2. La cabeza clasificadora usada solo en entrenamiento no se incluye en la exportación.

El entrenamiento del modelo original emplea datos de VoxCeleb, VoxBlink2, CN-Celeb y otros corpus, con el objetivo explícito de robustez frente a códecs de compresión, ruido y reverberación. La exportación a ONNX se realizó con el script oficial `benchmarking/onnx_conversion/export_redimnet2_to_onnx.py` del repositorio `lab260ru/redimnet2-plus`, partiendo de `pytorch_model_fsdp.bin`, con precisión fp32 y configuración `--model_name b6` sobre PyTorch 2.15 en CPU. La conversión sustituye los bloques de ponderación de características por acumulación secuencial, lo que afecta al uso de memoria pero no a los resultados. La verificación frente a PyTorch sobre dos entradas de 6 segundos en CPU reporta una diferencia absoluta máxima de 1,4e-5, RMSE de 3,7e-6 y similitud coseno media de 1,0.

## Capacidades

- Extracción de embeddings de locutor de 192 dimensiones a partir de audio mono a 16 kHz.
- Verificación de locutor (misma persona o no) mediante similitud coseno entre embeddings.
- Reconocimiento de locutor (identificación de hablantes registrados en una base de embeddings).
- Diarización de hablantes (segmentación y agrupación de turnos de habla) mediante embeddings por ventana.
- Robustez frente a códecs de compresión (Opus, AMR, MP3 y otros), ruido y reverberación.
- Procesamiento de audio de longitud arbitraria: el grafo acepta cualquier número de muestras y gestiona internamente el frontend log-Mel.
- Inferencia sin PyTorch, sobre ONNX Runtime (CPU) o CoreML.
- No soporta tool calling, agentes ni razonamiento multi-step: es un modelo de clasificación de audio, no un modelo generativo.

## Casos de uso

- Verificación biométrica de locutor: comparar el embedding de una muestra de voz con el de un usuario registrado mediante similitud coseno, con umbral calibrado. El tamaño de 12,3 M parámetros y la ejecución en CPU permiten validación en tiempo real en servidores modestos.
- Diarización de reuniones y transcripciones: dividir un audio largo en ventanas de pocos segundos, calcular embeddings, normalizarlos y agruparlos por similitud para atribuir cada turno a un hablante. La robustez frente a códecs es clave cuando el audio proviene de videollamadas comprimidas.
- Control de acceso por voz en dispositivos edge: el modelo ONNX de 49 MB se ejecuta en CoreML o en CPU sin GPU, lo que permite integrarlo en aplicaciones de autenticación local sin enviar audio a la nube.
- Indexación y búsqueda de archivos de audio: generar embeddings de locutor para cada fragmento de un archivo de medios y construir un índice vectorial que permita buscar «todas las intervenciones de esta persona» en un archivo histórico.
- Moderación y análisis de contenido audiovisual: detectar la presencia de un locutor concreto en emisiones, pódcast o material subido por usuarios, comparando embeddings contra una lista de referencia.
- Preprocesado para pipelines de ASR: etiquetar hablantes antes de la transcripción para producir transcripciones con atribución de turnos, aprovechando que el modelo no depende de PyTorch y puede convivir con otros componentes ONNX en el mismo servicio.
- Investigación en biometría de voz: servir como extractor de características ligero y reproducible para experimentos de verificación de locutor, con una diferencia frente a PyTorch inferior a 1,5e-5 en valor absoluto.

## Benchmarks y rendimiento

Los datos de precisión provienen de la model card del modelo original (ventanas aleatorias de 4 segundos, puntuación coseno, VoxCeleb1; EER en %, menor es mejor). La exportación ONNX reproduce estas salidas dentro del error de coma flotante.

| Sistema | Vox1-O | Vox1-E | Vox1-H |
|---|---:|---:|---:|
| WeSpeaker CAM++ | 0,787 | 0,928 | 1,824 |
| ReDimNet2+ LMFT | 0,351 | 0,523 | 1,055 |

No se han publicado en la información disponible datos de latencia o throughput para la versión ONNX.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 49 MB en fp32 y se ejecuta en CPU.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU compatible con ONNX Runtime (CUDA EP) o CoreML puede acelerar el procesamiento por lotes.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML), integración en servicios Python mediante `onnxruntime`, o en Rust mediante el crate `ort` 2.x.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo procesa ventanas de audio de al menos 2 segundos; para audio largo se recomienda embeber ventanas de pocos segundos y promediar los vectores normalizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | EER Vox1-O | Licencia | Formato |
|---|---|---|---|---|---|
| ReDimNet2+ (ONNX, este repo) | 12,3 M | longitud arbitraria (ventanas >= 2 s) | 0,351 | Apache 2.0 | ONNX fp32 |
| WeSpeaker CAM++ | no disponible | no disponible | 0,787 | no disponible | PyTorch |
| ReDimNet2 (base) | no disponible | no disponible | no disponible | MIT | PyTorch |

La comparación con WeSpeaker CAM++ procede de la model card del modelo original y muestra una EER aproximadamente la mitad en las tres condiciones de VoxCeleb1. No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: no está afiliada ni respaldada por los autores originales (LAB260).
- Solo se distribuye en fp32; no hay versiones cuantizadas en este repositorio, lo que limita la reducción de tamaño para despliegues muy restringidos.
- El embedding de salida no está normalizado: es obligatorio aplicar normalización L2 antes de calcular similitud coseno; omitirla produce comparaciones incorrectas.
- Se recomienda usar al menos 2 segundos de habla de un único locutor por ventana; ventanas más cortas degradan la calidad del embedding.
- Los datos de entrenamiento (VoxCeleb, VoxBlink2, CN-Celeb y otros) tienen sus propios términos de uso, que deben revisarse por separado de la licencia Apache 2.0 de los pesos.
- Riesgo de sesgo: el rendimiento puede degradarse en locutores y condiciones acústicas poco representadas en los corpus de entrenamiento; no se han publicado análisis de sesgo en la información disponible.
- No es un modelo generativo: no produce texto ni razonamiento, por lo que no aplican riesgos de alucinación de contenido, pero sí posibles falsos positivos o negativos en la verificación de locutor según el umbral elegido.
- El uso en autenticación biométrica conlleva obligaciones legales y de privacidad (consentimiento, protección de datos biométricos) que deben evaluarse antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chrissmartin/redimnet2-plus-onnx
- Modelo original: https://huggingface.co/lab260/redimnet2-plus
- Código del modelo original: https://github.com/lab260ru/redimnet2-plus
- ReDimNet2 (base, MIT): https://github.com/PalabraAI/redimnet2
- Crate `ort` para Rust: https://crates.io/crates/ort
