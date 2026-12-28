# Helsinki-NLP/opus-mt-tc-big-itc-ar

## Resumen

opus-mt-tc-big-itc-ar es un modelo de traducción automática neuronal (NMT) desarrollado por el Grupo de Investigación en Tecnología del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Su función es traducir desde lenguas itálicas (catalán, francés, gallego, italiano, portugués, rumano y español) hacia árabe, empleando para ello una única arquitectura multilingüe con etiquetas de idioma de destino.

El modelo se basa en la arquitectura transformer de tipo "big" entrenada originalmente con el framework Marian NMT y convertida posteriormente a PyTorch para su uso con la librería transformers de Hugging Face. Cuenta con aproximadamente 239,4 millones de parámetros, entrada y salida de texto (text2text-generation), y una ventana de contexto que en estos modelos Marian suele situarse en torno a 512 tokens (dato no confirmado en la ficha). Su relevancia radica en que ofrece una solución abierta, con licencia permisiva (Apache 2.0 y CC-BY 4.0), para uno de los pares lingüísticos menos cubiertos en traducción automática de alta calidad como es el itálico→árabe, y en su integración directa en pipelines de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (seq2seq, Marian NMT) |
| Parametros totales | 239.397.951 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los modelos Marian suelen usar 512 tokens, sin confirmar en la ficha) |
| Tipos de cuantizacion | No especificado por el autor (compatible con cuantización dinámica int8/fp16 en PyTorch/transformers) |
| Idiomas soportados | Origen: catalán (ca), francés (fr), gallego (gl), italiano (it), latín (lat_Latn), portugués (pt), rumano (ro), español (es). Destino: árabe (ar) y variantes (ajp, apc, ara, arq, ary, arz) |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | Safetensors, PyTorch, TensorFlow; conversión a GGUF posible mediante herramientas Marian |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder de tipo "big" de Marian NMT, con atención encoder-decoder estándar y decodificación autorregresiva. El entrenamiento se realizó con datos paralelos procedentes del corpus OPUS mediante los pipelines del proyecto OPUS-MT-train, empleando el esquema multilingüe donde la lengua origen se indica implícitamente por el texto y la lengua destino mediante un token inicial como `>>ara<<`.

La model card no proporciona números exactos de tokens de entrenamiento ni detalles sobre el dataset de composición más allá de referirse a OPUS. No se indica el uso de técnicas específicas de alineación como RLHF o DPO (no aplica en modelos NMT tradicionales) ni de innovaciones como decodificación especulativa. El modelo se entrenó sobre una colección común del reto Tatoeba (OPUS-TC), con una versión original del 9 de agosto de 2022.

## Capacidades

