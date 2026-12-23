# alphaedge-ai/mbart-large-50-khm-32768

## Resumen

mbart-large-50-khm-32768 es una versión podada (trimmed) de facebook/mbart-large-50, un modelo seq2seq multilingüe basado en la arquitectura mBART-50. Lo publica el usuario alphaedge-ai y está optimizado específicamente para el idioma jemer (khmer, código `km`) mediante la reducción del vocabulario del tokenizador de 250.054 a 32.768 tokens, lo que elimina el 86,90 % de las entradas léxicas y reduce el número de parámetros un 36,44 %, pasando de 611.129.542 a 388.411.392.

El objetivo de este recorte es disminuir la huella de memoria y el coste de inferencia del modelo original manteniendo un comportamiento equivalente en la lengua objetivo. Es relevante para desarrolladores que necesitan desplegar traducción o generación de texto en jemer sobre hardware con recursos limitados, ya que el modelo resultante ocupa aproximadamente 3,5 GB en el repositorio y conserva los 52 códigos de idioma de mBART-50 junto con el token `<mask>`.

El modelo se distribuye bajo licencia MIT, en formato safetensors para la librería transformers, y está pensado para tareas de text2text-generation (traducción y generación condicionada) en jemer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parámetros totales | 388.411.392 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo se publica en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | km (jemer); se conservan los 52 códigos de idioma de mBART-50 en el tokenizador, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3,5 GB |
| Vocabulario | 32.768 tokens (original: 250.054) |
| Modelo base | facebook/mbart-large-50 |
| Librería | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es mBART-50, un transformer encoder-decoder preentrenado de forma multilingüe con objetivos de denoising (reconstrucción de texto enmascarado) sobre 50 idiomas, tal como se describe en el paper arXiv:2008.00401 ("Multilingual Translation with Extensible Multilingual Pretraining and Finetuning"). El modelo original tiene 611.129.542 parámetros y un vocabulario de 250.054 tokens.

La versión publicada por alphaedge-ai no ha sido reentrenada: es un proceso de trimming (poda de vocabulario) aplicado sobre el modelo base. Según la model card, se usaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar qué tokens del vocabulario son relevantes para el jemer y eliminar el resto. El vocabulario resultante tiene 32.768 tokens, con una reducción del 86,90 % respecto al original. Se conservan los 52 códigos de idioma de mBART-50 (`ar_AR` … `sl_SI`) y el token `<mask>`, manteniendo el formato original del tokenizador `[lang_code] X [eos]`.

No se dispone de información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto condicionada (text2text-generation) en jemer.
- Traducción automática entre jemer y otros idiomas, siempre que el tokenizador recortado conserve los tokens necesarios para el par de idiomas; la model card advierte que el rendimiento puede degradarse en idiomas distintos del jemer.
- Soporte de los 52 códigos de idioma de mBART-50 en el tokenizador, con formato `[lang_code] X [eos]`.
- Capacidad de denoising / reconstrucción de texto enmascarado (token `<mask>` conservado).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.

## Casos de uso

- Traducción jemer-inglés y inglés-jemer en aplicaciones web: el modelo puede integrarse en un pipeline de transformers para traducir textos de usuario en tiempo real, aprovechando que el vocabulario recortado reduce el coste de memoria frente al mBART-50 completo.
- Localización de contenido para el mercado camboyano: traducción de documentación, interfaces de producto y textos de marketing al jemer con un modelo de 388 M de parámetros desplegable en una sola GPU consumer.
- Generación de resúmenes o paráfrasis en jemer: al ser un encoder-decoder preentrenado con denoising, puede afinarse para tareas de resumen o reescritura en jemer con datasets propios.
- Procesamiento por lotes de corpus jemer en investigación: el tamaño reducido (3,5 GB en safetensors) facilita la experimentación académica en entornos con VRAM limitada.
- Sistemas de atención al cliente en jemer: generación de respuestas o normalización de consultas de usuarios en jemer antes de pasarlas a un sistema posterior.
- Clasificación o etiquetado de texto jemer mediante fine-tuning del encoder: el modelo base puede adaptarse para tareas discriminativas en jemer con un coste de entrenamiento menor que el mBART-50 original.
- Despliegue en entornos edge o servidores sin GPU de gama alta: la reducción del 36,44 % en parámetros permite servir el modelo en CPU con latencias aceptables para cargas moderadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta estadísticas de tamaño (vocabulario y parámetros) y la reducción porcentual respecto al modelo original, sin métricas de calidad como BLEU, MMLU, HumanEval o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB para los pesos (388 M parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB para los pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas GPUs de 4 GB o menos en fp16.
- Opciones de despliegue: transformers (librería indicada en la model card), y potencialmente vLLM, TGI o llama.cpp si se generan conversiones compatibles, aunque no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-khm-32768 | 388.411.392 | no disponible | km (52 códigos en tokenizador) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la información | no disponible | 50 idiomas | MIT | Hugging Face |
| Modelos NLLB de Meta | no disponible en la información | no disponible | más de 200 idiomas | CC-BY-NC (no comercial) | Hugging Face |

El modelo trimmed ofrece un 36,44 % menos de parámetros que el mBART-50 original, a costa de perder cobertura léxica en idiomas distintos del jemer. Frente a alternativas como NLLB, la licencia MIT del modelo trimmed es más permisiva para uso comercial.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en jemer; el rendimiento en otros idiomas puede degradarse significativamente, tal como advierte la model card.
- Aunque se conservan los 52 códigos de idioma de mBART-50, la cobertura efectiva del tokenizador para esos idiomas es reducida.
- No se han publicado benchmarks que validen la calidad de traducción o generación tras el trimming; la afirmación de que "debería comportarse de forma similar" al original es una expectativa del autor, no un resultado medido.
- Riesgo de alucinación inherente a los modelos seq2seq generativos; no se documenta ninguna mitigación específica.
- La longitud máxima de contexto no está documentada en la información disponible, lo que dificulta planificar el despliegue en producción.
- El modelo tiene 27 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La licencia MIT permite uso comercial, pero el modelo base facebook/mbart-large-50 también es MIT, por lo que no hay restricciones adicionales conocidas.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue eficiente en CPU o GPUs pequeñas requeriría conversiones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-khm-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART-50: https://arxiv.org/abs/2008.00401
