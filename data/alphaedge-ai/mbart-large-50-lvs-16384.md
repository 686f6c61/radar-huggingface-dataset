# alphaedge-ai/mbart-large-50-lvs-16384

## Resumen

`alphaedge-ai/mbart-large-50-lvs-16384` es una version recortada (trimming) del modelo multilingue `facebook/mbart-large-50` de Meta AI, optimizada especificamente para el idioma letón (codigo `lvs` en la nomenclatura de mBART-50). El autor, alphaedge-ai, ha reducido el vocabulario del tokenizador original de 250.054 a 16.384 tokens mediante la tecnica de trimming documentada por Hugging Face, lo que reduce el numero de parametros de 611.129.542 a 371.617.792 (un 39,19% menos) y el tamano del repositorio a 3,2 GB.

El modelo conserva la arquitectura seq2seq transformer encoder-decoder de mBART-50, los 52 codigos de idioma originales y el token `<mask>`, manteniendo el formato de tokenizador `[lang_code] X [eos]`. Su proposito es ofrecer una alternativa mas ligera para tareas de generacion texto-a-texto (traduccion, resumen, parafraseo) centradas en letón, con una huella de memoria notablemente menor.

Es relevante porque demuestra una tecnica practica de compresion de vocabulario aplicada a modelos multilingues grandes: al eliminar tokens poco frecuentes para el idioma objetivo, se obtiene un modelo mas pequeno y rapido de desplegar sin reentrenar desde cero, aunque a costa de degradar el rendimiento en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | letón (`lvs`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 en el tokenizador |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del Hub: tamano del repositorio 3,2 GB, 15 descargas, 0 likes, creado el 2026-03-12 y actualizado el 2026-12-22. Modelo base: `facebook/mbart-large-50` (relacion: quantized).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mBART-50 (Tang et al., 2020), un transformer encoder-decoder multilingue preentrenado con denoising de texto en 50 idiomas. Sobre esa base, alphaedge-ai aplica trimming de vocabulario: reduce el vocabulario de 250.054 a 16.384 tokens (una reduccion del 93,45%), lo que elimina las filas y columnas correspondientes de las matrices de embedding y de la capa de salida, disminuyendo los parametros totales en un 39,19%.

El proceso de seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientados al idioma letón. No se documenta en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o tecnicas de RLHF/DPO tras el trimming; la model card indica que el modelo recortado "deberia comportarse de forma similar al original" con 16.384 tokens y una huella de memoria mucho menor. Se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato `[lang_code] X [eos]`.

## Capacidades

- Generacion de texto texto-a-texto (pipeline text2text-generation).
- Traduccion automatica hacia y desde letón (y potencialmente otros idiomas, con rendimiento degradado).
- Resumen, parafraseo y reescritura de texto.
- Razonamiento y generacion condicionada por codigo de idioma mediante el prefijo `[lang_code]`.
- Soporte multilingue nominal: el tokenizador conserva los 52 codigos de idioma de mBART-50, aunque el vocabulario eliminado puede afectar a idiomas distintos del letón.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Traduccion letón-espanol y espanol-letón en entornos con recursos limitados: el modelo puede desplegarse en una unica GPU de consumo gracias a sus 371 millones de parametros y su vocabulario reducido, sirviendo como traductor especializado en un pipeline de localizacion.
- Traduccion letón-ingles para procesamiento de documentacion administrativa o legal: al conservar los codigos de idioma de mBART-50, puede recibir el prefijo de idioma origen y destino y generar la traduccion en una sola pasada encoder-decoder.
- Resumen de articulos y noticias en letón: el modelo seq2seq puede condensar textos largos en resumenes breves, util para agregadores de noticias en letón con presupuesto de inferencia ajustado.
- Parafraseo y normalizacion de textos en letón: util en pipelines de aumento de datos o de limpieza de corpus para entrenar otros modelos en ese idioma.
- Generacion de subtitulos o descripciones cortas a partir de transcripciones en letón: el modelo puede reformular texto hablado en frases concisas para interfaces de accesibilidad.
- Servicio de traduccion en el borde (edge) o en contenedores pequenos: con 3,2 GB de pesos en safetensors y licencia MIT, es adecuado para despliegues on-premise o en entornos con memoria limitada donde no cabe el mBART-50 completo.
- Prototipado de investigacion sobre compresion de vocabulario: sirve como referencia reproducible para estudiar el impacto del trimming en calidad de traduccion y en latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 371,6 millones de parametros en fp32 los pesos ocupan aproximadamente 1,5 GB, y en fp16/bf16 unos 0,75 GB, a lo que hay que sumar el overhead de activaciones y del tokenizador.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, asi como en A100, H100 o L4 para despliegues en servidor.
- Cabe en GPU de consumo: si, con cuantizacion o en fp16/bf16 en practicamente cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria declarada en el Hub); no se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo transformers estandar es probable que pueda servirse con TGI o con el pipeline de transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-lvs-16384 | 371,6 M | no disponible | letón (objetivo); 52 codigos en tokenizador | MIT | Hugging Face |
| facebook/mbart-large-50 | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | no disponible | 50 idiomas (traduccion many-to-many) | MIT | Hugging Face |
| facebook/m2m100_418M | 418 M | no disponible | 100 idiomas | MIT | Hugging Face |

El modelo recortado reduce un 39,19% los parametros respecto al mBART-50 original, a costa de perder cobertura de vocabulario en idiomas distintos del letón. Frente a m2m100_418M, tiene un tamano comparable pero esta especializado en letón y no cubre 100 idiomas.

## Limitaciones y advertencias

- El trimming elimina tokens poco frecuentes en letón; el rendimiento en otros idiomas puede degradarse significativamente, aunque los codigos de idioma se conserven.
- La model card advierte explicitamente de que el modelo "puede no funcionar bien para otros idiomas" distintos del seleccionado.
- No se documentan evaluaciones de calidad (BLEU, chrF, MMLU u otras) que respalden el rendimiento tras el trimming.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq, especialmente en traduccion de textos tecnicos o con terminologia fuera del vocabulario recortado.
- No se documenta la longitud de contexto soportada; mBART-50 original usa posiciones absolutas y suele limitarse a 1024 tokens, pero este dato no se confirma en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `facebook/mbart-large-50` (tambien MIT) y del dataset de mineria.
- El modelo tiene muy poca traccion en el Hub (15 descargas, 0 likes) y no hay evidencia de validacion por parte de la comunidad.
- No se documenta soporte para tool calling, agentes ni modos de razonamiento, por lo que no es adecuado para flujos agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-lvs-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART-50: https://arxiv.org/abs/2008.00401
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mbart-large-50-16384.png
