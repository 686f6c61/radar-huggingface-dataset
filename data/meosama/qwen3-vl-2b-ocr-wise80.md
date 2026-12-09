# Meosama/qwen3-vl-2b-ocr-wise80

## Resumen

`Meosama/qwen3-vl-2b-ocr-wise80` es un adaptador LoRA de PEFT publicado por el usuario Meosama sobre el modelo base `Qwen/Qwen3-VL-2B-Instruct`, un modelo de visión-lenguaje de 2 mil millones de parámetros desarrollado por Alibaba Qwen. El adaptador está especializado en extracción de información estructurada en JSON a partir de documentos vietnamitas, es decir, en tareas de OCR combinadas con parsing semántico del contenido extraído.

El adaptador emplea la técnica WiSE-FT (Weight-Space Ensembling for Fine-Tuning) con un factor de escala global de 0,8125, lo que produce un alpha efectivo de 52 sobre un LoRA de rango 32 y alpha original 64. Según la model card, esta interpolación en el espacio de pesos busca mejorar la generalización fuera de dominio y sobre documentos degradados. El adaptador se deriva de un checkpoint previo denominado `knots_30_70` y afecta únicamente a las capas del modelo de lenguaje, no al encoder visual.

El repositorio tiene un tamaño de 0,1 GB, coherente con un adaptador LoRA de rango moderado, y no incluye pesos completos del modelo base. Es relevante para quienes necesiten pipelines de digitalización documental en vietnamita con salida JSON estructurada sobre hardware modesto, dado el tamaño reducido del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (VLM) Qwen3-VL-2B-Instruct |
| Parametros totales | Adaptador LoRA de rango 32; modelo base de 2B (aproximado segun nomenclatura) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | Vietnamita (segun tags); no se detallan otros |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-2B-Instruct, un modelo de visión-lenguaje con arquitectura transformer que combina un encoder visual con un decoder de lenguaje. El LoRA tiene rango 32 y alpha 64 en su formulación original, y afecta solo a las capas del modelo de lenguaje (LLM-only), dejando el encoder visual congelado. La model card indica que el adaptador se deriva del checkpoint `knots_30_70` y que se aplica WiSE-FT con escala global 0,8125, lo que da un alpha efectivo de 52. WiSE-FT interpola linealmente los pesos del modelo fine-tuneado con los del modelo base para mejorar la robustez fuera de dominio.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el objetivo es mejorar la generalización en documentos degradados y fuera de dominio, lo que sugiere un conjunto de entrenamiento con documentos vietnamitas de diversa calidad, pero no se aportan detalles cuantitativos.

## Capacidades

- Extracción de información estructurada en formato JSON a partir de documentos vietnamitas.
- OCR y comprensión de documentos con posible degradación (ruido, baja calidad de escaneo), segun el objetivo declarado del adaptador.
- Procesamiento multimodal: el modelo base acepta imágenes y texto como entrada.
- Generación de texto y razonamiento sobre el contenido visual, heredado del modelo base Qwen3-VL-2B-Instruct.
- Soporte de tool calling y function calling: no confirmado para este adaptador; depende de las capacidades del modelo base, no documentadas en la información disponible.
- Capacidades multilingües: el adaptador está orientado al vietnamita; el modelo base podría soportar otros idiomas, pero no se detalla.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el adaptador convierte imágenes de documentos en JSON estructurado con campos como fecha, importe, proveedor e impuestos, adecuado para pipelines contables automatizados.
- Extracción de datos de formularios administrativos: procesamiento de documentos oficiales vietnamitas escaneados para poblar bases de datos o sistemas de gestión documental.
- Procesamiento de documentos degradados: gracias a la interpolación WiSE-FT, el adaptador está pensado para mantener precisión en escaneos de baja calidad, útil en archivos históricos o fotocopias.
- Automatización de onboarding documental: integración en flujos de alta de clientes o proveedores donde se requiere extraer datos de identificaciones o contratos en vietnamita.
- Enriquecimiento de repositorios documentales: conversión masiva de PDFs e imágenes a JSON para búsqueda semántica o análisis posterior con modelos de lenguaje.
- Despliegue en hardware modesto: al ser un adaptador sobre un modelo de 2B, puede ejecutarse en GPUs de consumo con cuantización del modelo base, adecuado para prototipos o entornos con recursos limitados.
- Validación de extracción en pipelines de QA: el JSON generado puede compararse contra esquemas predefinidos para detectar errores de OCR o campos faltantes antes de su consumo aguas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de 2B en precisión FP16 se estiman alrededor de 4-5 GB, y en cuantización de 4 bits podría reducirse a 2-3 GB, aunque son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no especificadas. Por el tamaño del modelo base, una RTX 3060 de 12 GB o superior podría ser suficiente en FP16; una RTX 4090 o A100 no serían necesarias pero ofrecerían mayor throughput.
- Compatibilidad con GPU de consumo: probable para el modelo base cuantizado, pero no confirmado en la información disponible.
- Opciones de despliegue: el adaptador es compatible con PEFT y puede cargarse sobre el modelo base con librerías como Transformers, vLLM (si soporta adaptadores LoRA), o TGI. No se documentan integraciones específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meosama/qwen3-vl-2b-ocr-wise80 | Adaptador LoRA sobre base 2B | No disponible | OCR y extraccion JSON en vietnamita | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-VL-2B-Instruct | 2B | No disponible | VLM generalista | No disponible | Hugging Face (modelo base) |
| Alternativas OCR especializadas | No disponible | No disponible | OCR multilingue | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con otros adaptadores o modelos de OCR. La comparación con el modelo base es la más directa: el adaptador añade especialización en documentos vietnamitas y extracción JSON, a costa de un posible deterioro en capacidades generales del VLM original.

## Limitaciones y advertencias

- El adaptador está entrenado específicamente para vietnamita; su rendimiento en otros idiomas no está documentado y probablemente sea inferior.
- No se especifica la licencia, lo que impide confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor o revisar la licencia del modelo base antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad y escasa evidencia empírica de su calidad.
- No se publican benchmarks ni métricas de evaluación, por lo que no hay evidencia objetiva del rendimiento declarado.
- La model card es extremadamente breve y no detalla el dataset de entrenamiento, los hiperparámetros ni el proceso de evaluación.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en la generación de campos JSON que no estén presentes en el documento.
- La extracción JSON puede fallar en documentos con formatos muy distintos a los vistos en entrenamiento, a pesar de la mejora declarada con WiSE-FT.
- El adaptador solo modifica las capas del LLM, no el encoder visual; documentos con imágenes de muy baja resolución podrían no procesarse correctamente.
- No se especifica la longitud de contexto del modelo base en la información disponible, lo que limita la planificación de documentos largos.

## Enlaces

- [Hugging Face: Meosama/qwen3-vl-2b-ocr-wise80](https://huggingface.co/Meosama/qwen3-vl-2b-ocr-wise80)
- [Modelo base: Qwen/Qwen3-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