- Traducción automática de texto entre las lenguas itálicas (catalán, francés, gallego, italiano, portugués, rumano, español) y árabe, incluyendo variantes dialectales etiquetadas.
- Generación de texto a texto (text2text-generation).
- Soporte de etiquetas de idioma de destino (`>>ara<<`, `>>ary<<`, `>>arz<<`, `>>apc<<`, `>>ajp<<`, `>>arq<<`) para especificar la variedad de árabe de salida.
- Capacidades multilingües limitadas al conjunto de lenguas origen y destino declarado.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Traducción de documentación técnica y manuales: el modelo puede integrarse en procesos de localización de documentación en español, francés o italiano a árabe, con calidad suficiente para textos generales y la ventaja de no requerir APIs comerciales.
- Atención al cliente multilingüe: traducción de mensajes entrantes en varias lenguas itálicas a árabe para su clasificación o respuesta posterior, aunque el modelo no gestiona diálogo multi-turno por sí mismo.
- Traducción de titulares y noticias de prensa digital: el modelo puede emplearse en pipelines ETL de medios que publiquen en varias lenguas europeas y necesiten una versión en árabe para audiencias regionales.
- Investigación lingüística y corpus paralelos: generación de traducciones de referencia o preliminares para estudios de alineación entre lenguas románicas y árabe.
- Localización de contenidos web y e-commerce: traducción automática de fichas de producto y reseñas de usuarios desde español, francés o italiano hacia árabe.
- Traducción en entornos con recursos limitados: al ser un modelo de 239 M de parámetros, puede desplegarse en hardware modesto o en entornos offline, útil para organizaciones humanitarias o administraciones con requisitos de privacidad.
- Detección previa a traducción humana: como paso de pre-traducción en flujos de trabajo de traductores profesionales que revisan la salida generada.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (métricas verificadas = false):

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| cat-ara | flores101-devtest | 18,9 | 0,52029 |
| fra-ara | flores101-devtest | 19,5 | 0,52573 |
| glg-ara | flores101-devtest | 19,2 | 0,51181 |
| ita-ara | flores101-devtest | 15,0 | 0,49401 |
| por-ara | flores101-devtest | 20,2 | 0,53356 |
| ron-ara | flores101-devtest | 18,4 | 0,51849 |
| spa-ara | flores101-devtest | 14,3 | 0,47872 |
| ita-ara | tatoeba-test-v2021-08-07 | 25,7 | 0,53797 |
| spa-ara | tatoeba-test-v2021-08-07 | 26,6 | 0,55520 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp32/fp16 (modelo de 239 M de parámetros), reducible a menos de 1 GB con cuantización int8.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o más (GTX 1650, RTX 3060, RTX 4090) es suficiente; en entornos de servidor, A100 y H100 no son necesarias pero permiten mayor throughput por batch.
- Cabe en GPU de consumo: sí, incluso en CPU con latencia moderada.
- Opciones de despliegue: transformers (PyTorch/TensorFlow), vLLM no aplica de forma nativa para Marian pero es posible vía pipeline de traducción, conversión a GGUF para llama.cpp, integración en FastAPI o servicios de inferencia; los endpoints de Hugging Face son compatibles.
- Latencia y throughput estimados: no disponibles de forma oficial; en GPU de consumo se espera una latencia por frase del orden de decenas de milisegundos, sin datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas origen/destino | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| opus-mt-tc-big-itc-ar | 239 M | No disponible | itc (ca, fr, gl, it, pt, ro, es) → ar | BLEU 14,3-20,2 (FLORES), 25,7-26,6 (Tatoeba) | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| opus-mt-tc-big-itc-* (otros destinos) | ~239 M | No disponible | itc → otras lenguas | No disponible en esta ficha | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos NLLB-200 (Meta) | 54 M-54 B | Variable | 200 lenguas, incluido ar | No disponible en esta ficha | CC-BY-NC (restricciones comerciales) | Hugging Face |
| M2M-100 (Meta) | 418 M-10 B | ~1024 tokens | 100 lenguas | No disponible en esta ficha | MIT | Hugging Face |

## Limitaciones y advertencias

- Sesgos y contenido: entrenado sobre corpus públicos (OPUS) que pueden contener sesgos históricos y contenido ofensivo; la model card incluye un aviso expreso (CONTENT WARNING).
- Riesgo de alucinación: al ser un modelo NMT dedicado, puede producir traducciones fluidas pero incorrectas, especialmente con entidades raras o terminología especializada.
- Cobertura limitada: solo traduce hacia árabe desde las siete lenguas itálicas indicadas; no funciona para otros idiomas ni direcciones inversas.
- Restricciones de licencia: doble licencia (Apache 2.0 o CC-BY 4.0); para uso comercial ambos son permisivos pero debe verificarse la atribución requerida en CC-BY.
- Longitud de contexto: no documentada; los modelos Marian suelen truncar entradas largas, lo que puede requerir segmentación previa.
- Etiqueta de idioma obligatoria: es necesario incluir el token `>>xx<<` al inicio para indicar el árabe de destino; su ausencia degrada la salida.
- Variantes dialectales: la calidad para dialectos (egipcio, levantino, etc.) no está evaluada en los benchmarks publicados, que solo cubren árabe estándar.
- Modelo de 2022: no incorpora mejoras recientes en NMT, por lo que puede quedar por detrás de modelos más nuevos en calidad o eficiencia.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-ar
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio de entrenamiento: https://github.com/Helsinki-NLP/Opus-MT-train
- Documentation de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README de modelos itc-ara: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/itc-ara/README.md
- Corpus OPUS: https://opus.nlpl.eu/
- Pesos originales Marian: https://object.pouta.csc.fi/Tatoeba-MT-models/itc-ara/opusTCv20210807_transformer-big_2022-08-09.zip
