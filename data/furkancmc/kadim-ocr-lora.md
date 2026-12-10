# furkancmc/kadim-ocr-lora

## Resumen

KADİM OCR LoRA es un adaptador LoRA de bajo rango entrenado sobre el modelo vision-language Qwen2.5-VL-7B-Instruct para la transcripción de documentos turcos escaneados o fotografiados. Lo desarrolla Furkan Camcıoğlu (usuario `furkancmc` en Hugging Face) como componente lector del sistema KADİM (Kamu Dilekçe ve İnceleme Mekanizması), un agente extremo a extremo para tramitación de correspondencia del sector público presentado a la competición TEKNOFEST 2026 de agentes de lenguaje (escenario 1).

El adaptador no modifica el codificador visual del modelo base: congela el vision encoder y añade capas LoRA únicamente en las capas del modelo de lenguaje, con rango 16, alpha 32 y dropout 0,05, entrenado en bf16. El resultado declarado por el autor es una reducción del error de carácter (CER) de 0,4283 a 0,1076 sobre un conjunto de test de 100 imágenes, con mejora especialmente marcada en las letras específicas del turco (ı, ş, ğ, ö, ü, ç).

Es relevante porque demuestra un patrón habitual y económico en el ecosistema open source: especializar un VLM generalista de 7B mediante un adaptador de pocos cientos de MB (0,2 GB de repositorio) en lugar de reentrenar el modelo completo, obteniendo una mejora de aproximadamente 4× en una tarea concreta de OCR sobre un idioma con diacríticos problemáticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-VL-7B-Instruct (transformer vision-language; vision encoder congelado, adaptadores en las capas del LM) |
| Parámetros totales | no disponible (adaptador LoRA; el modelo base Qwen2.5-VL-7B-Instruct tiene 7B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantización | no disponible (entrenamiento y referencia en bf16; el adaptador puede combinarse con el base cuantizado, aunque no se documenta) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT (modelo base Apache-2.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo vision-language que combina un codificador visual con un modelo de lenguaje. En este caso, el codificador visual permanece congelado y los adaptadores LoRA (r=16, alpha=32, dropout=0,05) se insertan solo en las capas del modelo de lenguaje, de modo que el ajuste se centra en la generación de texto condicionada por las representaciones visuales ya existentes. El entrenamiento se realizó en bf16.

Los datos de entrenamiento son 1.000 imágenes sintéticas de documentos (800 de entrenamiento, 100 de validación, 100 de test), generadas a partir del corpus público `erdem-erdem/Turkish-Law-Documents-700k-clustered` de decisiones judiciales turcas (Yargıtay y Danıştay). El script `generate_dataset_1000.py` recompone cada texto como una página con membrete y la degrada en cuatro grupos de 250 imágenes: (A) impresión limpia sin degradación, (B) desenfoque leve y pequeño cambio de contraste, (C) desenfoque claro, contraste reducido y ruido, y (D) baja resolución, ruido intenso y rotación. No se documenta el uso de RLHF o DPO; el ajuste es supervisado sobre pares imagen-texto.

## Capacidades

- Transcripción de texto en imágenes de documentos turcos (OCR image-to-text) con salida en texto plano.
- Reconocimiento mejorado de caracteres específicos del turco: ı, ş, ğ, ö, ü, ç.
- Procesamiento de imágenes degradadas: desenfoque, ruido, bajo contraste, baja resolución y rotación (según los grupos de degradación del dataset).
- Integración en pipelines multimodales mediante la API de chat de Qwen2.5-VL con instrucciones en lenguaje natural.
- Servido en producción con vLLM junto al modelo base Qwen2.5-VL (según indica el autor).
- Capacidades heredadas del modelo base no evaluadas específicamente para esta tarea: razonamiento multimodal, tool calling y comprensión de documentos; el adaptador está orientado exclusivamente a OCR.
- No se documentan capacidades de agente multi-paso, audio ni thinking mode en el adaptador.

## Casos de uso

- Digitalización de expedientes administrativos: el adaptador convierte páginas escaneadas de solicitudes y oficios en texto plano como primera etapa de un pipeline OCR → análisis → recuperación normativa → decisión, que es exactamente el flujo para el que fue entrenado.
- Archivo judicial y jurídico: al estar entrenado sobre decisiones de Yargıtay y Danıştay, es adecuado para transcribir resoluciones y sentencias turcas con membrete y tipografía similar a la del corpus.
- Extracción de texto previa a búsqueda semántica: el texto transcrito puede indexarse en un motor de búsqueda o base vectorial para consulta posterior por parte de funcionarios.
- Automatización de entrada de datos en ventanilla: captura fotográfica de documentos con el móvil y transcripción automática, con la advertencia de que el CER de 0,1076 exige revisión humana.
- Preprocesado para pipelines RAG sobre normativa y jurisprudencia: el adaptador alimenta un paso de chunking y embeddings con texto limpio de documentos escaneados.
- Evaluación comparativa de adaptadores LoRA para OCR: sirve como referencia reproducible (dataset y notebooks publicados) para medir el impacto de especializar un VLM de 7B en un idioma con diacríticos.
- Prototipado en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre un base de 7B, permite desplegar la especialización sin alojar un modelo adicional completo.

## Benchmarks y rendimiento

Conjunto de test: 100 imágenes de documento, 21.571 caracteres turcos. Modelo base y adaptador evaluados en las mismas condiciones.

| Modelo | CER (menor es mejor) | Precisión en caracteres turcos |
|---|---:|---:|
| Qwen2.5-VL-7B-Instruct (base) | 0,4283 | 78,55% |
| + adaptador KADİM OCR LoRA | 0,1076 | 85,90% |

La reducción del CER es de aproximadamente el 75% (unas 4×). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable en un adaptador especializado en OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al requerir el modelo base Qwen2.5-VL-7B-Instruct, se necesita memoria suficiente para un VLM de 7B más el adaptador (que añade una fracción pequeña). En bf16, un modelo de 7B requiere del orden de 14-16 GB solo para pesos, más overhead de activaciones y del codificador visual.
- GPU recomendadas: no especificadas por el autor. Por tamaño del base, GPUs de datacenter como A100 o H100 son adecuadas; GPUs consumer de gama alta con suficiente VRAM podrían alojar el modelo en cuantización, aunque no se documenta.
- ¿Cabe en GPU consumer? No confirmado en la información proporcionada; depende de la cuantización del modelo base, que no se documenta.
- Opciones de despliegue: vLLM (mencionado por el autor para el sistema completo, sirviendo el adaptador junto al base), transformers + PEFT (ejemplo de código de la model card), y potencialmente otras herramientas compatibles con adaptadores LoRA de PEFT, no confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada. La comparación más directa disponible es con el propio modelo base sin adaptador, incluida en la tabla de benchmarks. Como alternativas de la misma categoría (OCR sobre VLM) podrían considerarse otros adaptadores del mismo autor (`kadim-analiz-lora`, `kadim-yazi-lora`), pero no son sustitutos directos sino componentes complementarios del mismo sistema. Datos cuantitativos de terceros: no disponible.

| Modelo | Base | Especialización | Licencia | CER en el test del autor |
|---|---|---|---|---|
| KADİM OCR LoRA | Qwen2.5-VL-7B-Instruct | OCR turco | MIT | 0,1076 |
| Qwen2.5-VL-7B-Instruct | — | generalista | Apache-2.0 | 0,4283 |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado sobre degradaciones sintéticas de texto tipografiado; no cubre escaneos reales, escritura manuscrita, sellos ni maquetaciones inusuales.
- La precisión en caracteres turcos es del 85,9%, por lo que la salida debe tratarse como entrada ruidosa para el paso de análisis posterior y requiere revisión humana en contextos críticos.
- Los documentos largos de varias páginas deben procesarse página a página.
- El dataset de entrenamiento son páginas sintéticas, no escaneos de documentos oficiales reales, y no contiene datos personales de ciudadanos reales; el rendimiento en documentos reales puede diferir.
- `adapter_config.json` almacena la ruta local del modelo base usada en entrenamiento; debe cargarse el base desde el Hub, ya que PEFT utiliza el base que se le pasa.
- Licencia MIT para el adaptador, con el modelo base bajo Apache-2.0; conviene verificar ambas condiciones para uso comercial.
- Sesgos conocidos: no documentados por el autor; al derivar de un corpus de decisiones judiciales, podría heredar sesgos de ese corpus.
- Riesgo de alucinación: no evaluado específicamente; en tareas de OCR, el modelo podría generar texto plausible no presente en la imagen, especialmente con degradaciones severas.
- Idiomas: solo turco; no se garantiza comportamiento en otros idiomas.
- El adaptador está diseñado para OCR y no para razonamiento o tool calling, aunque herede esas capacidades del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/furkancmc/kadim-ocr-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/furkancmc/kadim-ocr-data
- Corpus de origen (decisiones judiciales turcas): https://huggingface.co/datasets/erdem-erdem/Turkish-Law-Documents-700k-clustered
- Código del proyecto KADİM: https://github.com/furkancmc/teknofest-kadim-kamu-evrak-ajani
- Adaptador hermano de análisis: https://huggingface.co/furkancmc/kadim-analiz-lora
- Adaptador hermano de redacción: https://huggingface.co/furkancmc/kadim-yazi-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
