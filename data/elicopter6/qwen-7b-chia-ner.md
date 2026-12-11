# Elicopter6/qwen-7b-chia-ner

## Resumen

Elicopter6/qwen-7b-chia-ner es un adaptador LoRA/PEFT entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct para realizar reconocimiento de entidades nombradas (NER) en el dominio clinico, concretamente sobre criterios de elegibilidad de ensayos clinicos en ingles. Lo desarrolla el equipo del proyecto CliNER (Arnaud Hoarau, Christopher Gilleron, Jeremie Becker, Patrick Mouliom y Karim Atebata) en el marco de un proyecto de certificacion RNCP 41993 en Jedha, y lo publica Arnaud Hoarau bajo el identificador Elicopter6.

El modelo no es un transformer nuevo: es un adaptador de bajo rango que se carga encima de Qwen2.5-7B-Instruct y convierte la tarea de extraccion de entidades en una tarea de generacion. Recibe un criterio de elegibilidad en texto plano y devuelve un objeto JSON estricto con nueve claves de entidad (Condition, Drug, Procedure, Measurement, Temporal, Qualifier, Negation, Mood y Value). El adaptador ocupa unos 0,1 GB en el repositorio, mientras que los pesos completos del modelo base rondan los 15 GB en precision de 16 bits.

Su relevancia es doble. Por un lado, demuestra un patron practico de ajuste fino con QLoRA sobre un modelo instructivo grande para una tarea estructurada y de dominio muy especifico, con un coste de entrenamiento declarado de aproximadamente 0,18 dolares en la nube. Por otro, forma parte de un sistema mayor, CliNER, que combina la extraccion de entidades con un pipeline RAG basado en BioBERT y pgvector para responder preguntas sobre protocolos de ensayos clinicos. Es, por tanto, una pieza de infraestructura de un proyecto MLOps educativo, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer causal decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; heredada del modelo base Qwen2.5-7B-Instruct |
| Tipos de cuantizacion | Entrenamiento con QLoRA (cuantizacion del base durante el ajuste); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-7B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer causal decoder-only. La innovacion no esta en la arquitectura del modelo, sino en el enfoque: se reformula el NER como generacion condicionada. Cada criterio de elegibilidad se convierte en una instruccion con un encabezado fijo que enumera los nueve tipos de entidad, y la salida esperada es un objeto JSON estricto donde cada clave contiene un array de spans de texto. El preprocesado transforma el formato BRAT standoff del corpus CHIA a ChatML, el formato conversacional que espera Qwen 2.5 Instruct.

El entrenamiento usa QLoRA sobre el corpus CHIA (bigbio/chia), un conjunto de referencia de criterios de elegibilidad de ensayos clinicos con aproximadamente 1.000 ensayos y 15 clases de entidad, de las cuales se usan 9. El conjunto contiene unos 12.409 criterios y alrededor de 41.000 entidades anotadas. El split es hermetico a nivel de estudio: 800 ensayos para entrenamiento y 200 para test, lo que evita fuga de informacion entre particiones. No se documentan en la informacion disponible el numero de tokens de entrenamiento, el rango del adaptador ni hiperparametros como learning rate o epochs.

## Capacidades

