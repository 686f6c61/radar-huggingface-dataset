# hungiewungie/opus-mt-en-int8

## Resumen

opus-mt-en-int8 es un paquete de modelos de traduccion automatica ingles a otras lenguas publicado por el usuario hungiewungie en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una recopilacion de siete modelos OPUS-MT de Helsinki-NLP convertidos a formato ONNX y cuantizados a int8 mediante cuantizacion dinamica. Cada idioma destino se distribuye en una carpeta independiente dentro del mismo repositorio.

Los modelos originales OPUS-MT, desarrollados por Jorg Tiedemann y Santhosh Thottingal (Helsinki-NLP), son sistemas de traduccion neuronal basados en la arquitectura transformer encoder-decoder del tipo Marian, entrenados sobre corpus paralelos del proyecto OPUS. Esta version int8 busca reducir el peso y acelerar la inferencia en entornos con recursos limitados, manteniendo la calidad del modelo original.

El paquete cubre siete pares de traduccion desde el ingles: aleman, espanol, frances, ruso, turco, vietnamita y chino. Es relevante para despliegues ligeros de traduccion en produccion, especialmente en CPU o entornos edge, donde el formato ONNX y la cuantizacion int8 permiten ejecutar inferencia sin GPU dedicada. El repositorio ocupa 1,2 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, base de OPUS-MT) |
| Parametros totales | no disponible (depende del modelo fuente; los OPUS-MT estandar rondan los 70-80 M, pero no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica sobre formato ONNX |
| Idiomas soportados | en (origen), de, es, fr, ru, tr, vi, zh (destino) |
| Licencia | other (mixta: CC-BY 4.0 para de y tr; Apache 2.0 para es, fr, ru, vi, zh) |
| Formato de pesos | ONNX con pesos int8 |

## Arquitectura y entrenamiento

Cada carpeta contiene un modelo de traduccion independiente derivado de los modelos OPUS-MT de Helsinki-NLP. La arquitectura subyacente es la de Marian NMT, un transformer encoder-decoder con atencion multi-cabeza, disenado especificamente para traduccion automatica. Los modelos originales fueron entrenados sobre corpus paralelos del proyecto OPUS, que agrega decenas de fuentes de datos bilingues de dominios diversos.

La unica transformacion aplicada en este repositorio es la conversion a ONNX y la cuantizacion dinamica a int8, que reduce el tamano de los pesos y acelera la inferencia en CPU sin requerir un conjunto de calibracion (la cuantizacion dinamica calcula los rangos de escala en tiempo de ejecucion). No se documentan datos de entrenamiento adicionales, fine-tuning, RLHF ni innovaciones tecnicas propias; el valor anadido es exclusivamente el empaquetado y la optimizacion para despliegue.

## Capacidades

- Traduccion de texto del ingles a siete idiomas destino: aleman, espanol, frances, ruso, turco, vietnamita y chino.
- Ejecucion en formato ONNX, compatible con ONNX Runtime y otros motores que consumen este formato.
- Inferencia con pesos int8, orientada a reducir requisitos de memoria y mejorar velocidad en CPU.
- Prefijos de idioma requeridos en algunos pares: `>>vie<< ` para vietnamita y `>>cmn_Hans<< ` para chino (los demas pares no requieren prefijo segun la model card).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada a la direccion ingles a X; no se documenta traduccion inversa ni entre idiomas distintos del ingles.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo permite convertir manuales y guias en ingles a espanol, frances o aleman dentro de pipelines automatizados, con inferencia en CPU gracias al formato ONNX int8.
- Localizacion de interfaces de aplicacion: integracion en servicios backend que necesitan traducir cadenas cortas de UI desde el ingles a varios idiomas, con latencia baja al ejecutarse sobre ONNX Runtime.
- Procesamiento por lotes de contenidos editoriales: traduccion masiva de articulos o entradas de blog en ingles a los siete idiomas soportados, ejecutando el modelo en servidores sin GPU.
- Traduccion en dispositivos edge: despliegue en entornos con memoria limitada (por ejemplo, dispositivos embebidos o portatiles) donde un modelo int8 ONNX cabe en recursos reducidos.
- Preprocesamiento de corpus multilingues: conversion de textos en ingles a otros idiomas para tareas de analisis, indexacion o entrenamiento de sistemas posteriores.
- Traduccion de soporte al cliente: generacion de respuestas en el idioma del usuario a partir de plantillas o respuestas base en ingles, con un coste computacional bajo.
- Prototipado rapido de sistemas de traduccion: al estar empaquetado por carpetas, permite evaluar distintos pares de idiomas sin gestionar multiples repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; al ser modelos Marian de tamano base cuantizados a int8, el consumo de memoria es reducido y la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el formato ONNX int8 esta pensado principalmente para CPU, aunque puede ejecutarse en GPU con ONNX Runtime.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido de los modelos Marian base, aunque no se confirma con cifras en la informacion.
- Opciones de despliegue: ONNX Runtime (principal), y potencialmente otros motores compatibles con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| opus-mt-en-int8 (este) | no disponible (base Marian) | no disponible | en a 7 idiomas | mixta (CC-BY 4.0 / Apache 2.0) | ONNX int8 |
| Helsinki-NLP/opus-mt-en-de | no disponible (base Marian) | no disponible | en a de | CC-BY 4.0 | PyTorch/safetensors |
| Helsinki-NLP/opus-mt-en-es | no disponible (base Marian) | no disponible | en a es | Apache 2.0 | PyTorch/safetensors |
| Helsinki-NLP/opus-mt-tc-big-en-tr | no disponible (variante big) | no disponible | en a tr | CC-BY 4.0 | PyTorch/safetensors |

La comparativa se limita a los modelos fuente, ya que no se dispone de datos de rendimiento ni de modelos alternativos documentados en la informacion proporcionada. La diferencia principal de este paquete es el formato ONNX int8 y la agrupacion de varios pares de idiomas en un unico repositorio.

## Limitaciones y advertencias

- La licencia es "other" y mixta: las carpetas de y tr heredan CC-BY 4.0, mientras que es, fr, ru, vi y zh son Apache 2.0. Es necesario respetar la licencia de cada carpeta por separado en uso comercial.
- No se documentan sesgos conocidos, pero al derivar de corpus OPUS pueden heredar sesgos presentes en los datos paralelos originales.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos NMT, especialmente en dominios especializados o textos ambiguos.
- La direccion de traduccion es unicamente ingles a X; no se soporta traduccion inversa ni entre idiomas distintos del ingles.
- Algunos pares requieren prefijos obligatorios (`>>vie<< `, `>>cmn_Hans<< `); omitirlos puede degradar la calidad o producir resultados incorrectos.
- No se documenta la longitud maxima de contexto, lo que limita la planificacion de traduccion de documentos largos.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion por parte de la comunidad.
- No se ofrecen garantias de calidad ni evaluaciones publicadas para la version cuantizada; la cuantizacion int8 puede introducir una ligera perdida de calidad respecto al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hungiewungie/opus-mt-en-int8
- Modelo fuente en a de: https://huggingface.co/Helsinki-NLP/opus-mt-en-de
- Modelo fuente en a es: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Modelo fuente en a fr: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Modelo fuente en a ru: https://huggingface.co/Helsinki-NLP/opus-mt-en-ru
- Modelo fuente en a tr: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
- Modelo fuente en a vi: https://huggingface.co/Helsinki-NLP/opus-mt-en-vi
- Modelo fuente en a zh: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
