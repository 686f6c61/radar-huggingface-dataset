# labadain/Labadain-MedQA-QLoRA-LLaMA-3.2-3B-it-Tetun

## Resumen

Labadain-MedQA-QLoRA-LLaMA-3.2-3B-it-Tetun es un adaptador LoRA (PEFT) sobre Llama 3.2 3B-Instruct, especializado en respuesta a preguntas médicas en tetun, la lengua hablada mayoritariamente en Timor-Leste. Lo desarrollan el Labadain Research Center (Dili, Timor-Leste) e investigadores del INESC TEC (HumaNISE, Porto), con Gabriel de Jesus y Sérgio Nunes como autores del trabajo asociado. Resuelve un problema de baja representación: el tetun apenas cuenta con corpus técnicos y prácticamente ninguno de dominio médico, por lo que un modelo instructivo genérico rinde muy por debajo de lo aceptable en esta lengua.

Técnicamente no es un modelo completo, sino un adaptador QLoRA que se monta sobre los pesos de `unsloth/Llama-3.2-3B-Instruct`; el repositorio pesa 0,1 GB y no contiene la copia de los pesos base. La adaptación se entrenó sobre 39.077 pares de pregunta-respuesta médicos traducidos del inglés al tetun (33.135 de flashcards médicas y 5.942 de información para pacientes de WikiDoc). La relevancia actual está en que demuestra el flujo completo de transferencia cross-lingual de conocimiento médico a una lengua de bajos recursos con un presupuesto de cómputo mínimo.

El resultado, sin embargo, es modesto: en 325 preguntas estilo USMLE traducidas al tetun, el modelo alcanza un 20,41 % de precisión media (15,96 % en Step 1, 24,77 % en Step 2 y 20,49 % en Step 3). Es una base de investigación y de prototipado educativo no clínico, no una herramienta lista para producción sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) con adaptador LoRA entrenado mediante QLoRA |
| Parametros totales | 3B en el modelo base; el adaptador publicado ocupa 0,1 GB (rango y alpha en `adapter_config.json`, no disponibles en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B-Instruct) |
| Tipos de cuantizacion | Base cargada en 4 bits (bitsandbytes) durante el ejemplo de inferencia; el adaptador se publica en safetensors |
| Idiomas soportados | Tetun (`tdt`); el ingles esta presente en los recursos de origen |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | unsloth/Llama-3.2-3B-Instruct |
| Libreria | peft |
| Framework de entrenamiento | Unsloth, Transformers, PEFT |
| Tamano del repositorio | 0,1 GB |
| Descargas | 25 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 3.000 millones de parametros de la familia Llama 3.2 Instruct. Sobre el se aplica QLoRA: el checkpoint base se carga cuantizado en 4 bits y se entrenan unicamente los parametros del adaptador LoRA, lo que reduce drasticamente los requisitos de memoria. El repositorio publicado contiene la configuracion del adaptador, los pesos LoRA y los ficheros de tokenizer y plantilla de chat cuando corresponde; no incluye los pesos completos del modelo base.

El corpus de entrenamiento son 39.077 pares de pregunta-respuesta medicos en tetun, construidos traduciendo material ingles (flashcards medicas tipo MedAlpaca y articulos de informacion para pacientes de WikiDoc). La traduccion se hizo de forma automatica con Gemini 2.5 Flash, con refinamiento iterativo de prompts y revision ortografica posterior. Se realizo ademas un estudio de calidad de traduccion sobre 100 documentos (50 pares de pregunta-respuesta) evaluados por profesionales sanitarios nativos de tetun, considerando precision medica y fluidez. No se documentan en la informacion disponible detalles sobre volumen de tokens, mezcla de datos, ni si hubo fases de RLHF o DPO adicionales sobre el adaptador.

## Capacidades

- Generacion de texto conversacional en tetun con plantilla de chat instructiva.
- Respuesta a preguntas de dominio medico (fisiologia, patologia, farmacologia basica) en formato USMLE y en formato abierto.
- Seguimiento de instrucciones heredado del modelo base Llama 3.2 3B-Instruct.
- Capacidad multilingue limitada: entrenado principalmente en tetun, con presencia de ingles en los datos de origen.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- Inferencia solo texto en el ejemplo oficial de uso.

## Casos de uso

