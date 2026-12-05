# HoonkiLee/whisper-large-v3-AR2to8

## Resumen

Whisper-large-v3-AR2to8 es una versión cuantizada del modelo de reconocimiento automático del habla Whisper-large-v3 de OpenAI, publicada por el usuario HoonkiLee en Hugging Face. La particularidad del artefacto es que emplea un método de cuantización denominado "Any-Rate" (AR) que permite obtener pesos a distintos anchos de bit (2, 2,5, 3, 3,5, 4, 6 y 8 bits) a partir de un único proceso, en lugar de generar un checkpoint independiente por cada tasa de compresión. El repositorio contiene pesos en formato safetensors con un total de 1.687.669.760 parámetros y un tamaño de 1,8 GB, lo que sugiere que el artefacto publicado corresponde a una de las variantes cuantizadas (la de menor ancho de bit) y no al modelo completo en precisión original.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper-large-v3, diseñada para transcripción multilingüe y traducción de voz a texto, y mantiene la licencia Apache 2.0 del modelo base. Su relevancia práctica radica en la reducción de huella de memoria y del coste de inferencia respecto al Whisper-large-v3 original (aproximadamente 1,55 mil millones de parámetros en fp16, unos 3 GB), lo que facilita el despliegue en entornos con recursos limitados o en escenarios donde se requiere ajustar el compromiso entre precisión y velocidad.

No obstante, conviene señalar que se trata de un artefacto con muy baja adopción (6 descargas y 0 likes en el momento de la consulta), sin model card detallada más allá de la mención del método de cuantización y los anchos de bit objetivo, y sin resultados de evaluación publicados. Por tanto, debe considerarse un experimento técnico reproducible más que un modelo listo para producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), cuantizado con método Any-Rate |
| Parametros totales | 1.687.669.760 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper-large-v3 base admite ventanas de audio de 30 s) |
| Tipos de cuantizacion | 2, 2,5, 3, 3,5, 4, 6 y 8 bits (método Any-Rate) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8-bit según tags) |

## Arquitectura y entrenamiento

El modelo base, openai/whisper-large-v3, es un transformer encoder-decoder con aproximadamente 1,55 mil millones de parámetros entrenado por OpenAI sobre cientos de miles de horas de audio supervisado y pseudo-etiquetado, con capacidad de transcripción y traducción multilingüe. Whisper-large-v3 incorpora mejoras sobre v2 en datos de entrenamiento, tokenizer multilingüe y robustez frente a ruido y acentos, y utiliza un esquema de ventanas de 30 segundos para procesar audio de duración arbitraria.

