# kjarni-ai/emotion-english-distilroberta-base

## Resumen

`emotion-english-distilroberta-base` de kjarni-ai es una redistribución en formato safetensors del modelo de clasificación de emociones de Jochen Hartmann, empaquetada para ejecutarse localmente con la librería Kjarni (Rust, con bindings para Python, C#, C++, Go y CLI). El modelo clasifica texto en inglés en siete categorías: las seis emociones básicas de Ekman (ira, asco, miedo, alegría, tristeza, sorpresa) más neutro.

Se trata de un DistilRoBERTa-base afinado, con 82.123.783 parámetros y un peso de repositorio de 0,3 GB. No es un modelo generativo: es un clasificador de secuencia que devuelve etiquetas y puntuaciones de probabilidad. Su relevancia radica en que elimina la dependencia de Python, PyTorch u ONNX Runtime para inferencia, lo que lo hace adecuado para despliegues embebidos, aplicaciones de escritorio o entornos sin runtime de Python.

La model card original reporta una precisión del 66 % en su split de evaluación frente al 14 % de azar, entrenado sobre un subconjunto equilibrado de seis conjuntos de datos con textos de Twitter, Reddit, autoinformes de estudiantes y diálogos de televisión. Esta copia solo cambia el formato de los pesos; configuración y tokenizador son los originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilRoBERTa-base (transformer encoder, 6 capas) |
| Parametros totales | 82.123.783 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilRoBERTa-base admite hasta 512 tokens de entrada; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision original) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (la copia; el repositorio original no declara licencia) |
| Formato de pesos | safetensors |
| Etiquetas de salida | anger, disgust, fear, joy, neutral, sadness, surprise (7 clases) |

## Arquitectura y entrenamiento

DistilRoBERTa-base es una destilación de RoBERTa-base con 6 capas de encoder transformer en lugar de 12, lo que reduce parámetros y latencia manteniendo gran parte del rendimiento. Sobre esta base, Jochen Hartmann realizó un fine-tuning de clasificación de secuencia con una cabeza de 7 clases. El entrenamiento se llevó a cabo sobre un subconjunto equilibrado de seis conjuntos de datos que combinan textos de Twitter, Reddit, autoinformes de estudiantes y diálogos de televisión, según la model card original.

Esta redistribución no modifica ni reentrena los pesos: `model.safetensors` contiene los mismos pesos PyTorch del modelo original, convertidos en el repositorio `olafuraron/emotion-english-distilroberta-base-safetensors` (revisión `84acee014c9211b0a52f3e649d0054db91010b31`). La configuración y el tokenizador son los del modelo original. La innovación aquí es de empaquetado y despliegue, no de modelado: inferencia nativa sin Python ni PyTorch a través de Kjarni.

## Capacidades

- Clasificación de texto en inglés en siete emociones: anger, disgust, fear, joy, neutral, sadness, surprise.
- Salida con etiqueta principal, puntuación de confianza y lista completa de etiquetas ordenadas por puntuación.
- Inferencia local sin runtime de Python, PyTorch, ONNX Runtime ni servidor.
- API multi-lenguaje: CLI, Python (`kjarni`), Rust (`kjarni`), C# (`Kjarni`), C++23 (`kjarni.hpp`) y Go (`kjarni-go`).
- Descarga automática del modelo en el primer uso (~330 MB).
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Capacidad monolingüe: solo inglés.

## Casos de uso

- Moderación de comunidades online: clasificar mensajes de foros o chats para detectar ira o asco y priorizar revisiones humanas, aprovechando la inferencia local sin enviar datos a servicios externos.
- Análisis de sentimiento a nivel de emoción en reseñas de producto: distinguir entre tristeza, ira y decepción neutra para enrutar feedback negativo a los equipos adecuados.
- Enrutamiento de tickets de soporte: etiquetar automáticamente la emoción dominante de un correo entrante y escalar los casos con miedo o ira a agentes senior.
- Monitorización de salud mental en foros de apoyo: detectar señales de tristeza o miedo en textos de autoinforme (el modelo se entrenó parcialmente con este tipo de datos) para activar protocolos de intervención.
- Análisis de audiencia en medios: procesar diálogos de televisión o subtítulos y medir la distribución emocional por escena, dado que el modelo se entrenó con diálogos de TV.
- Aplicaciones de escritorio o embebidas: integrar el clasificador en herramientas nativas en Rust, C++ o C# sin arrastrar un intérprete de Python, gracias al empaquetado de Kjarni.
- Investigación en psicología computacional: replicar experimentos de etiquetado emocional con un pipeline reproducible y ligero (82 M de parámetros, 0,3 GB).

## Benchmarks y rendimiento

La model card original reporta una precisión del 66 % en su split de evaluación, frente al 14 % de azar (7 clases). No se han publicado en la información disponible resultados desglosados por clase ni comparativas con otros modelos en formato de tabla.

| Metrica | Valor |
|---|---|
| Precision en split de evaluacion | 66 % |
| Precision de azar (7 clases) | 14 % |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 82 M de parámetros y pesos safetensors en fp32, el modelo ocupa ~330 MB en memoria.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU sin problema.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en dispositivos de borde.
- Opciones de despliegue: Kjarni (CLI, Python, Rust, C#, C++, Go). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; para un encoder de 6 capas y secuencias cortas se espera latencia de milisegundos en CPU, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| kjarni-ai/emotion-english-distilroberta-base | 82,1 M | 7 emociones | no disponible | MIT (copia) | safetensors |
| j-hartmann/emotion-english-distilroberta-base | 82,1 M | 7 emociones | no disponible | no declarada | PyTorch, TensorFlow |
| olafuraron/emotion-english-distilroberta-base-safetensors | 82,1 M | 7 emociones | no disponible | no disponible | safetensors |

Las tres variantes comparten pesos idénticos; la diferencia es el formato y el runtime de despliegue. No se dispone de datos de benchmarks comparativos con otros clasificadores de emociones en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo inglés; no debe usarse con textos en castellano u otros idiomas.
- No es generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgo: entrenado con datos de Twitter, Reddit, autoinformes y TV, lo que puede introducir sesgos demográficos y de dominio; el rendimiento puede degradarse en textos formales, técnicos o de otros registros.
- Precisión limitada: 66 % en el split de evaluación deja un margen de error considerable; no es adecuado como única fuente de decisión en aplicaciones sensibles (salud mental, moderación crítica).
- Licencia: el repositorio original no declara licencia; esta copia se distribuye bajo MIT, pero el uso comercial de los pesos originales podría requerir verificación legal adicional.
- Sin afiliación: Kjarni y este hosting no están afiliados ni respaldados por Jochen Hartmann.
- Sin cuantizaciones publicadas: solo se ofrecen pesos safetensors en precisión original; no hay versiones GGUF ni ONNX en este repositorio.
- Posible desactualización: el modelo se creó en diciembre de 2026; verificar la revisión de los pesos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/emotion-english-distilroberta-base
- Modelo original: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Conversión a safetensors: https://huggingface.co/olafuraron/emotion-english-distilroberta-base-safetensors
- Documentación de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
