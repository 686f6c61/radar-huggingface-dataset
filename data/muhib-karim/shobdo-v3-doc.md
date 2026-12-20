# muhib-karim/shobdo-v3-doc

## Resumen

Shobdo-Doc-v3 es un adaptador QLoRA de 4 bits (NF4) sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, desarrollado por el usuario muhib-karim y publicado en Hugging Face. Está especializado en inteligencia documental bangladesí: OCR de página completa de escritura manual en bengalí (conjuntos BN-HTRd y Bongabdo), extracción de tablas HTML de registros de tierras Khatian/Porcha y análisis de recetas médicas bangladesíes en JSON, ancladas al catálogo farmacológico `shobdo_v3.pharma_bd` (334 entradas DGDA/MedEx) con pautas de dosificación en bengalí hablado.

El modelo se distribuye como adaptador PEFT con pesos en safetensors (tamaño del repositorio: 2,1 GB) y se apoya en la arquitectura multimodal de Qwen3-VL-4B-Instruct, que combina un codificador visual con un transformer de lenguaje de 4.000 millones de parámetros. Su relevancia actual radica en cubrir un nicho escasamente atendido por los modelos generalistas: documentos administrativos y médicos bangladesíes con mezcla de inglés y bengalí, incluyendo escritura manuscrita real y tablas de registro catastral.

La ficha refleja los datos declarados por el autor en la model card; los resultados de benchmarks proceden del `model-index` oficial y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (4-bit NF4, PEFT) sobre Qwen/Qwen3-VL-4B-Instruct (VLM transformer multimodal) |
| Parametros totales | 4B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el adaptador; cuantizaciones del modelo base no disponibles |
| Idiomas soportados | bn (bengalí), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; librería `peft`) |

## Arquitectura y entrenamiento

Shobdo-Doc-v3 (versión 3.5.0) es un adaptador QLoRA de 4 bits NF4 entrenado sobre Qwen/Qwen3-VL-4B-Instruct, un modelo de visión-lenguaje que procesa pares imagen-texto y genera texto conversacional. El adaptador se ajusta para tres tareas concretas: OCR de página completa de escritura manual bangladesí, extracción de tablas HTML `<table>` de registros de tierras Porcha/Khatian y análisis de recetas médicas bangladesíes en JSON ancladas al catálogo `shobdo_v3.pharma_bd` (334 entradas DGDA/MedEx).

Los datos de entrenamiento citados en la model card incluyen `Reza2kn/bangla-ocr-double-benchmark`, `rifathridoy/bengali-ocr-synthetic` y `ai4bharat/sangraha`. El autor declara además un generador sintético determinista (`shobdo_v3/doc_synth.py`, semillas fijas 99002 y 99001) para páginas degradadas por cámara en las evaluaciones de Porcha y recetas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La selección del mejor checkpoint se realiza mediante una puntuación compuesta `_doc_composite_score` que pondera CER de HTRd, cell_f1 de Porcha, brand_f1 y dosage_f1 de recetas y validez JSON.

## Capacidades

- OCR de página completa de escritura manual en bengalí (conjuntos BN-HTRd y Bongabdo).
- Extracción estructurada de tablas HTML `<table>` de registros de tierras Khatian/Porcha.
- Análisis de recetas médicas bangladesíes bilingües inglés-bengalí a JSON, con anclaje al catálogo farmacológico `shobdo_v3.pharma_bd`.
- Generación de pautas de dosificación en bengalí hablado (por ejemplo, esquemas `1+0+1`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Conversación multi-turno en bengalí e inglés.
- Capacidades heredadas del modelo base Qwen3-VL-4B-Instruct (razonamiento visual general, descripción de imágenes, etc.), aunque el adaptador está especializado en documentos bangladesíes.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos catastrales: el modelo convierte páginas escaneadas de Porcha/Khatian en tablas HTML estructuradas, lo que facilita la migración de registros de tierras bangladesíes a bases de datos relacionales.
- Asistencia a la accesibilidad en recetas médicas: a partir de una foto de receta bilingüe, el modelo extrae medicamentos y pautas en JSON y genera una versión hablada en bengalí para pacientes con baja alfabetización.
- Automatización de farmacias y clínicas: integración del JSON de receta en sistemas de dispensación para verificar nombres de marca y dosis contra el catálogo DGDA/MedEx antes de la validación humana.
- OCR de manuscritos históricos bangladesíes: procesamiento de documentos BN-HTRd y Bongabdo para proyectos de preservación digital y búsqueda de texto completo.
- Extracción de datos de formularios administrativos: conversión de documentos escaneados con tablas y campos mixtos en inglés y bengalí a formatos estructurados para pipelines de back-office.
- Investigación en OCR de bajo recurso: uso del adaptador como punto de partida para fine-tuning adicional en lenguas índicas o en dominios documentales específicos, gracias a su licencia Apache 2.0.
- Evaluación comparativa de VLM en bengalí: referencia para medir el impacto de QLoRA sobre un modelo base de 4B en tareas de OCR manuscrito y comprensión documental.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados de forma independiente):

