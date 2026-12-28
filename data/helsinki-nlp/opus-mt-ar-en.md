# Helsinki-NLP/opus-mt-ar-en

## Resumen

opus-mt-ar-en es un modelo de traducción automática neuronal especializado en la dirección árabe a inglés, desarrollado por el grupo de investigación de lenguaje natural de la Universidad de Helsinki (Helsinki-NLP) dentro del proyecto OPUS-MT. Convierte texto en árabe a inglés mediante una arquitectura transformer "align" entrenada sobre corpus paralelos del proyecto OPUS.

El modelo forma parte de la colección OPUS-MT, una familia de más de mil sistemas de traducción publicados con licencia Apache 2.0 y pensados para despliegue ligero y multilingüe. Su relevancia actual radica en que ofrece traducción árabe-inglés con pesos abiertos y compatibilidad con la librería transformers, lo que permite integrarlo en pipelines propios sin depender de APIs comerciales.

La información pública del repositorio no detalla el número exacto de parámetros ni la longitud de contexto; el tamaño del repositorio es de 2,7 GB e incluye pesos en varios formatos (PyTorch, TensorFlow y Rust).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante "transformer-align" de Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (origen) e ingles (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, TensorFlow y Rust (repositorio de 2,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer de Marian, en su variante "transformer-align", que incorpora mecanismos de alineación entre tokens de origen y destino. El preprocesamiento combina normalización de texto y tokenización mediante SentencePiece. Se trata de un modelo seq2seq encoder-decoder de traducción unidireccional árabe-inglés.

El entrenamiento se realizó sobre el corpus paralelo del proyecto OPUS, con los pesos originales publicados el 18 de diciembre de 2019 (opus-2019-12-18). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

## Capacidades

- Traducción automática de texto de árabe a inglés.
- Generación de texto seq2seq mediante la tarea text2text-generation de transformers.
- Compatibilidad con la infraestructura de inferencia de Hugging Face (endpoints_compatible).
- Soporte en múltiples frameworks: PyTorch, TensorFlow y Rust.
- No se dispone de información sobre tool calling, capacidades de agente, razonamiento multietapa ni thinking mode.

## Casos de uso

- Localización de contenidos: traducción de artículos, documentación o webs en árabe al inglés dentro de pipelines editoriales, usando el modelo como paso automático previo a revisión humana.
- Análisis de redes sociales: traducción de publicaciones y comentarios en árabe para su posterior clasificación, moderación o análisis de sentimiento en inglés.
- Procesamiento de noticias: conversión de titulares y cuerpos de noticias árabes a inglés para agregadores y sistemas de monitorización de medios.
- Atención al cliente multilingüe: traducción de mensajes de usuarios en árabe a inglés para que un sistema posterior (por ejemplo, un clasificador de intenciones o un chatbot) los procese en inglés.
- Investigación académica: normalización de corpus árabes a inglés para estudios comparativos o entrenamiento de modelos posteriores.
- Preprocesamiento de datos para fine-tuning: generación de pares árabe-inglés automáticos que sirvan como datos adicionales en proyectos de investigación lingüística.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba.ar.en | 49,4 | 0,661 |

No se han publicado en la información disponible resultados adicionales de benchmarks como MMLU, HumanEval o GSM8K, que resultan además poco aplicables a un modelo de traducción de propósito específico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 2,7 GB por incluir pesos en varios formatos, por lo que la carga en un solo framework debería requerir bastante menos memoria.
- GPU recomendadas: no disponible; modelos transformer pequeños de este tipo suelen funcionar en GPUs consumer, aunque la información disponible no confirma el tamaño exacto de parámetros.
- Cabe en GPU consumer: probable, pero no confirmado con datos de la ficha.
- Opciones de despliegue: transformers (PyTorch/TensorFlow), conversión a Rust, y cualquier runtime compatible con modelos Marian/transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma dirección (árabe-inglés) ni sobre modelos de la familia OPUS-MT con los que contrastar parámetros, contexto o rendimiento. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- El modelo es unidireccional (árabe a inglés); no traduce en sentido inverso.
- No se especifica la longitud máxima de contexto, lo que limita saber cómo se comporta con textos muy largos.
- El único benchmark publicado corresponde a Tatoeba, un conjunto de frases cortas, por lo que el rendimiento en documentos largos o dominios técnicos no está documentado.
- Riesgo de alucinación y de traducciones incorrectas en terminología especializada, nombres propios y variantes dialectales del árabe.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia.
- Es un modelo de 2019 (pesos originales opus-2019-12-18), por lo que puede estar superado por sistemas de traducción más recientes.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- README de entrenamiento OPUS-MT (ar-en): https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/ar-en/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/ar-en/opus-2019-12-18.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/ar-en/opus-2019-12-18.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/ar-en/opus-2019-12-18.eval.txt
- Paper de referencia (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
