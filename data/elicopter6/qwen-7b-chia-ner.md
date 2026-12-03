# Elicopter6/qwen-7b-chia-ner

## Resumen

Elicopter6/qwen-7b-chia-ner es un adaptador LoRA/PEFT sobre Qwen/Qwen2.5-7B-Instruct, disenado para la extraccion de entidades nombradas (NER) en texto clinico de criterios de elegibilidad de ensayos clinicos. Lo desarrolla el equipo del proyecto CliNER (Arnaud Hoarau, Christopher Gilleron, Jeremie Becker, Patrick Mouliom y Karim Atebata) en el marco de una certificacion RNCP 41993 en Jedha, y se publica bajo licencia apache-2.0 heredada del modelo base.

El modelo aborda la NER clinica como una tarea de generacion: recibe un criterio de elegibilidad en ingles y devuelve un objeto JSON estricto con nueve tipos de entidades (Condition, Drug, Procedure, Measurement, Temporal, Qualifier, Negation, Mood y Value). Se entrena con QLoRA sobre el corpus CHIA (BigBIO), que contiene aproximadamente 1.000 ensayos clinicos y unos 41.000 spans anotados, usando un split hermetico de 800 ensayos para entrenamiento y 200 para test.

Su relevancia actual es acotada y de prototipo: forma parte de un pipeline RAG (recuperacion con BioBERT y base vectorial pgvector) para asistir en la lectura y el screening de protocolos de ensayos clinicos. No es un dispositivo medico y el propio autor lo restringe a investigacion y prototipado con supervision humana sistematica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2.5) con adaptador LoRA/PEFT |
| Parametros totales | No disponible (adaptador sobre Qwen2.5-7B-Instruct; el repo pesa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (entrenamiento con QLoRA; el adaptador es safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre un transformer causal decoder-only (Qwen2.5-7B-Instruct). La tarea se formula como generacion instruida: un prompt fijo pide extraer entidades medicas de un criterio de elegibilidad y devolver un JSON estricto con nueve claves (Condition, Drug, Procedure, Measurement, Temporal, Qualifier, Negation, Mood y Value), cada una con un array de spans textuales. El entrenamiento se hizo con QLoRA y un coste de computo en nube declarado de aproximadamente 0,18 dolares.

Los datos provienen del corpus CHIA (BigBIO), un conjunto de referencia de criterios de elegibilidad de ensayos clinicos con unas 1.000 publicaciones y 15 clases de entidad, de las cuales se usaron 9. El conjunto contiene 12.409 criterios de elegibilidad y unos 41.000 entidades anotadas; el split es hermetico por ensayo: 800 para entrenamiento y 200 para test. El preprocesado convierte anotaciones BRAT standoff a formato conversacional ChatML, con pares instruccion-salida y salida JSON estricta. No se documentan fases de RLHF o DPO especificas para el adaptador.

## Capacidades

- Extraccion de entidades clinicas (condiciones, farmacos, procedimientos, medidas, valores, criterios temporales, calificadores, negacion y modo) a partir de criterios de elegibilidad en ingles.
- Generacion de salida estructurada en JSON estricto con nueve claves de entidad.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-7B-Instruct.
- Integracion como componente de extraccion en un pipeline RAG con recuperacion BioBERT y pgvector.
- Soporte de tool calling y function calling: no documentado para este adaptador (el modelo base Qwen2.5-Instruct lo soporta, pero no se valida aqui).
- Razonamiento multi-paso y modo thinking: no documentado para este adaptador.
- Capacidades multilingues: solo ingles; no validado en otros idiomas.
- Vision y audio: no disponibles.

## Casos de uso

- Screening de protocolos de ensayos clinicos: el modelo extrae condiciones, farmacos y criterios temporales de cada criterio de elegibilidad para que un revisor humano acelere la seleccion de candidatos; encaja porque su entrenamiento se centra exactamente en ese dominio (CHIA).
- Asistencia a la lectura de protocolos: convierte texto denso de criterios en un JSON estructurado que alimenta visores o resumenes, reduciendo el tiempo de lectura manual.
- Componente de extraccion en un pipeline RAG: las entidades extraidas se indexan junto a los fragmentos recuperados por BioBERT y pgvector, mejorando la precision de las respuestas del chatbot de preguntas y respuestas sobre protocolos.
- Normalizacion de entidades para busquedas: los spans de Drug, Condition o Measurement pueden mapearse a vocabularios controlados (por ejemplo, RxNorm o MeSH) en una capa posterior del sistema.
- Generacion de datasets estructurados: uso en investigacion para preanotar corpus clinicos en ingles que luego se revisan y corrigen manualmente, aprovechando el formato JSON de salida.
- Prototipado de herramientas de MLOps clinico: el adaptador sirve como ejemplo reproducible de QLoRA sobre Qwen2.5 para tareas de extraccion, integrable en flujos de evaluacion y despliegue con supervision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el rendimiento end-to-end del pipeline completo es notablemente inferior al de la NER aislada, pero no aporta cifras concretas (F1, precision o recall) ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es ligero (repo de 0,1 GB), pero requiere cargar el modelo base Qwen2.5-7B-Instruct; en fp16 se estiman del orden de 14-16 GB de VRAM, y en cuantizacion de 4 bits del orden de 5-6 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: A100 o H100 para despliegue en fp16 con throughput alto; RTX 4090 o RTX 3090 para inferencia en fp16 o cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 8-16 GB segun la cuantizacion del modelo base (no verificado en la informacion).
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador y requeririan fusionar el LoRA con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elicopter6/qwen-7b-chia-ner | Adaptador sobre Qwen2.5-7B-Instruct | No disponible | NER clinica generativa (CHIA) | apache-2.0 | Hugging Face (77 descargas) |
| BioBERT (base para recuperacion en el pipeline CliNER) | No disponible en la informacion | No disponible | Embeddings y NER biomedico | No disponible | Referenciado en la model card |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7B | No disponible en la informacion | Generacion de texto general | No disponible en la informacion | Hugging Face |

La comparacion cuantitativa con alternativas de NER clinica (por ejemplo, modelos discriminativos tipo BioBERT o SciSpacy) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente con CHIA (ensayos clinicos en ingles), por lo que la generalizacion a otros dominios o idiomas es limitada.
- La NER con coincidencia exacta de limites es dificil: puede omitir entidades o delimitar mal los spans.
- Al ser un modelo generativo, puede alucinar entidades que no aparecen en el texto de entrada.
- El rendimiento end-to-end del pipeline completo es notablemente inferior al de la NER aislada, segun el autor.
- No es un dispositivo medico: no debe usarse para diagnostico, decision terapeutica ni uso clinico real sin supervision experta.
- Uso recomendado solo en investigacion y prototipos, con supervision humana sistematica.
- No validado fuera del dominio CHIA ni en idiomas distintos del ingles.
- La licencia apache-2.0 se hereda del modelo base; conviene verificar las condiciones del modelo Qwen2.5-7B-Instruct para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elicopter6/qwen-7b-chia-ner
- Repositorio del proyecto: https://github.com/Whiitewizzard/cliner-mlops
- Demo: https://cliner-mlops.onrender.com/
- Paper del corpus CHIA (Kury F. et al., Nature Scientific Data 7:281, 2020): https://doi.org/10.1038/s41597-020-0526-3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset CHIA (BigBIO): https://huggingface.co/datasets/bigbio/chia
