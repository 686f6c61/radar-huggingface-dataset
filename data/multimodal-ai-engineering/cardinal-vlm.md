# multimodal-ai-engineering/cardinal-vlm

## Resumen

Cardinal v0.3.2 es un modelo de vision-lenguaje (VLM) de pequeno tamano (461 millones de parametros) desarrollado por multimodal-ai-engineering, disenado para leer documentos, graficos y fotografias y responder preguntas sobre ellos en ingles. Combina un codificador visual SigLIP 2 base patch16-512 con el modelo de lenguaje SmolLM2-360M mediante un conector MLP de dos capas entrenado desde cero.

Su relevancia radica en que ofrece un pipeline completo y reproducible (codigo, datasets, configuraciones y logs de entrenamiento publicados) que cabe en un portatil con 8 GB de memoria, incluido un Apple M3. El modelo se distribuye bajo licencia Apache-2.0 y esta orientado a comprension de documentos y graficos, con capacidad de procesar imagenes en mosaicos (hasta 9 tiles de 512 px) mas una vista global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: SigLIP 2 base patch16-512 (encoder visual) + MLP connector de 2 capas + SmolLM2-360M (LLM) |
| Parametros totales | 460.974.144 (461,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El pipeline procesa cada imagen en mosaicos de 512 px (hasta 9, en cualquier forma) mas una vista global. Cada vista genera 1.024 parches con SigLIP 2 base patch16-512, que se reducen a 64 tokens mediante pixel shuffle 4x4. Un conector MLP de dos capas, entrenado desde cero, proyecta esos tokens al espacio del LLM SmolLM2-360M, que ha sido ajustado. El encoder visual se ajusta con una tasa de aprendizaje 0,1x respecto al resto, con todos sus 12 bloques activos a partir de la etapa 3b. El formato de prompt es `[image] Question: <question>\nAnswer:` y la respuesta termina en un salto de linea.

El entrenamiento se estructuro en cinco etapas con un total de 21,1 horas de A100: etapa 1 (solo conector, pares imagen-caption, 1.730 pasos); etapa 2 (conector y LLM, captions, preguntas y conversaciones, 7.576 pasos); etapa 3 (documentos, tablas, graficos, opcion multiple, datos solo texto y paginas en mosaico, top 4 bloques del encoder, 10.204 pasos); etapa 3b (180.000 paginas escaneadas sinteticas para lectura exacta, todos los 12 bloques del encoder, 18.667 pasos); y etapa 3c (texto en fotos a resolucion de tile, graficos sinteticos mas amplios y replay de 3b, 12.468 pasos). Los datos de entrenamiento incluyen COCO, Localized Narratives, TextCaps, TextVQA, CLEVR, PlotQA, DocLayNet, TAT-DQA, paginas escaneadas y graficos sinteticos generados por el propio repositorio, TextOCR, Dolly, OpenAssistant y HelpSteer2. Se excluyeron deliberadamente DocVQA, conjuntos basados en COCO y datos generados por modelos de IA propietarios. Las imagenes y preguntas de evaluacion se eliminaron del entrenamiento por sha256, hash perceptual y solapamiento de 13-gramas.

## Capacidades

- Generacion de texto condicionada por imagen: responde preguntas sobre documentos, graficos, tablas y fotografias.
- Comprension de documentos: lectura de paginas escaneadas, facturas e informes con preguntas directas.
- Interpretacion de graficos y tablas: evaluado en ChartQA y en conjuntos sinteticos propios de graficos y tablas.
- Procesamiento de imagenes en mosaico: hasta 9 tiles de 512 px en cualquier forma mas una vista global, adecuado para documentos de alta resolucion.
- Modo conversacional: la CLI `cardinal read report.pdf --chat` permite interaccion multi-turno.
- Capacidad solo texto: evaluado en ARC (53,1 acc_norm medio), lo que indica cierta competencia en razonamiento textual.
- No dispone de tool calling, function calling, capacidades de agente ni modo thinking documentados.

## Casos de uso

- Extraccion de datos de facturas: el modelo puede responder "What is the total due?" sobre una factura en PDF o imagen gracias a su pipeline de mosaicos que preserva la resolucion del texto; conviene verificar valores numericos largos por su tendencia a confundir digitos.
- Analisis de informes financieros con graficos: la capacidad de tiled processing y su rendimiento en ChartQA (27,7 relajado) lo hacen util para consultas sobre tendencias y valores en graficos, aunque con precision limitada.
- Digitalizacion de formularios y documentos escaneados: con 61,3 de exact match en paginas escaneadas retenidas, puede emplearse para extraer campos concretos en flujos de ingestion documental, siempre con validacion posterior.
- Asistente de lectura de documentos en local: la CLI `cardinal read` con modo `--chat` permite consultar informes sin acceso a red, util en entornos con requisitos de privacidad.
- Clasificacion y resumen de imagenes de producto: su CIDEr de 81,0 en COCO captions lo hace adecuado para generar descripciones de imagenes en catalogos, aunque su rendimiento en VQAv2 (55,4) es inferior a SmolVLM-256M.
- Educacion y accesibilidad: responder preguntas sobre diagramas y figuras en materiales educativos en ingles, aprovechando su capacidad de leer texto en fotos a resolucion de tile.
- Prototipado de pipelines VLM reproducibles: al publicarse codigo, datasets y logs, sirve como base para investigacion en vision-lenguaje de bajo coste computacional (21,1 horas de A100 en total).

## Benchmarks y rendimiento

| Eval | Cardinal v0.3.2 | SmolVLM-256M | SmolVLM-500M |
|---|---:|---:|---:|
| Paginas escaneadas, exact match (retenido) | 61,3 | 69,0 | 78,7 |
| Paginas escaneadas 1536 px, exact match | 69,6 | 63,2 | 76,2 |
| Graficos y tablas, relajado (retenido) | 50,9 | 38,8 | 43,5 |
| TextVQA | 35,0 | 39,7 | 45,3 |
| ChartQA, relajado | 27,7 | 22,5 | 60,2 |
| VQAv2 | 55,4 | 60,6 | 64,4 |
| COCO captions, CIDEr | 81,0 | 14,6 | 81,0 |
| MMBench, circular | 24,2 | 26,0 | 43,9 |
| CV-Bench | 47,1 | 43,0 | 47,2 |
| ARC, solo texto (acc_norm medio) | 53,1 | 42,5 | 47,1 |

Cardinal v0.3.2 supera a SmolVLM-256M en 6 de 10 evaluaciones. Los conjuntos de paginas escaneadas y graficos son sinteticos y retenidos del propio Cardinal, por lo que pueden favorecerlo. El bajo CIDEr de SmolVLM refleja su estilo de caption, no la calidad. Una semilla por modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bf16 (461 M de parametros, repo de 0,9 GB); con cuantizacion a 8 bits o 4 bits cabe por debajo de 0,5 GB, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; el autor indica que funciona en un Apple M3 con 8 GB de memoria unificada.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y en portatiles con memoria unificada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere revisar el codigo del repo), CLI `cardinal` (pip install cardinal-vlm, sin acceso a red en tiempo de ejecucion). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cardinal v0.3.2 | 461 M | No disponible | Apache-2.0 | Hugging Face, CLI propia | Mejor en graficos/tablas sinteticos y CV-Bench; peor en VQAv2 y MMBench |
| SmolVLM-256M | ~256 M | No disponible | Apache-2.0 | Hugging Face | Mejor en paginas escaneadas retenidas, TextVQA, VQAv2 y MMBench |
| SmolVLM-500M | ~500 M | No disponible | Apache-2.0 | Hugging Face | Mejor en ChartQA (60,2), MMBench (43,9) y VQAv2 (64,4) |

