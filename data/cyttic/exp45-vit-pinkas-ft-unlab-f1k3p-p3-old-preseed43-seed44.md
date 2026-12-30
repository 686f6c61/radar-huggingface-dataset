# cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43-seed44

## Resumen

El modelo `cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43-seed44` es un lector de texto basado en Vision Transformer con cabecera CTC, desarrollado por el usuario `cyttic`, especializado en el reconocimiento automático de manuscritos históricos del dataset Pinkas. Con 88,5 millones de parámetros, se trata de un modelo de ajuste fino (finetune) derivado del checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43`, entrenado sobre 83 líneas reales del conjunto Pinkas repartidas en tres páginas de adaptación.

El problema que aborda es el reconocimiento óptico de escritura manuscrita histórica, un dominio donde los modelos genéricos de OCR tienen un rendimiento limitado por la variabilidad caligráfica y la degradación del soporte. La relevancia del modelo reside en su resultado sobre el conjunto de desarrollo: CER de 0,1669 y WER de 0,5471 sobre tres páginas (108 líneas) con preprocesado de contraste y decodificación voraz.

Se trata de un modelo de nicho, orientado a investigación y experimentación en transcripción de manuscritos, con licencia MIT, pesos en formato safetensors y sin documentación sobre idiomas ni pipeline declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC (lector de texto) |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 0,4 GB; archivos incluidos `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de un lector ViT-CTC: un codificador Vision Transformer procesa la imagen de la línea manuscrita y una cabecera de Connectionist Temporal Classification (CTC) produce la secuencia de caracteres sin necesidad de segmentación previa. El checkpoint es un ajuste fino del modelo `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43`, con semilla 44, sobre 83 líneas reales del corpus Pinkas pertenecientes a tres páginas de adaptación.

Durante el entrenamiento se aplicó aumento de datos del script `exp42_pinkas/pinkas_augment.py`, con rotación tipo A1 y partición fold 1. Las páginas excluidas del entrenamiento (held-out) fueron `pinkas:Page 130_2`, `Page 115_1`, `Page 121_2`, `Page 130_1`, `Page 107_1` y `Page 122_1`. No se documenta el volumen total de tokens de entrenamiento, la composición del dataset completo ni el uso de RLHF o DPO (no disponible). Los datos proceden del dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito (OCR/HTR) en líneas de documentos históricos del corpus Pinkas mediante decodificación CTC.
- Transcripción de secuencias de caracteres sin segmentación explícita de caracteres.
- Evaluación cuantitativa sobre líneas mediante métricas CER y WER.
- Generación de predicciones por línea exportables a TSV (`dev_predictions.tsv`).
- No disponible: generación de texto libre, razonamiento, código, matemáticas, visión general más allá del OCR, tool calling, function calling, agentes, capacidades multilingües declaradas, modo de razonamiento o voz.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas de páginas del corpus Pinkas con un CER de 0,1669 en el conjunto de desarrollo, lo que permite obtener transcripciones automáticas de archivos manuscritos con revisión posterior.
- Investigación en reconocimiento de escritura histórica: sirve como punto de partida (checkpoint preentrenado y fine-tuned) para experimentos de adaptación a nuevos fondos documentales mediante ajuste fino con pocas líneas, como las 83 utilizadas en este run.
- Construcción de líneas base reproducibles: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite replicar la evaluación y comparar configuraciones de aumento de datos (rotación A1, fold 1) y semillas.
- Evaluación de estrategias de aumento de datos: la inclusión de `pinkas_augment.py` y la separación explícita de páginas held-out permiten medir el efecto de la rotación y del preprocesado de contraste sobre CER y WER.
- Integración en pipelines de transcripción por lotes: al ser un modelo ViT-CTC de 88,5 millones de parámetros con pesos safetensors y 0,4 GB de repo, puede cargarse en inferencia por línea dentro de un flujo de procesado de páginas previamente segmentadas.
- Filtrado y control de calidad de transcripciones: las métricas CER/WER y las predicciones TSV permiten detectar líneas con mayor tasa de error para derivarlas a revisión humana.

## Benchmarks y rendimiento

| Conjunto | Metricas | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contraste estirado, decodificacion voraz) | CER | 0,1669 |
| Dev (3 paginas, 108 lineas, contraste estirado, decodificacion voraz) | WER | 0,5471 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,35 GB solo para pesos (88,5 millones de parámetros), más memoria de activaciones para imágenes de línea, no cuantificada en la información disponible.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente en teoría, aunque no se documentan pruebas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, gama RTX 30/40), si bien el autor no publica requisitos ni pruebas.
- Opciones de despliegue: no disponible; el repo solo incluye `model.safetensors`, sin configuraciones de vLLM, llama.cpp, Ollama o TGI documentadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43-seed44 | 88,5 M | no disponible | CER 0,1669 / WER 0,5471 en dev Pinkas | MIT | Hugging Face (0 descargas, 0 likes) |
| cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base citado) |
| Otros lectores ViT-CTC para HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre el corpus Pinkas y 83 líneas reales de adaptación; su generalización a otros fondos documentales, caligrafías o idiomas no está documentada.
- El WER de 0,5471 en dev indica una tasa de error elevada a nivel de palabra, por lo que las transcripciones requieren revisión humana en producción.
- Las métricas se obtuvieron con preprocesado de contraste estirado y decodificación voraz; no se documenta el rendimiento con otras configuraciones.
- No se declaran idiomas soportados ni pipeline en los metadatos del Hub, lo que dificulta la integración automática en frameworks estándar.
- Riesgo de alucinación y sesgos: no documentado por el autor; en modelos CTC el riesgo se manifiesta como sustituciones, inserciones y omisiones de caracteres, no como texto inventado libre.
- Restricciones de licencia: licencia MIT para los pesos del modelo; los datos de entrenamiento proceden del dataset Pinkas con licencia CC-BY-4.0, por lo que su uso debe respetar la atribución de los autores del dataset.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado el 30 de diciembre de 2026, por lo que carece de validación externa.
- No se documentan requisitos de hardware, cuantizaciones compatibles ni opciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43-seed44
- Checkpoint base citado: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible en la información proporcionada (sin URL directa)
