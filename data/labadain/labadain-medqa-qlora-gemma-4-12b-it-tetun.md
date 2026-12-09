# labadain/Labadain-MedQA-QLoRA-Gemma-4-12B-it-Tetun

## Resumen

Labadain-MedQA-QLoRA-Gemma-4-12B-it-Tetun es un adaptador LoRA entrenado con QLoRA sobre el modelo base `unsloth/gemma-4-12b-it` (familia Gemma 4 12B instruction-tuned de Google) para responder preguntas médicas en tetun, la lengua hablada en Timor-Leste. Lo desarrolla el Labadain Research Center (Dili, Timor-Leste) en colaboración con INESC TEC (HumaNISE, Porto), y su objetivo es trasladar conocimiento médico en inglés a una lengua de bajos recursos mediante ajuste fino supervisado sobre corpus traducidos.

El adaptador resuelve el problema de la escasez de modelos de dominio médico en tetun: en lugar de entrenar desde cero, se apoya en la capacidad multilingüe del Gemma 4 12B instruction-tuned y añade 39.077 pares pregunta-respuesta médicos traducidos del inglés al tetun. El resultado es un artefacto PEFT de unos 0,3 GB que se carga sobre el checkpoint base cuantizado en 4 bits, sin redistribuir los pesos originales.

Es relevante porque demuestra una vía reproducible (QLoRA + Unsloth + traducción automática con revisión ortográfica y evaluación por profesionales sanitarios nativos) para llevar razonamiento médico a lenguas de bajos recursos, y publica además conjuntos de evaluación USMLE traducidos al tetun que permiten medir la transferencia cross-lingual de conocimiento clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4 12B instruction-tuned); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el adaptador no contiene los pesos completos del modelo base; el base es Gemma 4 12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de la model card usa `max_seq_length=2048` |
| Tipos de cuantizacion | QLoRA con carga en 4 bits (`load_in_4bit=True`, bitsandbytes) para el modelo base |
| Idiomas soportados | Tetun (`tdt`, `tet`); el inglés está presente en los recursos de origen |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el checkpoint base `unsloth/gemma-4-12b-it` o `google/gemma-4-12b-it` |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA entrenado con QLoRA: el checkpoint base Gemma 4 12B instruction-tuned se carga cuantizado en 4 bits y se entrenan únicamente los parámetros del adaptador, que se publican por separado. La configuración concreta de LoRA (rank, alpha, módulos objetivo y referencia al checkpoint base) está en el `adapter_config.json` del repositorio. El entrenamiento se realizó con Unsloth, Transformers y PEFT.

Los datos de entrenamiento son dos colecciones traducidas del inglés al tetun: el dataset de flashcards médicas (33.135 pares QA) y el dataset de información al paciente basado en WikiDoc (5.942 pares), con un total de 39.077 pares. Los campos son `input_en`, `input_tdt`, `output_en` y `output_tdt`. La traducción se hizo automáticamente con Gemini 2.5 Flash, con refinamiento iterativo de prompts y revisión ortográfica posterior; además, un estudio independiente de calidad de traducción evaluó 100 documentos médicos con profesionales sanitarios nativos de tetun, considerando precisión médica y fluidez. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas médicas en tetun.
- Seguimiento de instrucciones (instruction following) heredado del modelo base instruction-tuned.
- Razonamiento clínico básico orientado a preguntas tipo USMLE (opción múltiple) en tetun.
- Transferencia cross-lingual de conocimiento médico desde el inglés al tetun.
- Soporte de conversaciones multi-turno mediante plantilla de chat (`chat_template.jinja`).
- Capacidades multilingües limitadas al par inglés-tetun en el dominio médico entrenado.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) específico del adaptador.

## Casos de uso