- Investigacion en QA medico en lenguas de bajos recursos: sirve como linea base reproducible para medir cuanto conocimiento medico se transfiere al tetun con 39.077 pares traducidos y QLoRA sobre un modelo de 3B.
- Prototipos educativos no clinicos: material de repaso para estudiantes de medicina o personal de salud en formacion que trabajen en tetun, siempre con supervision humana y sin uso diagnostico.
- Evaluacion de tecnicas de PEFT: el adaptador es un caso de estudio util para comparar QLoRA frente a fine-tuning completo en un modelo de 3B y un corpus pequeno.
- Traduccion y adaptacion terminologica: apoyo a la revision de vocabulario medico en tetun generando borradores que despues valida un profesional nativo.
- Generacion de preguntas de practica: a partir de apuntes o resumenes, el modelo puede producir items de estilo USMLE en tetun para bancos de preguntas docentes.
- Investigacion en calidad de traduccion automatica: el par de datasets publicados (original en ingles y traduccion en tetun) permite analizar errores de traduccion automatica en texto biomedico.
- Despliegue en hardware modesto: al ser un adaptador sobre un 3B cuantizado en 4 bits, cabe en GPUs de consumo para demos y pruebas internas.

## Benchmarks y rendimiento

Evaluacion sobre 325 preguntas estilo USMLE traducidas al tetun, divididas por pasos:

| Conjunto de evaluacion | Preguntas | Precision |
|---|---:|---:|
| USMLE Step 1 (tetun) | 94 | 15,96 % |
| USMLE Step 2 (tetun) | 109 | 24,77 % |
| USMLE Step 3 (tetun) | 122 | 20,49 % |
| Media macro entre pasos | 325 | 20,41 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos en estos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB con el base en 4 bits y el adaptador cargado; en FP16 el base de 3B requiere aproximadamente 6-7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el flujo 4 bits; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para lotes mayores.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: el ejemplo oficial usa Unsloth, Transformers, PEFT y bitsandbytes. Es viable exportar el adaptador fusionado y servir con vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF, aunque estas rutas no estan documentadas en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Labadain-MedQA-QLoRA-LLaMA-3.2-3B-it-Tetun | 3B (adaptador LoRA) | No disponible | QA medico en tetun | llama3.2 | Hugging Face, 25 descargas |
| Llama 3.2 3B-Instruct | 3B | No disponible en la informacion proporcionada | Instructivo general multilingue | llama3.2 | Amplia, muy extendida |
| Modelos medicos en ingles de 3-7B (p. ej. adaptaciones tipo MedAlpaca) | 3-7B | Variable | QA medico en ingles | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la unica cifra publicada es el 20,41 % de precision media en USMLE traducido al tetun. No se conocen adaptadores equivalentes para tetun con los que contrastar directamente.

## Limitaciones y advertencias

- Precision baja en conocimiento medico: 20,41 % de media en USMLE, con un minimo del 15,96 % en Step 1; no es apto para uso clinico ni diagnostico.
- Riesgo alto de alucinacion en contenido medico, agravado por el dominio y por la escasez de datos de calidad en tetun.
- La calidad del corpus depende de una traduccion automatica con Gemini 2.5 Flash; solo 50 pares fueron evaluados por profesionales nativos, una muestra muy reducida frente a los 39.077 pares totales.
- Sesgos: no se documenta analisis de sesgos de genero, etnicos o geograficos en la informacion disponible.
- Cobertura limitada de variantes dialectales del tetun (tetun dili frente a tetun terik) y de terminologia medica regional.
- El adaptador no incluye los pesos base: requiere descargar `unsloth/Llama-3.2-3B-Instruct` y respetar su licencia.
- Licencia Llama 3.2 Community: uso comercial permitido con condiciones (atribucion, limite de 700 millones de usuarios mensuales, politica de uso aceptable); conviene revisar el texto completo antes de desplegar.
- No se documentan capacidades de tool calling ni de agentes, por lo que integrarlo en pipelines automatizados exige validacion adicional.
- Uso previsto declarado: investigacion y prototipos educativos no clinicos con supervision; cualquier aplicacion sanitaria real necesita revision profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/labadain/Labadain-MedQA-QLoRA-llama-3.2-3B-it-Tetun
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Dataset de flashcards medicas: https://huggingface.co/datasets/labadain/Labadain-MedQA-MedAlpaca-Medical-Flashcards-English-Tetun
- Dataset de informacion para pacientes WikiDoc: https://huggingface.co/datasets/labadain/Labadain-MedQA-MeadAlpaca-WikiDoc-Patient-Information-English-Tetun
- Dataset USMLE Step 1 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-1-English-Tetun
- Dataset USMLE Step 2 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-2-English-Tetun
- Dataset USMLE Step 3 (tetun): https://huggingface.co/datasets/labadain/Labadain-MedQA-USMLE-Step-3-English-Tetun
- Paper: arXiv 2611.00935 (Labadain-MedQA: A Tetun Medical QA Dataset for Fine-Tuning and Evaluating Large Language Models)
