# ggml-org/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma 2 E4B-it es un modelo multimodal de dominio médico desarrollado por Google, distribuido en formato GGUF por ggml-org para su uso con llama.cpp y llama.app. Se trata de la version cuantizada del modelo base `google/medgemma-2-E4B-it`, un transformer denso de tipo Gemma 4 con 7.518.069.290 parametros totales (4.5B efectivos) que acepta entradas de texto, imagen y audio, y produce salidas de texto. Su ventana de contexto alcanza los 128K tokens, lo que lo hace adecuado para historiales clinicos extensos, informes radiologicos o transcripciones de consulta.

El modelo resuelve el problema de desplegar un asistente medico multimodal en infraestructura modesta: gracias a las cuantizaciones Q8_0 (8 GB) y Q4_K_M (5.65 GB), puede ejecutarse en GPU de consumo y en CPU, manteniendo una divergencia KL muy baja respecto al BF16 original (0.0012 en Q8_0 y 0.0265 en Q4_K_M sobre wikitext-2). La arquitectura incorpora 42 capas, de las cuales 18 son de KV compartida, ademas de embeddings de entrada por capa, una innovacion que reduce el coste de atencion en contextos largos.

Es relevante ahora porque combina tres modalidades de entrada (texto, imagen, audio) en un unico modelo de 7.5B con licencia especifica para desarrolladores de salud, y porque su publicacion en GGUF por parte de ggml-org facilita la inferencia local sin depender de APIs en la nube, algo critico en entornos sanitarios con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Gemma 4, multimodal (texto, imagen, audio), 42 capas con 18 capas de KV compartida |
| Parametros totales | 7.518.069.290 (7.5B) |
| Parametros activos | 4.5B efectivos (no es MoE; el termino "E4B" hace referencia a los parametros efectivos) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M; mmproj en BF16 y Q8_0 para codificadores de vision y audio |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

MedGemma 2 E4B-it emplea una arquitectura transformer densa derivada de Gemma 4, con 42 capas, de las cuales 18 son de KV compartida, lo que reduce el coste de memoria y computo en la atencion al reutilizar claves y valores entre capas. Incorpora embeddings de entrada por capa (`inp_gate`, `proj`), un mecanismo que permite adaptar la representacion de entrada en cada nivel de la red. El modelo es multimodal: integra codificadores de vision y audio que se distribuyen como ficheros `mmproj` separados (992 MB en BF16, 560 MB en Q8_0), y genera texto como salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card del repositorio GGUF unicamente documenta el proceso de conversion y cuantizacion, no el entrenamiento original. La innovacion tecnica destacable en esta distribucion es la estrategia de cuantizacion de Q4_K_M: mantiene las proyecciones de atencion activas (`attn_`) y las proyecciones de embedding por capa (`inp_gate`, `proj`) en Q8_0, lo que reduce la divergencia KL 4.8 veces sin necesidad de imatrix. Las metricas de divergencia frente a BF16 sobre wikitext-2 (40 x 512 tokens) son 0.0012 para Q8_0 (98.7% mismo token top) y 0.0265 para Q4_K_M (92.9% mismo token top).

## Capacidades

