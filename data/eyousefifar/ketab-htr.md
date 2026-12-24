# eyousefifar/ketab-htr

## Resumen

Ketab HTR v7 es un modelo de reconocimiento de escritura manual persa (HTR, del inglés *handwriting text recognition*) desarrollado por Erfan Yousefifar (`eyousefifar`). Se trata de un modelo CTC de reconocimiento de líneas y palabras que se afina a partir de Ketab OCR v9 (`iw4p/ketab-ocr`), especializado exclusivamente en texto manuscrito en persa (farsi), no en texto impreso. El pipeline completo combina el modelo lector con un modelo de lenguaje de trigramas de palabras (`word3u.arpa`), un reranker neuronal basado en un Transformer causal de caracteres (`charlm2.pt`) y un decodificador nativo en C++ para búsqueda por haces.

El modelo se distribuye en safetensors (unos 22,5 MB) y en ONNX con dimensiones dinámicas de lote y anchura, lo que facilita su integración en servicios de OCR. Sobre seis conjuntos de evaluación (41.243 líneas) alcanza un 11,55 % de CER, un 26,83 % de WER y un 69,0 % de exactitud exacta con el pipeline de reranking, frente al 14,77 % de CER del decodificado greedy.

Su relevancia actual radica en que la escritura manual persa es un dominio con escasez de datos etiquetados y con gran variabilidad caligráfica; el autor combina datos sintéticos generados por un modelo texto-a-trazo (text-to-stroke), limpieza mediante VLM y un decodificador rápido en C++ (1.241 líneas/s end-to-end en bf16), lo que lo convierte en una propuesta práctica para pipelines de digitalización de documentos manuscritos persas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red CTC de reconocimiento de texto (fine-tune de Ketab OCR v9); pipeline con LM de trigramas de palabras y reranker Transformer causal de caracteres |
| Parametros totales | Aproximadamente 22,5 MB en pesos safetensors (el recuento de parametros del lector no se detalla); reranker `charlm2.pt`: 14,41 M de parametros; prototipo texto-a-trazo: 5,19 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto por líneas o palabras) |
| Tipos de cuantizacion | No disponible; se documenta inferencia en bfloat16 y exportación ONNX |
| Idiomas soportados | Persa (farsi, `fa`) |
| Licencia | No disponible en la informacion proporcionada (existen ficheros `LICENSE` y `NOTICE` en el repositorio, sin detalle de su contenido) |
| Formato de pesos | Safetensors (PyTorch/CTC) y ONNX; LM en formato ARPA (`word3u.arpa`); reranker en PyTorch (`charlm2.pt`) |

## Arquitectura y entrenamiento

El lector es un modelo CTC de reconocimiento de texto derivado de Ketab OCR v9, afinado sobre escritura manual real y sintética: datos de escritura manual real, escritura manual persa sintética generada por ordenador, trazos online de POH-Db, líneas de POH Text y limpieza/revisión mediante VLM. La decodificación final combina búsqueda por haces sobre un modelo de lenguaje de trigramas de palabras (`word3u.arpa`, alpha=0,5, beta=4,0, haz de 50) con un reranking sobre las 10 mejores hipótesis mediante un Transformer causal de caracteres de 14,4 M de parámetros entrenado con 41,7 millones de caracteres (etiquetas locales y texto de Wikipedia persa en orden visual limpio). El reranker neuronal aporta -0,30 CER, -1,65 WER y +1,4 puntos de exactitud exacta respecto al LM de palabras solo.

El entrenamiento con datos sintéticos reduce el CER relativo un 12,6 % frente al fine-tune solo con datos reales en MPHD y MR3z4. El repositorio incluye además un decodificador nativo en C++17 (prefijo CTC + LM ARPA) que alcanza 7.604 líneas/s en modo solo-decodificación con haz 50 (35 veces más rápido que `pyctcdecode`), 9.896 líneas/s con poda -6 (+0,06 CER) y 1.241 líneas/s end-to-end en bf16. Se documenta también un prototipo de generación texto-a-trazo (modelo autorregresivo de pluma condicional sobre POH-Db WordGroup InkML) cuya generación libre aún es limitada (94,7 % CER del lector frente al 11,7 % en líneas reales de validación). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento de escritura manual persa a nivel de línea y de palabra (pipeline `image-to-text`).
- Inferencia en PyTorch (safetensors) y en ONNX con lote y anchura dinámicos y soporte de CUDA Execution Provider.
- Decodificación de calidad con búsqueda por haces + LM de trigramas de palabras + reranking con LM neuronal de caracteres.
- Decodificación rápida mediante módulo nativo en C++ (`fastdecode`), con modos de poda configurables.
- Pipeline de evaluación reproducible sobre seis conjuntos de test (MPHD, MR3z4 líneas y palabras, DastKhat recortado, POH WordGroup renderizado y POH Text renderizado).
- Prototipo experimental de generación texto-a-trazo para síntesis de escritura.
- No dispone de soporte documentado de tool calling, agentes, visión general fuera del reconocimiento de texto manuscrito, audio ni modo de razonamiento.
- Capacidad multilingüe limitada al persa (`fa`).

