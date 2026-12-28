# Helsinki-NLP/opus-mt-bem-en

## Resumen

opus-mt-bem-en es un modelo de traducción automática neuronal desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Traduce exclusivamente de bemba (bem), una lengua bantú hablada principalmente en Zambia, al inglés (en). El modelo se ha entrenado con datos paralelos del corpus OPUS y sigue la arquitectura transformer-align habitual de la familia OPUS-MT.

Se distribuye bajo licencia Apache 2.0 y está disponible en formato de pesos PyTorch, TensorFlow y Marian, lo que facilita su integración en pipelines de traducción mediante la librería transformers. Es relevante para escenarios de traducción de lenguas de bajos recursos, donde los modelos multilingües genéricos suelen ofrecer coberturas limitadas, y para documentar el estado del arte en pares lingüísticos minoritarios.

El repositorio ocupa 0,9 GB y cuenta con 131 descargas en Hugging Face. No se dispone de información sobre parámetros, longitud de contexto ni idiomas adicionales más allá del par bem-en especificado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (transformer-align) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bem (origen) y en (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch, TensorFlow y Marian (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer-align, una variante de transformer encoder-decoder con alineación de atención, típica de la familia OPUS-MT. El preprocesamiento combina normalización de texto y tokenización mediante SentencePiece. El entrenamiento se realizó exclusivamente con el par de idiomas bem-en procedente del corpus OPUS, aunque no se detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de refuerzo como RLHF o DPO.

No se documentan innovaciones técnicas adicionales más allá del esquema estándar de traducción neuronal supervisada de OPUS-MT. El modelo se publicó originalmente el 18 de diciembre de 2019 (según los pesos originales enlazados) y se subió a Hugging Face en marzo de 2022.

## Capacidades

- Traducción de texto de bemba a inglés en modalidad text2text-generation.
- Pipeline de traducción integrado en la librería transformers.
- Compatible con endpoints de Hugging Face (endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- El soporte multilingüe se limita al par bem-en indicado.

## Casos de uso

- Traducción de documentación administrativa en Zambia: el modelo permite convertir textos oficiales en bemba a inglés para su publicación o archivado, aprovechando que está entrenado específicamente con datos OPUS de ese par.
- Localización de contenido web para comunidades bemba-parlantes: se puede integrar en un pipeline de traducción automática para renderizar contenido en inglés a partir de originales en bemba.
- Procesamiento de corpus de investigación lingüística: investigadores en lenguas bantúes pueden usar el modelo para generar traducciones de referencia en estudios comparativos o para anotar corpus.
- Sistemas de atención al ciudadano: ayuntamientos o ONG que atienden a población bemba-parlante pueden emplear el modelo para traducir consultas o formularios al inglés antes de su revisión humana.
- Traducción de transcripciones de medios: transcripciones en bemba de radio o televisión pueden traducirse a inglés para su indexación y búsqueda.
- Evaluación de modelos de traducción de bajos recursos: sirve como línea base para comparar el rendimiento de modelos multilingües más grandes en el par bem-en.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bem.en | 33.4 | 0.491 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB, por lo que la inferencia en fp32 o fp16 debería caber en GPUs de consumo con suficiente memoria, aunque no se confirma el número de parámetros.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es probable que funcione en GPUs de consumo como RTX 3060 o superiores, pero no hay datos oficiales.
- Cabe en GPU de consumo: no confirmado, aunque el tamaño de 0,9 GB sugiere que sí en la mayoría de GPUs modernas.
- Opciones de despliegue: transformers (PyTorch/TensorFlow), Marian, y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta soporte nativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bem-en | no disponible | no disponible | BLEU 33.4 (JW300.bem.en) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-mul-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| NLLB-200 (Meta) | hasta 54.5B | no disponible | no disponible para bem-en | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (Meta) | hasta 12B | no disponible | no disponible para bem-en | MIT | Hugging Face |

No se dispone de datos comparativos de rendimiento para los modelos alternativos en el par bem-en en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse con corpus OPUS puede heredar sesgos de las fuentes JW300 y otras.
- Riesgo de alucinación: inherente a los modelos de traducción neuronal, especialmente con entradas fuera de dominio.
- Limitaciones de contexto o idioma: el modelo solo está entrenado para bem-en; no soporta otros pares ni direcciones inversas (en-bem).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias de los corpus subyacentes (JW300) para usos concretos.
- Caveats para producción: no hay información sobre longitud máxima de secuencia, tokens especiales ni requisitos de normalización previa más allá de la normalización mencionada en la model card. El rendimiento BLEU de 33.4 se ha medido en JW300.bem.en, un dominio concreto, por lo que puede degradarse en otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bem-en
- OPUS-MT train README: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bem-en/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bem-en/opus-2019-12-18.zip
- Traducciones de test: https://object.pouta.csc.fi/OPUS-MT-models/bem-en/opus-2019-12-18.test.txt
- Puntuaciones de test: https://object.pouta.csc.fi/OPUS-MT-models/bem-en/opus-2019-12-18.eval.txt
- Paper OPUS-MT (DOI): https://doi.org/10.1007/s10579-023-09704-w
