# cyttic/exp42-ctc-p3augft-aug-k3p-seed43

## Resumen

El modelo `exp42-ctc-p3augft-aug-k3p-seed43` es un lector CTC (Connectionist Temporal Classification) basado en Vision Transformer (ViT), desarrollado por el autor cyttic dentro de su serie de experimentos "exp42" sobre el dataset Pinkas. Está especializado en el reconocimiento automático de texto manuscrito hebreo histórico, concretamente en las lineas de los registros del Pinkas, un corpus de manuscritos comunitarios judíos documentado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019).

El modelo es un fine-tune del checkpoint previo `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, entrenado con 83 lineas reales del Pinkas y aumentación de datos en tiempo de entrenamiento, con semilla 43. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a una tarea muy específica: la transcripción de lineas manuscritas, no un modelo generativo de propósito general.

Su relevancia es acotada pero clara para el nicho de procesamiento de documentos históricos: proporciona un punto de referencia reproducible (CER 0,2610 y WER 0,7387 en el conjunto de desarrollo) para la transcripción de manuscritos hebreos, un dominio con escasez de datos anotados y donde los modelos comerciales rara vez rinden bien. La licencia MIT facilita su reutilización y extensión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto en imagen |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, sin ventana de contexto de tokens definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (por la tarea, orientado a hebreo manuscrito histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un lector CTC construido sobre un backbone ViT: la imagen de la linea manuscrita se procesa como una secuencia de parches visuales y la cabecera CTC alinea la salida con la secuencia de caracteres sin necesidad de segmentación previa a nivel de glifo. El modelo parte de un checkpoint previo (`exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k`) y se afina con 83 lineas reales de 3 páginas adaptadas del Pinkas, aplicando aumentación de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. La semilla del experimento es 43.

El pipeline de evaluación emplea decodificación greedy sobre 3 páginas de desarrollo (108 lineas) con contraste estirado, obteniendo CER 0,2610 y WER 0,7387. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de las lineas reales y la aumentación, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo CTC de reconocimiento). La innovación principal es el uso de aumentación agresiva combinada con un preentrenamiento previo sobre glifos del Pinkas y datos generados por LLM.

## Capacidades

- Reconocimiento de texto manuscrito hebreo (OCR/HTR) a nivel de linea sobre imágenes del corpus Pinkas.
- Transcripción secuencial mediante decodificación CTC greedy.
- Robustez parcial frente a variaciones de contraste, gracias al preprocesamiento con contraste estirado y a la aumentación de entrenamiento.
- Alineación automática entre imagen y secuencia de caracteres sin segmentación explícita de glifos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión general más allá del OCR de lineas.
- Capacidades multilingües: no disponibles; el modelo está entrenado específicamente para hebreo manuscrito histórico.
- No soporta audio ni otras modalidades.

## Casos de uso

- Digitalización de archivos comunitarios judíos: el modelo transcribe lineas de registros del Pinkas, permitiendo a archiveros convertir manuscritos en texto buscable sin transcripción manual línea a línea.
- Investigación histórica y genealógica: los investigadores pueden indexar nombres, fechas y eventos de los registros y consultarlos posteriormente, usando el modelo como primer paso de un pipeline de extracción de entidades.
- Construcción de corpus anotados: dado su CER de 0,2610, sirve como etiquetador preliminar para generar transcripciones candidatas que luego se corrigen manualmente, reduciendo el coste de anotación.
- Evaluación comparativa de HTR: al ser un experimento reproducible con semilla y métricas publicadas, se puede usar como baseline para comparar nuevas técnicas de aumentación o arquitecturas sobre el mismo conjunto de desarrollo.
- Preprocesamiento para modelos de lenguaje: las transcripciones generadas pueden alimentar modelos mayores para resumen, traducción o búsqueda semántica sobre el contenido del Pinkas.
- Despliegue en entornos con recursos limitados: con 87,3 millones de parámetros y 0,3 GB de pesos, el modelo puede ejecutarse en CPU o en GPUs de gama baja para procesar lotes de imágenes de lineas en archivos pequeños.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.2610 | Dev, 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.7387 | Dev, 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87,3 millones de parámetros en fp32 ocupan aproximadamente 350 MB); en fp16, unos 175 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4090, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: al ser un modelo ViT+CTC con pesos safetensors, requiere un script de inferencia propio (no es compatible directamente con vLLM, llama.cpp, Ollama o TGI, orientados a modelos de lenguaje). Se puede servir con PyTorch, TorchScript u ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-p3augft-aug-k3p-seed43 | 87,3 M | no aplica | HTR hebreo (Pinkas) | MIT | Hugging Face |
| exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k | no disponible | no aplica | HTR hebreo (Pinkas), checkpoint previo | no disponible | Hugging Face |
| TrOCR (Microsoft) | 334 M (base) / 558 M (large) | no aplica | HTR genérico (inglés) | MIT | Hugging Face |

La comparación con TrOCR es solo orientativa: TrOCR es un modelo encoder-decoder genérico para texto impreso y manuscrito en inglés, mientras que este modelo está especializado en hebreo histórico. No se dispone de benchmarks cruzados entre ambos en la información proporcionada.

## Limitaciones y advertencias

- El WER de 0,7387 es elevado: la salida a nivel de palabra requiere corrección humana sustancial antes de considerarse fiable.
- El conjunto de desarrollo es muy pequeño (3 páginas, 108 lineas), por lo que las métricas tienen alta varianza y no garantizan generalización a otras páginas o manuscritos.
- Entrenado con solo 83 lineas reales: riesgo alto de sobreajuste al estilo, caligrafía y condiciones de las páginas de entrenamiento.
- No se documentan sesgos específicos, pero al operar sobre un corpus histórico puede reproducir sesgos de representación del propio dataset Pinkas.
- Riesgo de alucinación de caracteres: los modelos CTC pueden insertar o omitir glifos en zonas de baja calidad o con ruido.
- Limitación de idioma: no hay evidencia de soporte para otros idiomas o sistemas de escritura distintos del hebreo manuscrito del Pinkas.
- Licencia MIT: permite uso comercial y modificación, pero el dataset Pinkas subyacente tiene licencia CC-BY-4.0, que exige atribución.
- No apto para producción sin un paso de verificación humana y sin evaluación en un conjunto de test independiente más amplio.
- No dispone de pipeline declarado en Hugging Face ni de documentación de inferencia, lo que añade coste de integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-k3p-seed43
- Checkpoint previo: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/records/3238280 (referencia citada en la model card; no se proporciona URL exacta en la información disponible)