## Casos de uso

- Digitalización de manuscritos persas en archivos y bibliotecas: el modelo reconoce líneas de escritura manual con un CER del 11,55 % sobre 41.243 líneas de prueba, lo que permite transcribir lotes de documentos escaneados y usar el reranker de caracteres para reducir errores en nombres propios y términos poco frecuentes.
- Reconocimiento de palabras aisladas en formularios y registros: el pipeline ofrece 12,96 % CER en el conjunto de palabras de MR3z4, adecuado para campos manuscritos de formularios administrativos en persa.
- Extracción de texto de notas manuscritas de campo o agendas: el lector trabaja sobre recortes de líneas (DastKhat recortado, 16,59 % CER) y puede integrarse en una aplicación de digitalización que pase cada línea por el pipeline de haz + LM + reranker.
- Procesado por lotes de alta velocidad: el decodificador nativo en C++ logra 7.604 líneas/s en modo solo-decodificación y 1.241 líneas/s end-to-end en bf16, lo que permite transcribir corpus de decenas de miles de líneas en un servicio de GPU dedicada.
- Investigación en HTR persa: el repositorio incluye código de entrenamiento, generación sintética, scripts de evaluación y experimentos aplicados, lo que lo hace útil como punto de partida reproducible para comparar técnicas de aumentación con datos sintéticos.
- Servicio local o en el borde con ONNX: la exportación ONNX con lote y anchura dinámicos permite desplegar el lector en entornos con requisitos de portabilidad y sin dependencia de PyTorch.
- Limpieza y revisión de etiquetas en conjuntos de datos: el uso de un VLM dentro del bucle de entrenamiento y de revisión está documentado en `reports/`, lo que sirve como referencia metodológica para curar datasets de escritura manual.

## Benchmarks y rendimiento

Resultados publicados en la model card (20/12/2026, pipeline v8 de reranking):

| Conjunto de test | v9 zero-shot | Greedy v7 | + LM de palabras | + LM neuronal de caracteres |
|---|---:|---:|---:|---:|
| MPHD (escritores disjuntos) | 37,11 % | 8,65 % | 4,68 % | 4,60 % |
| MR3z4 líneas | 42,54 % | 12,91 % | 10,76 % | 10,49 % |
| MR3z4 palabras | 55,53 % | 14,50 % | 13,21 % | 12,96 % |
| DastKhat (recortado) | 45,93 % | 22,67 % | 16,85 % | 16,59 % |
| POH WordGroup renderizado | 48,54 % | 16,88 % | 12,46 % | 11,85 % |
| POH Text renderizado | 49,24 % | 25,06 % | 20,78 % | 20,35 % |
| Todos los 6 conjuntos (41.243 líneas) | — | 14,77 % | 11,85 % | 11,55 % CER / 26,83 % WER / 69,0 % exact |
| 5 conjuntos sin POH Text | — | — | 10,97 % | 10,68 % |
| POH Text más grande (1.333 líneas) | — | 23,83 % | 19,30 % | 18,92 % |

Métricas de velocidad documentadas:

| Modo | Velocidad | Notas |
|---|---:|---|
| Decodificador nativo C++, solo decodificación, haz 50 | 7.604 líneas/s | 35 veces más rápido que `pyctcdecode` |
| Decodificador nativo C++, poda -6 | 9.896 líneas/s | +0,06 CER respecto a haz 50 |
| End-to-end en bf16 | 1.241 líneas/s | Sin detalle adicional de hardware en la informacion disponible |

No se publican resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje generalista.

## Requisitos de hardware