- Investigación en QA médico en tetun: el adaptador sirve como línea base para estudiar acceso a información sanitaria en lenguas de bajos recursos, comparando con el modelo base sin ajuste.
- Evaluación de transferencia cross-lingual: permite medir cuánto conocimiento médico en inglés se transfiere al tetun usando los conjuntos USMLE traducidos publicados por el autor.
- Asistencia formativa a personal sanitario de Timor-Leste: responder preguntas de repaso tipo USMLE Step 1/2/3 en tetun para preparación de exámenes, con revisión humana obligatoria.
- Traducción y adaptación de material de información al paciente: el dataset WikiDoc sugiere uso para generar explicaciones divulgativas en tetun a partir de contenido inglés.
- Prototipos de triaje informativo no diagnóstico: clasificar y responder consultas frecuentes de salud en tetun en entornos de investigación, nunca como sustituto de atención médica.
- Estudio de calidad de traducción automática en dominio sanitario: comparar salidas del adaptador con traducciones de referencia para analizar fluidez y precisión terminológica en tetun.
- Base para futuros ajustes de dominio: al ser un adaptador PEFT ligero (0,3 GB), se puede recomponer con otros adaptadores o continuar el ajuste con nuevos corpus tetun sin reentrenar el modelo base.

## Benchmarks y rendimiento

Evaluación sobre 325 preguntas USMLE traducidas al tetun, en configuración QLoRA de 4 bits:

| Conjunto de evaluación | Preguntas | Precisión |
|---|---:|---:|
| USMLE Step 1 (tetun) | 94 | 51,06% |
| USMLE Step 2 (tetun) | 109 | 44,04% |
| USMLE Step 3 (tetun) | 122 | 50,82% |
| Media macro entre pasos | 325 | 48,64% |

No se han publicado en la información disponible resultados comparativos frente al modelo base sin ajuste ni frente a otros modelos en los mismos conjuntos.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial carga el base en 4 bits con `max_seq_length=2048`; un Gemma 4 12B en 4 bits requiere del orden de 8-10 GB solo para pesos, más overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 12-16 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) o RTX 3090 para experimentación cómoda en 4 bits.
- GPU de consumo: sí cabe en GPUs consumer de 16 GB o más en 4 bits con secuencias moderadas; en 8 GB no es viable sin offloading.
- Opciones de despliegue: el flujo documentado usa Unsloth + Transformers + PEFT + bitsandbytes. No se documenta en la información disponible compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA, requeriría fusionarlo con el base o usar un servidor con soporte de adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros adaptadores médicos en lenguas de bajos recursos ni con el modelo base sin ajuste.

## Limitaciones y advertencias

- Riesgo de alucinación clínica: es un modelo de lenguaje ajustado sobre QA traducido, no un sistema validado clínicamente; no debe usarse para diagnóstico ni decisiones terapéuticas.
- Traducción automática del corpus: los datos se generaron con Gemini 2.5 Flash y revisión ortográfica; pueden persistir errores terminológicos médicos pese al estudio de calidad con 100 documentos.
- Cobertura limitada a tetun e inglés: no se garantiza calidad en otras lenguas ni en variantes dialectales del tetun.
- Contexto limitado en el ejemplo oficial (2048 tokens); secuencias más largas requieren verificar el soporte real del base.
- Licencia no disponible: no se puede confirmar el uso comercial; además, el modelo base Gemma tiene sus propias condiciones de uso que deben respetarse.
- No se documentan capacidades de tool calling, agentes, visión ni audio en el adaptador.
- El adaptador no incluye los pesos del base: su uso requiere descargar `unsloth/gemma-4-12b-it` o `google/gemma-4-12b-it` y respetar su licencia.
- Sesgos: no se documenta un análisis de sesgos demográficos o culturales en la información disponible.
- Advertencia de la model card: el ejemplo de inferencia es ilustrativo y puede requerir APIs actualizadas de Unsloth/Transformers para modelos multimodales de Gemma 4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labadain/Labadain-MedQA-QLoRA-Gemma-4-12B-it-Tetun
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-4-12b-it
- Dataset de flashcards médicas: https://huggingface.co/datasets/labadain/Labadain-MedQA-MedAlpaca-Medical-Flashcards-English-Tetun
- Dataset WikiDoc de información al paciente: https://huggingface.co/datasets/labadain/Labadain-MedQA-MeadAlpaca-WikiDoc-Patient-Information-English-Tetun
- USMLE Step 1 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-1-English-Tetun
- USMLE Step 2 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-2-English-Tetun
- USMLE Step 3 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-3-English-Tetun
- Paper referenciado (arXiv:2611.00935): https://arxiv.org/abs/2611.00935
