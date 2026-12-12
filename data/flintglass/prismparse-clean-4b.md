# flintglass/PrismParse-Clean-4B

## Resumen

PrismParse-Clean-4B es un modelo de vision-lenguaje (VLM) especializado en OCR y parseo de documentos, desarrollado por Flintglass Labs. Se trata de un fine-tune de Qwen/Qwen3.5-4B (licencia Apache-2.0) orientado a convertir imagenes de documentos en Markdown estructurado: tablas financieras, graficos convertidos a tabla, facturas y recibos, documentos estructurados y ecuaciones LaTeX. El modelo resuelve el problema de extraer contenido de documentos con alta fidelidad estructural sin depender de datasets OCR de terceros con licencias restrictivas.

La propuesta central del autor es la trazabilidad de licencia: el entrenamiento se realizo exclusivamente sobre `flintglass/PrismParse-Clean-Corpus`, un corpus de 6.000 imagenes renderizadas programaticamente (4.500 documentos multicategoria y 1.500 ecuaciones LaTeX en 10 familias de formulas), sin CROHME, DocVQA, CORD ni datos no comerciales. Esto lo hace atractivo para pipelines comerciales que necesitan un OCR con licencia limpia y sin obligaciones de atribucion adicionales.

El modelo tiene 5.174.964.736 parametros segun los pesos en safetensors (aproximadamente 5,2B, por encima de los 4B nominales del nombre), se distribuye en formato safetensors y cuenta con cuantizaciones GGUF publicadas en un repositorio separado. La ventana de contexto, el numero de tokens de entrenamiento y los detalles de alineacion no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), derivada de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 5.174.964.736 (pesos safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0, con proyector multimodal mmproj-F16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5, y se ha ajustado mediante fine-tuning supervisado sobre el corpus propio del autor. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset mas alla del desglose por categoria, ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint seleccionado fue la epoca 2, elegida estrictamente sobre validacion (n = 750, perdida de validacion 0,01).

El dato mas relevante del entrenamiento es la procedencia de los datos: 4.500 documentos renderizados en multiples categorias y 1.500 ecuaciones LaTeX generadas programaticamente en 10 familias de formulas, todo renderizado con matplotlib y PIL. El autor advierte explicitamente que los conjuntos de test (500 imagenes) y latex_math/test (250 imagenes en 4 familias de formulas no vistas) no tienen solapamiento con train/validation, pero comparten el mismo pipeline de renderizado, por lo que las metricas miden generalizacion a contenido nuevo dentro de ese pipeline, no a fotografias escaneadas o manuscritas del mundo real. La evaluacion se realizo con decodificacion greedy identica (temperature=0.0, etiquetas think desactivadas y prompt de sistema OCR identico) entre el modelo base y el ajustado.

## Capacidades

- OCR de documentos completos con salida en Markdown estructurado.
- Conversion de graficos a tablas (`chart_to_table`).
- Extraccion de tablas financieras preservando estructura y valores.
- Parseo de facturas y recibos (`invoice_receipt`).
- Parseo de documentos estructurados genericos (`structured_doc`).
- OCR de formulas matematicas y ecuaciones en LaTeX, incluyendo familias de formulas no vistas durante el entrenamiento.
- Procesamiento de entrada imagen + texto y generacion de texto (pipeline image-text-to-text).
- Modo conversacional.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision: si, como entrada principal.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo convierte imagenes de facturas en Markdown con campos y lineas de detalle, lo que permite alimentar sistemas de contabilidad o ERP con datos estructurados sin OCR generico ni post-procesado manual intensivo.
- Extraccion de tablas financieras: balances, estados de resultados y hojas de calculo escaneadas se transcriben a tablas Markdown manteniendo filas y columnas, utiles para pipelines de analisis financiero y auditoria documental.
- Conversion de graficos a datos tabulares: a partir de capturas de graficos de barras o lineas, el modelo genera la tabla subyacente, lo que facilita la reutilizacion de datos publicados solo en formato visual en informes y articulos.
- Procesamiento de documentacion tecnica y cientifica: la transcripcion de ecuaciones a LaTeX permite reconstruir papers y apuntes en formato editable, integrable en editores LaTeX o sistemas de publicacion.
- Pipeline de ingestion documental para RAG: al producir Markdown limpio y estructurado, el modelo encaja como etapa previa a un sistema de recuperacion aumentada, convirtiendo PDFs e imagenes en texto indexable con estructura preservada.
- Automatizacion de back-office: el parseo de documentos estructurados (formularios, contratos, informes) reduce la introduccion manual de datos en flujos administrativos, con la ventaja de una licencia Apache-2.0 sin restricciones de uso comercial.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en infraestructura modesta para tareas de OCR por lotes.

## Benchmarks y rendimiento

Resultados verificados con decodificacion greedy identica, comparando el modelo base y el ajustado:

| Modelo | Multi-Doc CharSim | Multi-Doc TokF1 | Math CharSim (n=250) | Math TokF1 (n=250) |
|---|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 82,38% | 91,23% | 74,51% | 63,03% |
| flintglass/PrismParse-Clean-4B | 99,85% | 99,64% | 97,78% | 94,17% |
| Delta vs base | +17,47 pts | +8,41 pts | +23,27 pts | +31,14 pts |

Desglose por categoria en `test_multi` (n=500):

| Categoria | n | Base CharSim / TokF1 | Ajustado CharSim / TokF1 | Delta |
|---|---:|---:|---:|---|
| chart_to_table | 123 | 63,13% / 75,97% | 99,64% / 99,39% | +36,51 / +23,42 pts |
| financial_table | 123 | 92,73% / 100,00% | 99,99% / 99,94% | +7,26 / -0,06 pts |
| invoice_receipt | 122 | 77,47% / 94,58% | 99,98% / 99,85% | +22,51 / +5,27 pts |
| latex_math | 9 | 70,69% / 53,77% | 97,17% / 91,78% | +26,48 / +38,01 pts |
| structured_doc | 123 | 97,00% / 97,13% | 99,99% / 99,94% | +2,99 / +2,81 pts |

Baselines de referencia VLM sin ajuste sobre `test_multi` (n=500, JSON guardado `49ca1997`):

| Modelo | Multi-Doc CharSim | Multi-Doc TokF1 |
|---|---:|---:|
| Gemma-4-31B-IT (referencia via OpenRouter) | 88,26% | 95,50% |
| Qwen3.8-27B (referencia via OpenRouter) | 87,30% | 95,46% |
| Gemma-4-26B-A4B-IT (referencia via OpenRouter) | 83,21% | 92,99% |
| Qwen3-VL-8B-Instruct (referencia via OpenRouter) | 81,76% | 91,83% |

Advertencia del autor: las metricas se obtuvieron sobre datos renderizados con el mismo pipeline que el entrenamiento, no sobre escaneos o fotografias reales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 5,17B parametros, en BF16 se situaria en torno a 10-11 GB de pesos mas el proyector visual y el coste de activaciones, y en Q4_K_M alrededor de 3-4 GB de pesos.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU consumer de 16 GB o superior (RTX 4080, RTX 4090) deberia alojar el modelo en BF16, y GPUs de 8 GB podrian bastar con cuantizacion Q4_K_M.
- Cabe en GPU consumer: previsiblemente si con las cuantizaciones GGUF publicadas; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF del repositorio `flintglass/PrismParse-Clean-4B-GGUF`; vLLM y TGI no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismParse-Clean-4B | 5,17B | no disponible | OCR y parseo documental | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-VL-8B-Instruct | 8B (aprox.) | no disponible | VLM generalista | no disponible | Hugging Face y OpenRouter |
| Gemma-4-26B-A4B-IT | 26B (MoE, A4B) | no disponible | VLM generalista | no disponible | OpenRouter |
| Gemma-4-31B-IT | 31B | no disponible | VLM generalista | no disponible | OpenRouter |

En los baselines publicados por el autor, el modelo ajustado supera a los VLM generalistas de mayor tamano en las metricas CharSim y TokF1 sobre su propio conjunto de test renderizado (99,85% frente a 88,26% del mejor baseline), aunque esa comparacion no es directamente extrapolable a documentos reales escaneados.

## Limitaciones y advertencias

- Los resultados se miden sobre imagenes renderizadas con matplotlib/PIL, el mismo pipeline que el entrenamiento; no hay evidencia publicada de rendimiento en escaneos, fotografias o manuscritos reales.
- El modelo solo declara soporte de ingles; otros idiomas no estan cubiertos.
- Riesgo de alucinacion en documentos con layout, tipografia o contenido fuera de la distribucion de entrenamiento; el autor no publica analisis de este riesgo.
- Sesgos conocidos: no documentados en la informacion disponible.
- El corpus de entrenamiento es enteramente sintetico, lo que puede limitar la robustez ante ruido, inclinacion, iluminacion o artefactos de compresion propios de imagenes reales.
- Licencia Apache-2.0, que permite uso comercial sin restricciones adicionales; conviene verificar igualmente las condiciones del modelo base Qwen3.5-4B.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- No se detallan la longitud de contexto, los tokens de entrenamiento ni si hubo alineacion con RLHF/DPO, lo que dificulta evaluar su comportamiento en conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismParse-Clean-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismParse-Clean-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismParse-Clean-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
