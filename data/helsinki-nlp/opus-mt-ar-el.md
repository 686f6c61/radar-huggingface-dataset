# Helsinki-NLP/opus-mt-ar-el

## Resumen

El modelo Helsinki-NLP/opus-mt-ar-el es un sistema de traducción automática neuronal especializado en el par de idiomas árabe a griego moderno. Desarrollado por el grupo de investigación de Lenguajes y Traducción de la Universidad de Helsinki, este modelo forma parte de la familia OPUS-MT, un proyecto que busca democratizar la traducción automática neuronal mediante el entrenamiento y la publicación de modelos abiertos para cientos de pares de idiomas, especialmente aquellos con recursos limitados.

Se trata de un modelo basado en la arquitectura transformer-align, un transformer estándar de tipo encoder-decoder entrenado con datos paralelos del corpus OPUS. El modelo está orientado específicamente a la traducción de textos árabe-griego moderno, con un enfoque en la normalización y tokenización mediante SentencePiece para ambos idiomas. Su relevancia radica en su licencia permisiva (Apache 2.0) y su tamaño relativamente compacto, lo que permite su despliegue en infraestructuras modestas sin necesidad de GPUs de gran capacidad.

El modelo ha sido entrenado específicamente para traducir de árabe (incluyendo variantes dialectales como arz) a griego moderno, lo que lo convierte en una herramienta útil para aplicaciones de traducción en contextos donde este par de idiomas es poco común en los sistemas comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (transformer-align) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de traducción por segmentos) |
| Tipos de cuantización | no disponible en la información proporcionada; compatible con cuantización estándar de transformers (fp32, fp16, int8) |
| Idiomas soportados | Árabe (ara, arz y otras variantes) como origen; griego moderno (ell) como destino |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch/TensorFlow (transformers); safetensors no confirmado, modelo original en zip |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura transformer-align, que es una implementación de transformer encoder-decoder optimizada para tareas de traducción automática. Esta arquitectura consta de un codificador que procesa la secuencia de origen y un decodificador que genera la secuencia de destino, con mecanismos de atención que permiten alinear las representaciones de ambos idiomas. El preprocesamiento combina normalización de texto con tokenización SentencePiece, utilizando vocabularios de 32.000 tokens para ambos idiomas (spm32k, spm32k).

El entrenamiento se realizó con datos paralelos procedentes del repositorio OPUS, que agrega corpus de múltiples fuentes como OpenSubtitles, TED Talks, JW300 y otros. El modelo fue entrenado en julio de 2020 (versión opus-2020-07-03) como parte del proyecto Tatoeba-Challenge, que busca construir modelos de traducción para pares de idiomas con bajos recursos. Los idiomas de origen incluyen múltiples variantes del árabe (apc, ara, arq, arq_Latn, afb, ara_Latn, apc_Latn, arz), lo que aporta cierta robustez frente a la variabilidad dialectal del árabe, mientras que el idioma de destino es exclusivamente griego moderno (ell). No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de técnicas de ajuste como RLHF o DPO, que no son estándar en modelos de traducción de esta generación.

## Capacidades

- Traducción de texto de árabe a griego moderno, incluyendo variantes dialectales del árabe en la entrada.
- Generación de texto en griego moderno a partir de entrada en árabe, con alineación a nivel de frase.
- Procesamiento de texto normalizado con tokenización SentencePiece (32.000 tokens por idioma).
- Soporte para inferencia en lotes (batch processing) mediante la librería transformers.
- Compatibilidad con el pipeline de traducción de Hugging Face (`text2text-generation`).
- No dispone de soporte para tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de pensamiento (thinking mode).
- Capacidad multilingüe limitada exclusivamente al par árabe-griego.

## Casos de uso

