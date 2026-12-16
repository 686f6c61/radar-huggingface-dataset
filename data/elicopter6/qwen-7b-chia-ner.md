# Elicopter6/qwen-7b-chia-ner

## Resumen

`Elicopter6/qwen-7b-chia-ner` es un adaptador LoRA/PEFT sobre el modelo base Qwen/Qwen2.5-7B-Instruct, entrenado para realizar reconocimiento de entidades nombradas (NER) en el dominio clinico, concretamente sobre criterios de elegibilidad de ensayos clinicos en ingles. Lo desarrolla el equipo del proyecto CliNER (Arnaud Hoarau, Christopher Gilleron, Jeremie Becker, Patrick Mouliom y Karim Atebata) en el contexto de una certificacion RNCP 41993 en Jedha, y lo publica en Hugging Face el usuario Elicopter6.

El modelo aborda el NER clinico como una tarea de generacion: dado un texto de criterio de elegibilidad, devuelve un objeto JSON estricto con nueve claves de entidad (Condition, Drug, Procedure, Measurement, Temporal, Qualifier, Negation, Mood y Value) y los spans textuales correspondientes. Se entrena mediante QLoRA sobre el dataset CHIA (bigbio/chia), un corpus anotado de aproximadamente 1.000 ensayos clinicos con unas 12.409 frases de criterios y cerca de 41.000 entidades anotadas.

Su relevancia practica radica en que sirve como componente de extraccion dentro de un sistema RAG mas amplio (recuperacion con BioBERT y base vectorial pgvector) orientado a la lectura y el cribado de protocolos de ensayos clinicos. No es un modelo generalista: es un adaptador especializado, ligero (el repositorio pesa 0,1 GB) y pensado para prototipos y flujos de investigacion con supervision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo causal decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA/PEFT entrenado con QLoRA |
| Parametros totales | 7B en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible; el entrenamiento uso QLoRA y los pesos publicados son del adaptador en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-7B-Instruct) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; requiere cargar el modelo base Qwen/Qwen2.5-7B-Instruct) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/PEFT sobre Qwen2.5-7B-Instruct, un transformer causal decoder-only. El adaptador se entrena con QLoRA (cuantizacion de bajo rango durante el ajuste) y se distribuye como pesos PEFT en safetensors, por lo que la inferencia requiere cargar primero el modelo base y despues aplicar el adaptador con `PeftModel.from_pretrained`.

Los datos de entrenamiento provienen del dataset CHIA (Kury et al., 2020), un corpus anotado de criterios de elegibilidad de ensayos clinicos en ingles con unos 1.000 ensayos, 15 clases de entidad en el corpus original y 9 clases utilizadas en este ajuste. El split es hermetico por estudio: 800 ensayos para entrenamiento y 200 para test. El total asciende a aproximadamente 12.409 criterios de elegibilidad y unas 41.000 entidades anotadas. El preprocesado convierte las anotaciones BRAT standoff a formato conversacional ChatML, con un prompt de instruccion fijo que solicita un objeto JSON estricto con las nueve claves de entidad, y una salida esperada de arrays de spans textuales por tipo. No se informa del numero de tokens de entrenamiento ni de si hubo RLHF o DPO; el coste de computo en la nube del fine-tuning se cifra en aproximadamente 0,18 dolares.

## Capacidades

