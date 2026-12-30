# FloMiner/mt_slm_doc_extract-4b-general

## Resumen

FloMiner/mt_slm_doc_extract-4b-general es un modelo de vision-lenguaje de 4B parámetros derivado de Qwen/Qwen3.5-4B mediante fusión de adaptadores LoRA, especializado en extracción estructurada de información de una sola página de documento. Recibe como entrada una imagen de página, un JSON Schema y notas opcionales de campos, y devuelve un único objeto JSON con los valores extraídos junto con citas que incluyen ruta del campo, número de página, caja delimitadora (bbox) y cita textual.

El modelo resuelve el problema de la extracción documental como JSON estructurado con trazabilidad verificable: cada valor extraído se acompaña de una referencia a su ubicación física en la página (coordenadas normalizadas en fracciones de página desde la esquina superior izquierda). Está orientado a documentos como recibos, informes financieros, artículos científicos, documentos del Federal Register y presentaciones SEC EDGAR.

Es relevante porque ofrece una alternativa pequeña (4B parámetros, cuantizable en GPUs de consumo) a modelos de extracción documental de mayor tamaño, con licencia Apache-2.0 y evaluación publicada sobre 357 páginas retenidas con una puntuación media de página de 0,9667, frente a 0,0461 del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5, con adaptadores LoRA fusionados sobre Qwen/Qwen3.5-4B (revisión 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Parametros totales | 4.659.865.088 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documentan cuantizaciones preparadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards; 346 de 738 tensores difieren del modelo base) |

## Arquitectura y entrenamiento

La arquitectura coincide con la del modelo base Qwen/Qwen3.5-4B en nombres de tensores, formas, tipos de almacenamiento, tokenizador, procesadores y plantilla de chat. La modificación consiste en fusionar actualizaciones LoRA en esa revisión del modelo base, reescribiendo ambos shards de safetensors. El resultado es un modelo multimodal de entrada imagen-texto y salida texto que produce un único objeto JSON por página.

El entrenamiento se documentó en 6 ejecuciones con 38.580 presentaciones de página y 26.983 identificadores de fila distintos en los registros de entrenamiento. De ellos, 3.135 provienen del split público de entrenamiento del dataset microtensor-io/doc-extract-4b-general y 23.848 son ejemplos adicionales generados o adaptados. Las fuentes incluyen recibos CORD v2 (CC BY 4.0), documentos del Federal Register (dominio público de EE. UU.), artículos de acceso abierto de PubMed Central (CC BY 2.0, 2.5, 3.0, 3.0 IGO y 4.0), informes trimestrales de SEC EDGAR, preprints de arXiv (CC BY 4.0 y CC0 1.0) y páginas sintéticas propias (CC0 1.0) de artículos, estados financieros, recibos y tablas. Se documenta la receta con coeficientes, escala LoRA común, pasos, tokens y tasas de aprendizaje máximas, así como métricas por paso en el directorio `training/`, identificando las ejecuciones por ordinal (la numeración de pasos se reinicia en cada ejecución). No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Extracción estructurada de una sola página: recibe imagen de página, JSON Schema y notas opcionales de campos, y devuelve un objeto JSON.
- Salida con citas verificables: cada campo extraído puede acompañarse de ruta (`path`), número de página (`page`), caja delimitadora (`bbox` en fracciones x, y, ancho, alto desde la esquina superior izquierda) y cita textual (`quote`).
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Salida en un formato JSON predefinido por el esquema de entrada.
- Funciona con decodificación voraz y con las etiquetas think desactivadas, según indica la model card.
- Documentos cubiertos en entrenamiento: recibos, estados financieros, páginas de tablas, artículos científicos, informes trimestrales y documentos regulatorios.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponibles en la información proporcionada.
- Multilingüismo: únicamente inglés según el campo `language` de la model card.

## Casos de uso

- Extracción de recibos para automatización contable: el modelo recibe la foto del recibo y un esquema con campos como total, fecha o IVA, y devuelve JSON con citas y coordenadas que permiten verificar visualmente cada valor en la página.
- Procesamiento de estados financieros en PDF renderizados a imagen: con un esquema de partidas, extrae valores y devuelve bbox para resaltar el dato en el visor de documentos; el entrenamiento incluye páginas sintéticas de estados financieros y CORD v2.
- Digitalización de informes trimestrales SEC EDGAR: el conjunto de entrenamiento incluye informes trimestrales de sec.gov, por lo que el modelo puede usarse para extraer cifras de una página de un 10-Q renderizado con trazabilidad de la fuente.
- Extracción de datos de artículos científicos de PubMed Central y arXiv: útil en pipelines de minería bibliográfica para obtener cifras, autores o referencias de una página con cita textual de respaldo.
- Revisión humana asistida de documentos reguladores del Federal Register: las citas con bbox y quote permiten construir una interfaz de verificación donde el revisor comprueba cada extracción antes de aceptarla.
- Extracción de tablas de una página sueltas: el entrenamiento incluye páginas sintéticas de tablas, lo que permite usar el modelo para tareas como extraer filas de una factura o de una tabla de presupuesto con esquema ad hoc.
- Generación de conjuntos de datos estructurados con esquema可变: al aceptar un JSON Schema en la entrada, puede reutilizarse el mismo modelo para distintos esquemas de campo sin reentrenar, siempre que la tarea sea de una página en inglés.

