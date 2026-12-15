# NavaIO2026/voxlingua107-ecapa-onnx

## Resumen

`NavaIO2026/voxlingua107-ecapa-onnx` es una exportación a formato ONNX del modelo `speechbrain/lang-id-voxlingua107-ecapa`, desarrollado originalmente por el equipo de SpeechBrain. Se trata de un clasificador de audio especializado en identificación de idioma hablado (spoken language identification) que reconoce 107 idiomas a partir de muestras de audio de 16 kHz en mono. El modelo se usa en la aplicación Nava para detectar qué idioma se está hablando antes de transcribir.

La arquitectura subyacente es una red ECAPA-TDNN entrenada sobre el conjunto de datos VoxLingua107 (Valk y Alumäe, 2021). La exportación incluye la extracción de características dentro del propio grafo ONNX, de modo que la entrada es directamente la forma de onda (`wav` con forma `[1, samples]`) y la salida son log-probabilidades sobre 107 clases (`log_probs` con forma `[1, 107]`). El repositorio ocupa aproximadamente 0,1 GB y está liberado bajo licencia Apache 2.0.

Su relevancia radica en que ofrece un pipeline de identificación de idioma listo para producción en un único archivo ONNX, sin dependencias de PyTorch, y con una verificación numérica frente al modelo original (diferencia máxima de log-probabilidad de 2,9e-6). Los nodos de padding se reescribieron para que el grafo funcione en el runtime ONNX de tract.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ECAPA-TDNN (red neuronal de embeddings de voz con atención de canal y propagación jerárquica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de audio, no de texto; entrada variable en número de muestras a 16 kHz) |
| Tipos de cuantizacion | exportación ONNX; no se detallan cuantizaciones específicas más allá de la conversión a ONNX |
| Idiomas soportados | 107 idiomas (identificación de idioma hablado; lista concreta no disponible en la información proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`voxlingua107-ecapa.onnx`) más `label_encoder.txt` con el orden de etiquetas |

## Arquitectura y entrenamiento

El modelo es una ECAPA-TDNN, una variante de red neuronal convolucional con mecanismos de atención de canal y agregación jerárquica de características, diseñada para tareas de reconocimiento de locutor y de idioma. La exportación a ONNX integra la extracción de características dentro del grafo, por lo que la entrada es directamente la señal de audio a 16 kHz en mono con valores float (`[1, samples]`) y la salida son log-probabilidades sobre 107 clases (`[1, 107]`).

El entrenamiento original corresponde al equipo de SpeechBrain sobre el conjunto de datos VoxLingua107 (Valk y Alumäe, 2021), un corpus de audio multilingüe orientado a identificación de idioma hablado. No se dispone en la información proporcionada de detalles sobre número de tokens, composición exacta del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a este tipo de modelo de clasificación). La exportación fue verificada frente al modelo PyTorch original con una diferencia máxima de log-probabilidad de 2,9e-6, y se reescribieron los nodos de padding para compatibilidad con el runtime ONNX de tract.

## Capacidades

- Identificación de idioma hablado entre 107 idiomas a partir de audio de 16 kHz en mono.
- Clasificación de audio con salida de log-probabilidades por clase (`[1, 107]`), lo que permite obtener la etiqueta más probable y también la distribución completa.
- Inclusión de la extracción de características dentro del grafo ONNX, lo que simplifica el despliegue.
- Compatibilidad con el runtime ONNX de tract tras la reescritura de nodos de padding.
- Uso previo a transcripción en la aplicación Nava para detectar el idioma antes de procesar el habla.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes (no aplicables a este tipo de modelo).

## Casos de uso

- Enrutamiento previo a transcripción en aplicaciones de voz: el modelo detecta el idioma del audio entrante antes de enviarlo al motor de transcripción adecuado, lo que permite seleccionar el modelo de ASR correcto y evitar errores de idioma en la transcripción.
- Atención al cliente multilingüe: en un centro de contacto con llamadas en varios idiomas, el clasificador identifica el idioma del cliente al inicio de la llamada para enrutar la conversación al agente o al sistema de transcripción correspondiente.
- Moderación y análisis de contenido audiovisual: plataformas que reciben audio subido por usuarios pueden etiquetar automáticamente el idioma para aplicar políticas de contenido o indexar el material por idioma.
- Subtitulado y doblaje automatizados: en pipelines de generación de subtítulos, la identificación previa del idioma permite elegir el modelo de reconocimiento de voz y el modelo de traducción adecuados.
- Investigación lingüística y sociolingüística: análisis de corpus de audio para cuantificar la distribución de idiomas en grabaciones, con la ventaja de ejecutarse en ONNX sin dependencias de PyTorch.
- Despliegue en dispositivos con recursos limitados: al ser un único archivo ONNX de aproximadamente 0,1 GB y funcionar en el runtime tract, es adecuado para entornos embebidos o de borde donde no se quiere cargar un stack completo de PyTorch.
- Filtrado previo en sistemas de reconocimiento de voz: descartar o marcar segmentos de audio en idiomas no soportados por el ASR principal antes de procesarlos, ahorrando cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,1 GB, por lo que el modelo es pequeño y cabe holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, dado el tamaño reducido del archivo ONNX (aproximadamente 0,1 GB).
- Opciones de despliegue: runtime ONNX de tract (mencionado explícitamente en la model card), ONNX Runtime y otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NavaIO2026/voxlingua107-ecapa-onnx | ECAPA-TDNN (ONNX) | 107 | Apache 2.0 | ONNX | Hugging Face |
| speechbrain/lang-id-voxlingua107-ecapa | ECAPA-TDNN | 107 | Apache 2.0 | PyTorch (SpeechBrain) | Hugging Face |
| Otros clasificadores de idioma hablado | no disponible | no disponible | no disponible | no disponible | no disponible |

La alternativa más directa es el modelo original `speechbrain/lang-id-voxlingua107-ecapa`, del que esta exportación deriva. La diferencia principal es el formato: la versión ONNX elimina la dependencia de PyTorch y SpeechBrain en inferencia, a costa de una conversión que, según la model card, mantiene una diferencia máxima de log-probabilidad de 2,9e-6 frente al original. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre VoxLingua107, el rendimiento puede variar según la calidad y la duración del audio y según el idioma.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos; al ser un clasificador, el riesgo es de clasificación errónea cuando el audio es corto, ruidoso o contiene varios idiomas.
- Limitaciones de contexto o idioma: el modelo está limitado a los 107 idiomas del conjunto VoxLingua107; la lista concreta de idiomas no está disponible en la información proporcionada. La entrada debe ser audio a 16 kHz en mono.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: la model card indica que los nodos de padding se reescribieron para el runtime tract, por lo que conviene verificar la compatibilidad con el runtime ONNX concreto que se vaya a usar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-15, por lo que no hay un historial de uso comunitario que valide su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NavaIO2026/voxlingua107-ecapa-onnx
- Modelo base: https://huggingface.co/speechbrain/lang-id-voxlingua107-ecapa
- Paper de VoxLingua107 (Valk y Alumäe, 2021): https://arxiv.org/abs/2106.04624 (referencia arXiv incluida en los tags; el paper de VoxLingua107 se cita en la model card como Valk y Alumäe, 2021)
- SpeechBrain: https://speechbrain.github.io (proyecto del que proviene el modelo original)
