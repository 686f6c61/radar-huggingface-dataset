# andrzejmontano/Nemotron-3.5-Parse-mlx-8bit

## Resumen

Nemotron-3.5-Parse-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo Nemotron-3.5-Parse de NVIDIA, un modelo vision-language de 0,63 mil millones de parámetros diseñado especificamente para el parseo de documentos. El modelo recibe como entrada la imagen renderizada de una pagina y emite como salida un flujo de tokens que codifica cajas delimitadoras con clase semantica, markdown en orden de lectura, tablas reconstruidas, datos de graficos y texto contenido dentro de figuras. Este checkpoint concreto no es un modelo nuevo: es un reempaquetado de los pesos originales de NVIDIA para inferencia en Apple Silicon mediante MLX, realizado por el usuario andrzejmontano.

La arquitectura subyacente es `RadioMBartPrefixForCausalLM`, que combina un codificador de vision Radio ViT (27 bloques, dimension 1152) con un decodificador causal de estilo mBART (10 capas, GQA con 16 cabezas de query y 8 de key/value, lm_head atado a los embeddings). El prefijo espacial generado por el codificador se concatena directamente en el contexto del decodificador, sin atencion cruzada. El modelo base declara soporte para 163 idiomas y una puntuacion de 75,20 en ParseBench.

La relevancia de este checkpoint es practica: reduce el peso en disco de 2,52 GB en FP32 (o aproximadamente 1,26 GB en BF16) a 0,72 GB, lo que permite ejecutar un modelo de parseo documental de calidad industrial en portatiles y equipos de sobremesa con chip de Apple. Es una pieza util para pipelines de digitalizacion de documentos, extraccion de tablas y conversion de PDF a markdown estructurado sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RadioMBartPrefixForCausalLM (Radio ViT encoder + decodificador causal estilo mBART, sin atencion cruzada) |
| Parametros totales | 632.293.496 (0,63B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el decodificador genera hasta 8744 tokens nuevos por pagina) |
| Tipos de cuantizacion | 8 bits afino (group size 64) en 168 capas `nn.Linear`; resto en BF16 |
| Idiomas soportados | 163 segun la model card del modelo base; el tag de Hugging Face declara `en` |
| Licencia | openmdw-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (MLX, con bloque `quantization` en `config.json`) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de prefijo espacial: el codificador de vision Radio ViT procesa la imagen de la pagina y produce un prefijo que se inyecta directamente en la secuencia de contexto del decodificador. El decodificador, de 10 capas con GQA (16 cabezas de query, 8 de key/value) y `lm_head` atado a los embeddings, genera un flujo de tokens que codifica de forma intercalada las cajas delimitadoras normalizadas, las clases semanticas y el contenido markdown en orden de lectura. No hay atencion cruzada entre vision y lenguaje; toda la informacion visual viaja como prefijo concatenado.

El procesador aplica `LongestMaxSizeHW` con un tamano final limitado a 2048 x 1664, remuestreo bilineal de PIL, relleno blanco hasta multiplos de 16 (x64 para la ruta de geometria) y normalizacion CLIP. La decodificacion es voraz con `repetition_penalty=1.1` y parada en EOS. El postprocesado se delega al paquete `nemotron_parse` de NVIDIA, que convierte el flujo de tokens en documentos estructurados con bloques, clases y cajas delimitadoras.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del checkpoint cuantizado no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Parseo de estructura documental: genera bloques con clases `Page-header`, `Title`, `Section-header`, `Text`, `Caption`, `Footnote` y `Page-footer`, cada uno con caja delimitadora normalizada (origen en esquina superior izquierda, rango 0-1).
- Transcripcion de contenido en regiones especiales: regiones `Picture`, `Chart` y `Table` cuyo contenido se transcribe como markdown, datos de grafico o texto contenido en figuras.
- Reconstruccion de tablas: salida en markdown con recall de contenido del 100 % en las pruebas de validacion del autor del checkpoint.
- Analisis de layout y orden de lectura: el flujo de tokens respeta el orden de lectura de la pagina.
- Vision-language: entrada image-text-to-text, pipeline `image-text-to-text` en Hugging Face.
- Multilingue: el modelo base declara 163 idiomas, aunque el tag del checkpoint solo declara `en`.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo extrae cabeceras, lineas de detalle en tablas y pies de pagina con sus cajas delimitadoras, lo que permite mapear cada campo a un esquema de datos sin OCR previo separado.
- Conversion de PDF a markdown estructurado: dado el render de cada pagina, el modelo emite markdown en orden de lectura con jerarquia de titulos y secciones, util para alimentar bases de conocimiento o sistemas RAG.
- Extraccion de tablas de informes financieros: la salida markdown de las regiones `Table` conserva el contenido con recall completo en las pruebas del autor, lo que facilita su carga en hojas de calculo o bases de datos.
- Procesamiento de articulos cientificos: el modelo distingue `Caption`, `Footnote` y `Text`, y transcribe el texto dentro de figuras, lo que ayuda a construir resumenes estructurados de papers.
- Digitalizacion en equipos Apple: al ocupar 0,72 GB en disco y requerir unicamente MLX, puede ejecutarse en portatiles Mac para digitalizar lotes de documentos sin GPU dedicada ni servicios en la nube.
- Preprocesado para pipelines de agentes documentales: la salida estructurada con bloques y cajas sirve como entrada de sistemas posteriores de extraccion de entidades o de validacion de formularios.
- Archivado y busqueda documental: la conversion a markdown con orden de lectura permite indexar texto de documentos escaneados manteniendo la estructura de secciones.