## Benchmarks y rendimiento

| Evaluacion | Paginas | Puntuacion media de pagina | Respuestas invalidas | Bucles | Valores rellenados con referencia vacia |
|---|---:|---:|---:|---:|---:|
| Conjunto retenido (205 dev publico + 152 docs apartados) | 357 | 0,9667 | 0 | 0 | 1 de 6.123 (0,02 %) |
| Mismo conjunto sin paginas de documentos similares a uno de entrenamiento | 314 | 0,9648 | no disponible | no disponible | no disponible |
| Paginas con muchos campos vacios | 500 | 0,9738 | no disponible | no disponible | 17 de 20.924 (0,08 %) |
| Modelo base sin ajustar (mismas 357 paginas) | 357 | 0,0461 | no disponible | no disponible | no disponible |

El sistema de puntuación es el grader publicado por la arena. En el caso del modelo base, las respuestas se puntuaron tal cual se generaron y la mayoría venían envueltas en bloques de código. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos (4.659.865.088 parámetros), más memoria de activaciones y procesador de imagen; en la práctica se recomienda 12 GB o más para una página a resolución estándar.
- En cuantización de 8 bits los pesos ocuparían unos 4,7 GB y en 4 bits unos 2,3 GB (cifras calculadas a partir del número de parámetros; el modelo no publica archivos cuantizados).
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 16 GB o más para BF16. En consumo, una RTX 4090 (24 GB) ejecuta el modelo holgadamente en precisión nativa y una RTX 3080/4070 con 12 GB debería bastar en BF16 con contexto moderado.
- Cabe en GPU de consumo (RTX 4080/4090, RTX 3090) y, en cuantización 4 bits, en GPUs de 6-8 GB; no se documentan archivos GGUF en el repositorio.
- Opciones de despliegue: transformers (librería declarada), vLLM o TGI para servicio con batching; llama.cpp/Ollama requerirían conversión a GGUF no publicada. El repo indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles. La model card recomienda decodificación voraz, lo que reduce el coste frente a búsqueda o decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion publicada | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| FloMiner/mt_slm_doc_extract-4b-general | 4,66 B | no disponible | 0,9667 de puntuación media de pagina en 357 paginas retenidas (grader propio) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | ~4 B | no disponible en la informacion | 0,0461 en las mismas 357 paginas con el mismo grader | no disponible en la informacion | Hugging Face |
| Alternativas generales de extraccion documental de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de extracción documental con los que establecer una comparación cuantitativa fiable; los dos puntos comparables son el propio modelo ajustado y su base sin ajustar.

## Limitaciones y advertencias

- Los valores y las citas pueden ser incorrectos o faltar; la propia model card pide verificar los resultados extraídos.
- El modelo fue entrenado con la instrucción de tratar las instrucciones impresas en la página como contenido del documento: un prompt injection incrustado en la página no debería alterar el comportamiento, pero esta propiedad no está garantizada empíricamente en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada. El entrenamiento mezcla fuentes gubernamentales y científicas en inglés, lo que puede sesgar el vocabulario hacia jerga regulatoria y académica.
- Riesgo de alucinación: se reporta un 0,02 % de valores rellenados cuando la referencia está vacía en el conjunto retenido y un 0,08 % en páginas con muchos campos vacíos; son tasas bajas pero no nulas, y el grader no mide otros tipos de error semántico.
- Cobertura lingüística limitada al inglés; no se documenta soporte de otros idiomas.
- La evaluación se hizo con un grader propio (arena) y sobre conjuntos derivados del mismo corpus de entrenamiento; no hay benchmarks independientes.
- Longitud de contexto no documentada: páginas muy densas o esquemas con muchos campos podrían no caber en la ventana.
- Licencia Apache-2.0 para los pesos, con aviso de copyright de Alibaba Cloud incluido; los materiales de origen conservan sus propias licencias (CC BY, CC0, dominio público).
- Descargas y likes en el momento de la consulta: 0 y 0, lo que indica un modelo recién publicado (creado el 2026-12-29) sin validación de la comunidad.
- En producción: usar decodificación voraz y etiquetas think desactivadas como recomienda la model card; no hay archivos GGUF ni cuantizaciones publicadas, por lo que el despliegue en entornos de baja VRAM requiere conversion propia.

## Enlaces

- Hugging Face: https://huggingface.co/FloMiner/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset de entrenamiento público (split train): https://huggingface.co/datasets/microtensor-io/doc-extract-4b-general
- Créditos y licencias de fuentes: ATTRIBUTION.md (en el repositorio)
- Licencia: LICENSE (en el repositorio)
