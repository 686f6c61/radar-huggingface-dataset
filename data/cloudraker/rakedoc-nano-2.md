# cloudraker/rakedoc-nano-2

## Resumen

rakedoc-nano-2 es un modelo de parseo de documentos de 1.156 millones de parametros (aproximadamente 1,2B) construido sobre la arquitectura Qwen2-VL, especializado en la conversion de imagenes de documentos a texto estructurado en Markdown. Lo desarrolla CloudRaker y es un fine-tune de KDLAI/KDL-Frontier-Parser-nano-v2, que a su vez deriva del Qwen2-VL de Alibaba. El modelo alimenta la pipeline de parseo de documentos de la API Paperwork de CloudRaker.

El modelo resuelve el problema de extraer contenido estructurado de documentos complejos: texto con formato, tablas, graficos y formularios, ademas de grounding visual (localizacion de elementos en la pagina). Su relevancia radica en que mejora a su modelo base en extraccion de graficos (+1,10 en ParseBench 2) y formularios (+0,95), manteniendo un rendimiento global de 80,31 en ParseBench 2, ligeramente por encima del 80,10 de KDL v2.

Con solo 1,2B de parametros, el modelo es desplegable en una unica GPU H100 y se distribuye con pesos fusionados en bf16 (no requiere cargar adaptadores). La licencia es AGPL-3.0, heredada de los pesos KDL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2-VL (transformer multimodal vision-lenguaje) |
| Parametros totales | 1.156.026.624 (aproximadamente 1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 8192` |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (bf16, pesos fusionados) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2-VL, un transformer multimodal que procesa imagenes de documentos junto con prompts de texto para producir salidas estructuradas. La pipeline de inferencia sigue el esquema de su modelo base KDL v2, con etapas diferenciadas mediante prompts concretos: deteccion de layout (`"\nLayout Detection:\n"`), reconocimiento de texto (`"\nText Recognition:\n"`) y reconocimiento de tablas (`"\nTable Recognition:\n"`, con salida en formato OTSL). El modelo base Qwen2-VL es de Alibaba (Apache-2.0); los pesos KDL v2 son de KoreaDeep (AGPL-3.0).

El entrenamiento consiste en un promedio de pesos de dos fine-tunes de KDL v2: 0,7 × A + 0,3 × B. El fine-tune A (formato) aplica GRPO sobre la etapa de reconocimiento de texto con LoRA en lenguaje y vision (150 pasos, LR 3e-5), usando recortes sinteticos de texto con estilos (negrita, cursiva, subrayado, tachado, superindice) y una recompensa que penaliza marcas ausentes en el ground truth y texto incorrecto, con un ancla NLL sobre las respuestas propias de graficos, layout y tablas para estabilizar las demas etapas. El fine-tune B (graficos) parte de un SFT corto sobre graficos de informe sinteticos, seguido de GRPO sobre la etapa de graficos (LoRA, 100 pasos, LR 5e-5) con datos de graficos sinteticos y ChartQA, incluyendo un ancla NLL de aproximadamente el 50% de respuestas de layout para evitar un fallo de truncamiento en paginas densas (verificado sobre paginas DocLayNet). No se usaron documentos de ParseBench para entrenamiento ni para seleccion de modelo en el lado del entrenamiento; ParseBench solo se empleo para elegir entre candidatos finalizados. Parte del dataset de fine-tuning esta publicada en github.com/CloudRaker/cloudraker-synthdocs.

## Capacidades

- Parseo de documentos a Markdown estructurado con preservacion de formato (negrita, cursiva, subrayado, tachado, superindice).
- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Extraccion de tablas con salida en formato OTSL.
- Extraccion de graficos, incluyendo tipos de grafico de informes no vistos en el modelo base.
- Lectura de formularios (mejorada respecto a KDL v2 en ParseBench 2: 74,56 frente a 73,61).
- Deteccion de layout de pagina y grounding visual de elementos.
- Capacidad conversacional y multimodal imagen-texto (pipeline `image-text-to-text`).
- Compatible con Text Generation Inference y endpoints compatibles.
- Sustituto directo (drop-in replacement) de KDL-Frontier-Parser-nano-v2, con los mismos prompts y formatos de salida.

## Casos de uso

- Digitalizacion masiva de archivos documentales: el modelo convierte lotes de imagenes de documentos en Markdown estructurado, lo que permite indexar y buscar contenido en repositorios escaneados. Su tamano de 1,2B permite procesar volumenes altos en una sola GPU.
- Extraccion de tablas financieras: con salida OTSL y un 80,34 en la metrica de tablas de ParseBench 2, es adecuado para convertir estados financieros y facturas en estructuras tabulares explotables.
- Procesamiento de graficos en informes: la mejora de +1,10 en graficos respecto a KDL v2 lo hace apropiado para pipelines que necesitan extraer datos de graficos de informes anuales o dashboards.
- Lectura de formularios: con 74,56 en formularios (ParseBench 2) y 76,36 en el ground truth v2.11, sirve para extraer campos de formularios administrativos y cuestionarios.
- Pipeline de atencion al cliente con documentos adjuntos: al ser compatible con TGI y endpoints compatibles, puede integrarse en flujos conversacionales donde el usuario sube facturas o justificantes y el sistema devuelve el contenido estructurado.
- Alimentacion de sistemas RAG sobre documentos escaneados: al preservar formato y estructura, el Markdown generado conserva la jerarquia y las tablas necesarias para una recuperacion de calidad en bases vectoriales.
- Sustitucion directa en despliegues existentes de KDL v2: al compartir prompts y formatos de salida, puede reemplazar al modelo base sin cambiar la pipeline, con una mejora de aproximadamente +0,35 en pesos y +1,0 global respecto a la fila publicada de KDL v2 en ParseBench v1.

## Benchmarks y rendimiento

ParseBench 2 (v2.2.4, 13 subconjuntos, 4.317 documentos, 0 fallos, vLLM 0.33.0, una H100):

| Modelo | Overall | Text | Formatting | Tables | Charts | Visual Grounding | Forms |
|---|---|---|---|---|---|---|---|
| rakedoc-nano-2 | 80,31 | 80,30 | 83,85 | 80,34 | 74,44 | 88,36 | 74,56 |
| KDL-Frontier-Parser-nano-v2 | 80,10 | 80,23 | 84,58 | 80,54 | 73,34 | 88,28 | 73,61 |

En el ground truth mas reciente (v2.11), rakedoc-nano-2 obtiene 80,64 global y 76,36 en formularios; la fila de KDL v2 no esta puntuada en esa revision.

ParseBench v1 (media de 3 ejecuciones completas, commit `a5eeca8`, pipeline `rakedoc_nano`, normalizacion LLM desactivada):

| Modelo | Overall | Tables | Charts | Content Faithfulness | Semantic Formatting | Visual Grounding |
|---|---|---|---|---|---|---|
| rakedoc-nano-2 (media de 3) | 80,09 | 85,86 | 71,73 | 87,80 | 79,99 | 75,07 |
| KDL v2, mismo harness, pipeline `rakedoc_nano` (media de 2) | 79,74 | 86,01 | 70,26 | 87,59 | 79,60 | 75,22 |
| KDL v2, mismo harness, pipeline `kdl_frontier_nano_v2` (1 ejecucion) | 79,06 | 85,96 | 69,46 | 87,62 | 76,94 | 75,34 |

Ejecuciones individuales de Overall en v1: 80,15 / 80,02 / 80,11. Segun el autor, la pipeline `rakedoc_nano` aporta aproximadamente +0,7 Overall sobre KDL v2 por si misma, de modo que los pesos aportan aproximadamente +0,35 y el cambio completo es +1,0 frente a la fila publicada de KDL v2 (79,07). Las puntuaciones de ParseBench 2 no son comparables con las de ParseBench v1.

## Requisitos de hardware

- VRAM estimada: los pesos bf16 ocupan aproximadamente 2,3 GB; con cache KV y overhead de inferencia, el ejemplo de servicio usa `--gpu-memory-utilization 0.85` en una H100, por lo que se recomienda al menos 24 GB de VRAM para margen comodo.
- GPU recomendadas: H100 (configuracion de referencia del autor), A100, y en general GPUs con 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo RTX 3090 o RTX 4090) usando vLLM con los parametros del ejemplo; no se han publicado mediciones especificas para estas tarjetas.
- Opciones de despliegue: vLLM (comando de ejemplo con `--max-model-len 8192 --max-num-seqs 24 --trust-remote-code --limit-mm-per-prompt '{"image":1}'`), Text Generation Inference y endpoints compatibles; tambien transformers como libreria.
- Latencia y throughput: no disponibles de forma explicita; el autor ejecuta ParseBench con `-m 24` (24 peticiones concurrentes) sobre una unica H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ParseBench 2 (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rakedoc-nano-2 | 1,2B | no disponible (ejemplo con 8192) | 80,31 | AGPL-3.0 | Hugging Face |
| KDL-Frontier-Parser-nano-v2 | no disponible | no disponible | 80,10 | AGPL-3.0 | Hugging Face |
| Qwen2-VL (modelo raiz) | no disponible para esta variante | no disponible | no evaluado en ParseBench | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos de la linea de linaje, ya que la informacion proporcionada no incluye resultados de otros parseadores de documentos en ParseBench.

## Limitaciones y advertencias

- En ParseBench 2, el formato esta 0,73 por debajo de KDL v2 (83,85 frente a 84,58); el tachado es el subconjunto de formato mas debil (53,4).
- En ParseBench 2, las tablas estan 0,20 por debajo de KDL v2 (80,34 frente a 80,54); las cabeceras de tabla complejas son el subconjunto mas debil (51,4).
- En ParseBench v1, las tablas estan 0,15 por debajo de KDL v2 (85,86 frente a 86,01) y el grounding visual tambien 0,15 por debajo.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y uso en red; es necesario revisar `LICENSE` y `NOTICE` antes de un uso comercial.
- Los prompts y formatos de salida estan acoplados a la pipeline de KDL v2; cambiar de pipeline puede alterar los resultados.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion en la documentacion proporcionada.
- El modelo esta especializado en parseo de documentos; no se documentan capacidades generales de razonamiento, codigo o matematicas.

## Enlaces

- Hugging Face: https://huggingface.co/cloudraker/rakedoc-nano-2
- Modelo base: https://huggingface.co/KDLAI/KDL-Frontier-Parser-nano-v2
- Modelo anterior de la familia: https://huggingface.co/cloudraker/rakedoc-nano
- Dataset de fine-tuning: https://github.com/CloudRaker/cloudraker-synthdocs
- Resultados de ParseBench 2: https://huggingface.co/datasets/llamaindex/ParseBench-2-results/discussions/23
- Envio al leaderboard: https://github.com/run-llama/ParseBench/pull/252
- Leaderboard ParseBench 2: https://github.com/run-llama/ParseBench/blob/main/leaderboard-v2.csv
- API Paperwork de CloudRaker: https://cloudraker.com
