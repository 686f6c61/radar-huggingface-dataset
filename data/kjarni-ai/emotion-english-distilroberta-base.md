# kjarni-ai/emotion-english-distilroberta-base

## Resumen

`kjarni-ai/emotion-english-distilroberta-base` es una redistribución en formato safetensors del modelo `j-hartmann/emotion-english-distilroberta-base`, un clasificador de emociones en inglés desarrollado originalmente por Jochen Hartmann. El modelo etiqueta texto en una de siete clases: las seis emociones básicas de Ekman (ira, asco, miedo, alegría, tristeza, sorpresa) más una categoría neutra. Es un fine-tuning de DistilRoBERTa-base sobre un subconjunto equilibrado de seis corpus de Twitter, Reddit, autoinformes de estudiantes y diálogos de televisión.

La relevancia de esta copia concreta no está en el modelo en sí (cuyos pesos son idénticos a los originales), sino en el ecosistema de despliegue: el autor la publica para ejecutarse localmente con Kjarni, una librería nativa que permite inferencia sin runtime de Python, sin PyTorch, sin ONNX Runtime y sin servidor. Con 82,1 millones de parámetros y unos 330 MB de pesos, el modelo cabe holgadamente en cualquier máquina y está pensado para clasificación de texto offline de baja latencia.

El modelo alcanza un 66 % de exactitud en su split de evaluación, frente al 14 % esperable por azar en una tarea de siete clases, según declara la propia model card. La licencia es MIT, aunque conviene señalar que el repositorio original de Hartmann no especifica licencia, lo que introduce una ambigüedad jurídica que se comenta más adelante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa-base, destilación de RoBERTa) |
| Parámetros totales | 82.123.783 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de DistilRoBERTa-base, típicamente 512 tokens; no confirmado en la información proporcionada) |
| Tipos de cuantización | no disponible (el repo solo publica safetensors en precisión original) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (la copia; el original no declara licencia) |
| Formato de pesos | safetensors |
| Tarea | clasificación de texto multi-clase (7 emociones) |
| Tamaño del repo | 0,3 GB |
| Modelo base | j-hartmann/emotion-english-distilroberta-base |
| Librería | kjarni |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de la familia RoBERTa en su variante destilada DistilRoBERTa-base, con 6 capas y 82,1 millones de parámetros. La destilación reduce el tamaño y el coste computacional respecto a RoBERTa-base (125 M de parámetros) manteniendo la mayor parte de la capacidad en tareas de comprensión. La cabeza de clasificación proyecta la representación del token `[CLS]` a siete logits, uno por emoción.

El entrenamiento original de Hartmann combinó un subconjunto equilibrado de seis datasets con textos de Twitter, Reddit, autoinformes de estudiantes y diálogos de televisión. La model card original documenta los detalles de composición y evaluación, pero esta copia no reproduce esa información. No se dispone de datos sobre número de tokens de entrenamiento, uso de RLHF/DPO (no aplicable en un clasificador) ni innovaciones técnicas adicionales. La única modificación respecto al original es el formato de los pesos: los mismos tensores PyTorch convertidos a safetensors, sin cambios, a partir de la conversión de `olafuraron/emotion-english-distilroberta-base-safetensors` en la revisión `84acee014c9211b0a52f3e649d0054db91010b31`. La configuración y el tokenizer son los originales.

## Capacidades

