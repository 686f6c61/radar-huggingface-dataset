# ArRENCEAI/9b_Chemistry_Expert

## Resumen

ArRENCE 9B Chemistry Expert es un ajuste fino (fine-tune) del modelo Qwen3.5-9B, desarrollado por ArRENCE AI, orientado especificamente a quimica en sus distintas ramas: analitica (espectroscopia, cromatografia, instrumentacion), organica (mecanismos y sintesis), inorganica y de coordinacion, fisicoquimica, ciencia de materiales, procedimientos de laboratorio y quimica aplicada. Es el segundo lanzamiento publico de especialista de ArRENCE AI, tras su modelo Linux Expert, y emplea el mismo pipeline repetible aplicado a un dominio tecnico distinto.

El modelo parte de una base de 8.953.803.264 parametros y conserva las caracteristicas de velocidad, huella de memoria y contexto largo de Qwen3.5-9B. Se distribuye en formato GGUF (cuantizaciones Q4_K_M y Q5_K_M) pensado para ejecucion local en LM Studio, llama.cpp, Ollama y otras aplicaciones de escritorio, de modo que las consultas no salen del equipo del usuario.

Su relevancia actual reside en que el autor reporta mejoras medibles frente al modelo base: entre un 32% y un 35% menos de errores factuales segun dos jueces automaticos independientes, una mejora de +4,4 puntos porcentuales en exact match sobre siete ramas cientificas de ChemBench (p = 0,0016) y una reduccion del 76,8% en tokens generados, con lo que responde mas correctamente en menos tiempo y con menos truncamientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf; compatible con llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer Qwen3.5-9B, del que hereda la arquitectura, el tokenizador y las capacidades de contexto largo. No se detalla en la informacion disponible la composicion exacta del dataset de ajuste fino, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; la model card solo indica que se construyo con el mismo pipeline repetible usado para el especialista Linux previo y que las evaluaciones se hicieron sobre 300 preguntas de quimica abiertas reservadas (sin solapamiento con los datos de entrenamiento).

La innovacion destacable no esta en la arquitectura sino en el comportamiento inducido por el ajuste: el modelo responde de forma mucho mas concisa (573 palabras por respuesta frente a 867 del base, un 33,9% menos) manteniendo o superando la densidad de afirmaciones verificables, y practicamente elimina el desbordamiento del limite de tokens (0,17% de truncamientos frente al 17,8% del base) y los bucles de repeticion. Tambien conserva el soporte de tool calling, con un 94,0% en los casos simples de BFCL v3 frente al 93,5% del base.

## Capacidades

- Generacion de texto especializada en quimica: mecanismos organicos, sintesis, espectroscopia, cromatografia, quimica inorganica y de coordinacion, fisicoquimica y ciencia de materiales.
- Razonamiento factual sobre preguntas tipo ChemBench (respuesta exacta y con credito parcial) en ocho ramas principales, incluidas toxicidad y seguridad.
- Respuestas concisas y directas, con menor tendencia a la divagacion y a los bucles de repeticion.
- Soporte de tool calling / function calling: 94,0% en casos simples de BFCL v3 y 81,7% en casos de irrelevancia (declinar cuando ninguna herramienta encaja).
- Capacidad conversacional multi-turno (etiqueta conversational en el Hub).
- Ejecucion 100% local: las consultas no abandonan la maquina del usuario.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades de vision, audio o modo thinking explicito: no disponibles en la informacion proporcionada (las evaluaciones se hicieron con thinking desactivado).

## Casos de uso

- Asistencia en laboratorio de quimica analitica: interpretacion de resultados de espectroscopia y cromatografia, seleccion de tecnicas e instrumentacion y resolucion de dudas sobre procedimientos, con respuestas breves y verificables que reducen el tiempo de lectura.
- Apoyo a la sintesis organica: propuesta y explicacion de mecanismos de reaccion y rutas sinteticas, aprovechando la mejora de +8,2 puntos porcentuales en la rama de quimica organica de ChemBench.
- Consulta de seguridad y toxicidad quimica: el modelo cubre la rama de Toxicidad y Seguridad de ChemBench, aunque con un rendimiento 2,7 puntos inferior al base, por lo que conviene usarlo como apoyo y no como unica fuente.
- Formacion y docencia: generacion de explicaciones concisas de conceptos de fisicoquimica, inorganica y materiales para estudiantes, con la ventaja de respuestas densas y sin divagacion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con GGUF sobre llama.cpp, LM Studio u Ollama, es adecuado para laboratorios o empresas que no pueden enviar datos quimicos confidenciales a la nube.
- Integracion como agente con herramientas: gracias al soporte de function calling (94,0% en BFCL simple), puede conectarse a calculadoras, bases de datos de compuestos o sistemas LIMS para flujos multi-paso.
- Procesamiento por lotes de preguntas quimicas: con 113 tokens medios por respuesta y tiempos de 30 minutos para 1.785 preguntas en una RTX 3060, es viable para clasificar o responder grandes volumenes de consultas en una GPU de consumo.

## Benchmarks y rendimiento

