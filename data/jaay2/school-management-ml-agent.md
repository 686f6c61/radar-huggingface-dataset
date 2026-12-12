# jaay2/school-management-ml-agent

## Resumen

El modelo `jaay2/school-management-ml-agent` es un clasificador de intenciones (intent classification) y extracción de entidades para un chatbot de gestión escolar. Lo desarrolla el usuario jaay2 y se publica bajo licencia MIT. No es un modelo de lenguaje neuronal: es un pipeline clásico de Scikit-Learn serializado con joblib, basado en un ensamble de votación suave (soft-voting) sobre características híbridas de n-gramas de palabras y de caracteres. Su función es mapear consultas en inglés a una de 27 intenciones predefinidas, ancladas al esquema de una base de datos PostgreSQL de gestión escolar (29 tablas y 4 vistas), y alimentar así la capa de razonamiento SQL de un agente conversacional.

El modelo resuelve el problema de enrutamiento semántico en un sistema neuro-simbólico: la parte "neuronal" (o estadística, en este caso) identifica la intención del usuario y extrae entidades, mientras que la parte simbólica construye y ejecuta consultas SQL sobre el esquema escolar. Es relevante porque ejemplifica un patrón de despliegue ligero para agentes de dominio cerrado, donde un clasificador de milisegundos evita el coste y la latencia de un LLM generativo para la tarea de enrutamiento.

El repositorio tiene un tamaño de 0.0 GB (probablemente inferior a 1 MB dado que solo contiene el pipeline serializado y un JSON de métricas), no registra descargas ni likes, y está etiquetado únicamente para inglés. No se dispone de información sobre el número de parámetros, la longitud de contexto ni datos de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamble de votación suave (soft-voting) sobre FeatureUnion híbrida de n-gramas de palabras y de caracteres; estimadores: regresión logística multinomial, SGDClassifier con pérdida logarítmica y Naive Bayes multinomial |
| Parametros totales | no disponible (modelo estadístico, no neuronal; el tamaño depende de los coeficientes aprendidos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de frases; sin ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (pipeline de Scikit-Learn serializado con joblib; no hay pesos en coma flotante cuantizables) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | joblib (`intent_model.joblib`), más `model_metrics.json` con métricas |
| Pipeline | text-classification |
| Dominio | 27 intenciones ancladas al esquema PostgreSQL `school` (29 tablas, 4 vistas) |
| Precisión reportada | 100.0 % Macro F1 en entrenamiento |

## Arquitectura y entrenamiento

El modelo no es una red neuronal transformer, sino un ensamble supervisado de tres estimadores lineales y probabilísticos de Scikit-Learn combinados por votación suave. La extracción de características usa una `FeatureUnion` con dos ramas: n-gramas de palabras de rango (1, 3) con escalado TF sublinear, y n-gramas de caracteres `char_wb` de rango (2, 5) para tolerancia a erratas y análisis morfológico. Los estimadores son: regresión logística multinomial con regularización C=4.0 y pesos de clase balanceados; SGDClassifier con pérdida logarítmica, alpha=1e-4 y penalización ElasticNet; y Naive Bayes multinomial con alpha=0.1 para suavizado de frecuencias cero.

La model card indica una precisión del 100.0 % de Macro F1 en entrenamiento y que existe un informe de validación cruzada de 5 folds en `model_metrics.json`, pero no se proporcionan los valores de validación cruzada, el número de muestras de entrenamiento, la composición del dataset ni si hubo aumento de datos. No se menciona RLHF, DPO ni ningún proceso de alineación, lo cual es coherente con un clasificador supervisado clásico. La innovación técnica destacable es el enfoque neuro-simbólico: el clasificador actúa como enrutador semántico hacia un motor SQL que conoce el esquema de la base de datos escolar.

## Capacidades

- Clasificación de intenciones en inglés sobre 27 clases predefinidas del dominio de gestión escolar.
- Extracción de entidades (slots) para alimentar consultas parametrizadas.
- Tolerancia a erratas y variaciones morfológicas gracias a los n-gramas de caracteres `char_wb` (2, 5).
- Enrutamiento hacia razonamiento SQL consciente del esquema (schema-aware) en un agente conversacional.
- Integración en arquitecturas de agentes multi-paso como capa de NLU previa al razonamiento simbólico.
- Funcionamiento determinista y de baja latencia, adecuado para pipelines en producción.
- No soporta tool calling genérico, generación de texto, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de consultas en un chatbot escolar: el modelo clasifica la frase del usuario en una de las 27 intenciones (por ejemplo, consulta de horarios, notas o asistencia) y pasa la etiqueta al motor SQL, que construye la consulta sobre el esquema `school`.
- Extracción de entidades para consultas parametrizadas: a partir de la intención y los slots detectados, el agente rellena los parámetros de la consulta SQL (identificador de alumno, asignatura, curso) sin necesidad de un LLM generativo.
- Prefiltro de peticiones fuera de dominio: al ser un clasificador cerrado, permite rechazar consultas que no encajan en ninguna de las 27 intenciones antes de invocar componentes más costosos.
- Despliegue en entornos con recursos limitados: al ser un pipeline de Scikit-Learn de tamaño reducido, puede ejecutarse en CPU en un contenedor pequeño o en el edge, con latencia de milisegundos y sin GPU.
- Capa de NLU en un sistema neuro-simbólico: sirve como componente de percepción en un agente que combina clasificación estadística con razonamiento simbólico sobre PostgreSQL, facilitando la trazabilidad de cada decisión.
- Prototipado rápido de asistentes administrativos: al estar serializado con joblib y licenciado MIT, se puede integrar en un servicio Python (Flask, FastAPI) en pocas líneas y sustituir después por un modelo mayor si el dominio crece.
- Normalización de entrada tolerante a errores: los n-gramas de caracteres permiten manejar erratas frecuentes en formularios o mensajes de usuarios sin necesidad de un corrector ortográfico previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta un 100.0 % de Macro F1 en entrenamiento y menciona un informe de validación cruzada de 5 folds en `model_metrics.json`, pero no se incluyen los valores de validación cruzada ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo de CPU; no requiere GPU).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: servicio Python con Scikit-Learn y joblib (Flask, FastAPI, BentoML), o integración directa en el backend del agente; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza del pipeline (regresión logística, SGD y Naive Bayes sobre n-gramas) se espera latencia de milisegundos por petición en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaay2/school-management-ml-agent | Ensamble Scikit-Learn (clasificación de intenciones) | no disponible | no aplica | MIT | Hugging Face, 0 descargas |
| Clasificadores de intenciones tipo Rasa DIET | Red neuronal (clasificación + extracción de entidades) | no disponible | no aplica | Apache 2.0 (Rasa Open Source) | Framework, no modelo aislado |
| Modelos tipo BERT fine-tuned para intent classification (p. ej. bert-base) | Transformer encoder | 110 M (bert-base) | 512 tokens | Apache 2.0 (bert-base) | Amplia disponibilidad en Hugging Face |
| LLMs generativos con function calling (p. ej. modelos de 7B) | Transformer decoder | 7 000 M | 8 000+ tokens | variable | Amplia disponibilidad |

