# innosynth-labs/trilingual-slm-architecture

## Resumen

Innosynth Trilingual SLM es un proyecto de modelo de lenguaje pequeno (aproximadamente 650-700 millones de parametros) desarrollado por innosynth-labs, disenado desde cero para tamil, hindi e ingles con soporte de primera clase para codigo y matematicas. El proyecto se distingue por su enfoque de entrenamiento basado en curriculo: en lugar de exponer el modelo a billones de tokens de texto web sin procesar, el material se ordena por dificultad (primaria, secundaria, bachillerato, grado universitario y tecnico) y se filtran duplicados exactos, cercanos y semanticos.

El estado actual del proyecto es "en desarrollo": la pagina documenta el diseno de la arquitectura y los resultados del tokenizer, pero no se han publicado pesos del modelo. La contribucion mas concreta y medible hasta ahora es un tokenizer de vocabulario 160.000 con BPE a nivel de caracter y fallback de bytes, disenado para la estructura de escritura del tamil y el devanagari, que reduce drásticamente la fertilidad (tokens por palabra) en comparacion con tokenizers de Gemma, Llama-3.2, Qwen3 y otros.

La relevancia del proyecto reside en dos frentes: por un lado, aborda el problema conocido de la ineficiencia de tokenizacion en lenguas indias, que encarece el entrenamiento y la inferencia; por otro, propone una metodologia de entrenamiento con fases de consolidacion intercaladas (estilo instruccion) dentro del bucle de entrenamiento, en lugar de un ajuste final separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, profundo y estrecho; GQA (10 cabezas de consulta, 5 de clave/valor, dimension 128), RoPE, QK-normalization, SwiGLU (hidden 3328), RMSNorm pre-norm |
| Parametros totales | Aproximadamente 650-700M (unos 205M en la tabla de embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Progresiva: 512 -> 1024 -> 2048 tokens segun avanza el curriculo |
| Tipos de cuantizacion | No disponible (sin pesos publicados) |
| Idiomas soportados | Tamil (ta), hindi (hi), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (no hay pesos publicados) |

Datos adicionales del tokenizer:

| Componente | Eleccion |
|---|---|
| Vocabulario | 160.000 |
| Algoritmo | BPE a nivel de caracter con fallback de bytes |
| Tamil / devanagari | Cada akshara (consonante + signo vocal / virama / nukta) se mapea a una unidad atomica antes de los merges |
| Pre-tokenizacion | Palabras estilo whitespace con puntuacion adjunta; digitos separados individualmente; salto de linea + indentacion como una unidad |
| Normalizacion | Unicode NFC; eliminacion de caracteres invisibles de ancho cero |
| Mezcla de entrenamiento | Tamil, hindi, ingles (web, enciclopedico, educativo, conversacional, cientifico), 10 lenguajes de programacion y matematicas |

## Arquitectura y entrenamiento

La configuracion planificada es un Transformer decoder-only de 26-28 capas con hidden size 1280, atencion GQA con 10 cabezas de consulta y 5 de clave/valor, embeddings con pesos atados de 160.000 x 1280 y normalizacion RMSNorm pre-norm. El optimizador combina Muon para las matrices de pesos con AdamW para embeddings y normas. El contexto se amplia de forma progresiva (512 -> 1024 -> 2048) a medida que avanza el curriculo.

El pipeline de datos aplica filtros basados en reglas (pureza de escritura, boilerplate, repeticion, licencia), eliminacion de duplicados exactos y cercanos, evaluacion por un modelo profesor sobre una muestra (idioma, nivel educativo, calidad, correccion, coherencia), un clasificador de calidad aprendido sobre embeddings multilingues y estadisticas de texto, y deduplicacion semantica mediante clustering con umbral de similitud. La innovacion metodologica es que las fases cortas de consolidacion estilo instruccion forman parte del ciclo de entrenamiento, no una etapa separada al final.

Resultados del tokenizer en fertilidad (tokens por palabra; menor es mejor) sobre 32 benchmarks publicos y 46 celdas benchmark-idioma (FLORES-200, Belebele, XNLI, XQuAD, WikiANN, MASSIVE, XCOPA, MILU, Samanantar, MMLU, ARC, HellaSwag, TriviaQA, GSM8K, MATH, HumanEval, MBPP, MultiPL-E, BigCodeBench, CRUXEval, DS-1000 y otros; se excluyo Sangraha por solapamiento con el texto de entrenamiento):

| Familia | Propio | Gemma | Qwen4-35B | Meta Muse | Llama-3.2 | Qwen3 |
|---|---|---|---|---|---|---|
| Tamil | **1.50** | 2.32 | 4.00 | 5.59 | 11.28 | 9.21 |
| Hindi | **1.25** | 1.42 | 2.20 | 1.77 | 2.65 | 4.60 |
| Ingles | **1.19** | 1.26 | 1.28 | 1.24 | 1.25 | 1.28 |
| Codigo | **2.23** | 2.78 | 2.59 | 2.40 | 2.37 | 2.45 |
| Matematicas | **1.95** | 2.28 | 2.30 | 2.03 | 2.08 | 2.26 |

Segun el autor, el tokenizer obtiene la mejor fertilidad en 41 de las 46 celdas; las cinco donde no lidera son enunciados cortos en ingles, matematicas con muchas cifras (otros tokenizadores agrupan digitos de tres en tres; este mantiene digitos individuales, lo que segun el autor favorece el aprendizaje aritmetico) y dos benchmarks de codigo (MBPP, DS-1000). En tamil, la media sobre 7 benchmarks independientes da fertilidad 1.50 y 5.64 caracteres por token, frente a IndicBERT v2 (1.63), MuRIL (1.70), BLOOM (2.03), Tamil-Llama (2.15), Sarvam-1 (2.21), Gemma (2.32), Param-1 (3.39) y Qwen4-35B (4.00). El autor advierte que la fertilidad mide solo eficiencia, no calidad del modelo.

## Capacidades

- Generacion de texto en tamil, hindi e ingles.
- Razonamiento, codigo y matematicas como areas de soporte de primera clase segun el diseno del curriculo.
- Tokenizacion eficiente de 10 lenguajes de programacion y contenido matematico.
- Fases de consolidacion estilo instruccion integradas en el ciclo de entrenamiento (segun el diseno).
- No disponible: soporte de tool calling, function calling, agentes, modo thinking, vision o audio (sin pesos ni documentacion al respecto).
- Cualquier capacidad multilingue fuera de ta/hi/en: no disponible.

## Casos de uso

- Tokenizacion de corpus en tamil e hindi para entrenamiento o analisis: el tokenizer reduce la fertilidad a 1.50 y 1.25 tokens por palabra, lo que abarata el coste de preprocesado y entrenamiento frente a tokenizers multilingues genericos. Relevante ahora aunque no haya pesos, porque el tokenizer es el componente con resultados publicados.
- Clasificacion y filtrado de calidad de datos multilingues: el propio proyecto describe un clasificador de calidad sobre embeddings multilingues que puede reutilizarse en pipelines de curación de datasets en ta/hi/en.
- Evaluacion comparativa de tokenizers: las cifras de fertilidad sobre 46 celdas sirven de referencia a investigadores que elijan tokenizer para modelos pequenos en lenguas indias.
- Formacion de modelos pequenos en entornos con recursos limitados: un modelo de 650-700M con contexto de 2048 tokens en cuantizacion de bajos bits podria desplegarse en GPU de consumo para asistentes en idioma local cuando se publiquen los pesos.
- Educacion bilingue y contenido educativo graduado: la metodologia de curriculo por niveles es aplicable a generacion y evaluacion de material de primaria a universitario en ta/hi/en.
- Investigacion en optimizacion (Muon + AdamW): la configuracion documentada es un caso de estudio para entrenamiento de modelos pequenos con Muon.
- Advertencia: al no existir pesos publicados, ningun caso de uso de inferencia es operativo en la fecha de esta ficha; las aplicaciones descritas son las previstas por el diseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo existen resultados del tokenizer (fertilidad), que se incluyen arriba. No hay cifras de MMLU, HumanEval, GSM8K ni de otros benchmarks para el modelo, porque no hay pesos liberados.

## Requisitos de hardware

- VRAM estimada: no disponible para inferencia (sin pesos publicados). Como referencia aritmetica no oficial, un modelo de 650-700M en fp16 requiere del orden de 1,3-1,4 GB solo de pesos; en cuantizacion de 4 bits bajaria a menos de 1 GB, pero es una estimacion, no un dato del autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado (sin pesos publicados).
- Opciones de despliegue: no disponible. El proyecto no documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota adicional: el diseno indica contexto progresivo maximo de 2048 tokens, lo que limita la memoria de KV cache en despliegue.

## Comparativa con modelos similares

No hay resultados de benchmark de modelo que permitan comparar rendimiento. A titulo de contexto se recogen los modelos que el propio autor usa como referencia para el tokenizer.

| Modelo | Tipo/rol en la comparativa | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|
| Innosynth Trilingual SLM | Modelo pequeno ta/hi/en (650-700M) en desarrollo | 160k | No disponible | Solo arquitectura y tokenizer |
| Gemma | Referencia de tokenizer | 262k (tamil) | No disponible en la fuente | Modelo publicado |
| Llama-3.2 | Referencia de tokenizer | No disponible | No disponible en la fuente | Modelo publicado |
| Qwen3 / Qwen4-35B | Referencia de tokenizer | 248k (Qwen4-35B) | No disponible en la fuente | Modelo publicado |
| IndicBERT v2, MuRIL, Sarvam-1, Tamil-Llama | Referencias de tokenizer en tamil | 250k / 197k / 68k / 47k | No disponible en la fuente | Modelos publicados |

La unica comparativa cuantitativa disponible es la fertilidad en tamil: Innosynth 1.50 frente a Gemma 2.32, Qwen4-35B 4.00 y Llama-3.2 11.28. No hay comparativa de calidad de modelo.

## Limitaciones y advertencias

- El estado del proyecto es "en desarrollo": no hay pesos, por lo que el modelo no puede evaluarse ni usarse.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion; hasta que se publique una, deben tratarse los materiales como sin derechos claros.
- La fertilidad no mide calidad del modelo; los resultados del tokenizer no deben extrapolarse a rendimiento.
- El tokenizer obtiene peor fertilidad en digit-heavy maths y en dos benchmarks de codigo (MBPP, DS-1000) que algunos competidores; el autor justifica el caso aritmetico, pero es un caveat para cargas numericas.
- Contexto maximo de 2048 tokens: insuficiente para tareas de documentos largos, agentes con historial extenso o repositorios grandes.
- No hay informacion sobre sesgos, tasa de alucinacion, datos de RLHF/DPO, idiomas fuera de ta/hi/en ni evaluaciones de seguridad.
- El pipeline de datos excluye Sangraha por solapamiento; el resto de garantias de no contaminacion no esta documentado en detalle.
- Las cifras de parametros y capas son configuracones planificadas ("26-28 capas"), no finales; pueden cambiar antes del lanzamiento.

## Enlaces

- Hugging Face: https://huggingface.co/innosynth-labs/trilingual-slm-architecture
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
