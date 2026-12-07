# labadain/Labadain-MedQA-QLoRA-Gemma-4-E4B-it-tetun

## Resumen

Labadain-MedQA-QLoRA-Gemma-4-E4B-it-Tetun es un adaptador LoRA entrenado con QLoRA sobre el checkpoint instruction-tuned `unsloth/gemma-4-E4B-it`, orientado a respuesta de preguntas medicas en tetun, lengua de Timor-Leste considerada de bajos recursos. Lo desarrolla el Labadain Research Center (Dili, Timor-Leste) en colaboracion con INESC TEC (HumaNISE, Porto), y su proposito es facilitar acceso a informacion medica en tetun mediante un modelo conversacional ajustado sobre corpus traducidos del ingles.

El modelo base pertenece a la familia Gemma 4 E4B instruction-tuned, de la que no se detallan en la informacion disponible el numero exacto de parametros, la longitud de contexto nativa ni la arquitectura interna mas alla de su naturaleza transformer multimodal. El adaptador publicado no contiene los pesos completos del modelo base: es un artefacto PEFT que debe cargarse junto al checkpoint original, lo que reduce el tamano del repositorio a unos 0,2 GB.

Su relevancia actual reside en dos factores: por un lado, aborda una lengua con escasa cobertura en modelos generativos, y por otro, publica un conjunto de evaluacion en tetun (325 preguntas estilo USMLE) con resultados medibles, lo que permite comparar el rendimiento del ajuste frente al modelo base en una tarea medica concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E4B instruction-tuned |
| Parametros totales | No disponible (el adaptador no incluye los pesos del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el modelo base; el ejemplo de inferencia usa `max_seq_length=2048` |
| Tipos de cuantizacion | QLoRA 4 bits para el modelo base durante el ajuste y la evaluacion; el adaptador se distribuye en safetensors |
| Idiomas soportados | Tetun (`tdt`, `tet`); el material de origen incluye ingles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), con `adapter_config.json` y plantilla de chat |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con QLoRA: el checkpoint base se carga en forma cuantizada a 4 bits y unicamente se optimizan los parametros del adaptador, que se publican por separado. La configuracion concreta de rango, alpha y modulos objetivo debe consultarse en el `adapter_config.json` del repositorio, ya que la model card no la reproduce. El marco de entrenamiento indicado es Unsloth junto con Transformers y PEFT.

Los datos de entrenamiento proceden de dos colecciones traducidas del ingles al tetun: el dataset de flashcards medicas MedAlpaca, con 33.135 pares de pregunta-respuesta, y el dataset WikiDoc de informacion para pacientes, con 5.942 pares, sumando 39.077 pares disponibles. La traduccion se realizo de forma automatica con Gemini 2.5 Flash, con refinamiento iterativo de prompts y revision ortografica posterior; ademas, se llevo a cabo un estudio de calidad de traduccion sobre 100 documentos medicos evaluados por profesionales sanitarios nativos de tetun, considerando precision medica y fluidez. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset final ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas medicas en tetun.
- Seguimiento de instrucciones en formato chat, con plantilla Jinja propia y la del modelo base instruction-tuned.
- Razonamiento medico basico orientado a preguntas de estilo USMLE (pasos 1, 2 y 3) en tetun.
- Capacidad multilingue limitada al tetun como idioma objetivo, con presencia de ingles en los recursos de origen.
- El modelo base Gemma 4 E4B-it es multimodal segun la model card, aunque el ejemplo de uso publicado es de inferencia solo texto.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Consulta medica divulgativa en tetun: un profesional o paciente puede formular preguntas sobre enfermedades comunes (por ejemplo, "Saida mak diabetes?") y obtener una respuesta en tetun generada a partir del conocimiento medico del modelo base y del ajuste.
- Formacion de personal sanitario en Timor-Leste: el modelo sirve como apoyo para repasar conceptos medicos en tetun, con preguntas de estilo USMLE adaptadas a la lengua local.
- Traduccion asistida de material clinico: dado que los datasets de origen contienen pares `input_en`/`input_tdt`, el modelo puede emplearse para generar borradores de traduccion de contenido medico que despues revise un profesional.
- Investigacion en lenguas de bajos recursos: el adaptador es un punto de partida reproducible para experimentos de QLoRA en tetun, con datasets y evaluacion publicados.
- Informacion para pacientes: el dataset WikiDoc de informacion al paciente sugiere uso en la generacion de explicaciones sencillas sobre condiciones medicas en tetun.
- Evaluacion comparativa de modelos: el conjunto de 325 preguntas USMLE en tetun permite medir el efecto del ajuste frente al modelo base en una tarea estandarizada.
- Prototipos de asistentes conversacionales en entornos con recursos limitados: al ser un adaptador pequeno (0,2 GB) sobre un base de 4 bits, el despliegue resulta viable en hardware modesto.