- Clasificación de texto en inglés en siete emociones: anger, disgust, fear, joy, neutral, sadness y surprise.
- Devuelve la etiqueta principal con su puntuación de confianza y, opcionalmente, el ranking completo de etiquetas ordenadas por score (top-k).
- Inferencia local sin dependencias de Python, PyTorch, ONNX Runtime ni servidor, a través de la librería Kjarni.
- API disponible en varios lenguajes: línea de comandos, Python, Rust, C# (.NET), C++23 y Go.
- Ejecución offline: el modelo se descarga en el primer uso y luego funciona sin conexión.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso; es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Moderación de comunidades y redes sociales: clasificar mensajes entrantes para detectar ira, asco o miedo y enrutar automáticamente el contenido hacia revisión humana o filtros, aprovechando la inferencia local sin enviar texto a servicios externos.
- Análisis de sentimiento a nivel de emoción en encuestas y feedback de producto: procesar respuestas abiertas de clientes y agregar la distribución de emociones para detectar picos de frustración o satisfacción.
- Enrutamiento inteligente en atención al cliente: etiquetar el tono emocional de un ticket antes de asignarlo a un agente o a una cola prioritaria, usando el score de confianza para derivar casos ambiguos a revisión.
- Monitorización de reputación de marca: analizar en lote menciones en foros y prensa para cuantificar la proporción de mensajes con carga emocional negativa (ira, asco, miedo) frente a positiva.
- Investigación en ciencias sociales y psicolingüística: etiquetar corpus de diálogos o autoinformes con las seis emociones de Ekman, ejecutando el modelo en local para cumplir requisitos de privacidad y reproducibilidad.
- Preprocesado en pipelines de datos: como paso previo a tareas de resumen o generación, filtrar o ponderar documentos según su emoción dominante, integrándolo en scripts de Python o Rust sin levantar un servidor de inferencia.
- Aplicaciones de escritorio o embebidas: al distribuirse como librería nativa con bindings en C++, C#, Go y Rust, encaja en herramientas locales que necesitan clasificación emocional sin depender de la nube.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es la exactitud del modelo original:

| Métrica | Resultado | Referencia |
|---|---|---|
| Exactitud (split de evaluación) | 66 % | 14 % por azar (7 clases) |

No se han publicado en la información disponible resultados desglosados por clase (F1, precisión, recall) ni comparaciones con otros clasificadores de emoción. Tampoco se documentan métricas de latencia o throughput para la implementación Kjarni.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (82 M de parámetros, ~330 MB de pesos más activaciones); en la práctica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problema. Cualquier GPU moderna (RTX 3060 en adelante, A100, H100) sobra para esta carga.
- Cabe en GPU consumer: sí, en todas, incluidas integradas y GPUs de portátil de gama baja.
- Opciones de despliegue: librería Kjarni (CLI, Python, Rust, C#, C++, Go) con inferencia local; también puede usarse con el pipeline `text-classification` de transformers si se cargan los pesos safetensors con la configuración y tokenizer originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/emotion-english-distilroberta-base | 82,1 M | no disponible | Clasificación de 7 emociones (en) | MIT (copia); original sin licencia | Hugging Face + Kjarni |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | no disponible | Clasificación de 7 emociones (en) | no declarada | Hugging Face (original) |
| DistilRoBERTa-base (base genérica) | 82,1 M | no disponible | Representaciones de texto (en) | MIT (según el modelo base de la familia) | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. La diferencia práctica entre la copia de kjarni-ai y el original de Hartmann es únicamente el formato de pesos (safetensors frente a PyTorch/TensorFlow) y el ecosistema de ejecución (Kjarni frente a transformers).

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni evaluado para otros idiomas, y su uso en castellano u otras lenguas producirá etiquetas poco fiables.
- Licencia ambigua: el repositorio original de Jochen Hartmann no declara licencia, mientras que esta copia se publica bajo MIT. Para uso comercial conviene verificar la situación jurídica con el autor original antes de desplegar en producción.
- Sin afiliación: Kjarni y este alojamiento no están afiliados ni respaldados por Jochen Hartmann, según declara la propia model card.
- Exactitud moderada: un 66 % en siete clases deja un margen de error considerable; no es adecuado como único criterio en decisiones sensibles (por ejemplo, moderación automática sin revisión humana).
- Riesgo de clasificación errónea en textos ambiguos, sarcásticos o con emociones mixtas, frecuentes en redes sociales.
- Sesgos potenciales heredados de los datasets de entrenamiento (Twitter, Reddit, diálogos de TV), con posible sobrerrepresentación de ciertos registros y demografías; la información disponible no documenta análisis de sesgo.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento, por lo que no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- El contexto máximo no se documenta en esta copia; para textos largos habrá que trocear y agregar resultados, con la consiguiente pérdida de coherencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/emotion-english-distilroberta-base
- Modelo original: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Conversión intermedia a safetensors: https://huggingface.co/olafuraron/emotion-english-distilroberta-base-safetensors
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni (releases e instrucciones de instalación): https://github.com/kjarni-ai/kjarni
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
