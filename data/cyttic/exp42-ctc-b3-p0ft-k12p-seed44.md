# cyttic/exp42-ctc-b3-p0ft-k12p-seed44

## Resumen
`cyttic/exp42-ctc-b3-p0ft-k12p-seed44` es un modelo de reconocimiento de texto manuscrito histórico (lector CTC) desarrollado por el usuario cyttic, entrenado mediante ajuste fino (finetune) del modelo `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` con la semilla 44. Su propósito es transcribir líneas de documentos manuscritos del conjunto de datos Pinkas, un corpus histórico hebreo de libros de actas manuscritos del siglo XIX.

El modelo emplea una cabeza de conexión temporal (CTC) sobre un backbone de 87.279.756 parámetros y se ha entrenado con 326 líneas reales del Pinkas de 12 páginas adaptadas. Su relevancia radica en la transcripción automática de manuscritos históricos hebreos con proyectos de digitalización humana limitada, reportando un CER (Character Error Rate) de 0,3630 y un WER de 0,8656 en páginas de validación (3 páginas, 108 líneas, con estramiento de contraste y decodificación greedy). Estos resultados reflejan un modelo experimental inicial (pilot) con un margen amplio de mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC sobre backbone transformer (detalles internos no disponibles) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un lector CTC (Connectionist Temporal Classification) que predice secuencias de caracteres a partir de imágenes de líneas de texto manuscrito. Se ha obtenido mediante ajuste fino desde `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, un modelo base previamente entrenado por el mismo autor. La arquitectura concreta del backbone (número de capas, dimensión de embedding, mecanismo de atención) no está documentada en la model card.

El entrenamiento de ajuste fino se realizó sobre 326 líneas reales del conjunto Pinkas, correspondientes a 12 páginas adaptadas, con semilla 44 (run `b3_k12_s44`). La evaluación en tres páginas de validación (108 líneas), con estramiento de contraste y decodificación greedy, arroja CER 0,3630 y WER 0,8656. No se especifican datos sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO (no aplicables en un pipeline típico de OCR/CTC).

## Capacidades
- Reconocimiento de texto manuscrito en imágenes de líneas (OCR/HTR) mediante decodificación CTC.
- Especialización en manuscritos hebreos históricos del corpus Pinkas.
- Entrada de imagen de línea, salida de secuencia de caracteres.
- No se documenta soporte de tool calling, agentes, visión general, audio ni multimodalidad adicional.
- No se documenta capacidad multilingüe fuera del hebreo manuscrito.

## Casos de uso
- Digitalización de archivos históricos hebreos: el modelo transcribe líneas manuscritas de libros de actas (Pinkas) para proyectos de preservación documental con revisión humana posterior dado el CER de 0,3630.
- Procesamiento por lotes de documentos en archivos regionales: integrado en pipelines de preprocesado de imágenes (binarización, estramiento de contraste) para generar transcripciones preliminares.
- Investigación en HTR (Handwritten Text Recognition): sirve como línea base reproducible (semilla 44, métricas publicadas) para comparar mejoras arquitectónicas o de datos en el dominio Pinkas.
- Asistencia a paleógrafos: las predicciones por línea (dev_predictions.tsv publicado) permiten al investigador corregir manualmente transcribiendo sobre propuestas automáticas.
- Detección de errores sistemáticos: al publicar CER/WER y predicciones, un equipo puede analizar patrones de fallo (glifos, abreviaturas) para dirigir anotación adicional.
- Prototipaje de lectores CTC en dominios históricos: el modelo demuestra la cadena completa (pre-entrenamiento en `exp39` + finetune en 326 líneas) replicable para nuevos corpus históricos.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | CER | 0,3630 |
| Dev (3 paginas, 108 lineas, contraste estirado, greedy) | WER | 0,8656 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 87,3 M de parámetros en safetensors y un repositorio de 0,3 GB, la memoria de pesos en fp32 ronda los 350 MB; en fp16/bf16, unos 175 MB.
- GPU recomendadas: no disponible específicamente en la información; por tamaño, cualquier GPU con más de 1 GB de VRAM es suficiente.
- Cabe en consumer GPU (incluso CPU), aunque el cuello de botella en HTR es el procesado de imágenes y el decodificado CTC.
- Opciones de despliegue: no documentadas; el uso de safetensors permite cargar con bibliotecas de PyTorch/transformers, pero no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI (cabe señalar que vLLM/llama.cpp no están orientados a modelos CTC de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-ctc-b3-p0ft-k12p-seed44` | 87,3 M | no disponible | CER 0,3630 / WER 0,8656 | CC-BY-NC-SA-4.0 | Hub (0 descargas) |
| `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` | no disponible | no disponible | no disponible | no disponible | Hub |
| Alternativas publicas de HTR hebreo (p. ej. modelos Kraken/Transkribus) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y obliga a compartir bajo la misma licencia (ShareAlike) las obras derivadas.
- Calidad experimental: CER 0,3630 y WER 0,8656 indican una tasa de error muy alta; el modelo no es utilizable en producción sin revisión humana.
- Entrenado con solo 326 líneas reales de 12 páginas; probable sobreajuste y escasa generalización a documentos fuera de la distribución Pinkas.
- Evaluación greedy y con estramiento de contraste en solo 3 páginas de validación; la muestra es pequeña.
- El idioma y la escritura son específicos (hebreo manuscrito histórico); no se documenta comportamiento fuera de ese dominio.
- El usuario autor (cyttic) y el modelo tienen 0 descargas y 0 likes; no hay señales de adopción ni mantenimiento comunitario.
- No se documenta la arquitectura del backbone ni el pipeline de preprocesado; replicar los resultados requiere reconstruir el setup del autor.
- Riesgo de alucinación: en OCR/CTC el error se manifiesta como sustituciones, omisiones e inserciones de caracteres; con CER 0,3630 el riesgo de transcripción incorrecta es alto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k12p-seed44
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace exacto no disponible en la búsqueda web.
