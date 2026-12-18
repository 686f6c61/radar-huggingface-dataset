# kjarni-ai/emotion-english-distilroberta-base

## Resumen

`kjarni-ai/emotion-english-distilroberta-base` es una réplica en formato safetensors del conocido modelo `j-hartmann/emotion-english-distilroberta-base`, un clasificador de emociones en texto en inglés desarrollado originalmente por Jochen Hartmann. La diferencia respecto al original es exclusivamente el formato de pesos: aquí se distribuye en safetensors para integrarse en la librería Kjarni, que permite ejecutar la inferencia en local desde C#, Rust, C++, Go, Python o línea de comandos, sin necesidad de runtime de Python, PyTorch, ONNX Runtime ni servidor.

El modelo resuelve una tarea concreta de clasificación de texto: asignar a una frase en inglés una de siete etiquetas emocionales (anger, disgust, fear, joy, neutral, sadness, surprise), siguiendo las seis emociones básicas de Ekman más la clase neutral. Con 82,1 millones de parámetros y un tamaño de repositorio de unos 0,3 GB, está pensado para despliegues ligeros y offline donde la latencia y las dependencias externas importan más que la generación de texto.

Es relevante porque demuestra un patrón creciente en el ecosistema open source: redistribuir modelos de clasificación populares en formatos portables (safetensors) y con bindings nativos para lenguajes compilados, de modo que puedan embeberse en aplicaciones de escritorio, servicios embebidos o pipelines sin infraestructura de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilRoBERTa (transformer encoder tipo RoBERTa destilado) con cabeza de clasificación |
| Parametros totales | 82.123.783 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por el tokenizador RoBERTa, habitualmente 512 tokens; el dato no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | kjarni |
| Pipeline | text-classification |
| Modelo base | j-hartmann/emotion-english-distilroberta-base |
| Tamano del repositorio | ~0,3 GB |
| Etiquetas de salida | 7: anger, disgust, fear, joy, neutral, sadness, surprise |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilRoBERTa-base, una versión destilada de RoBERTa-base (encoder transformer con atención bidireccional) a la que se añade una cabeza de clasificación de secuencia. El modelo original fue ajustado por Jochen Hartmann sobre un subconjunto equilibrado de seis conjuntos de datos con textos procedentes de Twitter, Reddit, autoinformes de estudiantes y diálogo de televisión. Según la ficha, alcanza un 66 % de exactitud en su partición de evaluación frente al 14 % que daría el azar en un problema de siete clases.

En esta réplica de `kjarni-ai` no se ha reentrenado nada: los pesos son los mismos que los del modelo original, convertidos a safetensors en el repositorio `olafuraron/emotion-english-distilroberta-base-safetensors` y copiados desde allí en la revisión `84acee014c9211b0a52f3e649d0054db91010b31`. La configuración y el tokenizador son los originales. No se documentan técnicas adicionales como RLHF, DPO, decodificación especulativa ni atención lineal, ya que se trata de un clasificador y no de un modelo generativo.

## Capacidades

- Clasificación de texto en inglés en siete emociones: anger, disgust, fear, joy, neutral, sadness y surprise.
- Devuelve la etiqueta principal y la puntuación de confianza, además de la distribución completa de etiquetas ordenada de mayor a menor.
- Inferencia offline y local, sin runtime de Python, sin PyTorch, sin ONNX Runtime y sin servidor.
- Integración nativa en varios lenguajes: Python (`pip install kjarni`), Rust (`cargo add kjarni`), C# (`dotnet add package Kjarni`), C++ (C++23 con `kjarni.hpp` y `libkjarni_ffi`) y Go (`go get github.com/kjarni-ai/kjarni-go`).
- Uso por línea de comandos mediante `kjarni classify -m distilroberta-emotion --top-k 3 "texto"`.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso, no soporta tool calling ni function calling, no tiene modo de pensamiento ni capacidades de visión o audio.
- No documenta capacidades multilingües: está entrenado y etiquetado únicamente para inglés.

## Casos de uso

- **Análisis de sentimiento y emociones en redes sociales**: clasificar tuits o comentarios en inglés en una de las siete emociones para monitorizar la reacción de la audiencia ante un lanzamiento o una campaña. El modelo es adecuado porque fue entrenado con textos de Twitter y Reddit, y su tamaño (82 M de parámetros, ~330 MB) permite ejecutarlo en local con baja latencia.
- **Enrutado de tickets de soporte**: etiquetar automáticamente mensajes de clientes en inglés como anger, fear o sadness para priorizar los casos críticos y escalarlos a un agente humano. La salida con distribución de etiquetas permite fijar umbrales de confianza antes de derivar.
- **Moderación de contenido en aplicaciones de escritorio**: integrar el clasificador en una app nativa en C#, Rust o C++ para detectar mensajes con carga emocional negativa (anger, disgust) sin enviar datos a la nube, gracias al modo offline de Kjarni.
- **Análisis de encuestas y autoinformes**: procesar respuestas abiertas de estudiantes o usuarios en inglés y agregar la distribución emocional por pregunta o por segmento. El modelo original se entrenó con autoinformes de estudiantes, lo que lo hace razonablemente alineado con este dominio.
- **Análisis de guiones y diálogo audiovisual**: etiquetar líneas de diálogo de series o películas en inglés por emoción para construir líneas temporales emocionales o alimentar sistemas de recomendación de contenido. El entrenamiento original incluyó diálogo de televisión.
- **Pipelines de CI/CD para evaluación de calidad conversacional**: ejecutar el clasificador como paso de un pipeline que evalúe las respuestas de un chatbot en inglés y marque aquellas con exceso de anger o fear, usando los bindings de Go o Rust para evitar dependencias de Python en el runner.
- **Investigación reproducible**: usar la versión safetensors como punto de partida estable y portable para experimentos de clasificación emocional, con la ventaja de que el formato safetensors evita la ejecución de código arbitrario asociado a algunos formatos de pesos.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es la exactitud del modelo original: 66 % en su partición de evaluación frente al 14 % del azar para siete clases. No se han publicado resultados detallados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, y estos no aplican realmente a un clasificador de emociones.

