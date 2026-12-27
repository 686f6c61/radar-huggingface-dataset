# bartowski/infly_Infinity-Parser3-Preview-GGUF

## Resumen

Infinity-Parser3-Preview es un modelo de lenguaje y vision (VLM) de 2B parametros desarrollado por infly, afinado a partir de Qwen3.5-2B para el parseo de documentos. Recibe imagenes de paginas y devuelve una lista JSON con los elementos de maquetacion detectados: categoria, texto y cuadros delimitadores (bounding boxes), con el texto renderizado en HTML o LaTeX. Su proposito es convertir paginas de documentos en marcado estructurado listo para consumo posterior.

La ficha corresponde a la cuantizacion GGUF realizada por bartowski sobre el checkpoint original `infly/Infinity-Parser3-Preview`, con 11 variantes de cuantizacion (desde bf16 de 3,78 GB hasta IQ4_NL de 1,24 GB) generadas con llama.cpp b13714 e imatrix. Su relevancia practica esta en que un modelo de 2B ejecutable en GPU de consumo con ~1,3 GB de pesos ofrece OCR y analisis de maquetacion sin depender de servicios externos en la nube, algo util para pipelines de ingestion documental.

El dato de parametros completos en el Hub es 1.881.825.088 (~1,88B), coherente con la cifra de 2B que declara el autor. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal), afinado desde Qwen3.5-2B; no disponible el detalle de vision encoder |
| Parametros totales | 1.881.825.088 (~1,88B; el autor indica 2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requiere archivo mmproj para entrada de imagen) |

## Arquitectura y entrenamiento

El modelo es un VLM multimodal de tipo image-text-to-text, afinado a partir de Qwen3.5-2B. Procesa texto e imagen (la imagen mediante un archivo mmproj adicional en el formato GGUF) y genera respuestas en una lista JSON estructurada que contiene elementos de maquetacion con sus categorias, texto y bounding boxes. El texto se renderiza como HTML o LaTeX. Fuente de la descripcion: model card de bartowski, señalada como generada por IA, por lo que conviene contrastarla con la del autor original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se empleo RLHF, DPO o tecnicas de RL. Tampoco se documentan innovaciones tecnicas especificas. La model card si indica que no se emplea decodificacion especulativa y que la cuantizacion se ha realizado con imatrix. El prompt format usa las etiquetas de chat de Qwen (`im_start`, `im_end`) y una etiqueta think vacia en los ejemplos, con soporte opcional de definiciones de herramientas (tool definitions) en formato XML.

## Capacidades

- Parseo de documentos: lectura de imagenes de pagina y extraccion de elementos de maquetacion en JSON, con categoria, texto y cuadro delimitador.
- OCR: reconocimiento de texto en imagenes de documentos, con salida en HTML o LaTeX segun el caso.
- Generacion de marcado estructurado: renderizado de contenido como HTML o LaTeX (util para formulas y tablas).
- Entrada multimodal image-text-to-text: acepta textos e imagenes.
- Soporte de function calling segun el prompt format documentado (bloque de herramientas y llamada en XML).
- Modo de razonamiento: el formato de prompt contempla una etiqueta think, aunque en los ejemplos aparece vacia.
- Multilingue limitado: ingles y chino declarados.
- Pipeline declarado como conversational en los metadatos del Hub.

## Casos de uso

- Digitalizacion de facturas y recibos: alimentar la imagen de una factura y obtener una lista JSON con lineas, importes y campos clave; el modelo anota categoria y bounding box, lo que permite reconstruir el layout y validar extracciones.
- Conversion de articulos cientificos a Markdown/LaTeX: el modelo renderiza formulas en LaTeX y bloques de texto en HTML, idoneo para pipelines de ingestion de papers.
- Extraccion de tablas en informes financieros: los bounding boxes y el texto en HTML permiten recuperar la estructura tabular de una pagina sin herramientas especializadas.
- Enriquecimiento de bases documentales (RAG): generar marcado limpio a partir de PDFs escaneados antes de trocear y vectorizar; el modelo devuelve solo elementos estructurados, lo que reduce el ruido del texto OCR sin formato.
- Despliegue local en portatiles o estaciones de trabajo: con ~1,3 GB de pesos (Q4_K_M) se puede ejecutar en CPU o GPU integrada con llama.cpp, util en entornos sin conexion o con datos confidenciales.
- Archivado y busqueda de documentacion historica en ingles y chino: el soporte bilingue permite procesar corpus mixtos con un solo modelo.
- Enrutado previo de documentos: clasificar paginas por tipo de contenido usando las categorias detectadas en el JSON de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: bf16 ~3,78 GB; Q8_0 ~2,01 GB; Q6_K ~1,64 GB; Q5_K_M ~1,49 GB; Q4_K_M ~1,24 GB; IQ4_NL y Q4_0 ~1,24 GB. Hay que añadir la memoria del archivo mmproj para procesar imagenes (tamano no disponible).
- GPU recomendadas: no disponibles en la informacion; por tamano de pesos, cualquier GPU con al menos 4 GB de VRAM puede alojar la cuantizacion Q4_K_M con margen.
- GPU de consumo: cabe en GPU consumer como RTX 3060 (6 GB), RTX 4060, RTX 4090 y en GPUs integradas recientes; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (release b13714 usada para cuantizar), Ollama y servidores compatibles con GGUF; endpoints compatibles segun los tags del Hub.
- Latencia y throughput: no disponibles.
- El autor recomienda Q4_K_M como equilibrio por defecto; Q6_K, Q6_K_L y Q6_K_S se marcan como muy alta calidad.

## Comparativa con modelos similares

No hay datos de benchmarks ni listado de modelos comparables en la informacion proporcionada. Como referencias de categoria (VLM pequenos para OCR y parseo documental) se pueden citar modelos como Qwen2-VL-2B, PaddleOCR-VL o GOT-OCR2, pero no se dispone de datos de esta ficha para compararlos numericamente; a efectos de formato y licencia, este modelo ofrece GGUF cuantizado y licencia Apache 2.0.

## Limitaciones y advertencias

- Riesgo de alucinacion en el texto extraido: como VLM de 2B, puede inventar contenido en paginas con baja resolucion, tablas complejas o caligrafia.
- Idiomas: solo ingles y chino declarados; no hay soporte documentado de castellano ni de marcas diacriticas externas.
- Ventana de contexto no disponible: documentos muy largos o con muchas regiones pueden truncarse o degradarse; conviene procesar pagina a pagina.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse avisos y condiciones de atribucion.
- Necesita archivo mmproj adicional para la entrada de imagen; sin el, el modelo solo operara en modo texto y no cumplira su funcion.
- Modelo etiquetado como Preview: la calidad final y el comportamiento pueden cambiar en versiones posteriores; no hay benchmark publico que valide sus prestaciones.
- La model card de esta ficha es una cuantizacion de terceros: la descripcion de arquitectura y capacidades procede de texto generado por IA y debe contrastarse con la del autor original (`infly/Infinity-Parser3-Preview`).
- No se recomienda su uso como modelo conversacional general: esta especializado en parseo documental.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/bartowski/infly_Infinity-Parser3-Preview-GGUF
- Modelo base: https://huggingface.co/infly/Infinity-Parser3-Preview
- Cuantizacion Q4_K_M recomendada: https://huggingface.co/bartowski/infly_Infinity-Parser3-Preview-GGUF/blob/main/infly_Infinity-Parser3-Preview-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usada: https://github.com/ggml-org/llama.cpp/releases/tag/b13714
