# ibm-granite/granite-docling-258M

## Resumen

Granite-Docling-258M es un modelo multimodal imagen-texto-a-texto desarrollado por IBM Research, disenado especificamente para la conversion eficiente de documentos. Se construye sobre la arquitectura Idefics3 con dos modificaciones clave: sustituye el codificador visual por siglip2-base-patch16-512 y reemplaza el modelo de lenguaje por un Granite de 165M de parametros. El resultado es un modelo compacto de 257,5 millones de parametros totales que convierte paginas de documentos en representaciones estructuradas (DocTags) compatibles con el ecosistema Docling.

El modelo resuelve el problema del parsing de documentos complejos: extrae layout, tablas, formulas matematicas, codigo, graficos y texto OCR de imagenes de paginas, generando una salida estructurada que puede exportarse a Markdown, HTML y otros formatos. Su integracion nativa con la libreria Docling y con DoclingDocuments lo convierte en una pieza lista para produccion dentro de pipelines de ingestion documental.

Es relevante por su relacion tamano-capacidad: con solo 258M de parametros ofrece inferencia en GPU de consumo, soporte de cuantizacion y despliegue via transformers, vLLM, ONNX y MLX-VLM. La licencia Apache 2.0 y sus mas de 626.000 descargas en Hugging Face lo posicionan como una opcion practica para equipos que necesitan procesar documentos a escala sin depender de modelos multimodales de gran tamano. IBM ha publicado sucesores (Granite Docling V2 en 2B y 500M), por lo que esta version debe considerarse la generacion anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Idefics3 modificada (vision encoder SigLIP2 + LLM Granite) |
| Parametros totales | 257.517.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (soporta despliegue via transformers, vLLM, ONNX y MLX-VLM) |
| Idiomas soportados | Ingles (principal); japones, arabe y chino en modo experimental |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Granite-Docling-258M parte de la arquitectura Idefics3, un modelo multimodal que combina un codificador visual con un modelo de lenguaje. En esta variante, el codificador visual original se sustituye por siglip2-base-patch16-512 (parches de 16x16 y resolucion de 512) y el LLM se reemplaza por un Granite de 165M de parametros. El modelo opera como image-text-to-text: recibe una imagen de pagina (o una region delimitada por bounding box) y genera DocTags, una representacion estructurada de los elementos del documento.

El entrenamiento utiliza datasets sinteticos y especializados: ds4sd/SynthCodeNet, ds4sd/SynthFormulaNet, ds4sd/SynthChartNet y HuggingFaceM4/DoclingMatix, orientados a codigo, formulas, graficos y layout documental respectivamente. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Entre las innovaciones destacables estan los modos de inferencia flexibles (pagina completa o region guiada por bbox), la mejora en la deteccion de ecuaciones en linea, una mayor estabilidad frente a bucles infinitos de generacion y la capacidad de responder preguntas sobre la estructura del documento (Document Element QA).

## Capacidades

- Conversion de documentos a formato estructurado (DocTags) con exportacion a Markdown, HTML y otros formatos via docling-core.
- Reconocimiento de layout: identificacion y ordenacion de elementos como titulos, parrafos, listas y secciones.
- Extraccion de tablas con preservacion de estructura.
- Reconocimiento de formulas matematicas, incluyendo ecuaciones en linea y en bloque.
- Deteccion y transcripcion de codigo fuente presente en documentos.
- Interpretacion de graficos y figuras.
- OCR de texto impreso en imagenes de paginas.
- Document Element QA: respuesta a preguntas sobre la estructura del documento (presencia y orden de elementos).
- Modos de inferencia flexibles: pagina completa o region delimitada por bounding box.
- Soporte multilingue experimental para japones, arabe y chino.
- Integracion nativa con la libreria Docling y compatibilidad con DoclingDocuments.

## Casos de uso