- Generacion de texto en dominio medico: respuestas a preguntas clinicas, resumenes de historiales y explicaciones de conceptos medicos.
- Comprension de imagenes medicas: el codificador de vision permite procesar radiografias, dermatoscopias y otras imagenes clinicas como entrada.
- Comprension de audio: el codificador de audio admite transcripciones de consultas o dictados clinicos como entrada directa.
- Razonamiento multimodal: combinacion de texto, imagen y audio en una misma conversacion para tareas de diagnostico asistido.
- Conversacion multi-turno: pipeline `any-to-any` con soporte conversacional y contexto de hasta 128K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia radiologica: el modelo puede recibir una imagen de radiografia junto con el historial del paciente y generar un borrador de informe descriptivo, aprovechando el codificador de vision y el contexto de 128K tokens para incluir antecedentes clinicos extensos.
- Transcripcion y resumen de consultas: gracias al codificador de audio, se puede alimentar la grabacion de una consulta y obtener un resumen estructurado con hallazgos, diagnosticos diferenciales y plan de seguimiento, sin necesidad de un pipeline separado de ASR.
- Atencion al paciente automatizada: conversaciones multi-turno con contexto largo permiten gestionar triajes, preguntas frecuentes sobre medicacion y seguimiento postoperatorio, manteniendo el historial completo dentro de la ventana de 128K.
- Formacion medica: generacion de casos clinicos, preguntas de autoevaluacion y explicaciones razonadas a partir de imagenes y textos de referencia, desplegable en local para evitar filtraciones de material docente.
- Apoyo a la codificacion clinica: extraccion de diagnosticos y procedimientos de notas clinicas o informes para asignar codigos CIE-10, usando el contexto largo para procesar documentos completos de una sola pasada.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp o llama.app (por ejemplo, `llama serve -hf ggml-org/medgemma-2-E4B-it-GGUF:Q8_0`), los datos de pacientes no salen de la infraestructura del hospital, cumpliendo requisitos de confidencialidad.
- Investigacion clinica: analisis de cohortes documentales con imagenes y texto asociado, resumiendo hallazgos y extrayendo variables de interes de forma reproducible en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la divergencia KL frente a BF16 sobre wikitext-2:

| Cuantizacion | Tamano | Divergencia KL | Mismo token top |
|---|---|---|---|
| BF16 | 15.1 GB | referencia | referencia |
| Q8_0 | 8.00 GB | 0.0012 | 98.7% |
| Q4_K_M | 5.65 GB | 0.0265 | 92.9% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15.1 GB en BF16, 8.0 GB en Q8_0 y 5.65 GB en Q4_K_M para los pesos del modelo de lenguaje; anadir 992 MB (BF16) o 560 MB (Q8_0) para el fichero `mmproj` de vision y audio.
- GPU recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 o Q8_0 con margen; RTX 3090, RTX 4080 o RTX 4070 Ti para Q8_0 y Q4_K_M.
- Cabe en GPU de consumo: si, en Q4_K_M (5.65 GB) y Q8_0 (8.0 GB) en tarjetas con 8-12 GB de VRAM; en CPU tambien es viable con Q4_K_M.
- Opciones de despliegue: llama.cpp y llama.app (comando documentado `llama serve -hf ggml-org/medgemma-2-E4B-it-GGUF:Q8_0`); al ser GGUF, es compatible con el ecosistema llama.cpp, aunque no se documenta soporte explicito de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| MedGemma 2 E4B-it (este) | 7.5B totales (4.5B efectivos) | 128K | texto, imagen, audio | health-ai-developer-foundations | GGUF, safetensors |
| Modelos medicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo medico, es previsible que herede sesgos de los datos clinicos de entrenamiento, pero no se documentan.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; en dominio medico, cualquier salida debe ser revisada por un profesional cualificado antes de su uso clinico.
- Limitaciones de contexto o idioma: el contexto es de 128K tokens, pero no se especifican los idiomas soportados ni su cobertura real.
- Restricciones de licencia: la licencia `health-ai-developer-foundations` es distinta de las licencias open source habituales; es necesario revisar los terminos en https://developers.google.com/health-ai-developer-foundations/terms antes de cualquier uso comercial o clinico.
- Caveat de produccion: el modelo es una conversion automatica mediante https://github.com/ggml-org/convert; conviene validar la calidad de las cuantizaciones en el caso de uso concreto antes de desplegar.
- El termino "E4B" no implica una arquitectura MoE: los 4.5B son parametros efectivos de un modelo denso, por lo que el coste de computo se aproxima al de un modelo de ese tamano, no al de un MoE de 7.5B.
- Uso clinico: no se documenta certificacion regulatoria ni validacion clinica en la informacion disponible; el modelo debe tratarse como herramienta de apoyo, no como dispositivo medico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Herramienta de conversion: https://github.com/ggml-org/convert
- Entorno de ejecucion: https://llama.app