- Traducción de documentación técnica árabe a griego: el modelo puede traducir manuales, guías y documentación de productos para audiencias griegas, aprovechando su entrenamiento con corpus OPUS que incluye textos técnicos y de divulgación.
- Localización de sitios web y aplicaciones: integrado en pipelines de localización, permite traducir contenido web del árabe al griego moderno de forma automatizada, con la ventaja de su licencia Apache 2.0 que permite uso comercial sin restricciones.
- Traducción de subtítulos y contenido audiovisual: el corpus de entrenamiento de OPUS incluye OpenSubtitles, lo que hace al modelo adecuado para traducir subtítulos entre ambos idiomas, aunque con las limitaciones propias de un modelo entrenado con datos de dominio general.
- Atención al cliente multilingüe: en entornos donde se atiende a clientes arabófonos en Grecia, el modelo puede traducir consultas y respuestas en tiempo real, aunque se recomienda supervisión humana para textos críticos.
- Traducción de contenido periodístico y noticias: útil para medios de comunicación que necesiten traducir noticias del árabe al griego, con la ventaja de un modelo ligero que puede desplegarse en infraestructura local sin depender de APIs externas.
- Investigación académica en traducción automática: como modelo de referencia para experimentos de comparación en pares de idiomas de bajos recursos, especialmente en estudios sobre traducción árabe-griego y evaluación de modelos OPUS-MT.
- Procesamiento de corpus paralelos: para investigadores que necesiten generar traducciones automáticas de corpus árabes a griego con fines de análisis lingüístico o creación de nuevos recursos.

## Benchmarks y rendimiento

| Test set | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.ara.ell | 43,9 | 0,636 |

El modelo reporta un BLEU de 43,9 y un chr-F de 0,636 en el conjunto de prueba Tatoeba-test.ara.ell. La penalización por brevedad (brevity_penalty) es de 0,993 y la longitud de referencia (ref_len) es de 2.009,0 tokens. No se han publicado resultados adicionales de benchmarks (como MMLU, HumanEval o GSM8K, que no son aplicables a un modelo de traducción) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 0,9 GB, lo que sugiere que el modelo completo en precisión fp32 ocupa aproximadamente esa cantidad en disco; en memoria durante la inferencia, un modelo transformer de este tamaño suele requerir entre 1 y 2 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se recomiendan GPUs consumer como NVIDIA GTX 1650, RTX 3060 o superiores. También puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU con latencia aceptable para uso no intensivo.
- Opciones de despliegue: transformers (PyTorch/TensorFlow), Hugging Face Inference Endpoints, y potencialmente conversión a formatos como ONNX o CTranslate2 para optimización. No se confirma soporte nativo en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BLEU (Tatoeba ara-el) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-ar-el | no disponible | no disponible (traducción por segmentos) | 43,9 | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-el | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada. Los modelos de la familia OPUS-MT comparten arquitectura y licencia, diferenciándose por el par de idiomas. Otras alternativas comerciales como Google Translate o DeepL no son comparables en términos de licencia abierta ni de despliegue local.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado con corpus OPUS, el modelo puede reflejar sesgos presentes en los datos de entrenamiento (dominio de textos religiosos, subtítulos y contenido web), lo que puede afectar a la representación de ciertos temas o registros.
- Riesgo de alucinación: como todo modelo de traducción neuronal, puede generar traducciones incorrectas, omitir información o producir texto gramaticalmente correcto pero semánticamente erróneo, especialmente en frases largas o ambiguas.
- Limitaciones de contexto: al ser un modelo de traducción por segmentos, no está diseñado para mantener coherencia a lo largo de documentos extensos; la traducción se realiza frase a frase, lo que puede degradar la calidad en textos con referencias cruzadas.
- Limitaciones de idioma: el modelo solo traduce de árabe a griego moderno; no soporta otros pares de idiomas ni traducción inversa (griego a árabe). El árabe de entrada incluye múltiples variantes, pero la calidad puede variar según el dialecto.
- Restricciones de licencia: la licencia Apache-2.0 permite uso comercial, modificación y distribución, siempre que se incluya el aviso de copyright y la licencia. No hay restricciones adicionales conocidas.
- Caveats para producción: el modelo fue entrenado en 2020 y no ha recibido actualizaciones posteriores; para aplicaciones críticas se recomienda validación humana y evaluación en el dominio específico. El tamaño del repositorio (0,9 GB) y la ausencia de datos sobre parámetros exactos dificultan la estimación precisa de requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ar-el
- OPUS readme (Tatoeba-Challenge): https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/ara-ell/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-ell/opus-2020-07-03.zip
- Traducciones del conjunto de prueba: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-ell/opus-2020-07-03.test.txt
- Puntuaciones del conjunto de prueba: https://object.pouta.csc.fi/Tatoeba-MT-models/ara-ell/opus-2020-07-03.eval.txt
- Paper de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