## Benchmarks y rendimiento

La model card del checkpoint cuantizado cita una puntuacion de ParseBench de 75,20 para el modelo base, pero no presenta una tabla comparativa con otros modelos. Los datos de validacion del propio checkpoint son los siguientes:

| Comprobacion | Resultado |
|---|---|
| Salida del procesador (pixeles, geometria) | Identica bit a bit frente a la referencia de Hugging Face |
| Interpolacion de posicion 2D (FP32) | Desviacion maxima <= 9,1e-7 |
| Prefijo de vision, 8 bits vs BF16 | Error relativo 0,29-0,30 (suelo de ruido BF16 de la arquitectura) |
| Extremo a extremo, 12 paginas reales | 1 identica en tokens, 6 solo con jitter de coordenadas (1-10 tokens), 1 semanticamente igual, 4 casi identicas (1-4 operaciones a nivel de palabra), 0 fallos estructurales |
| Tablas | 100 % de recall de contenido |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 0,72 GB en disco en 8 bits; en inferencia en MLX el consumo de memoria unificada es del orden de 1-2 GB incluyendo activaciones y el prefijo de vision, aunque no se proporciona una cifra oficial.
- GPU recomendadas: el checkpoint esta disenado para Apple Silicon mediante MLX; no se documenta soporte para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada; no se documenta su ejecucion en GPUs NVIDIA de consumo.
- Opciones de despliegue: requiere el port dedicado `nemotron35_parse_port` (clases `ParseModel` y `ParseProcessor`); no carga con `mlx-lm` ni `mlx-vlm`. El postprocesado usa el paquete `nemotron_parse` de NVIDIA.
- Latencia y throughput: no se proporcionan cifras; la model card advierte que una pagina densa puede tardar decenas de segundos en decodificar hasta 8744 tokens nuevos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (parseo documental):

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Parse-mlx-8bit (este) | 0,63B | no disponible | openmdw-1.1 | safetensors MLX | Solo Apple Silicon, requiere port dedicado |
| nvidia/Nemotron-3.5-Parse (base) | 0,63B | no disponible | openmdw-1.1 | safetensors | FP32/BF16, referencia oficial |
| Alternativas de parseo documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- El checkpoint solo carga con el port MLX dedicado; no es compatible con `mlx-lm` ni `mlx-vlm`, lo que limita su integracion en herramientas estandar.
- Esta disenado para Apple Silicon; no se documenta su funcionamiento en CUDA ni en CPU generica.
- La decodificacion puede tardar decenas de segundos por pagina densa al generar hasta 8744 tokens nuevos.
- El tag de idiomas del checkpoint solo declara `en`, aunque el modelo base declara 163 idiomas; conviene validar el rendimiento en castellano antes de usarlo en produccion.
- Riesgo de alucinacion en la transcripcion de texto dentro de figuras y graficos, especialmente con imagenes de baja calidad o resolucion.
- El postprocesado depende del paquete `nemotron_parse` de NVIDIA, que no se incluye en el repositorio del checkpoint.
- La licencia openmdw-1.1 esta etiquetada como `other` en Hugging Face; es necesario revisar sus terminos para uso comercial.
- El relleno con ceros en la dimension de entrada de `fc2` del MLP del decodificador (4304 a 4352) es matematicamente neutro segun el autor, pero conviene verificarlo en el pipeline propio.
- El checkpoint tiene solo 31 descargas y 0 likes en el momento de la ficha, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/andrzejmontano/Nemotron-3.5-Parse-mlx-8bit
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Repositorio MLX: https://github.com/ml-explore/mlx
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
