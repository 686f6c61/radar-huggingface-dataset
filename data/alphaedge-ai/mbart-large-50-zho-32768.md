# alphaedge-ai/mbart-large-50-zho-32768

## Resumen

`alphaedge-ai/mbart-large-50-zho-32768` es una version podada (trimmed) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de traduccion de Meta AI. La poda se ha aplicado sobre el vocabulario, optimizado para chino, y reduce el numero de tokens del vocabulario de 250.054 a 32.768 (una reduccion del 86,90 %), lo que se traduce en un modelo del 36,44 % mas pequeno: 388.411.392 parametros frente a los 611.129.542 del original.

El objetivo es permitir el despliegue de un modelo de traduccion de calidad similar en entornos con presupuesto de memoria reducido. Se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>` con el formato de tokenizador original (`[lang_code] X [eos]`), aunque el rendimiento fuera del chino puede degradarse porque se han eliminado tokens poco frecuentes en el idioma seleccionado.

Es relevante para desarrolladores que necesiten inferencia de traduccion o generacion texto-a-texto en chino con un footprint de memoria menor, especialmente en GPU de consumo. El modelo esta publicado bajo licencia MIT y es compatible con los endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | zh (optimizado para chino; se conservan los 52 codigos de idioma de mBART-50) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 1.6 GB |
| Tamano de vocabulario | 32.768 tokens (original: 250.054) |
| Modelo base | facebook/mbart-large-50 |
| Pipeline | text2text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de mBART-50: un transformer encoder-decoder con atencion completa, disenado para traduccion automatica multilingue. No es un modelo MoE ni hibrido; todos sus parametros estan activos en cada pasada. El modelo no ha sido reentrenado: la adaptacion consiste en una reduccion de vocabulario (trimming) aplicada sobre el checkpoint base de Facebook, con los parametros de embedding y de salida recortados a las 32.768 entradas mas relevantes para chino.

El vocabulario podado se selecciono minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, un conjunto de datos destinado especificamente a la tecnica de trimming descrita en el blog de Hugging Face sobre el tema. Se mantienen intactos los 52 codigos de idioma y el token de mascara, de modo que el formato de entrada sigue siendo `[lang_code] X [eos]`. No se documenta en la informacion disponible si hubo fine-tuning posterior, RLHF ni DPO.

## Capacidades

- Generacion de texto texto-a-texto (seq2seq) en chino.
- Traduccion automatica desde y hacia chino usando los codigos de idioma de mBART-50.
- Reescritura, parafraseado y reformulacion de textos en chino.
- Resumen y simplificacion de texto condicionados por el codigo de idioma de entrada.
- Razonamiento y codigo: no disponibles de forma especifica; el modelo base no esta optimizado para tareas de codigo ni agentes.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: limitado; aunque se conservan los codigos de idioma, el vocabulario recortado esta optimizado para chino y puede degradar el rendimiento en otros idiomas.

## Casos de uso

- Traduccion chino-ingles y ingles-chino en servicios web: el modelo conserva los codigos de idioma y el formato `[lang_code] X [eos]`, por lo que puede integrarse en APIs de traduccion con consumo de memoria un 36,44 % menor que el mBART-50 original.
- Traduccion de documentacion tecnica y articulos en lotes: con 388 millones de parametros y pesos safetensors de 1,6 GB, es viable el procesamiento por lotes en una sola GPU de consumo.
- Generacion de texto chino en entornos con GPU limitada (por ejemplo, RTX 3060 de 12 GB): el modelo cabe sin cuantizacion adicional en precision completa o half precision.
- Reescritura y correccion de textos en chino en herramientas de edicion: la arquitectura seq2seq permite tareas de transformacion condicionadas por el codigo de idioma.
- Prototipado de pipelines multilingues en investigacion: sirve como base para experimentos de reduccion de vocabulario y comparacion de calidad frente al modelo original.
- Resumen de texto en chino: el modelo puede emplearse como bloque de resumen dentro de un pipeline mayor cuando el presupuesto de memoria es restrictivo.
- Traduccion de contenidos para SEO o marketing en chino: con latencia baja al haber menos tokens en el vocabulario, la codificacion y decodificacion son mas rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en precisión completa (fp32) para los pesos safetensors, mas memoria adicional para el estado de la atencion y los activos; inferior en fp16 o bf16.
- GPU recomendadas: A100, H100, L4, T4, RTX 4090, RTX 3090 para cargas de produccion; el modelo cabe tambien en GPU de consumo como RTX 3060 (12 GB) o RTX 4060 Ti (16 GB).
- Cabe en GPU consumer: si, en la mayoria de GPU consumer con 8 GB o mas.
- Opciones de despliegue: libreria transformers (carga directa con `AutoModel` y `AutoTokenizer`), vLLM, TGI, y conversion a GGUF para llama.cpp u Ollama si se requiere.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-zho-32768 | 388.411.392 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | ~611 M | no disponible | MIT | Hugging Face |
| facebook/nllb-200-distilled-600M | ~600 M | no disponible | CC-BY-NC 4.0 | Hugging Face |

Frente al mBART-50 original, esta version reduce el tamano un 36,44 % y el vocabulario un 86,90 %, a cambio de un posible peor rendimiento fuera del chino. El modelo distilado de NLLB-200 (600 M) es una alternativa de tamano similar pero con licencia no comercial para su uso, a diferencia de la licencia MIT de esta version.

## Limitaciones y advertencias

- El modelo esta optimizado para chino; puede degradarse significativamente en otros idiomas porque se han eliminado tokens que no son frecuentes en el idioma seleccionado.
- La reduccion de vocabulario incrementa el riesgo de errores en tokens poco frecuentes o fuera del dominio de chino.
- Riesgo de alucinacion: como cualquier modelo seq2seq, puede generar traducciones plausibles pero incorrectas; conviene validar en dominios tecnicos.
- No se dispone de datos sobre la longitud de contexto maxima; la arquitectura mBART-50 base suele soportar ventanas de 1024 tokens, pero no hay confirmacion en la informacion proporcionada.
- La licencia MIT permite uso comercial; no obstante, el modelo base de Facebook mBART-50 tiene su propia licencia MIT, por lo que no se identifican restricciones adicionales.
- No esta entrenado para tool calling, agentes ni tareas de codigo; no debe usarse en esos escenarios sin adaptacion.
- El numero de descargas es bajo (44) y no hay valoraciones (0 likes), por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-zho-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Paper de mBART: https://arxiv.org/abs/2008.00401
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mbart-large-50-32768.png
