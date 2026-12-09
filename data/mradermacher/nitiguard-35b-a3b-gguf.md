# mradermacher/NitiGuard-35B-A3B-GGUF

## Resumen

NitiGuard-35B-A3B es un modelo de lenguaje especializado en seguridad y cumplimiento normativo (guardrail), desarrollado por akhilvarsh y cuantizado por mradermacher. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), lo que le permite ofrecer una capacidad de razonamiento propia de un modelo de 35B con un coste computacional de inferencia mucho menor. Su proposito principal es actuar como filtro de seguridad: detectar prompt injection, contenido danino y violaciones de politicas, y verificar cumplimiento normativo en entornos de produccion.

El modelo ha sido afinado mediante SFT y DPO sobre los datasets NitiCorpus y NitiBench-50, y cubre 50 idiomas, incluido el castellano. Esta publicado bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales.

Esta ficha corresponde concretamente a la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo con llama.cpp y herramientas compatibles en hardware de consumo, ofreciendo 11 niveles de cuantizacion desde Q2_K (13 GB) hasta Q8_0 (37 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | ~3 B (sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | 50 idiomas, entre ellos es, en, fr, de, pt, it, ca, zh, ja, ar, hi, ru (lista completa en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base akhilvarsh/NitiGuard-35B-A3B emplea una arquitectura Mixture of Experts con 34,66 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El entrenamiento combina SFT (supervised fine-tuning) y DPO (direct preference optimization) sobre dos datasets propios: NitiCorpus, presumiblemente el corpus de entrenamiento, y NitiBench-50, un conjunto de evaluacion de 50 casos orientado a medir el rendimiento en tareas de guardrail. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La especializacion del modelo se orienta a tres ejes declarados en sus etiquetas: deteccion de prompt injection, cumplimiento normativo (regulatory-compliance) y seguridad multilingue. La version aqui descrita es una cuantizacion estatica generada por mradermacher con llama.cpp; no se han publicado (por este autor) cuantizaciones ponderadas o con imatrix en el momento de la publicacion.

## Capacidades

- Clasificacion y filtrado de seguridad: identificacion de contenido danino, toxico o no conforme a politicas.
- Deteccion de prompt injection y jailbreak en entradas de usuario.
- Verificacion de cumplimiento normativo en textos y flujos de trabajo.
- Generacion de texto conversacional (etiqueta conversational en el repo).
- Capacidades multilingues en 50 idiomas, con soporte nativo de castellano.
- Afinado mediante DPO, orientado a preferencias de comportamiento seguro.
- Compatibilidad con vLLM y endpoints compatibles (segun etiquetas del repo).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Filtrado de entrada en chatbots: el modelo se situa delante del LLM principal para clasificar mensajes de usuario y bloquear intentos de prompt injection antes de que lleguen al modelo generativo, aprovechando su entrenamiento especifico en esta tarea.
- Moderacion de contenido en plataformas UGC: clasificacion de comentarios, publicaciones y mensajes en multiples idiomas (50 soportados) para detectar toxicidad o contenido prohibido, con una sola pasada por el modelo MoE.
- Cumplimiento normativo en atencion al cliente: verificacion de que las respuestas generadas por otro sistema cumplen las politicas regulatorias de un sector (finanzas, salud, seguros) antes de enviarlas al cliente.
- Guardrail en pipelines de agentes: validacion intermedia de las acciones y salidas de un agente autonomo para evitar que ejecute pasos no permitidos o filtre informacion sensible.
- Moderacion multilingue en mercados internacionales: al cubrir 50 idiomas, permite un unico modelo de seguridad para operaciones en Europa, America, Asia y Africa, simplificando el despliegue.
- Evaluacion de seguridad en CI/CD: integracion del modelo en pipelines de pruebas para validar que nuevas versiones de prompts o aplicaciones no introducen vulnerabilidades de inyeccion.
- Analisis de documentos para compliance: revision de contratos o comunicaciones internas para marcar posibles incumplimientos normativos antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia NitiBench-50 como dataset de evaluacion, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero GGUF):
  - Q2_K: 13,0 GB
  - Q3_K_S: 15,3 GB
  - Q3_K_M: 16,9 GB
  - Q3_K_L: 18,2 GB
  - IQ4_XS: 19,0 GB
  - Q4_K_S: 20,0 GB
  - Q4_K_M: 21,3 GB
  - Q5_K_S: 24,1 GB
  - Q5_K_M: 24,8 GB
  - Q6_K: 28,6 GB
  - Q8_0: 37,0 GB
- GPU de consumo: las cuantizaciones Q2_K a Q4_K_M (13-21,3 GB) caben en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) y, las mas bajas, en tarjetas de 16 GB. Q5 y Q6 requieren 24-32 GB; Q8_0 requiere 40 GB o mas.
- GPU profesionales: A100 (40/80 GB), H100 (80 GB) y L40S admiten cualquier cuantizacion, incluida Q8_0.
- Despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base admite vLLM y endpoints compatibles (segun etiquetas).
- Latencia y throughput: no disponibles. Al ser MoE con ~3 B activos, se espera un throughput notablemente superior al de un modelo denso de 35 B, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel cualitativo, la propuesta se diferencia de los guardrails basados en clasificadores pequenos (tipo BERT) por su naturaleza generativa y multilingue, y de los LLM generalistas usados como filtro por su afinado especifico en prompt injection y compliance.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NitiGuard-35B-A3B (este) | 34,66 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas de guardrail especializado | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en tareas de seguridad no esta cuantificado de forma publica.
- El modelo es una cuantizacion GGUF: las versiones de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad de clasificacion, algo critico en tareas de seguridad donde los falsos negativos tienen coste alto.
- Riesgo de alucinacion inherente a los modelos generativos; no debe usarse como unica capa de seguridad en produccion.
- La longitud de contexto no esta documentada, lo que impide planificar su uso con entradas largas.
- Aunque cubre 50 idiomas, la calidad por idioma puede variar y no se han publicado evaluaciones desagregadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo.
- El modelo base es de terceros (akhilvarsh); la version GGUF solo ha sido cuantizada por mradermacher, que no es el autor original.
- No hay informacion sobre sesgos especificos ni sobre la composicion del corpus de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NitiGuard-35B-A3B-GGUF
- Modelo base: https://huggingface.co/akhilvarsh/NitiGuard-35B-A3B
- Dataset NitiCorpus: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Dataset NitiBench-50: https://huggingface.co/datasets/akhilvarsh/NitiBench-50
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#NitiGuard-35B-A3B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
