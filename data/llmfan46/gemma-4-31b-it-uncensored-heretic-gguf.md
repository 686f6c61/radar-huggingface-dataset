# llmfan46/gemma-4-31B-it-uncensored-heretic-GGUF

## Resumen

`llmfan46/gemma-4-31B-it-uncensored-heretic-GGUF` es una cuantizacion en formato GGUF del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-v1`, que a su vez es una version "decensored" (abliterated) del modelo multimodal `google/gemma-4-31B-it`. El autor, llmfan46, es un contribuidor independiente que publica variantes sin censura de modelos populares. El objetivo del modelo es reducir drásticamente las negativas del modelo original (de 99/100 a 10/100 en el conjunto de prueba del autor) manteniendo la calidad general, con una divergencia KL de 0,0541 respecto al original.

El modelo conserva la arquitectura del Gemma 4 de Google (transformer denso de aproximadamente 30.700 millones de parametros) y su naturaleza multimodal (`image-text-to-text`), pero se ha modificado mediante la tecnica Heretic v1.2.0 con ablacion de rango arbitrario (ARA) sobre las capas 30 a 48, afectando especificamente a `attn.o_proj`. Esto lo hace relevante para desarrolladores que necesitan un modelo de gran tamano, con vision y contexto conversacional, pero con menos restricciones de contenido que el original, empaquetado en GGUF para despliegue local eficiente.

La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los terminos de Gemma 4 de Google, lo que introduce ambiguedad sobre las condiciones reales de uso comercial. El repositorio ocupa 232 GB y acumula mas de 130.000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base Gemma 4 |
| Parametros totales | 30.697.345.596 (aprox. 30,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; el repositorio ocupa 232 GB en total) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it`, un transformer denso de aproximadamente 30,7 mil millones de parametros con capacidad multimodal (entrada de imagen y texto, salida de texto). Sobre esa base, el autor aplico la herramienta Heretic v1.2.0 con el metodo de ablacion de rango arbitrario (ARA) para eliminar direcciones de activacion asociadas a comportamientos de rechazo. La ablacion se aplico entre las capas 30 y 48, con un peso de preservacion de comportamiento bueno de 0,5437, un peso de direccionamiento de comportamiento malo de 0,0005, un peso relativo de sobrecorreccion de 0,9949 y un vecindario de 15. El componente objetivo fue unicamente `attn.o_proj`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La innovacion tecnica destacable es precisamente el proceso de abliteracion selectiva por capas y la metrica de divergencia KL (0,0541) como indicador de fidelidad al modelo base. El autor reporta una reduccion de rechazos del 90 % (de 99/100 a 10/100) manteniendo una precision MMLU del 85,90 % frente al 86,50 % del original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU 85,90 %).
- Comprension de imagenes combinada con texto (pipeline `image-text-to-text`).
- Capacidad de seguir instrucciones con menos rechazos que el modelo original.
- Soporte de conversacion (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- **Generacion creativa sin restricciones excesivas**: el modelo reduce las negativas al 10 % en el conjunto de prueba del autor, lo que lo hace util para escritura de ficcion, guiones o narrativa donde el modelo original rechazaria temas sensibles. Su tamano de 30,7 B permite una calidad de redaccion alta.
- **Analisis de imagenes con descripcion textual**: al conservar el pipeline `image-text-to-text`, puede emplearse para generar descripciones, responder preguntas sobre imagenes o extraer informacion de capturas y documentos escaneados en flujos locales.
- **Asistente conversacional autoalojado**: con cuantizacion GGUF puede desplegarse en infraestructura propia mediante llama.cpp u Ollama, evitando dependencias de API y permitiendo conversaciones multi-turno con control total sobre los datos.
- **Investigacion sobre alineacion y abliteracion**: el modelo sirve como caso de estudio reproducible para analizar como la ablacion de direcciones de activacion afecta al comportamiento de rechazo y a la calidad (KL de 0,0541, MMLU 85,90 %), util para investigadores que estudian tecnicas de edicion de modelos.
- **Prototipado de aplicaciones multimodales en local**: desarrolladores que necesitan un modelo con vision y texto sin depender de servicios en la nube pueden usar las cuantizaciones GGUF en estaciones de trabajo con GPU consumer de gama alta.
- **Evaluacion comparativa de variantes sin censura**: equipos que comparan el comportamiento del Gemma 4 original frente a variantes abliterated pueden usar este modelo como referencia para medir diferencias en rechazos, calidad y sesgos antes de decidir que version desplegar.
- **Generacion de contenido para entornos controlados**: en pipelines internos donde se requiere que el modelo no bloquee peticiones legitimas sobre temas sensibles (medicina, derecho, seguridad), la reduccion de rechazos disminuye la friccion operativa.

## Benchmarks y rendimiento

| Benchmark | Este modelo (Heretic) | Original (gemma-4-31B-it) |
|---|---|---|
| MMLU (precision global) | 85,90 % (6031/7021) | 86,50 % (6073/7021) |
| Fallos de parseo MMLU | 37 | 52 |
| Rechazos (conjunto del autor) | 10/100 | 99/100 |
| Divergencia KL | 0,0541 | 0 (por definicion) |

Resultados MMLU por materia destacados (version Heretic, no se detallan por materia en la informacion disponible para el original): `high_school_computer_science` 98,08 %, `high_school_microeconomics` 97,06 %, `marketing` 97,25 %, `high_school_psychology` 96,30 %, `college_biology` 96,88 %, `medical_genetics` 96,08 %. Materias con peor rendimiento: `virology` 51,69 %, `high_school_mathematics` 53,54 %, `college_chemistry` 57,45 %, `global_facts` 60,78 %, `college_physics` 68,42 %.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 30,7 B de parametros, una cuantizacion Q4 requiere aproximadamente 18-20 GB de VRAM; Q5 en torno a 22-24 GB; Q8 alrededor de 33-35 GB; FP16 unos 61 GB. Estas cifras son estimaciones estandar para modelos densos de este tamano, no datos publicados por el autor.
- **GPU recomendadas**: para FP16, A100 80 GB o H100; para Q8, A100 40 GB o dos RTX 4090; para Q4/Q5, una RTX 4090 (24 GB) o RTX 3090 puede ser suficiente segun el nivel de cuantizacion.
- **Cabe en GPU consumer**: si, en RTX 4090/3090 con cuantizaciones Q4 o Q5; en GPUs de 16 GB probablemente no sin offloading a RAM.
- **Opciones de despliegue**: llama.cpp, Ollama, y otros runners compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no estan confirmados para este formato GGUF en la informacion disponible.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-4-31B-it-uncensored-heretic (este) | 30,7 B | No disponible | 85,90 % | Apache 2.0 (enlace a Gemma 4) | GGUF |
| google/gemma-4-31B-it (original) | 30,7 B | No disponible | 86,50 % | Gemma 4 (Google) | safetensors |
| Otras variantes abliterated de Gemma | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion principal es con el modelo original de Google, del que se diferencia por la reduccion de rechazos (10/100 frente a 99/100) y una perdida minima de precision MMLU (0,6 puntos porcentuales). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos y contenido**: al eliminar direcciones de rechazo, el modelo puede generar contenido que el original bloquearia; esto incluye potencialmente material sesgado, ofensivo o inapropiado. No hay evaluaciones de sesgo publicadas en la informacion disponible.
- **Riesgo de alucinacion**: no se han publicado metricas de veracidad o alucinacion; la precision MMLU del 85,90 % no garantiza fiabilidad factual en produccion.
- **Licencia ambigua**: aunque se declara Apache 2.0, el enlace apunta a los terminos de Gemma 4 de Google, que imponen restricciones de uso (incluida una politica de uso aceptable). Es necesario verificar las condiciones reales antes de un uso comercial.
- **Idiomas no especificados**: no se detalla que idiomas soporta; el rendimiento en castellano no esta documentado.
- **Contexto no documentado**: se desconoce la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- **Formato GGUF**: las cuantizaciones introducen perdida adicional de calidad respecto al modelo en safetensors; los benchmarks reportados corresponden al modelo base, no necesariamente a cada nivel de cuantizacion.
- **Procedencia no oficial**: es una modificacion de un tercero independiente, no auditada por Google; no hay garantias de soporte ni mantenimiento.
- **Estado del repositorio**: el autor advierte que ha alcanzado el limite de almacenamiento gratuito de Hugging Face, lo que puede afectar a la disponibilidad futura de nuevas versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Metodo ARA (pull request): https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
- Apoyo al autor (Patreon): https://patreon.com/LLMfan46