## Benchmarks y rendimiento

Resultados publicados en la model card para la configuracion de evaluacion QLoRA 4 bits sobre 325 preguntas USMLE traducidas al tetun:

| Conjunto de evaluacion | Preguntas | Precision |
|---|---:|---:|
| USMLE Step 1 (tetun) | 94 | 43,62% |
| USMLE Step 2 (tetun) | 109 | 45,87% |
| USMLE Step 3 (tetun) | 122 | 48,36% |
| Media macro entre pasos | 325 | 45,95% |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base sin ajuste ni frente a otros modelos en las mismas pruebas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con carga en 4 bits del modelo base Gemma 4 E4B y el adaptador de 0,2 GB, el consumo depende del checkpoint base, no cuantificado en la informacion.
- GPU recomendadas: no disponibles; el ejemplo oficial usa Unsloth con `load_in_4bit=True` y `max_seq_length=2048`, sin especificar GPU.
- Viabilidad en GPU de consumo: probable con cuantizacion 4 bits si el modelo base E4B mantiene un tamano contenido, pero no confirmado en la informacion disponible.
- Opciones de despliegue: Unsloth, Transformers y PEFT segun el ejemplo oficial; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros adaptadores o modelos para tetun ni con alternativas medicas multilingues, ni datos de rendimiento de modelos comparables.

## Limitaciones y advertencias

- El adaptador no contiene los pesos del modelo base: es imprescindible descargar `unsloth/gemma-4-E4B-it` o `google/gemma-4-E4B-it` para su uso.
- La licencia no esta indicada en la informacion disponible, por lo que no puede confirmarse el uso comercial; debe verificarse la licencia del modelo base Gemma y la del adaptador antes de desplegarlo.
- Los datos de entrenamiento se tradujeron de forma automatica con Gemini 2.5 Flash y solo se valido la calidad sobre 100 documentos, lo que deja margen a errores de traduccion y terminologia medica en el resto del corpus.
- Riesgo de alucinacion en contenido medico: la precision en USMLE en tetun ronda el 46%, insuficiente para uso clinico sin supervision profesional.
- Cobertura limitada al tetun y al ingles de origen; no se documentan otros idiomas.
- La model card advierte de posibles incompatibilidades de API segun las versiones de Unsloth y Transformers, especialmente en el manejo multimodal de Gemma 4.
- El ejemplo de inferencia es ilustrativo y debe probarse en el entorno de ejecucion previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labadain/Labadain-MedQA-QLoRA-Gemma-4-E4B-it-Tetun
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it
- Dataset Flashcards: https://huggingface.co/datasets/labadain/Labadain-MedQA-MedAlpaca-Medical-Flashcards-English-Tetun
- Dataset WikiDoc Patient Information: https://huggingface.co/datasets/labadain/Labadain-MedQA-MeadAlpaca-WikiDoc-Patient-Information-English-Tetun
- Evaluacion USMLE Step 1 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-1-English-Tetun
- Evaluacion USMLE Step 2 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-2-English-Tetun
- Evaluacion USMLE Step 3 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-3-English-Tetun
- Referencia arXiv indicada en los tags: arxiv:2611.00935 (no verificada en la informacion disponible)
