# DrMaxHealth/MIA-2

## Resumen

MIA 2.0 (Medical Intelligent Agent) es un sistema de razonamiento clinico desarrollado por Dr.MaxHealth (Hamburgo, Alemania), publicado el 17 de diciembre de 2026 como release de investigacion. Su proposito declarado es ayudar a los clinicos a contrastar su razonamiento con evidencia medica, evaluando como responde a preguntas de profesionales sanitarios, como resuelve preguntas de examenes de medicina y como revisa un juicio cuando aparece nueva evidencia.

El sistema se construye sobre el modelo base Inkling 2 Small, pero los resultados publicados describen el sistema completo de Dr.MaxHealth, incluido su arnes de razonamiento clinico propietario. El repositorio de Hugging Face no contiene pesos, codigo ni arnes: solo la model card y las figuras de evaluacion, que permanecen privados. Esto supone una limitacion fundamental para cualquier uso practico: el modelo no es descargable ni ejecutable a partir de este release.

Su relevancia actual radica en la evaluacion externa: HealthBenchAI audito los artefactos originales y recalculo de forma independiente los resultados de HealthBench Professional y MedQA-English, situando al sistema en el puesto 4 de 12 y 2 de 9 en sus respectivas tablas clasificatorias a 19 de diciembre de 2026. No obstante, se trata de una release de investigacion y evaluacion, no de un producto clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Inkling 2 Small; arquitectura del base no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio solo contiene model card y figuras; los pesos son privados) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling 2 Small ni del arnes de razonamiento clinico. La model card indica unicamente que MIA 2.0 utiliza Inkling 2 Small como modelo base y que los resultados describen el sistema completo de Dr.MaxHealth, incluido su arnes de razonamiento clinico. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Tampoco se detallan innovaciones tecnicas concretas como decodificacion especulativa, atencion lineal u otros mecanismos. La unica innovacion documentada es de caracter metodologico: el sistema evalua de forma explicita la revision de un juicio clinico cuando llega nueva evidencia, mediante el benchmark SCTPublic (174 preguntas del conjunto publico de SCT-Bench).

## Capacidades

