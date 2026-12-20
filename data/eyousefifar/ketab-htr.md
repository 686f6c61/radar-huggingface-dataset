# eyousefifar/ketab-htr

## Resumen

Ketab HTR v7 es un modelo de reconocimiento de escritura manuscrita persa (HTR/OCR) desarrollado por Erfan Yousefifar (`eyousefifar`) como un ajuste fino del modelo de OCR de texto impreso Ketab OCR v9 (`iw4p/ketab-ocr`). Resuelve el problema especifico de transcribir texto manuscrito en persa (farsi), tarea en la que los modelos de OCR entrenados sobre texto impreso tienen un rendimiento muy pobre: el modelo base v9 obtiene un CER del 37,11% en el conjunto MPHD, mientras que esta version lo reduce al 4,68% aplicando busqueda por haz con un modelo de lenguaje de trigramas de palabras.

El modelo es muy ligero: 5,6 millones de parametros (unos 22,5 MB en pesos safetensors), con una arquitectura de reconocimiento de lineas de texto basada en CTC. Se distribuye tambien como exportacion ONNX con batch y anchura dinamicos, lo que permite procesar lotes de lineas variables. La relevancia actual radica en que cubre un nicho poco atendido (HTR persa) con un coste computacional minimo, capaz de procesar aproximadamente 1.480 lineas por segundo en GPU con el execution provider de CUDA.

El entrenamiento combino datos reales de escritura manuscrita con datos sinteticos generados a partir de fuentes tipograficas, trazos online del corpus POH-Db y lineas de texto POH, ademas de dos rondas de revision y limpieza mediante un VLM. El modelo se publica con todo el material de investigacion: pesos, exportacion ONNX, modelo de lenguaje, scripts de entrenamiento y evaluacion, e informes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocimiento de lineas de texto con CTC (image-to-text); arquitectura base no detallada en la model card |
| Parametros totales | 5,6 M (~22,5 MB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision a texto por lineas; no disponible longitud de secuencia) |
| Tipos de cuantizacion | No disponible (pesos safetensors y exportacion ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | Persa (fa) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PyTorch/CTC) y ONNX (batch y anchura dinamicos) |

## Arquitectura y entrenamiento

La model card describe un modelo de reconocimiento de lineas manuscritas con salida CTC, ajustado a partir de Ketab OCR v9 (`iw4p/ketab-ocr`). No se detalla la arquitectura interna (tipo de backbone, capas, dimensiones), solo el numero de parametros (5,6 M) y el esquema de decodificacion: salida CTC greedy o busqueda por haz con un modelo de lenguaje de trigramas de palabras (`word3u.arpa`, alpha=0.5, beta=4.0). La exportacion ONNX soporta batch y anchura dinamicos, lo que indica una red convolucional o hibrida que procesa imagenes de linea de ancho variable.

El entrenamiento partio del modelo de OCR de texto impreso Ketab OCR v9 y se ajusto con datos reales de escritura manuscrita, datos sinteticos de escritura persa generados a partir de fuentes, trazos online del corpus POH-Db, lineas de texto POH y dos rondas de revision y limpieza mediante un VLM. La model card reporta que los datos sinteticos aportaron una reduccion relativa del CER del 12,6% frente al ajuste fino solo con datos reales en MPHD + MR3z4. El modelo de lenguaje de trigramas de palabras (`word3u.arpa`, ~26 MB) se construyo incluyendo las etiquetas de entrenamiento y validacion de POH Text, y su uso en busqueda por haz mejora especialmente el espaciado, el ZWNJ y las palabras frecuentes.

## Capacidades

- Reconocimiento de escritura manuscrita persa a nivel de linea (image-to-text), con salida de texto transcrito.
- Decodificacion CTC greedy o con busqueda por haz apoyada en un modelo de lenguaje de trigramas de palabras.
- Procesamiento por lotes con anchura y batch dinamicos en la exportacion ONNX.
- Inferencia acelerada en GPU mediante el execution provider de CUDA (reportado ~1.480 lineas/s).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades de vision general: es un modelo especializado de OCR/HTR.
- Capacidad multilingue limitada al persa (unico idioma declarado).

## Casos de uso

- Digitalizacion de archivos manuscritos persas: el modelo transcribe lineas de documentos historicos o administrativos escaneados, con un CER del 11,85% en el conjunto de evaluacion de 41.243 lineas, adecuado para generar indices de busqueda o copias editables que luego se revisan manualmente.
- Procesamiento de formularios y registros manuscritos: al trabajar a nivel de linea con imagenes de anchura variable, se puede segmentar un formulario en lineas y transcribir cada campo por separado en un pipeline de digitalizacion.
- Extraccion de texto de cuadernos y notas de estudiantes o investigadores: el modelo esta ajustado especificamente a escritura manuscrita real (MPHD, MR3z4, DastKhat), por lo que es aplicable a la transcripcion de apuntes con revision posterior.
- Archivado masivo con throughput alto: la exportacion ONNX con CUDA procesa ~1.480 lineas/s, lo que permite digitalizar lotes de decenas de miles de lineas en minutos en una sola GPU.
- Integracion en pipelines de OCR existentes basados en Ketab OCR: el modelo comparte el codigo de lectura de lineas de Ketab OCR (`trainer.eval_lm`), por lo que puede sustituir al lector de texto impreso en las etapas donde la entrada sea manuscrita.
- Investigacion en HTR persa: el repositorio incluye scripts de generacion sintetica, preparacion de datos, evaluacion y revision con VLM, lo que lo convierte en una base reproducible para experimentos de reconocimiento de escritura en persa.
- Transcripcion de conjuntos de trazos online convertidos a imagen: al haberse entrenado con trazos online de POH-Db, puede emplearse para reconocer lineas derivadas de datos de digitalizacion con lapiz optico o tableta.

