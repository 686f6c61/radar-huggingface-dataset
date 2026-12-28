# Helsinki-NLP/opus-mt-tc-big-he-itc

## Resumen

opus-mt-tc-big-he-itc es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde hebreo (he) hacia lenguas italicas y romances, cubriendo catalan, espanol, frances, gallego, italiano, portugues y rumano (siete pares: heb-cat, heb-fra, heb-glg, heb-ita, heb-por, heb-ron y heb-spa).

Se trata de un modelo transformer de tipo "big" entrenado originalmente con el framework Marian NMT en C++ y convertido posteriormente a PyTorch para su uso con la libreria transformers de Hugging Face. Cuenta con aproximadamente 239 millones de parametros y un tamano de repositorio de 2,5 GB.

Su relevancia practica reside en que concentra en un unico checkpoint la traduccion desde hebreo hacia siete idiomas europeos, lo que simplifica despliegues multilingues y reduce el numero de modelos que hay que servir en produccion. Esta publicado bajo doble licencia Apache 2.0 o CC-BY 4.0, lo que facilita su uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (marian, variante "big", text2text-generation) |
| Parametros totales | 239.032.026 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, PyTorch y TensorFlow) |
| Idiomas soportados | he (origen); cat, es, fr, gl, it, pt, ro (destino); etiquetas de destino adicionales de la familia italica/romance listadas en la model card |
| Licencia | Apache 2.0 o CC-BY 4.0 (doble licencia) |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

Modelo de traduccion neuronal basado en la arquitectura transformer de Marian NMT, en configuracion "big", con 239 millones de parametros. La tarea es text-to-text generation con etiquetas de idioma de destino para seleccionar la lengua de salida entre las lenguas italicas y romances soportadas.

Los datos de entrenamiento provienen del corpus OPUS y los pipelines de preparacion y entrenamiento siguen los procedimientos de OPUS-MT-train. El modelo se publico el 25 de julio de 2022 (el repositorio de Hugging Face se creo el 12 de agosto de 2022) y fue convertido de Marian a PyTorch mediante transformers. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, de la composicion detallada del dataset ni de si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica unidireccional desde hebreo hacia catalan, frances, gallego, italiano, portugues, rumano y espanol.
- Seleccion de idioma de destino mediante etiquetas de idioma (por ejemplo, >>spa<< para espanol).
- Generacion de texto condicionada a la fuente con salida en la lengua indicada.
- Compatible con el pipeline de traduccion de la libreria transformers y con endpoints compatibles.
- No dispone de tool calling, function calling, modo agente, capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica del hebreo al espanol: el modelo permite procesar manuales y guias mediante lotes en el pipeline de transformers, usando la etiqueta >>spa<< para fijar el idioma de salida.
- Localizacion de sitios web y aplicaciones a mercados europeos: un unico checkpoint cubre siete lenguas de destino, lo que simplifica el enrutamiento de peticiones segun el idioma solicitado por el usuario.
- Traduccion de correspondencia institucional y legal desde Israel hacia la Union Europea: adecuado para volumenes medios en entornos con revisión humana posterior, dado que el modelo no esta verificado en benchmarks.
- Subtitulado y doblaje de contenido audiovisual: traduccion de guiones y transcripciones de hebreo a catalan, frances, gallego, italiano, portugues o espanol dentro de pipelines de postproduccion.
- Atencion al cliente multilingue: integracion como paso de traduccion previo o posterior a un sistema de gestion de tickets, dirigiendo las consultas en hebreo al idioma del agente.
- Investigacion en traduccion automatica de bajo recursos: modelo base para experimentos de fine-tuning o comparativas con otras arquitecturas sobre pares hebreo-lenguas romances.
- Generacion de corpus paralelos: traduccion masiva de texto en hebreo para construir conjuntos de datos de entrenamiento o evaluacion en las siete lenguas de destino.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados). Se evalua con BLEU y chr-F.

| Par | Dataset | BLEU | chr-F |
|---|---|---|---|
| heb-cat | flores101-devtest | 30,4 | 0,56398 |
| heb-fra | flores101-devtest | 33,7 | 0,59254 |
| heb-glg | flores101-devtest | 24,5 | 0,51861 |
| heb-ita | flores101-devtest | 20,8 | 0,50540 |
| heb-por | flores101-devtest | 33,1 | 0,58818 |
| heb-ron | flores101-devtest | 22,3 | 0,51480 |
| heb-spa | flores101-devtest | 21,6 | 0,49786 |
| heb-fra | tatoeba-test-v2021-08-07 | 47,5 | 0,64713 |
| heb-ita | tatoeba-test-v2021-08-07 | 42,1 | 0,64836 |
| heb-por | tatoeba-test-v2021-08-07 | 41,2 | 0,61428 |
| heb-spa | tatoeba-test-v2021-08-07 | 51,3 | 0,69210 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP32 para los pesos de 239 millones de parametros, mas memoria adicional para activaciones y vocabulario; en la practica, entre 1,5 y 3 GB segun el tamano de los lotes.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM, incluidas NVIDIA T4, L4, A10, A100, H100 y tarjetas de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, una GTX 1060 de 6 GB o superior es suficiente para inferencia con lotes moderados.
- Opciones de despliegue: transformers con PyTorch o TensorFlow, servidores de inferencia compatibles con endpoints, y despliegue en CPU mediante conversion a formatos optimizados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pares | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-he-itc | 239 M | no disponible | he a 7 lenguas | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos opus-mt-tc-big para otros pares | no disponible | no disponible | familia OPUS-MT | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros modelos de traduccion hebreo-europeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos detallados con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Traduccion unidireccional: solo funciona desde hebreo hacia las lenguas de destino indicadas, no en sentido inverso.
- Sesgos conocidos: no disponibles en la model card; los modelos entrenados con OPUS pueden heredar sesgos de los corpus de origen.
- Riesgo de alucinacion: como cualquier modelo NMT, puede generar traducciones fluidas pero incorrectas en nombres propios, terminologia especializada o frases ambiguas.
- Cobertura de idiomas: las etiquetas de idioma de valido listadas incluyen muchas lenguas italicas minoritarias; conviene limitar la seleccion a las lenguas con evaluacion publicada.
- Evaluacion no verificada: los resultados de BLEU y chr-F estan marcados como no verificados en el model-index.
- Longitud de contexto no documentada: debe probarse con frases largas antes de usarlo en produccion con documentos extensos.
- Restricciones de licencia: licencia doble Apache 2.0 o CC-BY 4.0; en caso de optar por CC-BY 4.0 se requiere atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-he-itc
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS: https://opus.nlpl.eu/
- OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
- Papeles, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
