# Helsinki-NLP/opus-mt-bcl-fi

## Resumen

opus-mt-bcl-fi es un modelo de traducción automática neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigación Helsinki-NLP de la Universidad de Helsinki. Traduce del bcl (bicolano o bikol, una lengua filipina de la región de Bicol) al finés (fi). Resuelve una combinación lingüística de bajos recursos poco cubierta por sistemas comerciales.

Se trata de un modelo de arquitectura transformer-align (transformer encoder-decoder atención alineada) entrenado sobre datos del corpus OPUS, con preprocesado de normalización y tokenización mediante SentencePiece. El repositorio ocupa 0,9 GB y se distribuye bajo licencia Apache 2.0 en formato compatible con la librería transformers.

Su relevancia radica en ser una pieza abierta y ligera dentro del ecosistema OPUS-MT: un modelo dedicado y de fácil despliegue para una dirección de traducción muy específica, útil para pipelines multilingües de bajo coste y para investigación en traducción de lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (transformer-align) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en formato PyTorch; permite conversión a otros formatos) |
| Idiomas soportados | bcl (origen) y fi (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch / TensorFlow (librería transformers), pesos originales en el ZIP de OPUS |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-align de Marian, un transformer encoder-decoder con alineación de atención, pensado para traducción automática. El preprocesado combina normalización de texto y tokenización por SentencePiece. No se dispone de información detallada sobre el número de parámetros, la longitud máxima de secuencia ni el tamaño del vocabulario en la documentación publicada.

El entrenamiento se realizó con el pipeline del proyecto OPUS-MT (Helsinki-NLP) sobre el corpus OPUS. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, el uso de fines de ajuste específicos (RLHF/DPO) ni innovaciones técnicas adicionales. Los pesos originales corresponden a la versión opus-2020-01-08.

## Capacidades

- Traducción de texto del bcl al finés en una única dirección (bcl->fi).
- Traducción frase a frase con tokenización SentencePiece y normalización previa.
- Compatible con la librería transformers (pipeline de translation) y con TensorFlow/PyTorch.
- Integración en servicios HTTP mediante la infraestructura estándar de inferencia de transformers.
- Soporte limitado a dos idiomas concretos; no cubre otras direcciones.
- Sin capacidades detectadas de tool calling, agentes, visión, audio ni razonamiento multietapa.

## Casos de uso

- Traducción de documentación comunitaria al finés: el modelo permite traducir textos cortos de recursos en bcl a finés para publicación en repositorios lingüísticos.
- Investigación en traducción de lenguas de bajos recursos: sirve como línea base reproducible bcl->fi con métricas BLEU publicadas para comparar nuevos enfoques.
- Pipelines de corpus bilingüe: traducción masiva de conjuntos OPUS o similares para ampliar corpora paralelos bcl-finés.
- Integración en aplicaciones de traducción bajo demanda: servicio ligero para mostrar de forma automática contenido en bcl a hablantes de finés.
- Evaluación comparativa de modelos OPUS-MT: referencia dentro de benchmarks del proyecto para combinaciones lingüísticas pequeñas.
- Catalogación y archivo: traducción de metadatos y descripciones de obras en bcl a finés en bases documentales.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bcl.fi | 33.3 | 0.573 |

Son los únicos resultados publicados en la model card; no constan comparativas directas con otras combinaciones ni con variedades de bcl distintas.

## Requisitos de hardware

- Tamaño del repo: 0,9 GB; caben típicamente en GPU con 2-4 GB de VRAM, aunque el número exacto de parámetros no está documentado.
- Inferencia en CPU viable para volúmenes moderados; GPU (por ejemplo, RTX 3060 o superiores) acelera el procesamiento por lotes.
- Se puede ejecutar con transformers (PyTorch/TensorFlow); despliegue mediante servidores estándar de transformers o TGI si hay soporte para Marian, así como conversión a otros formatos siempre que la comunidad los produzca.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Dirección | Arquitectura | Licencia | Tamaño repo |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bcl-fi | bcl -> fi | transformer-align | Apache 2.0 | 0,9 GB |
| Otros modelos OPUS-MT bcl-* | bcl -> otras lenguas | transformer-align | Apache 2.0 | variable |
| Modelos OPUS-MT de lenguas de bajos recursos filipinas | filipinas -> otras lenguas | transformer-align | Apache 2.0 | variable |

No hay disponibles comparativas de rendimiento con modelos no OPUS-MT para esta combinación.

## Limitaciones y advertencias

- Restringido a una única dirección (bcl -> fi); no traduce del finés al bcl ni a otros idiomas.
- Lengua de muy bajos recursos: calidad limitada por los datos disponibles en OPUS; posibles errores en vocabulario, morfología y nombres propios.
- Riesgo de alucinación y omisiones en textos largos; recomendable validar muestras.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del corpus OPUS utilizado.
- Sin información de sesgos ni de calidad en dominios especializados.
- Modelo creado en 2022; su mantenimiento depende de la comunidad.

## Enlaces

- https://huggingface.co/Helsinki-NLP/opus-mt-bcl-fi
- https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bcl-fi/README.md
- https://object.pouta.csc.fi/OPUS-MT-models/bcl-fi/opus-2020-01-08.zip
- https://object.pouta.csc.fi/OPUS-MT-models/bcl-fi/opus-2020-01-08.test.txt
- https://object.pouta.csc.fi/OPUS-MT-models/bcl-fi/opus-2020-01-08.eval.txt
- https://doi.org/10.1007/s10579-023-09704-w
