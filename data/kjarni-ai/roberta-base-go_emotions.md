# kjarni-ai/roberta-base-go_emotions

## Resumen

roberta-base-go_emotions para Kjarni es una redistribución sin cambios del modelo de clasificación de emociones de Sam Lowe, empaquetado para ejecutarse localmente mediante la librería nativa Kjarni. Se trata de un RoBERTa-base de 125 millones de parámetros afinado sobre GoEmotions, el corpus de Google con 58.000 comentarios de Reddit etiquetados con 27 emociones más la clase neutral. El modelo realiza clasificación multi-etiqueta: cada emoción recibe una puntuación independiente entre 0 y 1, de modo que un mismo texto puede activar simultáneamente etiquetas como gratitud y alegría.

La propuesta de valor de esta ficha no reside en el modelo en sí, sino en su modo de distribución: Kjarni ofrece bindings nativos para Python, Rust, C#, C++23 y Go, sin necesidad de runtime de Python, PyTorch, ONNX Runtime ni servidor HTTP. El repositorio ocupa 0,5 GB y los pesos se descargan en el primer uso. Es relevante para equipos que necesitan inferencia de clasificación de emociones embebida en aplicaciones de escritorio, servicios en Rust o C++ o pipelines sin dependencias pesadas de Python.

El modelo subyacente es un transformer encoder de tipo RoBERTa-base con 124.667.678 parámetros reales según los safetensors. Su ventana de contexto efectiva es de 512 tokens, típica de la familia BERT/RoBERTa, y solo soporta inglés. La licencia es MIT tanto en el original como en esta redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parametros totales | 124.667.678 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (estandar en RoBERTa-base) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors sin cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es RoBERTa-base, un transformer encoder de 12 capas con atención bidireccional, 768 dimensiones ocultas y 125 millones de parámetros. Sobre esta base, Sam Lowe realizó un fine-tuning de clasificación multi-etiqueta sobre GoEmotions, el dataset de Google compuesto por 58.000 comentarios de Reddit anotados con 27 emociones y una categoría neutral. La cabeza de clasificación produce una probabilidad independiente por emoción (sigmoide), no una distribución softmax, de ahí que las puntuaciones no sumen uno y que el modelo pueda asignar varias etiquetas simultáneas al mismo texto.

Kjarni no ha modificado ni reentrenado el modelo: los pesos, la configuración y el tokenizer son idénticos byte a byte a los de SamLowe/roberta-base-go_emotions en la revisión `d75048347613a25d77de8cf6412eaae9fa7b26be`. La innovación técnica es de empaquetado: inferencia nativa sin PyTorch ni ONNX Runtime, con APIs en varios lenguajes y salida que incluye todas las etiquetas ordenadas por puntuación. Los detalles de composición del dataset, régimen de entrenamiento e hiperparámetros deben consultarse en la model card original.

## Capacidades

