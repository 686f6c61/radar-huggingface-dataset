# DrMaxHealth/MIA-2

## Resumen

MIA 2.0 (Medical Intelligent Agent) es un sistema de razonamiento clínico desarrollado por Dr.MaxHealth (Hamburgo, Alemania) y publicado el 17 de diciembre de 2026 como release de investigación. El sistema se construye sobre el modelo base Inkling 2 Small y añade un componente propietario denominado clinical reasoning harness, orientado a que clínicos contrasten su razonamiento con evidencia médica.

El modelo resuelve tres tareas evaluadas explícitamente: responder preguntas de clínicos (HealthBench Professional), resolver preguntas de examen médico (MedQA-English) y revisar un juicio clínico cuando llega evidencia nueva (SCTPublic). Los resultados publicados describen el sistema completo, no el modelo base por separado, y sitúan la precisión en MedQA-English en 96,39 % (1.227 de 1.273 preguntas correctas).

Es relevante ahora porque propone una evaluación centrada en el razonamiento clínico verificable frente a evidencia, pero conviene señalar de entrada que el repositorio de Hugging Face contiene únicamente la model card y las figuras de evaluación: los pesos, el código y el harness de razonamiento clínico permanecen privados. No hay arquitectura, tamaño ni contexto publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el sistema usa Inkling 2 Small como modelo base; arquitectura de este no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no contiene pesos; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna de MIA 2.0. La model card indica unicamente que el sistema se apoya en Inkling 2 Small como modelo base y que los resultados reportados corresponden al sistema completo de Dr.MaxHealth, incluido su clinical reasoning harness. No se detalla si el harness es un pipeline de prompting, un modulo de recuperacion, un verificador o una combinacion de estos.