- VRAM estimada: el lector en safetensors ocupa unos 22,5 MB; el LM de trigramas `word3u.arpa` unos 26 MB y el reranker `charlm2.pt` (14,41 M de parámetros, 57,7 MB) debe situarse también en memoria. En conjunto, la huella en GPU es muy reducida, con margen amplio para lotes grandes.
- GPU recomendadas: se cita el Execution Provider de CUDA para la exportación ONNX; cualquier GPU NVIDIA con soporte CUDA es suficiente dada la escasez de paramétros. Las pruebas de velocidad documentadas (1.241 líneas/s end-to-end en bf16) no especifican la GPU exacta.
- Cabe en GPU de consumo: sí, en términos de memoria cabe en tarjetas como una RTX 3060 o superior; las cifras de rendimiento publicadas no distinguen entre GPU de consumo y profesional.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors; ONNX Runtime (con CUDA EP); decodificador nativo en C++/Python (`fastdecode`); scripts de evaluación y reranking (`scripts/rerank_charlm.py`, `python -m fastdecode.eval_fast`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que el modelo es un CTC de imagen a texto.
- Latencia y throughput: 7.604 líneas/s en solo-decodificación con haz 50; 9.896 líneas/s con poda -6 y +0,06 CER; 1.241 líneas/s end-to-end en bf16.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Papel en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ketab HTR v7 (`eyousefifar/ketab-htr`) | Lector CTC + LM de trigramas + reranker de caracteres | Persa (`fa`) | Escritura manual | No disponible | Hugging Face, safetensors y ONNX |
| Ketab OCR v9 (`iw4p/ketab-ocr`) | OCR de texto impreso persa (base del fine-tune) | Persa (`fa`) | Texto impreso | No disponible en la informacion proporcionada | Hugging Face y GitHub |
| Alternativas de HTR para escritura persa | No disponible en la informacion proporcionada | Persian | HTR | No disponible | No disponible |

La model card indica explícitamente que Ketab OCR v9 está orientado a texto impreso y que Ketab HTR v7 es el modelo separado para escritura manual. No se han encontrado en la información disponible otros modelos comparables de HTR persa para establecer una tabla de rendimiento cruzada.

## Limitaciones y advertencias

- Es un modelo de escritura manual: para texto impreso debe usarse Ketab OCR v9, no este modelo.
- La generalización a escritura manual y contenidos no vistos sigue siendo limitada, según el propio autor.
- Los datos sintéticos derivados de fuentes tipográficas no reproducen del todo la variabilidad humana, y las etiquetas de MR3z4 son ruidosas.
- El prototipo de generación texto-a-trazo no es fiable en generación libre (94,7 % CER del lector frente al 11,7 % en líneas reales de validación).
- El CER medio del 11,55 % y el WER del 26,83 % implican una tasa de errores apreciable en producción; se recomienda revisión humana o reglas de validación posterior según la aplicación.
- Riesgo de alucinación de texto en salidas CTC: el LM de palabras y el reranker de caracteres suavizan errores, pero pueden sesgar hacia secuencias frecuentes en el corpus de Wikipedia persa.
- La licencia no consta en la información proporcionada; antes de uso comercial debe revisarse `LICENSE` y `NOTICE` del repositorio.
- Los resultados de POH Text renderizado (20,35 % CER) y del conjunto ampliado de POH Text (18,92 % CER) son peores que el resto y deben tenerse en cuenta al evaluar dominios de texto corto o formularios.
- La model card no detalla sesgos lingüísticos ni demográficos específicos más allá de la limitación al persa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eyousefifar/ketab-htr
- Ketab OCR (modelo base) en Hugging Face: https://huggingface.co/iw4p/ketab-ocr
- Ketab OCR (repositorio de código): https://github.com/iw4p/ketab-ocr
- Artefactos citados en la model card: `ketab-htr-v7.safetensors`, `ketab-htr-v7.onnx`, `word3u.arpa`, `charlm2.pt`, `decoder.json`, `word3_large.arpa`, `stroke-checkpoint-long.pt`
- Informes y documentación interna del repositorio: `reports/FINAL_REPORT.md`, `reports/LOOP_V8.md`, `reports/STROKE_PROTOTYPE.md`, `reports/APPLIED_EXPERIMENTS`, `HANDWRITING_GENERATION.md`, `ZERO_DATA_HANDWRITING.md`, `PROJECT_README.md`