- Clasificación multi-etiqueta de 28 emociones (27 emociones de GoEmotions más neutral) en texto en inglés.
- Puntuación independiente por emoción entre 0 y 1, permitiendo detectar emociones coocurrentes.
- Salida con top-k configurable y lista completa de etiquetas ordenadas por score.
- Inferencia local sin servidor, sin runtime de Python y sin dependencias de PyTorch u ONNX Runtime.
- Bindings nativos en Python, Rust, C#, C++23 y Go, más interfaz de línea de comandos.
- No soporta tool calling, function calling, agentes, generación de texto, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Moderación de comunidades y foros: clasificar comentarios de Reddit o foros propios para detectar toxicidad, enfado o frustración antes de que escalen, aprovechando que el modelo fue entrenado sobre ese dominio.
- Análisis de sentimiento granular en atención al cliente: etiquetar tickets y conversaciones con emociones concretas (annoyance, gratitude, disappointment) en lugar de un simple positivo/negativo, para priorizar casos con enfado.
- Enrutamiento inteligente de soporte: usar la emoción dominante para derivar conversaciones a agentes especializados o a colas de escalado, integrándolo en un servicio Rust o Go sin dependencias de Python.
- Monitorización de reputación de marca: procesar menciones en redes sociales y reseñas en inglés, agregando la distribución de emociones por producto o periodo.
- Investigación en psicología computacional y análisis de discurso: anotar corpus en inglés con 28 categorías emocionales de forma reproducible y offline, sin enviar datos a APIs externas.
- Aplicaciones de escritorio y herramientas locales: integrar clasificación emocional en apps nativas C# o C++23 mediante la librería Kjarni, con descarga del modelo en el primer uso y ejecución completamente local.
- Análisis de feedback de producto: clasificar respuestas abiertas de encuestas en inglés para extraer emociones asociadas a funcionalidades concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta redistribución remite a la model card original de SamLowe/roberta-base-go_emotions para datos de evaluación, que no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los pesos (124,7 M de parámetros); el uso real de memoria es inferior a 1 GB incluyendo activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el modelo es sobredimensionado para GPUs de datacenter como A100 o H100, que lo ejecutarían con latencias mínimas pero desaprovechadas.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4090 y prácticamente cualquier GPU moderna; también funciona en CPU.
- Opciones de despliegue: la vía principal es la librería nativa Kjarni (Python, Rust, C#, C++23, Go) o su CLI; al ser pesos safetensors estándar de RoBERTa, también puede cargarse con Transformers, aunque la model card no documenta ese flujo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para textos cortos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/roberta-base-go_emotions (esta ficha) | 124,7 M | 512 tokens | Clasificación multi-etiqueta de 28 emociones | MIT | Hugging Face, librería Kjarni |
| SamLowe/roberta-base-go_emotions (original) | 124,7 M | 512 tokens | Clasificación multi-etiqueta de 28 emociones | MIT | Hugging Face, Transformers |
| j-hartmann/emotion-english-distilroberta-base | no disponible en la información | no disponible | Clasificación de 7 emociones | no disponible | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | no disponible en la información | no disponible | Clasificación de 6 emociones | no disponible | Hugging Face |

La comparación más directa es con el modelo original de Sam Lowe, del que esta versión es una copia idéntica en pesos; la diferencia es el ecosistema de ejecución (Kjarni frente a Transformers). Frente a alternativas basadas en DistilRoBERTa o DistilBERT, esta ofrece un catálogo emocional más amplio (28 frente a 6-7 etiquetas) a costa de un mayor tamaño. Los datos de los modelos alternativos no estaban disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta castellano ni otros idiomas; su uso en textos en español produciría resultados no fiables.
- Entrenado sobre comentarios de Reddit: puede presentar sesgos de dominio y de registro lingüístico, con peor rendimiento en textos formales, técnicos o de otros géneros.
- Riesgo de clasificación errónea en textos ambiguos, irónicos o sarcásticos; las puntuaciones son probabilidades calibradas para el dominio de entrenamiento, no certezas.
- Ventana de contexto de 512 tokens: los textos más largos deben truncarse o dividirse, lo que puede perder la emoción global del documento.
- Las puntuaciones no suman uno (clasificación multi-etiqueta); cualquier umbral de decisión debe calibrarse para el caso de uso concreto.
- Licencia MIT: permite uso comercial sin restricciones, pero Kjarni y esta redistribución no están afiliados ni respaldados por Sam Lowe.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: baja validación comunitaria de esta copia concreta, aunque el modelo subyacente es ampliamente utilizado.
- El modelo no genera texto ni razona: no debe emplearse para tareas generativas o de agentes.
- Para sesgos y limitaciones detalladas debe consultarse la model card original, que esta redistribución no reproduce.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/roberta-base-go_emotions
- Modelo original: https://huggingface.co/SamLowe/roberta-base-go_emotions
- Documentación de Kjarni: https://kjarni.ai
- Script de instalación de Kjarni: https://kjarni.ai/install.sh
- Repositorio Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