- Digitalizacion masiva de PDFs cientificos: el modelo convierte articulos con formulas y tablas a Markdown estructurado, preservando la notacion matematica y la jerarquia de secciones, lo que facilita la indexacion en bases de conocimiento y motores de busqueda academicos.
- Construccion de pipelines RAG sobre documentacion corporativa: al generar DocTags estructurados, el contenido extraido puede fragmentarse por elementos (tablas, parrafos, titulos) en lugar de por caracteres, mejorando la precision de la recuperacion en sistemas de generacion aumentada.
- Extraccion de tablas financieras: en informes anuales y estados financieros, el modelo identifica y transcribe tablas manteniendo filas y columnas, lo que permite alimentar procesos de analisis cuantitativo sin transcripcion manual.
- Procesamiento de documentacion tecnica con codigo: manuales de API y guias de desarrollo que contienen bloques de codigo se convierten a Markdown con los fragmentos de codigo correctamente delimitados, listos para publicacion o para entrenamiento de asistentes.
- Conversion de articulos con graficos a formatos accesibles: la interpretacion de figuras y graficos permite generar descripciones y representaciones alternativas para plataformas de accesibilidad.
- Ingesta de documentos escaneados en entornos con GPU de consumo: gracias a sus 258M de parametros y soporte MLX-VLM, puede ejecutarse en estaciones de trabajo con GPU consumer o incluso en Mac con aceleracion MPS, lo que abarata el despliegue en pequenas organizaciones.
- Automatizacion de QA estructural sobre contratos y formularios: mediante Document Element QA, el modelo responde si un documento contiene determinados elementos y en que orden, util para verificaciones de completitud documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 257,5M de parametros en precision completa (fp16) el peso del modelo ronda los 0,5 GB, y en cuantizaciones de 8 o 4 bits seria inferior, aunque la model card no publica cifras oficiales.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano, cabe en GPU de consumo como RTX 4090, RTX 3090 o inferiores.
- Cabe en GPU consumer: si, por el reducido numero de parametros; la model card menciona soporte del acelerador MPS de macOS y despliegue con MLX-VLM.
- Opciones de despliegue: transformers, vLLM, ONNX, MLX-VLM y la libreria Docling (CLI y SDK).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Granite-Docling-258M | 257,5M | no disponible | Apache 2.0 | Hugging Face, integrado en Docling | Generacion anterior; IBM recomienda migrar a V2 |
| Granite-Docling V2 500M | no disponible | no disponible | no disponible | Hugging Face | Sucesor oficial, recibe actualizaciones y soporte |
| Granite-Docling V2 2B | no disponible | no disponible | no disponible | Hugging Face | Sucesor oficial de mayor tamano |
| SmolDocling-256M-preview | ~256M | no disponible | no disponible | Hugging Face (ds4sd) | Predecesor directo cuyas funciones hereda Granite-Docling |

## Limitaciones y advertencias

- Modelo superado: IBM ha publicado Granite Docling V2 (2B y 500M) como sucesores oficiales; esta version ya no recibe actualizaciones ni soporte, por lo que para nuevos proyectos conviene evaluar las versiones V2.
- Idioma principal ingles: el soporte de japones, arabe y chino es experimental y puede degradarse en documentos con mezcla de idiomas o tipografias complejas.
- Riesgo de alucinacion en la transcripcion: como modelo generativo, puede producir texto que no aparece en la imagen, especialmente en documentos con baja resolucion, ruido o fuentes tipograficas inusuales.
- Aunque la model card indica mejor estabilidad frente a bucles infinitos, no garantiza la ausencia de repeticiones en paginas atipicas.
- Contexto maximo no documentado en la informacion disponible; documentos con paginas muy densas o layouts poco convencionales pueden exceder la capacidad efectiva.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datasets de entrenamiento para usos derivados.
- El rendimiento en tablas anidadas o formularios complejos no esta cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-granite/granite-docling-258M
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ibm-granite/granite-docling-258m-demo
- Granite Docling V2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling V2 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Predecesor SmolDocling: https://huggingface.co/ds4sd/SmolDocling-256M-preview
- Documentacion de Docling: https://docling-project.github.io/docling
- Repositorio Docling: https://github.com/docling-project/docling
- Repositorio docling-core: https://github.com/docling-project/docling-core
- Paper (arxiv:2501.17887): https://arxiv.org/abs/2501.17887
- Paper (arxiv:2503.11576): https://arxiv.org/abs/2503.11576
- Paper (arxiv:2305.03393): https://arxiv.org/abs/2305.03393
