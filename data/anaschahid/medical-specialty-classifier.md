# anaschahid/medical-specialty-classifier

## Resumen
`anaschahid/medical-specialty-classifier` es un modelo de clasificación de texto en inglés, obtenido al ajustar (fine-tuning) el modelo biomédico `microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract-fulltext` sobre un corpus de textos médicos etiquetados por especialidad. Lo publica el usuario `anaschahid` en Hugging Face y está asociado a un artículo publicado en IJACSA (Vol. 17, No. 4, 2026) sobre triaje de especialidades médicas mediante PLN y transformers.

El modelo resuelve una tarea concreta de 13 clases: asignar un texto médico (consulta, informe, publicación o mensaje) a una de estas especialidades: cardiología, odontología, dermatología, endocrinología, gastroenterología, enfermedades infecciosas, nefrología, neurología, oftalmología, ortopedia, otorrinolaringología, neumología y urología. Su rasgo diferencial es que aborda explícitamente el desequilibrio de clases mediante pesos balanceados en la función de pérdida y aumento de datos por sustitución de sinónimos, con el objetivo de no degradar las especialidades minoritarias (nefrología, odontología).

Técnicamente es un transformer encoder BERT-base con 109,49 millones de parámetros y una ventana de 512 tokens, lo que lo sitúa en la categoría de modelos ligeros y desplegables en GPU de consumo o incluso CPU. Su relevancia práctica está en el triaje previo de consultas sanitarias y en la organización automática de documentación clínica, con métricas de validación publicadas (accuracy 0,9288 y F1 ponderado 0,9291).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BiomedBERT, base-uncased) con cabeza de clasificación de secuencias |
| Parametros totales | 109.492.237 (109,49 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantización estándar a FP16/BF16/INT8 por herramientas externas, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,4 GB) |

## Arquitectura y entrenamiento
El modelo parte de `microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract-fulltext`, un encoder BERT-base preentrenado sobre abstracts y texto completo de PubMed, y le añade una cabeza de clasificación para 13 especialidades médicas. El ajuste fino se realizó durante 3 épocas, con batch size 16, learning rate 5e-06, 200 pasos de warmup, scheduler coseno y early stopping con paciencia de 3 monitorizando el F1 ponderado. La longitud máxima de secuencia es de 512 tokens.

La innovación principal no está en la arquitectura, sino en el tratamiento del desequilibrio de clases. El autor aplica pesos balanceados calculados por frecuencia inversa (por ejemplo, nefrología con 7,0353 y odontología con 4,0576 frente a ortopedia con 0,2808 y gastroenterología con 0,3864) dentro de una CrossEntropyLoss ponderada, además de un split estratificado train/validación. También se aumentó el conjunto de entrenamiento con `nlpaug` mediante sustitución de sinónimos para reducir el sobreajuste. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO (en un modelo de clasificación supervisada no es el procedimiento habitual).

## Capacidades
- Clasificación de texto médico en 13 especialidades clínicas predefinidas, devolviendo una etiqueta por documento.
- Entrada de texto en inglés de hasta 512 tokens, adecuada para párrafos clínicos, notas de caso y publicaciones.
- Tratamiento explícito de clases minoritarias gracias a pesos balanceados, orientado a mantener recall en especialidades poco representadas.
- Uso directo mediante la API `AutoModel`/`BertForSequenceClassification` de Hugging Face Transformers.
- No dispone de generación de texto, tool calling, razonamiento multi-step ni capacidades multimodales (es un clasificador puro).
- Multilingüe: no. Solo inglés, según los metadatos y la model card.

## Casos de uso
- Triaje de consultas sanitarias de pacientes: el modelo clasifica un mensaje en inglés y lo enruta a la especialidad correspondiente (cardiología, neumología, etc.), reduciendo el tiempo de asignación manual en servicios de recepción o formularios online.
- Organización de documentación clínica: clasificar automáticamente notas de caso, informes o resúmenes de alta en un EHR para indexarlos por especialidad y facilitar búsquedas posteriores.
- Cribado de literature científica: etiquetar abstracts en PubMed por especialidad para construir filtros temáticos o alertas de publicación en investigación biomédica.
- Enrutamiento de tickets en plataformas de telesalud: como primera capa de clasificación en un flujo de soporte donde el modelo decide a qué equipo médico asignar cada caso.
- Construcción de paneles analíticos: procesar lotes de texto médico (encuestas, foros, redes) y contar volúmenes por especialidad para estudios epidemiológicos y de demanda asistencial.
- Pre-filtro en sistemas de IA clínica más amplios: usar la etiqueta de especialidad como contexto de entrada para un LLM posterior que redacte respuestas o resúmenes especializados.
- Pruebas de sesgo y auditoría de datasets médicos: al tener pesos balanceados documentados, sirve como línea base para comparar cómo cambia la precisión en clases raras frente a un clasificador sin ponderación.

