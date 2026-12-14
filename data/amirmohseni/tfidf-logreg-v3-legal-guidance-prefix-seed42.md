# AmirMohseni/tfidf-logreg-v3-legal-guidance-prefix-seed42

## Resumen

TF-IDF + logistic regression para detección de orientación jurídica con conciencia de prefijo (prefix-aware) es un clasificador de texto ligero publicado por Amirreza Mohseni (usuario AmirMohseni en Hugging Face) en el contexto del artículo "Legal Guidance in the Wild: How Users Seek Legal Help in Real-World LLM Conversations" (JURIX 2026). No es un modelo de lenguaje generativo ni un transformer: es un pipeline clásico de scikit-learn que combina características TF-IDF de palabras y de caracteres con una regresión logística, empaquetado en un artefacto joblib.

El problema que resuelve es acotado y específico: determinar si, en un prefijo acumulado de turnos de usuario de una conversación, ya ha aparecido orientación jurídica. Es decir, actúa como detector de onset (punto de aparición) sobre conversaciones reales extraídas de WildChat, y sirve como baseline de investigación para enrutamiento de conversaciones y análisis de comportamiento de usuarios que buscan ayuda legal mediante LLM.

Su relevancia es metodológica más que de rendimiento bruto: demuestra que un modelo disperso y lexical, con unas 4.865 muestras de prefijo de entrenamiento, puede alcanzar un macro-F1 ponderado por conversación de 0,8600 en validación silver y un macro-F1 de 0,826 sobre un conjunto gold de 200 conversaciones humanamente adjudicadas. Es, por tanto, una referencia barata y reproducible frente a la que comparar aproximaciones neuronales o basadas en LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: union de features TF-IDF (word 1-2 gramos + char_wb 3-5 gramos) y regresion logistica binaria con umbral calibrado |
| Parametros totales | No disponible (modelo lineal disperso; el numero de coeficientes depende del vocabulario TF-IDF ajustado, no se reporta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay ventana de atencion; se aplica sobre el texto del prefijo acumulado, sin limite documentado) |
| Tipos de cuantizacion | No disponible (no aplica; artefacto joblib en coma flotante) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | joblib (`tfidf_prefix_pipeline.joblib`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal sobre representacion dispersa. Las features combinan n-gramas de palabra (1,2) y n-gramas de caracteres `char_wb` (3,5) mediante TF-IDF, alimentando una regresion logistica binaria. La innovacion principal no esta en la arquitectura sino en la formulacion del problema: cada ejemplo es un prefijo acumulado de turnos de usuario, y los prefijos anteriores al `first_guidance_user_turn_id` se etiquetan como negativos mientras que el prefijo de onset y todos los posteriores se etiquetan como positivos. Cada prefijo se pondera por el inverso del numero de turnos de usuario de su conversacion, de modo que cada conversacion aporta un peso total de 1,0 y las conversaciones largas no dominan el ajuste.

El entrenamiento usa el dataset AmirMohseni/WildChat-Legal-Classification-V3-Hierarchical (revision resuelta 489b87c18e571e8c7e9a3b1c2463b79e50cef120), con 1.632 conversaciones y 4.865 prefijos para entrenamiento y 290 conversaciones y 912 prefijos para validacion. Tanto el parametro de regularizacion C como el umbral de probabilidad se seleccionaron sobre el split de validacion silver maximizando macro-F1 de prefijos ponderado por conversacion, con F1 de la clase positiva ponderada como criterio de desempate. Los valores finales fueron C = 0,25 y umbral = 0,42, con semilla 42. No se emplearon tecnicas de RLHF, DPO ni ajuste generativo: es un ajuste supervisado clasico sobre etiquetas silver.

## Capacidades

- Clasificacion binaria de texto: decide si un prefijo de conversacion contiene ya orientacion juridica.
- Deteccion de onset a nivel de conversacion: a partir de las probabilidades por prefijo se puede estimar el turno en que aparece la orientacion.
- Procesamiento de prefijos acumulados de multiples turnos, no solo del ultimo mensaje.
- Manejo de variacion morfologica y errores de escritura parcial gracias a los n-gramas de caracteres `char_wb`.
- Inferencia determinista y reproducible con umbral explicito (0,42) y probabilidad calibrada de forma empirica.
- Ejecucion en CPU sin GPU, con dependencias limitadas a scikit-learn y joblib.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.

## Casos de uso

- Enrutamiento de conversaciones en un asistente legal: dado el historial de turnos de usuario, el modelo indica si ya se ha proporcionado orientacion juridica, lo que permite derivar a un revisor humano o cerrar el flujo sin duplicar respuestas.
- Baseline de investigacion en NLP juridico: sirve como referencia lexical barata contra la que medir modelos neuronales o clasificadores basados en LLM en la misma tarea de deteccion de orientacion.
- Analisis de comportamiento de usuarios en logs de LLM: clasificar grandes volumenes de conversaciones de WildChat para cuantificar en que punto los usuarios obtienen ayuda legal y con que frecuencia.
- Filtrado previo en pipelines de anotacion: priorizar conversaciones candidatas a revision humana, reduciendo el coste de anotacion gold al concentrar el esfuerzo en casos ambiguos.
- Monitorizacion de calidad y seguridad en productos legales: detectar conversaciones donde la orientacion aparece tarde o no aparece, como senal de posibles fallos de cobertura.
- Deteccion de cambios de dominio o deriva: al ser un modelo lexical, permite medir de forma rapida y economica si la distribucion de vocabulario juridico en produccion se aleja de la del entrenamiento.
- Prototipado rapido en entornos con recursos limitados: al ejecutarse en CPU y ocupar un artefacto de tamano minimo (repo de 0,0 GB), es desplegable en servicios ligeros o funciones serverless sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados de validacion silver reportados en la model card:

| Evaluacion | Macro-F1 | F1 positiva | AUPRC | Accuracy | Balanced accuracy |
|---|---:|---:|---:|---:|---:|
| Todos los prefijos, ponderado por conversacion | 0,8600 | 0,8387 | 0,8850 | 0,8632 | 0,8664 |
| Todos los prefijos, sin ponderar | 0,8269 | 0,8079 | 0,8452 | 0,8289 | 0,8354 |
| Prefijos finales/completos | 0,8787 | 0,8699 | 0,9199 | 0,8793 | 0,8789 |
| Referencia de mayoria, prefijos ponderados | 0,3740 | 0,0000 | 0,4026 | 0,5974 | 0,5000 |

Analisis de onset sobre etiquetas silver:

| Medida | Valor |
|---|---:|
| Tasa de falsa alarma en conversaciones negativas | 0,1474 |
| Tasa de falsa alarma pre-onset | 0,1269 |
| Tasa de orientacion no detectada | 0,0970 |
| Precision exacta del onset | 0,7164 |
| Precision con tolerancia de un turno de usuario | 0,8209 |
| Error absoluto medio de turno entre positivos detectados | 0,4215 |

Resultados sobre el conjunto gold (200 conversaciones adjudicadas por humanos, tablas 4 y 5 del articulo):

| Prefijo | Accuracy | Macro-F1 |
|---|---:|---:|
| Tras el turno de usuario 1 (N=200) | 0,830 | 0,826 |
| Tras el turno de usuario 2 (N=104) | 0,798 | 0,798 |
| Tras el turno de usuario final (N=200) | 0,825 | 0,823 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la misma tarea.

## Requisitos de hardware

- VRAM estimada: 0 GB; la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere aceleracion por GPU.
- Cabe en cualquier GPU consumer y tambien en entornos sin GPU (contenedores, funciones serverless, portatiles).
- Memoria RAM estimada: no disponible de forma explicita; el repositorio ocupa 0,0 GB y el artefacto es un joblib con matrices TF-IDF dispersas y coeficientes lineales, por lo que el consumo es bajo en terminos relativos.
- Opciones de despliegue: carga directa con `joblib.load` en Python; integrable en servicios FastAPI, Flask o por lotes con pandas; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de transformacion TF-IDF dispersa y producto escalar, la latencia esperada es de orden de microsegundos a milisegundos por muestra en CPU, aunque no se reporta una medicion oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TF-IDF + logreg v3 legal-guidance prefix (este modelo) | Clasificador lineal disperso | No disponible (vocabulario TF-IDF) | No aplica | Macro-F1 gold 0,826 (turno 1), 0,798 (turno 2) | Apache 2.0 | Hugging Face, 0 descargas |
| Clasificadores neuronales tipo LegalBERT | Transformer encoder | ~110 M (BERT-base) | 512 tokens | No disponible en la informacion | Varía segun checkpoint | Disponible en Hugging Face |
| LLM generativos con prompting para clasificacion juridica | Transformer decoder | Miles de millones | Decenas de miles de tokens | No disponible en la informacion | Varía | Disponible en Hugging Face y APIs |

No se dispone de resultados de benchmarks comparativos directos entre este modelo y las alternativas citadas en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas y las posiciones de onset son silver y no fueron validadas por humanos en esta ejecucion; las metricas de onset no deben presentarse como gold.
- Es un baseline de investigacion, no un sistema de asesoramiento juridico; no debe usarse para decidir si una persona tiene una reclamacion valida.
- Modelo lexical disperso: puede ser fragil ante parafrasis, cambios de ortografia, deriva de dominio y terminologia especifica de jurisdicciones.
- Solo soporta ingles; no hay evidencia de generalizacion a otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y negativos) con tasas documentadas: 14,74 % de falsa alarma en conversaciones negativas y 9,70 % de orientacion no detectada.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor restringe el proposito a investigacion y descarta el uso como asesoramiento legal.
- Cargar el artefacto joblib implica ejecutar codigo pickle; solo debe hacerse desde fuentes de confianza.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en produccion ni de mantenimiento posterior.
- El umbral (0,42) y la regularizacion (C = 0,25) estan ajustados a un split silver concreto; recalibrar si cambia la distribucion de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmirMohseni/tfidf-logreg-v3-legal-guidance-prefix-seed42
- Dataset: https://huggingface.co/datasets/AmirMohseni/WildChat-Legal-Classification-V3-Hierarchical
- Articulo: https://arxiv.org/abs/2610.25159
- Codigo: https://github.com/Amir-Mohseni/Legal-Guidance-in-the-Wild
- Notebook de entrenamiento: https://github.com/Amir-Mohseni/Legal-Guidance-in-the-Wild/blob/main/notebooks/train_tfidf.ipynb
- Ejecucion en W&B: https://wandb.ai/rl-research-team/legal-guidance-prefix-v3/runs/fru3wk9m