## Benchmarks y rendimiento

Resultados de CER (menor es mejor) reportados en la model card:

| Conjunto de test | v9 zero-shot | Greedy v7 | + beam con LM de palabras |
|---|---:|---:|---:|
| MPHD, writer-disjoint | 37,11% | 8,65% | 4,68% |
| MR3z4 lines | 42,54% | 12,91% | 10,76% |
| MR3z4 words | 55,53% | 14,50% | 13,21% |
| DastKhat (cropped) | 45,93% | 22,67% | 16,85% |
| POH WordGroup rendered | 48,54% | 16,88% | 12,46% |
| POH Text rendered | 49,24% | 25,06% | 20,78% |
| Todas las 41.243 lineas de test | — | 14,11% | 11,85% CER / 28,48% WER / 67,6% lineas exactas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; los unicos datos son las metricas de CER/WER sobre los conjuntos de evaluacion de HTR persa citados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el modelo tiene 5,6 M de parametros (~22,5 MB en safetensors); el modelo de lenguaje de trigramas (`word3u.arpa`, ~26 MB) anade un consumo minimo de memoria RAM.
- GPU recomendadas: cualquier GPU con soporte CUDA para la exportacion ONNX; el autor reporta ~1.480 lineas/s con el execution provider de CUDA, sin especificar el modelo de GPU empleado.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso puede ejecutarse en CPU con ONNX Runtime, aunque con menor throughput.
- Opciones de despliegue: ONNX Runtime (con execution provider CUDA o CPU), o PyTorch con los pesos safetensors mediante el codigo de Ketab OCR (`trainer.eval_lm`).
- Latencia y throughput estimados: ~1.480 lineas/s en GPU con ONNX + CUDA (dato del autor); no se reportan cifras para CPU ni para PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento HTR persa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ketab HTR v7 | 5,6 M | No aplica | 11,85% CER en 41.243 lineas de test | No disponible | Hugging Face (`eyousefifar/ketab-htr`) |
| Ketab OCR v9 (`iw4p/ketab-ocr`) | No disponible | No aplica | 37,11% CER zero-shot en MPHD (texto impreso, no manuscrito) | No disponible | Hugging Face (`iw4p/ketab-ocr`), GitHub |
| Otros modelos HTR persa | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente a Ketab OCR v9, que es el modelo base y esta orientado a texto impreso; en escritura manuscrita el modelo base obtiene CER muy superiores (37,11%–55,53% frente a 4,68%–14,50% de HTR v7 segun el conjunto). No se dispone de datos de otros modelos comparables de HTR persa en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para escritura manuscrita persa; para texto impreso debe usarse Ketab OCR v9.
- Los datos sinteticos derivados de fuentes tipograficas no son perfectamente realistas como escritura humana, lo que puede introducir sesgos en la distribucion de estilos aprendidos.
- Las etiquetas del conjunto MR3z4 son ruidosas, por lo que las metricas sobre ese conjunto deben interpretarse con cautela.
- La generalizacion a escritura y contenido arbitrarios no vistos sigue siendo limitada; el autor remite a `reports/FINAL_REPORT.md` para limitaciones completas y lineas de trabajo futuras (text-to-stroke, modelo de lenguaje mas potente, etc.).
- El CER sigue siendo alto en algunos conjuntos (20,78% en POH Text rendered, 16,85% en DastKhat), por lo que en produccion se recomienda revision humana o post-procesado.
- La licencia no esta disponible en la model card, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de un despliegue en produccion.
- El modelo no incorpora capacidades de vision general, razonamiento ni tool calling; cualquier flujo que requiera estas funciones debe combinarse con otros modelos.
- El modelo de lenguaje de trigramas incluido (`word3u.arpa`) incorpora etiquetas de entrenamiento y validacion de POH Text, por lo que su uso en busqueda por haz puede favorecer vocabulario presente en esos datos.

## Enlaces

- Hugging Face: https://huggingface.co/eyousefifar/ketab-htr
- Modelo base Ketab OCR v9 (Hugging Face): https://huggingface.co/iw4p/ketab-ocr
- Repositorio Ketab OCR (GitHub): https://github.com/iw4p/ketab-ocr