- Extraccion de entidades clinicas en ingles a partir de texto de criterios de elegibilidad de ensayos clinicos.
- Salida estructurada en JSON estricto con nueve claves: Condition, Drug, Procedure, Measurement, Temporal, Qualifier, Negation, Mood y Value.
- Manejo de negacion y modalidad (claves Negation y Mood), relevante para distinguir criterios de inclusion de exclusion.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-7B-Instruct.
- Integracion como componente de extraccion en pipelines RAG con BioBERT y pgvector.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Screening de protocolos de ensayos clinicos: el modelo extrae condiciones, farmacos y procedimientos de cada criterio de elegibilidad y los estructura en JSON, lo que permite filtrar candidatos de forma automatica antes de la revision humana.
- Construccion de bases de datos de criterios: al devolver spans etiquetados por tipo, los resultados se pueden cargar directamente en una base vectorial (pgvector) para busquedas semanticas posteriores.
- Componente de extraccion en un chatbot RAG: las entidades extraidas alimentan el recuperador BioBERT y permiten responder preguntas sobre protocolos concretos con contexto estructurado.
- Analisis de negacion y modalidad: la separacion explicita de las claves Negation y Mood ayuda a distinguir criterios de inclusion de exclusion, una tarea critica en la lectura de protocolos.
- Investigacion en NLP clinico: sirve como punto de partida reproducible para experimentos de NER generativo sobre CHIA, con un coste de ajuste muy bajo.
- Prototipado de herramientas MLOps: el repositorio cliner-mlops documenta el ciclo completo de ajuste, empaquetado y despliegue, util como referencia docente o plantilla interna.
- Preanotacion asistida para anotadores humanos: el modelo puede generar borradores de entidades que un experto revisa y corrige, reduciendo el coste de anotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa unos 0,1 GB, pero requiere cargar el modelo base Qwen2.5-7B-Instruct, de aproximadamente 15 GB en FP16.
- VRAM estimada para inferencia: alrededor de 16 GB en FP16; entre 5 y 6 GB en cuantizacion de 4 bits (QLoRA o GPTQ/AWQ), aunque la informacion disponible no detalla cuantizaciones publicadas del adaptador.
- GPU recomendadas: A100 o H100 para despliegue con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en FP16 de una sola instancia.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB en FP16 y en tarjetas de 8-12 GB con el base cuantizado a 4 bits.
- Opciones de despliegue: transformers con peft (patron documentado en la model card), vLLM o TGI fusionando el adaptador con el base, y llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elicopter6/qwen-7b-chia-ner | 7,6 mil millones (base) + adaptador LoRA | No disponible | NER clinico generativo sobre CHIA | Apache 2.0 | Hugging Face |
| BioBERT / modelos BERT clinicos | ~110-340 millones | 512 tokens | NER extractivo con clasificacion de tokens | Apache 2.0 o MIT segun variante | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6 mil millones | No disponible en esta ficha | LLM instructivo de proposito general | Apache 2.0 | Hugging Face |

Frente a los modelos BERT clinicos, este adaptador ofrece salida JSON estructurada y capacidad conversacional, a cambio de un mayor coste de inferencia y del riesgo de alucinacion propio de los modelos generativos. Frente al Qwen2.5-7B-Instruct sin ajustar, gana en adherencia al esquema de entidades del dominio pero pierde generalidad fuera de CHIA. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente sobre CHIA (ensayos clinicos en ingles), por lo que la generalizacion a otros dominios o idiomas es limitada.
- El NER con coincidencia exacta de limites es dificil: puede omitir entidades o delimitar mal los spans.
- Al ser un modelo generativo, puede alucinar entidades que no aparecen en el texto de entrada.
- El rendimiento de extremo a extremo del pipeline completo es notablemente inferior al de la NER aislada, segun la propia model card.
- No es un dispositivo medico: no debe usarse para diagnostico, decision terapeutica ni uso clinico real sin supervision humana experta.
- Uso recomendado solo para investigacion y prototipos, con supervision humana sistematica.
- La licencia Apache 2.0 permite uso comercial, pero el autor no valida el modelo fuera de CHIA ni en idiomas distintos del ingles.
- La model card esta parcialmente autogenerada y en frances; parte de la documentacion tecnica (hiperparametros, rango del adaptador) no esta detallada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elicopter6/qwen-7b-chia-ner
- Repositorio del proyecto: https://github.com/Whiitewizzard/cliner-mlops
- Demo: https://cliner-mlops.onrender.com/
- Paper del corpus CHIA: Kury F. et al., "Chia, a large annotated corpus of clinical trial eligibility criteria", Nature Scientific Data 7:281 (2020), https://doi.org/10.1038/s41597-020-0526-3
- Dataset: https://huggingface.co/datasets/bigbio/chia
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