- Extraccion de entidades medicas (NER clinico) mediante generacion de JSON estructurado con nueve tipos: Condition, Drug, Procedure, Measurement, Temporal, Qualifier, Negation, Mood y Value.
- Generacion de texto en formato conversacional (ChatML) heredada del modelo base Qwen2.5-7B-Instruct.
- Salida estructurada en JSON estricto, adecuada para consumo programatico en pipelines.
- Integracion como componente de extraccion en sistemas RAG (recuperacion con BioBERT y base vectorial pgvector) y en chatbots de preguntas y respuestas sobre protocolos.
- Capacidad multilingue: limitada al ingles; no se ha validado en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Cribado de protocolos de ensayos clinicos: el modelo extrae condiciones, farmacos, procedimientos y criterios temporales de los textos de elegibilidad para ayudar al equipo de investigacion a revisar rapidamente si un paciente cumple los criterios.
- Componente de extraccion en un pipeline RAG: las entidades extraidas alimentan la recuperacion con BioBERT y la base vectorial pgvector, de modo que el chatbot de preguntas y respuestas puede responder consultas sobre protocolos concretos con contexto estructurado.
- Normalizacion de criterios de inclusion y exclusion: al devolver JSON con spans por tipo de entidad, el resultado se puede volcar directamente a una base de datos o a una hoja de calculo para analisis posterior.
- Asistencia a la lectura de literatura clinica: el modelo senala medicamentos, medidas y valores en textos de protocolos, reduciendo el tiempo de lectura manual del investigador.
- Prototipado de herramientas MLOps clinicas: el adaptador ligero (0,1 GB) se puede desplegar junto al modelo base en un entorno de desarrollo para validar flujos de extraccion antes de invertir en modelos mayores.
- Analisis agregado de cohortes de ensayos: procesar en lote los 200 ensayos del split de test o un corpus propio para obtener estadisticas de tipos de entidad y detectar patrones en los criterios de elegibilidad.
- Investigacion academica sobre NER clinico generativo: sirve como referencia reproducible para comparar enfoques de extraccion generativa frente a enfoques discriminativos tipo BioBERT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el rendimiento end-to-end del pipeline completo es notablemente inferior al rendimiento en NER aislada, y que el exact-boundary matching en NER clinico es dificil, pero no se aportan cifras concretas de precision, recall ni F1.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-7B-Instruct en precision completa (fp16/bf16) requiere aproximadamente 14-16 GB de VRAM; en cuantizacion de 8 bits, unos 8-10 GB; en 4 bits, unos 5-6 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precision completa con contexto largo; RTX 4090 (24 GB) o RTX A6000 (48 GB) para fp16/bf16 con holgura.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16/bf16 o en GPUs de 8-12 GB si se cuantiza el modelo base a 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI para servido de alto rendimiento del modelo base con el adaptador cargado; llama.cpp u Ollama si se convierte el modelo base a GGUF y se aplica el adaptador; transformers con PEFT para prototipos y scripts de evaluacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elicopter6/qwen-7b-chia-ner | 7B (adaptador LoRA sobre Qwen2.5-7B-Instruct) | No disponible | NER clinico generativo sobre CHIA | Apache 2.0 | Hugging Face |
| BioBERT (base) | ~110M | 512 tokens | NER clinico discriminativo (clasificacion de tokens) | Apache 2.0 | Hugging Face, GitHub |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible en esta ficha | LLM generalista sin ajuste clinico | Apache 2.0 | Hugging Face |

El adaptador se diferencia de BioBERT en que aborda el NER como generacion estructurada en JSON, lo que facilita la integracion en pipelines conversacionales y RAG, a cambio de un mayor coste de inferencia y del riesgo de alucinacion de entidades. Frente al modelo base Qwen2.5-7B-Instruct, el adaptador anade especializacion en el dominio CHIA pero hereda todas sus limitaciones generales.

## Limitaciones y advertencias

- Entrenado unicamente sobre CHIA (ensayos clinicos en ingles): la generalizacion a otros dominios clinicos o a otros idiomas es limitada.
- El NER clinico con exact-boundary matching es dificil: pueden faltar entidades o delimitarse mal los spans.
- Al ser un modelo generativo, puede alucinar entidades ausentes del texto de entrada.
- El rendimiento end-to-end del pipeline completo es notablemente inferior al rendimiento en NER aislada.
- No es un dispositivo medico: no debe usarse para diagnosticar, decidir tratamientos ni en uso clinico real sin supervision humana experta.
- Uso recomendado solo en investigacion y prototipos, con supervision humana sistematica y con usuarios informados de los riesgos y sesgos.
- Licencia Apache 2.0 heredada del modelo base; no se documentan restricciones adicionales para uso comercial, pero el uso clinico queda fuera de alcance por la propia model card.
- No se documentan sesgos especificos mas alla de los derivados del corpus CHIA y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Elicopter6/qwen-7b-chia-ner
- Repositorio del proyecto: https://github.com/Whiitewizzard/cliner-mlops
- Demo: https://cliner-mlops.onrender.com/
- Paper del dataset CHIA: https://doi.org/10.1038/s41597-020-0526-3
- Dataset: https://huggingface.co/datasets/bigbio/chia
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Perfil del autor del proyecto: https://huggingface.co/Whiitewizzard