## Limitaciones y advertencias

- Solo ingles; no soporta otros idiomas.
- Misread de cadenas largas de digitos: puede devolver un numero de factura con un digito anadido o cambiado; es necesario verificar valores exactos.
- En preguntas generales sobre fotos (VQAv2, MMBench) queda por detras de SmolVLM-256M.
- No entrenado ni evaluado para uso critico de seguridad, documentos medicos o legales, ni escritura manuscrita.
- No debe usarse para identificar personas; no fue entrenado para reconocimiento facial.
- Licencia Apache-2.0 en pesos y codigo, pero algunos conjuntos de entrenamiento son CC BY 4.0 o CC BY-SA (MapQA, CLEVR-Math, Dolly), con atribuciones en LICENSES.md.
- Requiere `trust_remote_code=True` en transformers, con el riesgo de seguridad que implica ejecutar codigo del repositorio.
- Una sola semilla por modelo en la evaluacion, lo que limita la significancia estadistica de las diferencias.

## Enlaces

- Hugging Face: https://huggingface.co/multimodal-ai-engineering/cardinal-vlm
- Repositorio GitHub: https://github.com/multimodal-ai-engineering/cardinal-vlm
- LICENSES.md: https://github.com/multimodal-ai-engineering/cardinal-vlm/blob/main/LICENSES.md
- Modelo base visual: https://huggingface.co/google/siglip2-base-patch16-512
- Modelo base LLM: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
