# kjarni-ai/roberta-base-go_emotions

## Resumen

`kjarni-ai/roberta-base-go_emotions` es una réplica sin modificaciones del modelo `SamLowe/roberta-base-go_emotions`, un RoBERTa-base de 124,7 millones de parámetros ajustado para clasificación multi-etiqueta de emociones en texto en inglés. El autor original es Sam Lowe y el modelo se entrenó sobre GoEmotions de Google, un corpus de aproximadamente 58.000 comentarios de Reddit anotados con 27 emociones más la clase neutral. La versión aquí descrita la publica `kjarni-ai` con el único propósito de servir el modelo a través de la librería nativa Kjarni, que permite inferencia local sin runtime de Python, PyTorch, ONNX Runtime ni servidor.

El modelo resuelve un problema acotado pero muy demandado en producción: asignar a un texto una o varias etiquetas emocionales (gratitude, joy, annoyance, anger, etc.) con una puntuación independiente entre 0 y 1 por etiqueta. Al ser multi-etiqueta, un mismo fragmento puede recibir simultáneamente `gratitude` y `joy`, y las puntuaciones no suman uno. Es relevante ahora porque el ecosistema Kjarni lo ofrece como binario autocontenido multiplataforma (CLI, Python, Rust, C#, C++23 y Go) con un peso de unos 500 MB que se descarga en el primer uso, lo que facilita integrar análisis de sentimiento fino en aplicaciones de escritorio, servicios backend o entornos sin dependencias pesadas.

La ficha se centra en el modelo tal como se distribuye en este repositorio: pesos safetensors idénticos byte a byte a los del modelo original en la revisión `d75048347613a25d77de8cf6412eaae9fa7b26be`, con configuración y tokenizador también sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder, 12 capas, 768 de dimensión oculta, 12 cabezas de atención) |
| Parametros totales | 124.667.678 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (RoBERTa-base estándar admite 512 tokens de posición, pero no se confirma en la ficha) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precisión original; no se listan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (se excluyen las copias PyTorch, TensorFlow, ONNX y otras del modelo original) |
| Tarea / pipeline | `text-classification` (multi-etiqueta, 28 clases: 27 emociones + neutral) |
| Librería de inferencia | `kjarni` (también consumible con `transformers` al ser pesos RoBERTa estándar) |
| Tamaño del repositorio | 0,5 GB |
| Modelo base | `SamLowe/roberta-base-go_emotions` (revisión `d75048347613a25d77de8cf6412eaae9fa7b26be`) |
| Descargas / likes | 244 descargas, 0 likes en el momento de la consulta |

## Arquitectura y entrenamiento

La arquitectura es un RoBERTa-base estándar: un encoder transformer de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, sobre el que se añade una cabeza de clasificación lineal con 28 salidas (27 emociones de GoEmotions más neutral). La función de activación de la cabeza es sigmoide por etiqueta, lo que explica el comportamiento multi-etiqueta: cada emoción se puntúa de forma independiente entre 0 y 1 y no se aplica softmax entre clases. Kjarni detecta esta configuración automáticamente y por eso las puntuaciones no suman uno.

El entrenamiento corresponde íntegramente al trabajo de Sam Lowe sobre el corpus GoEmotions de Google: aproximadamente 58.000 comentarios de Reddit etiquetados con 27 emociones y neutral. No se ha realizado ningún ajuste adicional en esta réplica; los pesos, la configuración y el tokenizador son idénticos byte a byte a los del modelo original. No se dispone en la información proporcionada de detalles sobre hiperparámetros, número de épocas, composición exacta del dataset, uso de técnicas de regularización o si hubo etapas de ajuste adicionales. Tampoco se documentan innovaciones técnicas propias de esta versión más allá del empaquetado para la librería Kjarni.

## Capacidades

- Clasificación multi-etiqueta de emociones en texto en inglés: 27 emociones (admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire, disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy, love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise) más la clase neutral.
- Puntuación independiente por etiqueta entre 0 y 1, con ordenación descendente de resultados y soporte para `top-k` en la CLI.
- Procesamiento de fragmentos de texto cortos y medios, típicos de comentarios, reseñas, tickets o mensajes de chat.
- Inferencia local en múltiples lenguajes de programación mediante la librería Kjarni: CLI, Python (`pip install kjarni`), Rust (`cargo add kjarni`), C# (`dotnet add package Kjarni`), C++23 (cabecera `kjarni.hpp` y librería `kjarni_ffi`) y Go (`github.com/kjarni-ai/kjarni-go`).
- Ejecución sin runtime de Python, sin PyTorch, sin ONNX Runtime y sin servidor, lo que permite desplegar el modelo en aplicaciones de escritorio y servicios nativos.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni capacidades de agente: es exclusivamente un clasificador.

## Casos de uso

