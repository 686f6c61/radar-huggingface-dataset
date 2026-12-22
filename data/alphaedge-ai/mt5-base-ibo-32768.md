# alphaedge-ai/mt5-base-ibo-32768

## Resumen

mt5-base-ibo-32768 es una version recortada (trimmed) de google/mt5-base, publicada por alphaedge-ai y optimizada para el idioma igbo (codigo ISO 639-1: `ig`). El modelo reduce el vocabulario original de 250.112 tokens a 32.768 tokens mediante la tecnica de trimming descrita por Hugging Face, lo que elimina el 86,90 por ciento de las entradas del vocabulario y reduce el numero de parametros de 582.401.280 a 248.560.896, un 57,32 por ciento menos.

La motivacion es reducir la huella de memoria y el coste de despliegue de un modelo multilingue masivo cuando solo se necesita un idioma concreto. Al conservar los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, el modelo mantiene la funcionalidad de secuencia a secuencia de mT5 (arquitectura encoder-decoder tipo T5) pero con una matriz de embeddings y una capa de salida mucho mas pequenas.

Es relevante porque demuestra una via practica de adaptar modelos multilingues de gran vocabulario a entornos con recursos limitados o a lenguas de bajos recursos como el igbo, sin reentrenar desde cero. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | igbo (`ig`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de google/mt5-base: un transformer encoder-decoder con atencion completa, preentrenado de forma masiva y multilingue sobre datos de tipo mC4 (segun el paper mT5, arXiv:2010.11934). No se ha realizado un reentrenamiento desde cero; el proceso aplicado es de trimming de vocabulario, es decir, se seleccionan los tokens mas relevantes para el igbo y se recortan las matrices de embeddings y la capa de proyeccion de salida en consecuencia.

El vocabulario se mino a partir de 95.184 textos del dataset lbourdois/fineweb-2-trimming. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` originales, necesarios para la funcionalidad de denoising y fill-mask de mT5. La reduccion del vocabulario implica que los tokens poco frecuentes en igbo (pero utiles en otros idiomas) desaparecen, por lo que el modelo pierde capacidad multilingue general. No se documentan fases de RLHF, DPO ni ajuste fino supervisado adicionales en la informacion disponible.

## Capacidades

- Generacion de texto condicionada (text-to-text) en igbo, heredada del preentrenamiento mT5.
- Relleno de mascaras (fill-mask) mediante los tokens centinela `<extra_id_N>`.
- Tareas de denoising y reconstruccion de texto, propias del objetivo de preentrenamiento de mT5.
- Procesamiento de texto en igbo con un vocabulario especifico y compacto.
- Soporte de byte fallback para caracteres fuera del vocabulario reducido.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue muy limitada: el propio autor advierte que el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens no usados en igbo.

## Casos de uso

- Normalizacion y limpieza de texto en igbo: el modelo puede usarse como base para tareas de denoising o correccion de texto en corpus de igbo, aprovechando el objetivo de preentrenamiento de mT5 y su vocabulario especializado.
- Relleno de huecos en textos academicos o periodisticos en igbo: mediante fill-mask con tokens centinela, util para sistemas de autocompletado o para anotacion asistida en corpus lingueisticos.
- Clasificacion de texto en igbo mediante ajuste fino: al ser un encoder-decoder pequeno (248 millones de parametros), es viable afinar la cabeza de clasificacion en una unica GPU consumer para tareas como deteccion de spam o analisis de sentimiento en igbo.
- Traduccion igbo-ingles o igbo-otras lenguas: si bien el vocabulario se ha recortado, el modelo puede servir de punto de partida para ajuste fino en pares de traduccion donde el igbo sea la lengua fuente o destino.
- Investigacion en lenguas de bajos recursos: sirve como referencia para estudiar el impacto del trimming de vocabulario en el rendimiento de modelos multilingues, comparando con google/mt5-base.
- Despliegue en entornos con memoria limitada: al ocupar aproximadamente 2,0 GB en el repositorio y tener 248 millones de parametros, puede ejecutarse en GPUs consumer o incluso en CPU para inferencia por lotes en tareas de procesamiento de lenguaje natural en igbo.
- Generacion de resumenes o parafraseo en igbo: con ajuste fino supervisado, el modelo puede adaptarse a tareas generativas concretas en este idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas comparativas (por ejemplo, MMLU, HumanEval o GSM8K) en la model card; solo se documentan las estadisticas de reduccion de vocabulario y parametros. Tampoco se aportan comparaciones cuantitativas de rendimiento frente a google/mt5-base en tareas de igbo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB en precision fp16 (248 millones de parametros x 2 bytes), mas el overhead de activaciones y del tokenizador. En fp32, alrededor de 2,0 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; por ejemplo, RTX 3050, RTX 3060, RTX 4090, A100 o H100 (estas ultimas sobredimensionadas para este tamano).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM; tambien es viable en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (libreria nativa, segun la model card), y en principio cualquier runtime compatible con safetensors; no se documentan conversiones a GGUF, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-ibo-32768 | 248.560.896 | no disponible | igbo | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | no disponible | multilingue (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300.000.000 (aprox.) | no disponible | multilingue | Apache 2.0 | Hugging Face |

Frente a google/mt5-base, este modelo reduce parametros en un 57,32 por ciento y vocabulario en un 86,90 por ciento, a costa de perder cobertura multilingue. Frente a google/mt5-small, tiene un numero de parametros ligeramente inferior pero un vocabulario mucho mas reducido y especializado en igbo. No se dispone de datos de rendimiento comparativo en benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en igbo; su rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens no frecuentes en igbo.
- Riesgo de alucinacion y de generacion de texto incoherente en dominios o registros poco representados en los 95.184 textos usados para el minado del vocabulario.
- La longitud de contexto no se documenta en la informacion disponible; conviene verificar la configuracion de mT5-base (habitualmente 512 tokens) antes de usarlo en produccion.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que no hay evidencia publica del rendimiento real frente al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/mt5-base tiene sus propias condiciones que deben revisarse.
- El modelo no incluye capacidades de tool calling, agentes, vision ni audio; su uso en produccion debe limitarse a tareas de texto en igbo.
- El numero de descargas (18) y likes (0) es muy bajo, lo que sugiere poca validacion comunitaria; se recomienda evaluar exhaustivamente antes de adoptarlo.
- Al ser un modelo derivado por trimming, los tokens centinela y el byte fallback se conservan, pero cualquier pipeline que dependa de tokens especificos del vocabulario original de mT5 puede fallar.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-ibo-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