| Metrica | Valor | Referencia |
|---|---|---|
| Exactitud en evaluacion (7 clases) | 66 % | Azar: 14 % |
| Paridad con transformers | Etiquetas y puntuaciones identicas en los dos textos de ejemplo | Pipeline `text-classification` con pesos originales |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; con 82,1 M de parámetros en safetensors (fp32) el peso ronda los 328 MB, por lo que la huella en memoria es inferior a 1 GB en la mayoria de configuraciones.
- **GPU recomendadas**: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada, y el modelo puede ejecutarse en CPU sin problema.
- **Cabe en GPU consumer**: sí, con amplio margen, en cualquier GPU con al menos ~1 GB de memoria libre; también en CPU.
- **Opciones de despliegue**: librería Kjarni con bindings para Python, Rust, C#, C++ y Go, además de CLI (`kjarni classify`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que están orientadas a modelos generativos.
- **Latencia y throughput**: no disponibles en la información proporcionada. El modelo descarga unos 330 MB en el primer uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/emotion-english-distilroberta-base | 82,1 M | No disponible | Clasificacion de 7 emociones (en) | MIT | Hugging Face, libreria Kjarni |
| j-hartmann/emotion-english-distilroberta-base | 82,1 M | No disponible | Clasificacion de 7 emociones (en) | No declarada en el repo original | Hugging Face, transformers |
| olafuraron/emotion-english-distilroberta-base-safetensors | 82,1 M | No disponible | Clasificacion de 7 emociones (en) | No disponible | Hugging Face |
| Modelos de sentimiento binario (positivo/negativo) en ingles | Variable | Variable | Clasificacion binaria | Variable | Hugging Face |

La comparativa más directa es con el modelo original de Jochen Hartmann: mismos pesos y mismas salidas, pero el original no declara licencia y se distribuye en PyTorch y TensorFlow, mientras que esta copia usa safetensors y se publica bajo MIT. Frente a clasificadores binarios de sentimiento, este modelo ofrece granularidad de siete emociones, lo que es útil cuando la polaridad positiva/negativa no captura matices como fear o surprise. No se dispone de datos de benchmarks comparativos entre alternativas en la información proporcionada.

## Limitaciones y advertencias

- **Solo inglés**: el modelo está entrenado y etiquetado únicamente para inglés; su uso con textos en castellano u otros idiomas no está soportado y producirá etiquetas poco fiables.
- **Riesgo de alucinación**: al ser un clasificador, no genera texto, pero sí puede asignar etiquetas con alta confianza a entradas ambiguas o fuera de dominio; conviene aplicar umbrales de confianza en producción.
- **Exactitud moderada**: el 66 % de exactitud en siete clases deja un margen amplio de error; no es adecuado para decisiones críticas sin revisión humana.
- **Sesgos del dataset**: el entrenamiento combina Twitter, Reddit, autoinformes de estudiantes y diálogo de televisión, lo que puede introducir sesgos de dominio y de registro lingüístico; textos formales o técnicos pueden clasificarse peor.
- **Licencia**: la copia de `kjarni-ai` se publica bajo MIT, pero el repositorio original no declara licencia. Para uso comercial conviene revisar la situación del modelo base, ya que la licencia MIT de esta réplica no resuelve necesariamente los derechos sobre los pesos originales.
- **Sin afiliación**: Kjarni y este alojamiento no están afiliados ni respaldados por Jochen Hartmann, según la propia ficha.
- **Longitud de contexto**: no se documenta explícitamente; los modelos RoBERTa suelen limitarse a 512 tokens, por lo que textos largos deben truncarse o dividirse.
- **Dependencia de Kjarni**: aunque los pesos son safetensors estándar, el flujo de uso documentado depende de la librería Kjarni; para usar el modelo con transformers hay que recurrir al repositorio original o al de safetensors de `olafuraron`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/emotion-english-distilroberta-base
- Modelo original: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Conversion a safetensors: https://huggingface.co/olafuraron/emotion-english-distilroberta-base-safetensors
- Libreria Kjarni: https://kjarni.ai
- Guia de analisis de sentimiento en C#: https://kjarni.ai/blog/sentimentanalysis/
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- README de instalacion de Kjarni: https://github.com/kjarni-ai/kjarni#install
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
