# nativ-community/granite-docling-v2-2b-nvfp4

## Resumen

Granite Docling V2 2B NVFP4 es una cuantizacion en formato NVFP4 del modelo multimodal IBM Granite Docling V2 2B, publicada por la comunidad nativ-community para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo original de IBM resuelve la conversion de documentos: recibe imagenes de paginas (tipicamente PDF renderizados) y genera DocLang, un formato estructurado que preserva texto, disposicion, tablas y formulas matematicas. Esta version cuantizada reduce los pesos a 1,91 GB, lo que la hace viable en equipos Mac con memoria unificada moderada.

La relevancia de esta ficha radica en que permite ejecutar localmente una tarea de OCR y analisis de layout de calidad sin depender de servicios en la nube. El modelo base tiene 2.201.851.376 parametros, una ventana de contexto de 131.072 tokens y soporte para doce idiomas, incluido el castellano. La cuantizacion NVFP4 mantiene el stack de vision en BF16, un detalle tecnico importante porque la cuantizacion agresiva de la torre visual suele degradar la precision en tareas de reconocimiento.

Se trata, por tanto, de una pieza de infraestructura para pipelines de digitalizacion documental, no de un modelo conversacional de proposito general. Su licencia Apache 2.0 y su formato MLX la orientan a prototipado e inferencia local en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Granite Docling; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 2.201.851.376 |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (nvfp4, group size 16); stack de vision en BF16; el modelo base dispone de checkpoints BF16 y FP8 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); tamano del repo 1,9 GB; pesos NVFP4 1,91 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text especializado en conversion documental. Procesa una imagen de pagina y emite DocLang, un lenguaje de marcado disenado para representar la estructura del documento: bloques de texto, jerarquia de secciones, tablas y formulas. La arquitectura combina una torre de vision con un decodificador de lenguaje; en esta exportacion la torre de vision permanece en BF16 mientras que el decodificador se cuantiza a NVFP4 con tamano de grupo 16.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que se trata de checkpoints de generacion estandar y que no se incluyen pesos separados de drafter MTP (multi-token prediction), lo que implica que no se puede aplicar decodificacion especulativa con este export tal cual. Los autores indican que cada exportacion se recargo y verifico con conversiones de pagina completa y de solo tablas, pero que se trata de comprobaciones funcionales, no de una evaluacion de benchmarks.

## Capacidades

- Conversion de imagenes de pagina a DocLang con preservacion de texto, layout, tablas y formulas.
- Reconocimiento de tablas: el prompt `<doclang> [<table>]` restringe la salida a la extraccion de tablas.
- Reconocimiento de formulas matematicas dentro del flujo de conversion.
- Analisis de layout: identificacion de bloques y estructura del documento.
- OCR multilingue en doce idiomas, incluidos espanol, aleman, frances, italiano, portugues, neerlandes, polaco, arabe, chino, japones y coreano.
- Procesamiento de contexto largo: hasta 131.072 tokens, util para documentos extensos o conversiones por lotes dentro de una misma sesion.
- No es un modelo conversacional: la model card indica explicitamente que deben usarse los prompts de tarea documentados en lugar de preguntas abiertas.

## Casos de uso

- Digitalizacion de archivos PDF en empresas: renderizar cada pagina a imagen y ejecutar el modelo con el prompt `<doclang>` para obtener una representacion estructurada que alimente un indice de busqueda o un repositorio documental. La ventana de 131.072 tokens permite procesar documentos largos sin trocear en exceso.
- Extraccion de tablas financieras: usar `<doclang> [<table>]` sobre paginas de balances e informes anuales para obtener tablas en formato estructurado que luego se convierten a CSV o se cargan en una base de datos.
- Conversion de papers academicos: extraer texto, secciones y formulas matematicas de articulos cientificos para construir bases de conocimiento o repositorios de investigacion consultables.
- Procesamiento local en macOS para sectores regulados: al ejecutarse con MLX sobre Apple Silicon y no requerir conexion a servicios externos, encaja en flujos donde los documentos no pueden salir del dispositivo, como despachos juridicos o departamentos de salud.
- Accesibilidad documental: transformar documentos escaneados en texto estructurado que pueda leerse con lectores de pantalla o reflowarse en dispositivos moviles.
- Preprocesado para RAG: generar DocLang como paso previo a la fragmentacion y vectorizacion de documentos, conservando la estructura de tablas y secciones que un OCR plano perderia.
- Prototipado rapido en equipos de desarrollo con Mac: gracias a los 1,91 GB de pesos, un Mac con memoria unificada de 16 GB puede ejecutar el modelo con mlx-vlm para validar pipelines antes de escalar a infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del export indica que las comprobaciones realizadas son funcionales (conversion de pagina completa y de solo tablas), no una evaluacion comparativa. Tampoco se proporcionan datos de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos NVFP4 ocupan 1,91 GB; con overhead de ejecucion y el stack de vision en BF16, es razonable reservar entre 4 y 6 GB de memoria unificada, aunque no se dispone de una cifra oficial.
- Plataforma objetivo: Apple Silicon (MLX). No es un checkpoint para CUDA ni para llama.cpp en su formato actual.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo esta pensado para chips Apple M-series. Para el modelo base en BF16 serian necesarias GPU con suficiente VRAM, pero este export concreto esta atado a MLX.
- Cabe en GPU de consumo: si, en equipos Mac con memoria unificada de 16 GB o superior, siempre que se use MLX.
- Opciones de despliegue: mlx-vlm 0.8.2 (version indicada en la model card); no se documentan integraciones con vLLM, TGI, Ollama o llama.cpp para este export.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B NVFP4 (este) | 2,2 B | 131.072 | MLX safetensors NVFP4 | Apache 2.0 | Hugging Face, comunidad |
| IBM Granite Docling V2 2B | 2,2 B | 131.072 | BF16, FP8 | Apache 2.0 | Hugging Face, IBM |
| IBM Granite Docling V2 500M | no disponible | no disponible | BF16, FP8, NVFP4 | Apache 2.0 | Hugging Face, IBM |

La comparativa se limita a la propia familia porque la informacion proporcionada no incluye datos de rendimiento frente a alternativas de OCR como Donut, Nougat o modelos de vision generalistas. La diferencia practica entre este export y el modelo base de IBM es el formato: NVFP4 para MLX frente a BF16/FP8 para GPUs, con el consiguiente ahorro de memoria a costa de una posible perdida de precision no cuantificada publicamente.

## Limitaciones y advertencias

- No es un modelo conversacional: usarlo con preguntas abiertas produce resultados pobres; hay que emplear los prompts de tarea documentados.
- Requiere renderizar las paginas PDF a imagen antes de la inferencia; no acepta PDF directamente.
- La cuantizacion NVFP4 puede degradar la precision en tablas densas o formulas complejas; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Sin pesos de drafter MTP, no se puede aprovechar decodificacion especulativa con este export.
- Dependencia de la libreria mlx-vlm y de hardware Apple Silicon; no es portable a CUDA sin reconversion.
- Riesgo de alucinacion en contenido ilegible o imagenes de baja calidad: el modelo puede generar texto plausible donde el OCR falla.
- Sesgos: no se documentan sesgos especificos, pero al ser un modelo multilingue entrenado con datos no descritos, puede tener cobertura desigual entre idiomas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de IBM y citar adecuadamente la fuente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-2b-nvfp4
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-2b-nvfp4/blob/main/LICENSE
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ: https://runnativ.ai/
- Referencia de lanzamiento (noviembre de 2026): https://www.nocode.mba/ai-release-tracker/2026/11