- Análisis de sentimiento fino en atención al cliente: clasificar tickets y conversaciones de soporte en emociones concretas (annoyance, gratitude, disappointment) para priorizar casos y enrutar según el estado emocional del usuario, aprovechando que el modelo puede emitir varias etiquetas simultáneas sobre el mismo mensaje.
- Moderación de comunidades y foros: detectar automáticamente mensajes con carga negativa (anger, disgust, disapproval) en comentarios de tipo Reddit, el dominio para el que se entrenó GoEmotions, y aplicar reglas de escalado o revisión humana.
- Monitorización de reseñas de producto: agregar las emociones predominantes de reseñas y comentarios en inglés para construir paneles de satisfacción más granulares que un simple positivo/negativo, distinguiendo entre joy, gratitude, annoyance o disappointment.
- Enrutamiento inteligente en mesas de ayuda: combinar la etiqueta emocional con reglas de negocio para derivar a agentes especializados los casos con `anger` o `disapproval` y a colas estándar los de `curiosity` o `approval`.
- Análisis de encuestas abiertas: procesar respuestas de texto libre en inglés y obtener distribuciones de emociones por pregunta o segmento, con la ventaja de que el modelo se ejecuta localmente sin enviar datos a servicios externos.
- Integración en aplicaciones de escritorio o herramientas internas en C#, Rust, C++ o Go: al distribuirse como librería nativa Kjarni sin dependencias de Python, encaja en clientes de escritorio, plugins o servicios embebidos que necesitan clasificación offline con un peso de unos 500 MB.
- Filtrado previo en pipelines de datos: etiquetar grandes volúmenes de comentarios en inglés antes de alimentar modelos generativos o sistemas de recomendación, usando las emociones como señal auxiliar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del repositorio remite a la model card original de `SamLowe/roberta-base-go_emotions` para datos de evaluación, pero esos números no se incluyen en la información proporcionada y no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa para un encoder de 124,7 millones de parámetros en fp32, el peso ronda los 500 MB (coherente con el tamaño del repositorio de 0,5 GB); en fp16 o bf16 bajaría a unos 250 MB, aunque no se distribuyen variantes cuantizadas en este repositorio.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe con holgura en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para volúmenes moderados, pero estas cifras no están confirmadas por el autor.
- Cabe en GPU consumer: sí, por tamaño de pesos (aproximadamente 0,5 GB en fp32), aunque no hay datos oficiales de latencia ni de memoria pico.
- Opciones de despliegue: la vía principal documentada es la librería Kjarni (CLI, Python, Rust, C#, C++23, Go) con descarga automática del modelo en el primer uso. Al ser pesos safetensors de RoBERTa estándar, también debería poder cargarse con `transformers` de Hugging Face, aunque esta opción no se documenta en la model card de este repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kjarni-ai/roberta-base-go_emotions` (esta ficha) | 124,7 M | no disponible (RoBERTa-base estándar) | Clasificación multi-etiqueta de 28 emociones en inglés | MIT | Hugging Face + librería Kjarni (CLI, Python, Rust, C#, C++, Go) |
| `SamLowe/roberta-base-go_emotions` (original) | 124,7 M | no disponible | Clasificación multi-etiqueta de 28 emociones en inglés | MIT | Hugging Face, con copias PyTorch, TensorFlow y ONNX; ecosistema `transformers` |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~125 M (RoBERTa-base) | no disponible | Clasificación de sentimiento en 3 clases (negativo, neutral, positivo) | no disponible en la información proporcionada | Hugging Face, ecosistema `transformers` |
| `j-hartmann/emotion-english-distilroberta-base` | ~82 M (DistilRoBERTa) | no disponible | Clasificación de 7 emociones en inglés | no disponible en la información proporcionada | Hugging Face, ecosistema `transformers` |

La diferencia clave frente a los dos últimos es la granularidad: esta versión de GoEmotions ofrece 28 etiquetas multi-etiqueta frente a 3 clases de sentimiento o 7 emociones, a cambio de un mayor tamaño (124,7 M frente a ~82 M en el modelo destilado). Frente al original de Sam Lowe, el contenido del modelo es idéntico; cambian el empaquetado (solo safetensors), la librería de inferencia (Kjarni en lugar de `transformers`) y la ausencia de copias ONNX/TensorFlow.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó sobre comentarios de Reddit, por lo que hereda los sesgos de dominio, registro y demografía de esa plataforma; puede comportarse peor en textos formales, literarios o de otros dominios. La model card original remite a su sección de limitaciones y sesgos, no incluida en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de etiquetas espurias o de puntuaciones mal calibradas en textos ambiguos, sarcásticos o muy cortos, dado el carácter multi-etiqueta y la función sigmoide por clase.
- Limitaciones de idioma: solo inglés (`en`). El uso con textos en castellano u otros idiomas no está soportado y producirá etiquetas poco fiables.
- Restricciones de licencia: MIT, igual que el original, lo que permite uso comercial, modificación y redistribución con atribución y aviso de licencia. Kjarni y este hosting no están afiliados ni respaldados por Sam Lowe.
- Caveats para producción: las puntuaciones de las distintas emociones no suman uno y deben interpretarse de forma independiente; no se distribuyen variantes cuantizadas ni formatos ONNX en este repositorio, lo que limita las opciones de despliegue fuera de Kjarni o de un cargador de safetensors; no hay datos de benchmarks, latencia ni VRAM publicados en la información disponible; la longitud máxima de contexto no está confirmada en la ficha y conviene verificarla antes de procesar documentos largos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/roberta-base-go_emotions
- Modelo original: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Revisión de referencia del modelo original: `d75048347613a25d77de8cf6412eaae9fa7b26be`
- Web de Kjarni: https://kjarni.ai
- Guía de análisis de sentimiento en C#: https://kjarni.ai/blog/sentimentanalysis/
- Repositorio de Kjarni en GitHub: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni (cabeceras y librerías nativas): https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
