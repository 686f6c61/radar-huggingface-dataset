# alphaedge-ai/mbart-large-50-ita-32768

## Resumen

`alphaedge-ai/mbart-large-50-ita-32768` es una version podada (trimming) del modelo multilingue `facebook/mbart-large-50` de Meta AI, optimizada para italiano mediante la reduccion del vocabulario del tokenizador. El modelo conserva la arquitectura seq2seq de mBART-50 pero reduce el vocabulario de 250.054 a 32.768 tokens, lo que recorta el numero de parametros un 36,44% (de 611.129.542 a 388.411.392) y el tamano del repositorio a 3,5 GB.

La poda se realizo con el metodo de trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el italiano. Se mantienen los 52 codigos de idioma originales de mBART-50 y el token `<mask>`, asi como el formato de tokenizador `[lang_code] X [eos]`.

Es relevante porque permite desplegar un modelo de traduccion y generacion texto-a-texto multilingue con una huella de memoria notablemente menor, a costa de perder rendimiento en idiomas distintos del italiano. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Italiano (optimizado); se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del repositorio:

| Metrica | Original (mBART-50) | Podado |
|---|---|---|
| Vocabulario | 250.054 tokens | 32.768 tokens |
| Parametros | 611.129.542 | 388.411.392 |
| Reduccion de parametros | — | 36,44% |
| Reduccion de vocabulario | — | 86,90% |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/mbart-large-50`, un transformer encoder-decoder de tipo seq2seq para generacion texto-a-texto y traduccion automatica multilingue, descrito en el paper arXiv:2008.00401. No se ha reentrenado desde cero: la modificacion consiste en reducir el vocabulario del tokenizador a 32.768 tokens y ajustar las matrices de embeddings y de proyeccion de salida en consecuencia.

El proceso de trimming empleo 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar que tokens del vocabulario original son necesarios para el italiano. Los 52 codigos de idioma de mBART-50 (`ar_AR` ... `sl_SI`) y el token `<mask>` se mantienen, junto con el formato original del tokenizador `[lang_code] X [eos]`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas adicionales de alineacion.

## Capacidades

- Generacion de texto texto-a-texto (pipeline `text2text-generation`).
- Traduccion automatica multilingue, con rendimiento optimizado para italiano.
- Conserva los 52 codigos de idioma de mBART-50, aunque el rendimiento en idiomas distintos del italiano puede degradarse al haberse eliminado tokens poco frecuentes en ellos.
- Uso del token `<mask>` para tareas de denoising y relleno.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion italiano a otros idiomas y viceversa: el modelo conserva los codigos de idioma de mBART-50 y el formato `[lang_code] X [eos]`, por lo que puede usarse para traducir entre italiano y los 52 idiomas soportados, con mejor rendimiento esperado en el par que involucra italiano.
- Generacion de resumenes y parafraseo en italiano: al ser un modelo seq2seq texto-a-texto, puede recibir un texto en italiano y devolver una version resumida o reformulada.
- Procesamiento de documentos italianos a gran escala: la reduccion del 36,44% de parametros y del 86,90% de vocabulario disminuye la huella de memoria, lo que facilita el despliegue en entornos con recursos limitados.
- Normalizacion y limpieza de texto italiano: tareas de reescritura, correccion o estandarizacion de contenido en italiano dentro de pipelines de datos.
- Investigacion sobre tecnicas de trimming: el modelo sirve como referencia reproducible para evaluar el impacto de la poda de vocabulario en un modelo seq2seq multilingue.
- Prototipado de sistemas de traduccion en entornos con GPU consumer: el menor tamano permite experimentar con mBART-50 en hardware mas modesto que el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 388.411.392 parametros en precision completa (fp32) serian aproximadamente 1,55 GB solo de pesos, y en fp16/bf16 alrededor de 0,78 GB, mas el overhead de activaciones y del tokenizador.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: por el tamano de pesos, es previsible que quepa en GPU consumer con suficiente VRAM, pero no se documenta una lista concreta.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModel` y `AutoTokenizer`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-ita-32768` | 388.411.392 | 32.768 | No disponible | MIT | Podado para italiano |
| `facebook/mbart-large-50` | 611.129.542 | 250.054 | No disponible | MIT | Modelo original multilingue |
| Otros modelos seq2seq comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del italiano puede degradarse, ya que se eliminaron tokens poco frecuentes en esos idiomas.
- La reduccion de vocabulario puede afectar a la calidad en dominios con terminologia especializada o poco representada en los 200.000 textos usados para el trimming.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq; no se documentan evaluaciones de fidelidad.
- No se documenta la longitud maxima de contexto soportada.
- La licencia MIT permite uso comercial, pero no se documentan garantias ni evaluaciones de seguridad.
- El modelo tiene pocas descargas (22) y ningun like en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- No se han publicado benchmarks que confirmen que el rendimiento sea equivalente al del modelo original en italiano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-ita-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