## Benchmarks y rendimiento
Los únicos datos disponibles son métricas sobre el conjunto de validación reportadas en la model card (no hay comparación con otros modelos ni benchmarks estándar como MMLU o HumanEval, que no aplican a un clasificador de texto).

| Metrica | Valor (validacion) |
|---|---|
| Accuracy | 0,9288 |
| F1 macro | 0,9189 |
| F1 ponderado | 0,9291 |
| F1 micro | 0,9288 |
| Precision macro | 0,9151 |
| Precision ponderado | 0,9299 |
| Precision micro | 0,9288 |
| Recall macro | 0,9233 |
| Recall ponderado | 0,9288 |
| Recall micro | 0,9288 |

La model card incluye matrices de confusión (conteos brutos y normalizada) y curvas de entrenamiento (loss, accuracy y F1), pero no desglosa métricas por especialidad en formato numérico. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada en FP32: aproximadamente 440 MB solo para pesos (109,49 M × 4 bytes), más activaciones y batch; con batch pequeño cabe en menos de 1 GB.
- VRAM estimada en FP16: aproximadamente 220 MB de pesos; en cuantización INT8 cerca de 110 MB.
- GPU recomendadas: cualquier GPU con 2 GB o más (RTX 3050, RTX 4060, T4) es suficiente; en A100/H100 el modelo está claramente sobredimensionado para estas tarjetas y lo habitual es ejecutar grandes lotes.
- Cabe sin problema en GPU de consumo, e incluso en CPU para inferencia por lotes pequeños o moderados.
- Opciones de despliegue: Hugging Face `transformers` (ejemplo de la model card con `BertTokenizer` y `BertForSequenceClassification`), `text-classification` pipeline, TorchServe, FastAPI con `transformers`, y exportación a ONNX; el repo está en safetensors, no en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada (no se publican mediciones).

## Comparativa con modelos similares
No se han publicado comparativas en la model card frente a clasificadores biomédicos alternativos. A modo de referencia estructural, los modelos de la misma familia serían los siguientes (datos de arquitectura/longitud estándar, no de benchmarks comparativos):

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anaschahid/medical-specialty-classifier | 109,49 M | 512 tokens | Clasificación en 13 especialidades médicas | Apache-2.0 | Hugging Face (6 descargas) |
| microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract-fulltext | ~110 M | 512 tokens | Modelo base biomédico (encoder) | MIT (según repositorio de origen) | Hugging Face |
| Clasificadores BERT-base genéricos ajustados a texto biomédico | ~110 M | 512 tokens | Clasificación binaria/multiclase variable | Variable (MIT/Apache) | Hugging Face |

No hay datos comparativos de rendimiento publicados en la información disponible; cualquier comparación cuantitativa con otros clasificadores médicos queda fuera del alcance de esta ficha.

## Limitaciones y advertencias
- Modelo entrenado solo en inglés; no es aplicable a textos médicos en castellano sin reentrenamiento.
- Ventana de 512 tokens: documentos largos se truncan, lo que puede perder contexto relevante en informes extensos.
- Dataset de entrenamiento, número de ejemplos y fuente no están detallados, por lo que no se puede evaluar su representatividad ni el riesgo de sobreajuste a dominios concretos.
- Riesgo de alucinación en el sentido de clasificación errónea: al ser un clasificador, puede asignar especialidades incorrectas en textos ambiguos o con múltiples patologías. No se ha medido tasa de errores fuera de la validación.
- No es un sistema clínico: no sustituye la valoración de profesionales sanitarios y no está validado clínicamente.
- Sesgos potenciales derivados de los datos de origen (sesgos de publicación científica, desequilibrios residuales pese a la ponderación).
- Licencia Apache-2.0: permite uso comercial con atribución, sin garantía.
- Popularidad muy baja (6 descargas, 0 likes) y publicación reciente: no hay evidencia externa de robustez en producción.

## Enlaces
- Hugging Face: https://huggingface.co/anaschahid/medical-specialty-classifier
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract-fulltext
- Artículo asociado (IJACSA, Vol. 17, No. 4, 2026): https://doi.org/10.14569/IJACSA.2026.0170411
- Matriz de confusión (raw counts): https://cdn-uploads.huggingface.co/production/uploads/652e97d7960038a070460263/P3wXa91GDZeu-RHWhKyo0.png
- Matriz de confusión (normalizada): https://cdn-uploads.huggingface.co/production/uploads/652e97d7960038a070460263/sWEuCXADzWJs6CE-rjUft.png
- Curva de loss de entrenamiento: https://cdn-uploads.huggingface.co/production/uploads/652e97d7960038a070460263/bpA-wQkuQ06iC1GHxtCdL.png
- Curva de accuracy de validación: https://cdn-uploads.huggingface.co/production/uploads/652e97d7960038a070460263/4wd_rsjlC7eZdvyRVgWQ1.png
- Curva de F1-score: https://cdn-uploads.huggingface.co/production/uploads/652e97d7960038a070460263/h8pcKWL4WYxIG5cGAaqg9.png
