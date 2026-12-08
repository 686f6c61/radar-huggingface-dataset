# Kratim-Budhimata/LLM_is_LinearRegresison

## Resumen
LLM_is_LinearRegresison es un experimento publicado por el usuario Kratim-Budhimata que propone resolver la generacion de texto sin redes neuronales, sin atencion y sin GPU, usando unicamente regresion lineal multivariante con fronteras de decision sobre la libreria scikit-learn. El autor sostiene que, dado que la clasificacion puede formularse como regresion, un modelo lineal puede generar texto de forma no autorregresiva y en un solo paso (single-shot), integrandolo en la API de transformers mediante codigo personalizado y un artefacto joblib.

El modelo se presenta como una alternativa determinista y ligera a los transformers: no hay decodificacion token a token ni muestreo probabilistico, por lo que la misma entrada produce siempre la misma salida. El repositorio incluye un notebook reproducible (LLM_is_Linear_Regression.ipynb) y reporta metricas sobre el split de entrenamiento de GSM8K, con BLEU del 93 % y exact match del 100 %.

Es relevante mas como critica conceptual y ejercicio de divulgacion que como modelo utilizable en produccion: el tamano del repositorio es practicamente nulo (0.0 GB), el pipeline no esta declarado y las metricas publicadas se calculan sobre el propio conjunto de entrenamiento, sin evaluacion en test. La ficha describe lo que el autor declara, marcando como no disponible todo aquello que la informacion proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal multivariante con fronteras de decision (scikit-learn), no autorregresiva y single-shot; sin redes neuronales ni atencion |
| Parametros totales | no disponible (los coeficientes dependen del artefacto joblib; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | joblib, cargado mediante transformers con trust_remote_code=True |
| Libreria de integracion | transformers (custom_code) |
| Dataset declarado | openai/gsm8k |
| Metricas declaradas | BLEU, exact_match |
| Descargas / likes | 49 / 1 |
| Fecha de creacion | 2026-08-15 |
| Ultima actualizacion | 2026-09-27 |

## Arquitectura y entrenamiento
La arquitectura no es un transformer ni un modelo secuencial: el autor describe un ajuste de regresion lineal multivariante donde la variable dependiente (eje Y) se representa como un array de flotantes y la generacion se resuelve aplicando logica de fronteras de decision sobre la prediccion continua. No hay mecanismo de atencion, ni capas, ni decodificacion autoregresiva; la salida se produce en un unico paso, lo que el autor etiqueta como modelo "ahead of time" y de "system-one".

El entrenamiento se realiza, segun la model card, con scikit-learn sobre el split principal de GSM8K (dataset de problemas aritmeticos de nivel escolar en ingles). No se especifican numero de tokens, composicion del corpus, tecnicas de alineacion (RLHF, DPO) ni proceso de validacion. El autor menciona que la generalizacion requeriria embeddings tipo Word2Vec o GloVe, pero no documenta que se hayan usado en esta version. La innovacion declarada es la propia formulacion: tratar la generacion de texto como un problema de regresion determinista verificable en un notebook.

## Capacidades
- Generacion de texto no autorregresiva en un solo paso sobre el dominio del dataset de entrenamiento (problemas de GSM8K).
- Resolucion de problemas aritmeticos de tipo escolar en ingles, con salida que imita el formato de cadena de razonamiento de GSM8K.
- Determinismo: la misma entrada produce siempre la misma salida, lo que facilita la depuracion.
- Ejecucion en CPU sin GPU, con huella de memoria minima.
- Integracion con la API de transformers (AutoModel con trust_remote_code) y exposicion de un metodo predict.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el diseno es single-shot).
- Capacidades multilingues: no disponibles; solo ingles segun la model card.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso
- Docencia y divulgacion sobre los fundamentos del aprendizaje automatico: el notebook permite ilustrar como una regresion lineal con fronteras de decision puede imitar superficialmente el formato de salida de un LLM, util en cursos introductorios.
- Verificacion de la afirmacion "un LLM es una regresion lineal": investigadores pueden ejecutar el notebook reproducible y contrastar la metodologia con sus propios datos.
- Pruebas de concepto de generacion determinista en entornos sin GPU: sirve para validar pipelines de evaluacion (BLEU, exact match) antes de pasar a modelos neuronales reales.
- Baseline de comparacion en experimentos de generacion de texto: al ser trivialmente ligero, puede usarse como referencia inferior en estudios sobre coste computacional y calidad.
- Entornos con requisitos estrictos de reproducibilidad: al no haber muestreo probabilistico, encaja en escenarios donde se exige que la salida sea identica entre ejecuciones.
- Formacion interna sobre limitaciones de las metricas: util para demostrar por que un exact match del 100 % sobre el conjunto de entrenamiento no implica capacidad de generalizacion.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son los declarados por el autor, medidos sobre el split de entrenamiento de GSM8K:

