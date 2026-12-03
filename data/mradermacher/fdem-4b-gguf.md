# mradermacher/fdem-4b-GGUF

## Resumen

fdem-4b es un modelo de extraccion de documentos e informacion estructurada desarrollado originalmente por davidleitw y distribuido en formato GGUF por mradermacher. El modelo parte de una base Qwen3.5 (segun las etiquetas de la model card) y cuenta con 4.326.350.848 parametros totales (aproximadamente 4,3 mil millones), lo que lo situa en la gama compacta de modelos desplegables en hardware de consumo.

La especialidad del modelo es la extraccion de documentos (document-extraction), la extraccion estructurada (structured-extraction) y la extraccion de informacion (information-extraction). Es decir, esta afinado para convertir contenido documental no estructurado en datos estructurados, una tarea critica en pipelines de digitalizacion, procesamiento de facturas, contratos y formularios.

Esta ficha cubre la version cuantizada en GGUF publicada por mradermacher, que incluye un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta f16) y suplementos multimodales (mmproj), lo que permite su despliegue en llama.cpp, Ollama y entornos con recursos limitados. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, segun etiquetas de la model card) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es davidleitw/fdem-4b, del que esta publicacion es una cuantizacion estatica. Segun las etiquetas de la model card, la arquitectura deriva de Qwen3.5, un transformer denso de aproximadamente 4,3 mil millones de parametros. La model card del repositorio de cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La publicacion incluye suplementos multimodales (mmproj-Q8_0 y mmproj-f16), lo que sugiere capacidades de procesamiento de imagen ademas de texto, aunque la model card no describe en detalle el pipeline de vision ni el entrenamiento multimodal. Las cuantizaciones son estaticas; el autor indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Extraccion de documentos: conversion de contenido documental en representaciones estructuradas.
- Extraccion estructurada: generacion de salidas en formatos como JSON u otros esquemas definidos.
- Extraccion de informacion: identificacion y captura de entidades y campos relevantes.
- Procesamiento multimodal: la presencia de ficheros mmproj indica soporte de entrada de imagen junto a texto.
- Conversacion multi-turno: la etiqueta "conversational" sugiere uso en dialogos.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica integracion con APIs de inferencia.
- Soporte multilingue limitado a ingles, chino y japones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede extraer campos como importes, fechas, emisores y lineas de detalle a partir de documentos, generando JSON estructurado apto para sistemas contables.
- Procesamiento de contratos: extraccion de partes, clausulas, fechas de vigencia y obligaciones en esquemas estructurados para su revision automatizada.
- Gestion documental empresarial: clasificacion y extraccion de metadatos de grandes volumenes de documentos para alimentar repositorios indexados.
- Automatizacion de formularios: conversion de formularios escaneados o en imagen en registros estructurados, aprovechando el suplemento multimodal mmproj.
- Pipelines de enriquecimiento de datos: extraccion de entidades y relaciones de documentos en ingles, chino o japones para bases de datos y motores de busqueda.
- Atencion al cliente con documentos adjuntos: extraccion de datos de documentos enviados por usuarios en conversaciones multi-turno para su tramitacion automatica.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_M (2,9 GB) o Q5_K_M (3,3 GB), puede ejecutarse en estaciones de trabajo sin GPU dedicada de gran capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB con Q2_K; 2,9 GB con Q4_K_M; 3,3 GB con Q5_K_M; 4,7 GB con Q8_0; 8,8 GB con f16. Añadir aproximadamente 0,5-0,8 GB si se usa el suplemento multimodal mmproj.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 para cuantizaciones superiores; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 6 GB o mas, e incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; la etiqueta vllm del modelo base sugiere soporte en vLLM para los pesos originales en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fdem-4b (esta ficha) | 4,3 mil millones | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en extraccion de documentos; idiomas en, zh, ja |
| Qwen3.5 base (referencia) | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva fdem-4b |
| Alternativas de extraccion de documentos de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados: solo se declaran ingles, chino y japones; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores en la extraccion; se recomienda validacion posterior en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Contexto: no se especifica la longitud de contexto, lo que impide garantizar el procesamiento de documentos largos.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K pueden degradar la precision en tareas de extraccion estructurada; se recomienda Q4_K_M o superior.
- Cuantizaciones ponderadas/imatrix no disponibles: el autor indica que no las ha generado, lo que puede afectar a la calidad frente a cuantizaciones con imatrix.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base davidleitw/fdem-4b.
- La model card de la cuantizacion no detalla el entrenamiento ni las capacidades exactas; la informacion sobre tool calling, agentes y contexto es insuficiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/fdem-4b-GGUF
- Modelo base: https://huggingface.co/davidleitw/fdem-4b
- Pagina de descargas del autor: https://hf.tst.eu/model#fdem-4b-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
