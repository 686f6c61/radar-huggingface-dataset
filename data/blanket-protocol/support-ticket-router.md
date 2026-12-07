# blanket-protocol/support-ticket-router

## Resumen

Blanket Protocol Support Ticket Router es un clasificador de texto muy ligero publicado por el usuario blanket-protocol en Hugging Face. Su funcion es asignar tickets de soporte tecnico a una cola o categoria predefinida (por ejemplo, "authentication"). No es un modelo transformer ni un checkpoint de aprendizaje profundo: se trata de un clasificador Naive Bayes multinomial sobre n-gramas de caracteres (2 a 4), entrenado con scikit-learn y serializado como JSON portable.

El modelo esta pensado como prototipo ilustrativo dentro del proyecto "Blanket Protocol". La inferencia requiere unicamente Python 3, sin dependencias de terceros ni acceso a red, lo que lo hace extremadamente facil de desplegar en entornos restringidos. No es compatible con los pipelines automaticos de Transformers.

La relevancia de esta ficha es acotada: se trata de un artefacto pequeno, con un conjunto de evaluacion de solo 8 ejemplos y metricas que el propio autor califica como no representativas de generalizacion real. Resulta util como referencia de patron de clasificacion minima, no como solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de caracteres (2-4), entrenado con scikit-learn (alpha=0.5) |
| Parametros totales | no disponible (parametros serializados como JSON portable; no se indica recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de texto, sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors, no GGUF, no checkpoint de Transformers) |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial que opera sobre n-gramas de caracteres de longitud 2 a 4. El entrenamiento se realizo con scikit-learn usando un suavizado alpha de 0.5. Los parametros ajustados se serializan como JSON portable, de modo que la inferencia solo necesita Python 3 y ninguna biblioteca externa. No emplea atencion, embeddings neuronales ni capas transformer.

El conjunto de entrenamiento procede del repositorio `blanket-protocol/support-ticket-router-data`, descrito como datos sinteticos e ilustrativos. No se especifica el numero de tokens, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO (no aplicables a este tipo de modelo). La evaluacion se realizo sobre ejemplos retenidos del mismo dominio ilustrativo, excluidos del entrenamiento, con dos ejemplos por clase reservados.

## Capacidades

- Clasificacion de texto corto en categorias de colas de soporte tecnico (por ejemplo, "authentication").
- Prediccion mediante una interfaz Python simple: `Model().predict({'text': '...'})`.
- Ejecucion sin dependencias de terceros ni acceso a red, solo Python 3.
- Funcionamiento offline en entornos aislados o embebidos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues mas alla del ingles.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Prototipado rapido de enrutado de tickets: sirve para validar un flujo de triaje antes de invertir en un modelo mayor, dado que su inferencia es inmediata y sin dependencias.
- Entornos air-gapped: al requerir solo Python 3 y no acceder a red, puede desplegarse en sistemas con conectividad restringida para clasificar texto de soporte.
- Pruebas unitarias de pipelines de clasificacion: su naturaleza determinista y su formato JSON facilitan la creacion de fixtures y tests de integracion.
- Demostracion educativa de clasificacion Naive Bayes: util como ejemplo minimo de n-gramas de caracteres y serializacion portable en materiales docentes.
- Filtrado preliminar de tickets en ingles: puede etiquetar casos evidentes de autenticacion antes de pasarlos a un sistema mas robusto, siempre con validacion humana.
- Referencia de arquitectura para equipos que evaluan alternativas ligeras frente a transformers: permite comparar coste, latencia y precision en un dominio acotado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (held-out) | 1.0 |
| Ejemplos de test | 8 |
| Prediccion de ejemplo | authentication |

Los resultados proceden de un conjunto de evaluacion de solo 8 ejemplos del mismo dominio ilustrativo. El propio autor advierte que las metricas no son evidencia de generalizacion en el mundo real. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no usa GPU.
- GPU recomendadas: ninguna; la inferencia es en CPU.
- Cabe en cualquier equipo consumer: el requisito es unicamente un interprete de Python 3.
- Opciones de despliegue: script Python propio con el modulo `inference`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma cuantificada; al ser un clasificador Naive Bayes sobre n-gramas, la latencia esperada es de orden de microsegundos a milisegundos por peticion en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blanket-protocol/support-ticket-router | no disponible (JSON) | no aplica | Naive Bayes sobre n-gramas | Apache-2.0 | Hugging Face |
| Clasificadores lineales tipo TF-IDF + Logistic Regression | no disponible | no aplica | Bolsa de palabras | variable | scikit-learn, amplia |
| Modelos transformer pequenos para clasificacion (por ejemplo, DistilBERT) | ~66 M | 512 tokens | Transformer encoder | Apache-2.0 / MIT | Hugging Face, amplia |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; las filas anteriores son categorias genericas de referencia.

## Limitaciones y advertencias

- El conjunto de evaluacion tiene solo 8 ejemplos; la accuracy de 1.0 no demuestra generalizacion.
- Entrenado con datos sinteticos e ilustrativos; puede fallar ante vocabulario o temas fuera del dominio documentado.
- Solo soporta ingles.
- No es compatible con los pipelines automaticos de Transformers, lo que limita su integracion con ecosistemas estandar.
- Riesgo de alucinacion no aplica como tal, pero si de clasificacion erronea en entradas fuera de rango.
- El autor desaconseja su uso para decisiones consecuentes sin validacion independiente.
- Licencia Apache-2.0 permite uso comercial, pero la calidad del modelo no esta respaldada por evidencia empirica solida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blanket-protocol/support-ticket-router
- Dataset de entrenamiento: https://huggingface.co/datasets/blanket-protocol/support-ticket-router-data