| Benchmark | Metrica | Resultado | Conjunto evaluado |
|---|---|---|---|
| GSM8K | BLEU | 93 % | Train set (split principal) |
| GSM8K | Exact match | 100 % | Train set (split principal) |

No se han publicado resultados en test, validacion ni comparaciones con modelos neuronales en la informacion disponible. Las cifras sobre entrenamiento no son indicativas de generalizacion.

## Requisitos de hardware
- VRAM estimada: 0 GB; el modelo se ejecuta en CPU.
- GPU recomendadas: ninguna; el autor lo presenta explicitamente como "No-GPU-Required".
- Cabe en cualquier GPU consumer, pero no la necesita; basta con memoria RAM para cargar el artefacto joblib y scikit-learn.
- Opciones de despliegue: carga via transformers con trust_remote_code=True y llamada a model.predict; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor afirma que seria "al menos 1000 veces mas rapido" que la prediccion de siguiente palabra de los transformers, sin mediciones publicadas. No disponible como dato verificado.
- El repositorio ocupa 0.0 GB, por lo que el despliegue en contenedores o funciones serverless es trivial en terminos de almacenamiento.

## Comparativa con modelos similares
No se dispone de comparaciones publicadas con modelos de la misma categoria en la informacion proporcionada. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLM_is_LinearRegresison | no disponible (joblib, 0.0 GB) | no disponible | Regresion lineal, no autorregresivo | MIT | Hugging Face, 49 descargas |
| Modelos transformers de ~7B (referencia generica) | ~7B | 4k-32k tipico | Transformer autorregresivo | variable | amplia |
| Modelos de clasificacion lineales tipo TF-IDF + LogisticRegression | no aplica | no aplica | Bolsa de palabras + regresion logistica | variable | scikit-learn |

La comparacion cuantitativa con alternativas neuronales no esta disponible.

## Limitaciones y advertencias
- Las metricas publicadas (BLEU 93 %, EM 100 %) se calculan sobre el conjunto de entrenamiento, no sobre test; no evidencian capacidad de generalizacion.
- El alcance linguistico declarado es solo ingles y el dominio esta acotado a problemas aritmeticos tipo GSM8K.
- No hay evidencia de que el modelo funcione con prompts fuera del formato o distribucion del dataset de entrenamiento.
- El determinismo elimina la variabilidad, pero tambien impide el muestreo creativo y la diversidad de respuestas.
- La carga requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- El pipeline no esta declarado en Hugging Face y el autor no documenta versiones de dependencias, lo que puede romper la reproducibilidad con el tiempo.
- El uso comercial esta permitido por la licencia MIT, pero la ausencia de evaluacion independiente desaconseja su uso en tareas criticas.
- La afirmacion de que "un LLM es una regresion lineal" es una tesis del autor, no un resultado validado por la comunidad; debe tratarse como hipotesis divulgativa.
- No se documentan sesgos, pero al entrenar sobre GSM8K hereda las caracteristicas y posibles sesgos de ese corpus.
- Riesgo de alucinacion: el autor afirma que no existe por ser determinista; esta afirmacion no esta respaldada por evaluaciones externas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Kratim-Budhimata/LLM_is_LinearRegresison
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Notebook reproducible (referenciado en la model card): LLM_is_Linear_Regression.ipynb, incluido en el repositorio del modelo
- LinkedIn del autor: https://in.linkedin.com/in/aviral-vijay-299b5886
- Contacto del autor: connect@kratimbudhimata.com