Tampoco se especifican datos de entrenamiento: numero de tokens, composicion del corpus, tecnicas de ajuste (SFT, RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion metodologica disponible se refiere a la evaluacion: se puntuo una respuesta final por item, se incluyeron todos los items de las tres evaluaciones completadas y HealthBench Professional se califico con GPT-5.4 contra 1.135 criterios de rubrica. El technical report enlazado por el autor es la fuente indicada para el detalle, pero su contenido no esta recogido en la informacion disponible.

## Capacidades

- Razonamiento clinico y respuesta a preguntas de profesionales sanitarios, evaluado en HealthBench Professional con puntuacion ajustada por longitud de 60,77/100 (IC 95 %: 56,69-64,84) y puntuacion bruta media de 67,36/100 antes del ajuste.
- Resolucion de preguntas de examen medico de opcion multiple en ingles: 96,39 % de acierto en MedQA-English (IC 95 %: 95,21-97,28 %).
- Revision de juicios clinicos ante evidencia nueva (tarea de script concordance): 79,00/100 de acuerdo con panel de expertos en SCTPublic (IC 95 %: 74,27-83,89), con 112 valoraciones con credito completo, 52 parcial y 10 con cero sobre 174.
- Idiomas: solo ingles segun los metadatos del repositorio.
- Soporte de tool calling, function calling, agentes multi-paso, vision, audio, modo de pensamiento o generacion de codigo: no disponible en la informacion proporcionada.

## Casos de uso

- Revision de razonamiento clinico en consulta: un clinico plantea su hipotesis y el sistema la contrasta con evidencia; el harness de razonamiento clinico esta disenado precisamente para esta tarea, segun la descripcion del autor.
- Formacion medica y preparacion de examenes: el rendimiento de 96,39 % en MedQA-English lo hace util como banco de preguntas comentadas para estudiantes, siempre en modo investigacion y no como sustituto de evaluacion formal.
- Evaluacion de concordancia entre evaluadores: la tarea SCTPublic mide el acuerdo con un panel experto cuando cambia la evidencia, lo que permite usar el sistema como segundo evaluador en estudios de fiabilidad interjueces.
- Investigacion en razonamiento clinico: el sistema sirve como linea base reproducible para comparar metodos de revision de juicios bajo evidencia nueva.
- Auditoria de respuestas medicas generadas: con una puntuacion rubricada de 60,77/100 en HealthBench Professional, puede emplearse para senalar respuestas de baja calidad en conjuntos de datos clinicos antes de revision humana.
- Prototipado de asistentes de documentacion clinica en entorno de laboratorio: el modelo base y el harness permiten experimentar con flujos de pregunta-respuesta en ingles, con la advertencia de que el acceso a pesos y codigo requiere colaboracion con Dr.MaxHealth.

## Benchmarks y rendimiento

| Benchmark | Tamano de test | Metrica | MIA 2.0 | IC 95 % |
|---|---:|---|---:|---:|
| HealthBench Professional | 525 conversaciones | Puntuacion ajustada por longitud | 60,77/100 | 56,69-64,84 |
| MedQA-English | 1.273 preguntas | Precision en cuatro opciones | 96,39 % | 95,21-97,28 % |
| SCTPublic | 174 preguntas | Acuerdo con panel experto | 79,00/100 | 74,27-83,89 |

Notas de lectura de los resultados:

- HealthBench Professional: puntuacion bruta media de 67,36/100 antes del ajuste por longitud; calificada con GPT-5.4 contra 1.135 criterios de rubrica.
- MedQA-English: 1.227 aciertos de 1.273 preguntas.
- SCTPublic: subconjunto publico de 174 de las 750 preguntas de SCT-Bench; estas preguntas publicas influyeron en el desarrollo, por lo que la puntuacion solo aplica a ese subconjunto.
- La model card indica que las puntuaciones de referencia de GPT-6.1 Sol, Claude Opus 5.5, Gemini 4 Argon y Kimi K3 provienen de Artificial Analysis y Medmarks, y advierte que los ajustes de evaluacion difieren entre sistemas. No se incluyen esos valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no publicarse el tamano del modelo base ni los pesos, no es posible estimar requisitos.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el repositorio no contiene pesos ni codigo, y el acceso requiere contacto con Dr.MaxHealth para colaboraciones de investigacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIA 2.0 | No disponible | No disponible | MedQA-English 96,39 %; HealthBench Professional 60,77/100; SCTPublic 79,00/100 | No disponible | Solo model card y figuras; pesos privados |
| GPT-6.1 Sol | No disponible | No disponible | Citado como referencia por el autor; valores no incluidos en la informacion disponible | Propietaria | API comercial |
| Claude Opus 5.5 | No disponible | No disponible | Citado como referencia por el autor; valores no incluidos en la informacion disponible | Propietaria | API comercial |
| Gemini 4 Argon | No disponible | No disponible | Citado como referencia por el autor; valores no incluidos en la informacion disponible | Propietaria | API comercial |
| Kimi K3 | No disponible | No disponible | Citado como referencia por el autor; valores no incluidos en la informacion disponible | No disponible | No disponible |

La comparacion no es estrictamente equivalente: MIA 2.0 es un sistema con harness propio evaluado con su propia metodologia, mientras que las referencias provienen de agregadores externos (Artificial Analysis y Medmarks) con ajustes de evaluacion distintos, segun advierte la propia model card. No se dispone de datos de parametros, contexto ni licencia de ninguno de los sistemas comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Release de investigacion: la model card indica explicitamente que los resultados de benchmark no establecen seguridad clinica y que no debe usarse para diagnosticar, triar ni tratar pacientes.
- Pesos privados: el repositorio contiene solo la model card y las figuras de evaluacion; no hay pesos, codigo ni harness, por lo que no es reproducible ni desplegable sin acuerdo con Dr.MaxHealth.
- Contaminacion del benchmark: SCTPublic cubre 174 de las 750 preguntas de SCT-Bench y esas preguntas publicas informaron el desarrollo; la puntuacion de 79,00/100 no es extrapolable al conjunto completo.
- Evaluacion por modelo juez: HealthBench Professional se califico con GPT-5.4 contra rubricas, lo que introduce dependencia del juez y de sus sesgos.
- Ajuste por longitud: la puntuacion principal de HealthBench Professional es la ajustada (60,77/100) frente a la bruta (67,36/100); conviene no mezclar ambas cifras en comparaciones.
- Idioma: solo ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Sin datos de arquitectura, tamano, contexto ni licencia: no es posible evaluar coste de inferencia, requisitos de hardware ni restricciones legales de uso comercial.
- Sesgos y alucinacion: no se ha publicado informacion especifica sobre sesgos conocidos ni tasas de alucinacion; en un dominio clinico esto debe tratarse como riesgo no cuantificado.
- Intervalos de confianza amplios en SCTPublic (74,27-83,89) con solo 174 items, lo que limita la precision de la estimacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DrMaxHealth/MIA-2
- Anuncio de release: https://drmaxhealth.de/updates/mia-2-medical-intelligent-agent/
- Technical report: https://drmaxhealth.de/science/mia-2-technical-report/
- Seccion HealthBench Professional del informe: https://drmaxhealth.de/science/mia-2-technical-report/#healthbench-professional
- Seccion MedQA-English del informe: https://drmaxhealth.de/science/mia-2-technical-report/#medqa-english
- Seccion SCTPublic del informe: https://drmaxhealth.de/science/mia-2-technical-report/#sctpublic
- Sitio del autor: https://drmaxhealth.de/
- Referencia externa de puntuaciones (Artificial Analysis): https://artificialanalysis.ai/articles/healthbench-professional-health-conversations
- Referencia externa de puntuaciones (Medmarks): https://sophont.med/blog/medmarks-fall-2026/