| Conjunto de evaluación | Metrica | N | Base (step 0) | Mejor checkpoint (step 150) | Ultimo checkpoint (step 300) |
|---|---|---|---|---|---|
| BN-HTRd Real Handwritten (`bn_htrd_real_test`) | CER (menor mejor) | 15 | 79,65 % | 67,71 % | 66,96 % |
| BN-HTRd Real Handwritten (`bn_htrd_real_test`) | WER (menor mejor) | 15 | 98,27 % | 83,57 % | 82,79 % |
| Porcha Land-Record Tables (`porcha_table_test`) | CER (menor mejor) | 15 | 46,98 % | 0,30 % | 0,63 % |
| Porcha Land-Record Tables (`porcha_table_test`) | HTML cell_f1 (mayor mejor) | 15 | 0,1442 | 0,9724 | 0,9567 |
| Bangladeshi Prescriptions (1200 tokens) | json_valid_pct (mayor mejor) | 15 | 40,00 % | 100,00 % | 100,00 % |
| Bangladeshi Prescriptions (1200 tokens) | brand_f1 | 15 | 0,3778 | 0,9667 | 0,9778 |
| Bangladeshi Prescriptions (1200 tokens) | dosage_f1 | 15 | 0,1333 | 0,9333 | 0,9200 |

Puntuación compuesta `_doc_composite_score`: 0,2297 en el modelo base, 0,8058 en el mejor checkpoint (step 150) y 0,8032 en el último (step 300). El autor indica que un presupuesto de generación de 1200 tokens evita la truncación del JSON en recetas con múltiples medicamentos. Los conjuntos `porcha_table_test` y `bd_prescription_test` evalúan páginas sintéticas renderizadas por `shobdo_v3/doc_synth.py` con semillas fijas, no documentos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen3-VL-4B-Instruct en cuantización 4-bit NF4 requiere aproximadamente entre 3 y 5 GB de VRAM, más el adaptador PEFT (tamaño del repositorio: 2,1 GB).
- GPU recomendadas: no documentadas por el autor; por tamaño del modelo base, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 con cuantización 4-bit, así como en A100, H100 o L4 para despliegue en servidor.
- Compatibilidad con GPU de consumo: sí, en principio, gracias a la cuantización 4-bit NF4 del adaptador y al tamaño de 4B del modelo base; no hay datos de latencia publicados.
- Opciones de despliegue: no documentadas; al tratarse de un adaptador PEFT sobre Qwen3-VL-4B-Instruct, sería desplegable con la librería `peft` sobre transformers, y previsiblemente con vLLM o TGI si se fusionan los pesos, aunque no se ha verificado.
- Latencia y throughput: no disponible.
- Demo en vivo: Gradio Space en `https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-Doc-v3 (este modelo) | 4B (base) + adaptador QLoRA | no disponible | OCR bangladesí, Porcha, recetas médicas | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-VL-4B-Instruct | 4B | no disponible | VLM generalista multimodal | no disponible en la información | Hugging Face |
| Otros OCR bangladesíes (no identificados en la información) | no disponible | no disponible | OCR bengalí | no disponible | no disponible |

La comparativa con alternativas específicas de OCR bangladesí no está disponible en la información proporcionada. El único punto de referencia directo es el modelo base Qwen3-VL-4B-Instruct, frente al que el adaptador mejora de forma notable en los tres conjuntos evaluados (por ejemplo, cell_f1 de 0,1442 a 0,9724 y json_valid_pct de 40 % a 100 %).

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El CER en escritura manuscrita real (BN-HTRd) sigue siendo alto (67,71 % en el mejor checkpoint), lo que limita su uso en producción para OCR manuscrito sin revisión humana.
- Los conjuntos Porcha y recetas son sintéticos (páginas degradadas generadas con semillas fijas), por lo que el rendimiento en documentos reales puede diferir.
- El análisis de recetas es una ayuda de accesibilidad OCR y debe ser verificado por un médico o farmacéutico colegiado antes de tomar cualquier medicación; el propio autor lo advierte explícitamente.
- El modelo está especializado en documentos bangladesíes; su rendimiento fuera de ese dominio (otros países, otras lenguas índicas, otros formatos documentales) no está documentado.
- Solo se declaran los idiomas bengalí e inglés; no hay datos sobre otros idiomas.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen3-VL-4B-Instruct; la licencia del modelo base debe verificarse por separado antes de uso comercial.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni restricciones adicionales de licencia más allá de Apache 2.0.
- El presupuesto de generación debe ser de al menos 1200 tokens para evitar truncación del JSON en recetas con múltiples medicamentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-doc
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Demo Gradio (Shobdo v3 Bangla Studio): https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Dataset BN-HTRd: https://huggingface.co/datasets/Reza2kn/bangla-ocr-double-benchmark
- Dataset OCR sintético bengalí: https://huggingface.co/datasets/rifathridoy/bengali-ocr-synthetic
- Dataset Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