- Generacion de texto en ingles orientada a consultas clinicas de profesionales sanitarios.
- Razonamiento clinico evaluado con rubric criteria (1,135 criterios en HealthBench Professional, calificados por GPT-5.4).
- Resolucion de preguntas de examen medico de opcion multiple (MedQA-English, 1,273 preguntas).
- Revision de juicios clinicos ante nueva evidencia (SCTPublic, 174 preguntas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles documentado.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.

## Casos de uso

- Revision de razonamiento clinico: un profesional plantea una hipotesis diagnostica y el sistema contrasta su cadena de razonamiento con evidencia medica, devolviendo una evaluacion estructurada segun criterios de rubrica. Es el caso de uso principal declarado por el autor.
- Apoyo a la formacion medica: resolucion de preguntas tipo examen (MedQA-English) para practicar y comprobar el nivel de acierto en preguntas de opcion multiple. El sistema obtuvo 1,227 de 1,273 respuestas correctas en la evaluacion publicada.
- Evaluacion de la robustez de un juicio clinico: simulacion de escenarios en los que aparece nueva evidencia y el sistema debe revisar su valoracion inicial, midiendo la concordancia con un panel de expertos (SCTPublic).
- Investigacion en evaluacion de sistemas medicos: uso como objeto de estudio para metodologias de verificacion externa de artefactos y recalculado independiente de puntuaciones, como el llevado a cabo por HealthBenchAI.
- Analisis de calidad de respuestas clinicas: aplicacion de los criterios de rubrica de HealthBench Professional para auditar respuestas generadas por otros sistemas en conversaciones clinicas.
- Establecimiento de lineas base en investigacion sanitaria: comparacion de sistemas de razonamiento clinico frente a referencias como GPT-6.1 Sol, Claude Opus 5.5, Gemini 4 Argon y Kimi K3, con las cautelas de que los ajustes de evaluacion difieren entre sistemas.

## Benchmarks y rendimiento

Resultados originales de Dr.MaxHealth (una respuesta final por item, todos los items incluidos):

| Benchmark | Tamano de test | Metrica | MIA 2.0 | IC 95% |
|---|---:|---|---:|---:|
| HealthBench Professional | 525 conversaciones | Signed length-adjusted score | 60.77/100 | 56.69–64.84 (t de Student) |
| MedQA-English | 1,273 preguntas | Four-option accuracy | 96.39% | 95.21–97.28% |
| SCTPublic | 174 preguntas | Expert panel agreement | 79.00/100 | 74.27–83.89 |

Resultados verificados externamente por HealthBenchAI (auditoria publicada el 18 de diciembre de 2026):

| Benchmark | Puntuacion verificada | Metrica | Items evaluados | Posicion en leaderboard |
|---|---:|---|---:|---:|
| HealthBench Professional | 60.45/100 | Penalty-only length-adjusted score | 525 conversaciones | 4 de 12 |
| MedQA-English | 96.39% | Four-option accuracy | 1,227 de 1,273 correctas | 2 de 9 |

Notas sobre las metricas: la puntuacion original de HealthBench es 60.77/100 con ajuste de longitud firmado, que incluye un bonus por respuestas mas cortas; HealthBenchAI reporta 60.45/100 con ajuste solo de penalizacion. La puntuacion bruta original es 67.36/100. SCTPublic cubre 174 de las 750 preguntas de SCT-Bench, y esas preguntas publicas informaron el desarrollo; la puntuacion solo aplica al subconjunto publico y queda fuera de la verificacion externa. En SCTPublic, de 174 valoraciones, 112 recibieron credito completo, 52 parcial y 10 cero. La auditoria externa verifica los artefactos y los calculos de puntuacion, pero no incluye una nueva ejecucion del modelo ni del calificador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los pesos no se distribuyen y no se publica el tamano de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el repositorio solo contiene model card y figuras, sin pesos ni codigo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La model card incluye una comparativa grafica frente a GPT-6.1 Sol, Claude Opus 5.5, Gemini 4 Argon y Kimi K3 en HealthBench Professional, MedQA-English y SCTPublic, pero las puntuaciones de referencia provienen de Artificial Analysis y Medmarks y los ajustes de evaluacion difieren entre sistemas. No se dispone de los valores numericos concretos de esos modelos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIA 2.0 | no disponible | no disponible | 60.77/100 HealthBench Pro (original); 96.39% MedQA-EN; 79.00/100 SCTPublic | no disponible | Solo model card y figuras; pesos privados |
| GPT-6.1 Sol | no disponible | no disponible | figura comparativa sin valores numericos | no disponible | no disponible |
| Claude Opus 5.5 | no disponible | no disponible | figura comparativa sin valores numericos | no disponible | no disponible |
| Gemini 4 Argon | no disponible | no disponible | figura comparativa sin valores numericos | no disponible | no disponible |
| Kimi K3 | no disponible | no disponible | figura comparativa sin valores numericos | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmark no establecen seguridad clinica. La model card prohibe expresamente usar MIA 2.0 para diagnosticar, hacer triaje o tratar pacientes.
- El repositorio no contiene pesos, codigo ni el arnes de razonamiento clinico: no es posible reproducir, desplegar ni auditar el sistema a partir del release.
- La licencia no esta declarada, por lo que no se puede determinar si el uso comercial esta permitido.
- Solo se documenta soporte de ingles; no hay informacion sobre otros idiomas.
- SCTPublic cubre solo 174 de las 750 preguntas de SCT-Bench, que ademas informaron el desarrollo del modelo, y queda fuera de la verificacion externa: existe riesgo de sobreajuste al subconjunto publico.
- La puntuacion de HealthBench depende del ajuste de longitud aplicado (60.77 con ajuste firmado frente a 60.45 con ajuste solo de penalizacion), lo que introduce sensibilidad metodologica en la comparacion.
- La auditoria de HealthBenchAI verifica artefactos y calculos, pero no incluye una nueva ejecucion del modelo ni del calificador.
- Las comparativas con otros sistemas proceden de fuentes de terceros con ajustes de evaluacion distintos, por lo que no son estrictamente equivalentes.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion en contexto clinico ni comportamiento con contexto largo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DrMaxHealth/MIA-2
- Anuncio de release: https://drmaxhealth.de/updates/mia-2-medical-intelligent-agent/
- Informe tecnico: https://drmaxhealth.de/science/mia-2-technical-report/
- Seccion HealthBench Professional del informe: https://drmaxhealth.de/science/mia-2-technical-report/#healthbench-professional
- Seccion MedQA-English del informe: https://drmaxhealth.de/science/mia-2-technical-report/#medqa-english
- Seccion SCTPublic del informe: https://drmaxhealth.de/science/mia-2-technical-report/#sctpublic
- Informe de verificacion externa de HealthBenchAI: https://healthbenchai.com/research/mia-2-0-artifact-verification/
- Leaderboard HealthBench Professional: https://healthbenchai.com/benchmarks/professional/
- Leaderboard MedQA-English: https://healthbenchai.com/benchmarks/medqa/
- Analisis de Artificial Analysis sobre HealthBench Professional: https://artificialanalysis.ai/articles/healthbench-professional-health-conversations
- Medmarks (Sophont): https://sophont.med/blog/medmarks-fall-2026/
- Sitio de Dr.MaxHealth: https://drmaxhealth.de/