La contribución de este repositorio no es un reentrenamiento, sino una cuantización post-entrenamiento con el método Any-Rate, que según la model card permite generar pesos a múltiples anchos de bit (de 2 a 8 bits) de forma flexible. No se especifica en la información disponible el algoritmo concreto de cuantización (por ejemplo, si es uniforme por canal, con escala aprendida o con calibración sobre un conjunto de datos), ni el número de tokens o composición del dataset de calibración, ni si hubo ajuste fino posterior a la cuantización. Tampoco se documenta si se aplicó RLHF o DPO, algo que en el modelo base de Whisper no forma parte del pipeline habitual de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto, capacidad heredada del modelo base Whisper-large-v3.
- Traducción de voz a texto: el modelo base soporta traducción al inglés desde múltiples idiomas.
- Procesamiento de audio de hasta 30 segundos por ventana, con posibilidad de encadenar ventanas para audios más largos mediante el pipeline de Hugging Face.
- Multilingüismo: heredado del modelo base, aunque la lista exacta de idiomas no está especificada en la información disponible.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, visión ni audio más allá del ASR estándar.
- No se documentan capacidades de razonamiento multi-paso ni generación de código.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo puede procesar audio en ventanas de 30 segundos y encadenarlas para generar transcripciones completas, con la ventaja de que la versión cuantizada reduce la huella de memoria frente al Whisper-large-v3 en fp16.
- Subtitulado automático de vídeo: integrable en pipelines de generación de subtítulos (por ejemplo, con ffmpeg y el pipeline de ASR de Transformers) donde el coste por minuto de audio es un factor crítico.
- Despliegue en dispositivos con VRAM limitada: al ofrecer variantes de 2 a 8 bits, permite elegir el ancho de bit que quepa en GPUs de consumo o en entornos edge, a cambio de una posible pérdida de precisión que debe validarse.
- Investigación sobre cuantización: útil como artefacto de referencia para estudiar el impacto del método Any-Rate en la calidad de transcripción comparando las distintas tasas de bit.
- Preprocesado de datos de audio a gran escala: para generar transcripciones de corpus de audio en pipelines de investigación, donde el throughput y el coste de memoria importan más que la precisión absoluta.
- Prototipado rápido de aplicaciones de voz: permite montar demos de ASR con un modelo de 1,8 GB sin necesidad de infraestructura de GPU de gama alta.
- Evaluación comparativa de robustez: sirve para medir cómo degrada la cuantización agresiva (2-4 bits) la tasa de error de palabras en distintos idiomas y condiciones de ruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,8 GB, lo que corresponde a una de las variantes cuantizadas (probablemente 8 bits según los tags). Las variantes de 2 a 4 bits ocuparían previsiblemente entre 0,5 y 1 GB, aunque no se detalla el tamaño exacto por variante en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la variante de 8 bits; GPUs de consumo como RTX 3060, RTX 4060 o superiores deberían ser suficientes. Para mayor throughput, A100 o H100 en despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs modernas con 4 GB o más de VRAM, dado el tamaño del artefacto.
- Opciones de despliegue: pipeline de ASR de Transformers con safetensors; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI, que no están orientados a Whisper de forma estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoonkiLee/whisper-large-v3-AR2to8 | 1.687.669.760 | Ventanas de 30 s (heredado) | 2 a 8 bits (Any-Rate) | Apache 2.0 | Hugging Face, 6 descargas |
| openai/whisper-large-v3 | ~1.550 millones | Ventanas de 30 s | fp16/fp32 | Apache 2.0 | Hugging Face, ampliamente adoptado |
| openai/whisper-large-v3-turbo | ~809 millones | Ventanas de 30 s | fp16 | Apache 2.0 | Hugging Face, muy adoptado |
| distil-whisper/distil-large-v3 | ~756 millones | Ventanas de 30 s | fp16 | MIT/Apache según variante | Hugging Face, adoptado |

La comparativa se basa en los datos públicos de los modelos base; no hay resultados de benchmarks de la variante cuantizada que permitan comparar calidad de transcripción.

## Limitaciones y advertencias

- Artefacto con muy baja adopción (6 descargas, 0 likes) y sin evaluación publicada: no hay evidencia de que la cuantización preserve la calidad de transcripción del modelo base.
- La model card es mínima y no documenta el algoritmo de cuantización, el dataset de calibración ni el proceso de validación, lo que dificulta reproducir o auditar el artefacto.
- La cuantización agresiva (2-4 bits) puede degradar notablemente la tasa de error de palabras, especialmente en idiomas de bajos recursos o audio con ruido; debe validarse en el dominio de uso concreto.
- Riesgo de alucinación: Whisper es conocido por generar texto plausible en silencios o segmentos ambiguos; la cuantización puede agravar este comportamiento.
- No se especifica la lista de idiomas soportados en esta variante; se hereda del modelo base pero sin garantía documentada.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto derivado conviene verificar que el método Any-Rate no imponga restricciones adicionales (no documentadas).
- No se documenta soporte para tool calling, agentes ni otras capacidades más allá del ASR, por lo que no debe asumirse.
- El tamaño del repo (1,8 GB) sugiere que solo se publica una variante de las múltiples tasas de bit anunciadas; conviene verificar qué archivos contiene el repositorio antes de asumir disponibilidad de todas las tasas.

## Enlaces

- Hugging Face: https://huggingface.co/HoonkiLee/whisper-large-v3-AR2to8
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
- Documentación de Whisper en Transformers: https://huggingface.co/docs/transformers/model_doc/whisper