| Benchmark | ArRENCE 9B Chemistry Expert | Qwen3.5-9B (base) | Diferencia |
|---|---|---|---|
| Errores factuales por 100 afirmaciones (juez GLM-5.3-Flash) | 4,43 | 6,51 | -32,0% (p = 6,7e-11) |
| Errores factuales por 100 afirmaciones (juez DeepSeek-V4.1-Flash) | 4,60 | 7,03 | -34,5% (p = 3,3e-12) |
| Respuestas totalmente libres de errores (juez 1 / juez 2) | 51,9% / 35,4% | 35,5% / 15,4% | +16,4 pp / +20,0 pp |
| Palabras por respuesta | 573 | 867 | -33,9% |
| ChemBench, 7 ramas cientificas (1.110 preguntas), exact match | 71,4% | 66,9% | +4,4 pp (p = 0,0016) |
| ChemBench, 7 ramas cientificas, credito parcial | 76,1% | 70,8% | +5,3 pp (p = 0,000036) |
| ChemBench, Quimica Organica (429 preguntas) | 72,0% | 63,9% | +8,2 pp (p = 0,0006) |
| ChemBench, 8 ramas combinadas (1.785 preguntas), credito parcial | 70,2% | 67,5% | +2,65 pp (p = 0,0061) |
| ChemBench, 8 ramas combinadas, exact match | 57,4% | 55,7% | +1,74 pp (p = 0,100) |
| ChemBench, subconjunto human_wo_tool (115 preguntas), exact | 69,6% | 64,3% | +5,3 pp |
| Tokens medios por respuesta en ChemBench | 113 | 488 | -76,8% |
| Truncamientos por limite de tokens | 0,17% (3/1.785) | 17,8% (317/1.785) | p < 1e-94 |
| Respuestas sin formato valido | 0,50% (9/1.785) | 8,6% (153/1.785) | no disponible |
| BFCL v3, casos simples | 94,0% (376/400) | 93,5% (374/400) | +0,5 pp |
| BFCL v3, irrelevancia | 81,7% (196/240) | 84,6% (203/240) | -2,9 pp |

Las ramas donde el modelo base supera al ajustado son Toxicidad y Seguridad (-2,7 pp) y Technical (-10,0 pp). Tiempo total de evaluacion en una RTX 3060: 30 minutos para el ajustado frente a 104 minutos para el base.

## Requisitos de hardware

- VRAM estimada: con Q4_K_M, aproximadamente 5,5-6 GB; con Q5_K_M, aproximadamente 6,5-7 GB (estimacion a partir de los 9B parametros; el autor no publica cifras exactas).
- GPU recomendadas: RTX 3060 (usada por el autor en las evaluaciones), RTX 4060 Ti, RTX 4070, RTX 4090; en el ambito profesional, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM usando Q4_K_M; con 12 GB o mas se puede usar Q5_K_M con contexto amplio.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: en la evaluacion del autor, 1.785 preguntas en 30 minutos en una RTX 3060 (unas 59 preguntas por minuto) con 113 tokens medios por respuesta; no se publican cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArRENCE 9B Chemistry Expert | 8,95B | no disponible | Quimica (fine-tune) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B | 9B aprox. | no disponible | Proposito general | no disponible | Hugging Face (modelo base) |
| ArRENCE 9B Linux Expert | 9B aprox. | no disponible | Linux (fine-tune) | Apache 2.0 | GGUF en Hugging Face |

Frente a Qwen3.5-9B, el ajuste reduce errores factuales entre un 32% y un 35% y mejora el exact match en ChemBench en +4,4 puntos, a costa de un rendimiento inferior en las ramas Toxicity & Safety y Technical. Frente al ArRENCE 9B Linux Expert, comparte base, pipeline y licencia, pero cubre un dominio distinto. No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta validado.
- Sesgos: no se documentan sesgos especificos, pero al ser un fine-tune de un modelo general puede heredar los del base.
- Alucinacion: aunque reduce errores factuales un 32-35% frente al base, sigue produciendo afirmaciones erroneas; no debe usarse como unica fuente en decisiones de seguridad quimica o toxicologia, rama en la que rinde por debajo del base.
- Cobertura desigual: la rama Technical queda 10,0 puntos por debajo del base y Toxicidad y Seguridad 2,7 puntos por debajo.
- Tool calling: en casos de irrelevancia (declinar cuando no procede usar herramienta) rinde un 2,9% peor que el base, lo que puede provocar llamadas innecesarias en agentes.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento, no detalladas.
- Formato: solo se distribuyen pesos GGUF; no hay safetensors publicados, lo que limita el reentrenamiento o la inspeccion de pesos.
- Datos de evaluacion: los benchmarks son autoevaluados por el autor con jueces automaticos, no verificados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArRENCEAI/9b_Chemistry_Expert
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- ArRENCE 9B Linux Expert: https://huggingface.co/ArRENCEAI/9b_Linux_Expert
- Sitio web de ArRENCE AI: https://arrenceai.com
- X (Twitter): https://x.com/ArRENCEAI
- Facebook: https://www.facebook.com/arrenceai
- YouTube: https://www.youtube.com/@ArRENCEAI
- Dataset ChemBench: https://huggingface.co/datasets/jablonkagroup/ChemBench
- Berkeley Function Calling Leaderboard (BFCL v3): https://gorilla.cs.berkeley.edu/leaderboard.html
- LM Studio: https://lmstudio.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
