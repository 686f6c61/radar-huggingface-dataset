# mradermacher/MinerU2.5-2509-1.2B-GGUF

## Resumen
MinerU2.5-2509-1.2B es un modelo multimodal especializado en la extraccion y el parseo de documentos (PDF, imagenes de paginas, tablas y formulas) desarrollado originalmente por el equipo OpenDataLab. Esta ficha concreta corresponde a la version cuantizada en GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El modelo resuelve el problema del "document AI": convertir documentos visualmente complejos en Markdown estructurado, preservando orden de lectura, tablas, formulas LaTeX y jerarquia de secciones.

Aunque la etiqueta del repositorio indica "1.2B", los pesos en safetensors del modelo base suman 494.032.768 parametros (aproximadamente 0,5B), un dato relevante a la hora de planificar recursos. La arquitectura es un transformer multimodal con un proyector visual (mmproj) que se distribuye como fichero GGUF aparte. Es relevante ahora porque la mayoria de pipelines RAG y de ingesta documental necesitan un extractor local, barato y con licencia clara, y este modelo cabe en cualquier GPU consumer moderna.

La licencia AGPL-3.0 es el punto critico: es software libre copyleft fuerte, lo que impone obligaciones de liberacion de codigo si se ofrece el modelo como servicio en red. Para uso interno en investigacion o en productos que no se distribuyan como servicio, la friccion es menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con proyector visual separado (mmproj) |
| Parametros totales | 494.032.768 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | zh, en |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (original en safetensors/transformers) |

## Arquitectura y entrenamiento
El modelo base es un transformer multimodal orientado a la comprension de documentos: recibe una imagen de pagina (o un PDF rasterizado) y genera una secuencia de texto en Markdown con la estructura detectada. La parte visual se inyecta mediante un proyector (mmproj) que se distribuye como fichero GGUF independiente, de modo que en llama.cpp hay que cargar el modelo de lenguaje y el proyector por separado. El repositorio no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion practica de esta publicacion no esta en el entrenamiento sino en la distribucion: mradermacher ofrece cuantizaciones estaticas (sin imatrix) en un rango que va de 0,4 GB a 1,1 GB, ademas de variantes con imatrix en un repositorio hermano. La cuantizacion Q4_K_M ocupa aproximadamente 0,5 GB, lo que permite cargar el modelo completo, proyector incluido, en menos de 2 GB de VRAM.

## Capacidades
- Extraccion de contenido de documentos: conversion de paginas (PDF o imagen) a Markdown estructurado.
- Reconocimiento de orden de lectura en layouts complejos (columnas, cabeceras, pies, notas al margen).
- Deteccion y reconstruccion de tablas.
- Reconocimiento de formulas matematicas y salida en LaTeX.
- Extraccion de titulos, secciones y jerarquia del documento.
- Procesamiento multimodal: entrada de imagen, salida de texto.
- Soporte bilingue chino-ingles.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso
- Ingesta documental para RAG: usar el modelo como primer paso de un pipeline que convierte PDFs en Markdown antes de trocear y vectorizar; su tamano reducido permite procesar lotes grandes en una sola GPU.
- Digitalizacion de articulos cientificos: extraer texto, formulas LaTeX y tablas de papers en PDF preservando la estructura para su posterior indexacion o conversion a HTML.
- Procesamiento de facturas y formularios: convertir documentos escaneados en representaciones estructuradas que alimenten un ERP o un sistema de contabilidad.
- Extraccion de tablas financieras: reconstruir tablas de informes anuales en Markdown para su carga en hojas de calculo o bases de datos.
- Archivado y busqueda de documentacion interna: normalizar manuales y politicas corporativas a Markdown para habilitar busqueda semantica local sin enviar datos a la nube.
- Preprocesado en pipelines de entrenamiento: generar corpus de texto limpio a partir de PDFs para fine-tuning de otros modelos.
- Despliegue en edge o en portatiles: al ocupar menos de 2 GB en Q4_K_M, puede ejecutarse en un portatil con GPU integrada o CPU para digitalizacion offline.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,5-0,6 GB para Q4_K_M o Q8_0; 1,1 GB para f16; anadir 0,8-1,4 GB si se carga el proyector multimodal.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sobradamente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada de los ultimos ocho anos; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (endpoints_compatible segun los tags); vLLM y TGI no soportan GGUF de forma nativa, habria que usar los pesos originales en safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinerU2.5-2509-1.2B (este, GGUF) | ~0,5B | no disponible | Document AI multimodal | AGPL-3.0 | GGUF en HF |
| MinerU2.5-2509-1.2B (original) | ~0,5B | no disponible | Document AI multimodal | AGPL-3.0 | safetensors en HF |
| Nougat (Meta) | ~0,35B | no disponible | Conversion PDF a Markdown | CC-BY-NC | Pesos en HF |
| Donut | ~0,2B | no disponible | Document understanding | MIT | Pesos en HF |

La comparativa se limita a la categoria de modelos pequenos de document AI; los datos de rendimiento de los alternativos no se han verificado en la informacion disponible.

## Limitaciones y advertencias
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: si se ofrece el modelo como servicio accesible por red, hay que liberar el codigo fuente del servicio. Revisar con asesoria legal antes de uso comercial.
- Solo soporta chino e ingles de forma declarada; el rendimiento en castellano no esta documentado.
- El modelo esta especializado en documentos; no es un modelo de chat general y su uso fuera de ese dominio dara resultados pobres.
- Riesgo de alucinacion en tablas y formulas: verificar la salida en pipelines criticos.
- La etiqueta "1.2B" del nombre no coincide con los 494M parametros reales; planificar recursos con el dato de safetensors.
- No hay informacion publica sobre sesgos, dataset de entrenamiento ni evaluaciones de robustez.
- El proyector multimodal debe cargarse aparte; olvidarlo produce errores o salidas sin sentido.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/MinerU2.5-2509-1.2B-GGUF
- Modelo base: https://huggingface.co/opendatalab/MinerU2.5-2509-1.2B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/MinerU2.5-2509-1.2B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#MinerU2.5-2509-1.2B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