La comparación es cualitativa: el modelo de jaay2 es un clasificador cerrado de dominio específico, no un modelo de lenguaje. Frente a un BERT fine-tuned, ofrece menor coste computacional y despliegue en CPU, pero menor capacidad de generalización y sin extracción de entidades generativa. Frente a un LLM con function calling, ofrece determinismo y latencia muy inferior, a cambio de cubrir solo 27 intenciones y un único idioma.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre un dominio escolar concreto, puede heredar sesgos de los datos de entrenamiento no documentados.
- Riesgo de alucinación: bajo en el sentido generativo (no produce texto libre), pero puede asignar una intención incorrecta con alta confianza si la consulta queda fuera de las 27 clases, sin mecanismo de abstención documentado.
- Limitaciones de contexto e idioma: solo inglés y sin ventana de contexto definida; no maneja conversaciones multi-turno por sí mismo ni referencias anafóricas.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el 100.0 % de Macro F1 en entrenamiento sugiere posible sobreajuste; debe validarse con el informe de validación cruzada de `model_metrics.json` antes de desplegar. No hay información sobre el volumen ni la procedencia de los datos de entrenamiento, lo que dificulta evaluar la robustez ante distribución distinta. El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción por terceros.
- Dependencia del esquema: las 27 intenciones están ancladas a un esquema PostgreSQL concreto (29 tablas, 4 vistas); cualquier cambio en el esquema puede invalidar el clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaay2/school-management-ml-agent
- Repositorio de Scikit-Learn (dependencia principal): https://scikit-learn.org
- Documentación de joblib: https://joblib.readthedocs.io
