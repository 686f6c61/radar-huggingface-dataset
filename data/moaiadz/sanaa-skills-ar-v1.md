# moaiadz/sanaa-skills-ar-v1

## Resumen

Sanaa Skills AR v1 (صنعة) es un clasificador de texto multietiqueta muy ligero desarrollado por el usuario moaiadz, orientado a sugerir hasta tres campos profesionales a partir de una descripcion breve escrita en dialecto arabe palestino. El modelo no es una red neuronal: se trata de un pipeline clasico basado en TF-IDF sobre n-gramas de caracteres ponderados, con un vector de referencia por cada dominio y similitud de coseno como criterio de asignacion. Funciona localmente con la biblioteca estandar de Python 3.

El modelo cubre ocho dominios concretos: electricidad, transporte, restauracion, albanileria (yeso), redes, programacion, docencia y venta minorista. Si ningun dominio supera el umbral de similitud, devuelve una lista vacia, lo que evita forzar una etiqueta cuando la descripcion queda fuera de las categorias soportadas. La salida incluye el codigo de dominio, una sugerencia de trabajo y la puntuacion de similitud de coseno.

Es relevante como ejemplo de enfoque de bajo coste para clasificacion de texto en dialectos arabes poco representados en modelos grandes, pero conviene subrayar su naturaleza experimental: el conjunto de entrenamiento son 56 descripciones sinteticas y el de prueba 24, ambos generados por el autor. No es un modelo fundacional ni compite en la categoria de los LLM; su interes es metodologico y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador TF-IDF sobre n-gramas de caracteres con similitud de coseno (sin red neuronal) |
| Parametros totales | no disponible (no aplica; modelo no neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa descripciones cortas; sin ventana definida) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | arabe (dialecto palestino) |
| Licencia | no disponible |
| Formato de pesos | no disponible (ficheros del repositorio consumidos por `model.py`; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de recuperacion por similitud, no un transformer. Cada descripcion se representa mediante TF-IDF calculado sobre segmentos de caracteres ponderados, y cada dominio dispone de un vector de referencia construido a partir de sus ejemplos. La prediccion ordena los dominios por similitud de coseno y devuelve hasta tres que superen un umbral; si ninguno lo supera, la salida es una lista vacia. La inferencia se ejecuta con la biblioteca estandar de Python 3, sin dependencias de frameworks de aprendizaje profundo.

El entrenamiento se realiza con `python model.py --train` sobre `train.csv`, que contiene 56 descripciones sinteticas, siete por cada uno de los ocho dominios. La evaluacion se ejecuta con `python evaluate.py` sobre `test.csv`, con 24 ejemplos sinteticos separados, de los cuales cuatro son multihabilidad y cuatro no pertenecen a ningun dominio soportado. No se documenta uso de RLHF, DPO ni ajuste fino supervisado en sentido estricto; el "entrenamiento" consiste en construir los vectores de referencia de cada categoria.

## Capacidades

- Clasificacion multietiqueta de descripciones cortas en dialecto arabe palestino, con hasta tres dominios sugeridos por entrada.
- Asignacion de una puntuacion de similitud de coseno por dominio, lo que permite umbralizar y descartar predicciones de baja confianza.
- Deteccion de entradas fuera de dominio: devuelve lista vacia cuando ninguna categoria supera el umbral.
- Cobertura de ocho dominios: electricidad, transporte, restauracion, yeso/albanileria, redes, programacion, docencia y venta minorista.
- Ejecucion totalmente local y offline con Python 3 estandar, sin GPU.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al arabe palestino; no se documenta soporte de arabe estandar ni de otros dialectos.

## Casos de uso

- Clasificacion inicial de perfiles en portales de empleo locales: dado un texto libre de un candidato en dialecto palestino, el modelo propone los dominios probables para que un revisor humano confirme la categoria antes de publicar la oferta.
- Etiquetado previo de registros en bases de datos de trabajadores informales: permite agrupar descripciones heterogeneas en las ocho categorias soportadas como paso de triaje antes de un proceso manual.
- Filtrado de entradas irrelevantes en formularios: al devolver lista vacia cuando la descripcion no encaja en ningun dominio, sirve para descartar o derivar a revision manual envios fuera de alcance.
- Enrutamiento de consultas en un chatbot de servicios locales: la sugerencia de dominio puede dirigir la conversacion al modulo adecuado (electricista, transporte, restauracion) sin necesidad de un LLM.
- Prototipado rapido y docencia: al ejecutarse con Python estandar y sin GPU, es util para demostrar pipelines TF-IDF y evaluacion de clasificadores en entornos con recursos minimos.
- Preetiquetado para anotacion humana: las predicciones con puntuacion alta pueden precargarse en una herramienta de anotacion, reduciendo el esfuerzo de etiquetado en corpus de dialecto palestino.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Coincidencia exacta del conjunto de dominios predichos | 21 de 24 (87,5 %) | test.csv (24 ejemplos sinteticos) |

El autor indica que el modelo anadio erroneamente el dominio de docencia a una descripcion de electricidad que contenia la expresion "despues del turno", y que devolvio lista vacia para dos descripciones sobre desarrollo web y trabajo de cajero. El conjunto de prueba es pequeno y procede de la misma fuente sintetica que el entrenamiento, por lo que la cifra no mide rendimiento sobre usuarios reales. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con la biblioteca estandar de Python 3.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y entornos sin acelerador.
- Opciones de despliegue: ejecucion directa con `python model.py "<descripcion>"`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo neuronal.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del metodo (TF-IDF y coseno sobre ocho vectores) se espera un coste por consulta muy bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sanaa Skills AR v1 | TF-IDF + coseno | no aplica | no disponible | arabe palestino | no disponible | Hugging Face |
| Clasificadores TF-IDF genericos (p. ej. scikit-learn) | TF-IDF + modelo lineal | no aplica | no disponible | configurables | segun libreria | amplia |
| Modelos arabes tipo AraBERT | Transformer encoder | ~110 M (BERT-base) | 512 tokens | arabe estandar | variable | Hugging Face |
| LLM multilingues grandes | Transformer decoder | miles de millones | largo | multiples | variable | Hugging Face y APIs |

La comparativa con AraBERT o con LLM grandes es desigual: Sanaa Skills AR v1 esta especializado en un dialecto y un conjunto cerrado de ocho dominios, y no ofrece generacion ni razonamiento. Frente a un clasificador TF-IDF generico, su ventaja es el preprocesado especifico para dialecto palestino y los vectores de referencia ya construidos; su desventaja es el alcance limitadisimo y la ausencia de licencia declarada.

## Limitaciones y advertencias

- Entrenamiento y prueba con datos sinteticos (56 y 24 ejemplos respectivamente); no hay validacion con usuarios reales ni con corpus independientes.
- El 87,5 % de coincidencia exacta procede de un conjunto de prueba muy pequeno y de la misma distribucion que el entrenamiento, por lo que no es extrapolable.
- Sensibilidad al vocabulario: el autor documenta un falso positivo por la expresion "despues del turno" y dos falsos negativos en descripciones de desarrollo web y cajero.
- Puede fallar ante negaciones ("no trabajo en...") y ante habilidades fuera de las ocho categorias soportadas.
- Solo cubre dialecto arabe palestino; no se documenta comportamiento en arabe estandar ni en otros dialectos.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion; conviene contactar con el autor antes de integrarlo en produccion.
- El propio autor advierte que no debe usarse para tomar decisiones de contratacion ni para verificar cualificaciones; la salida es una sugerencia que requiere revision humana.
- No apto para tareas de generacion, razonamiento, codigo, vision ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moaiadz/sanaa-skills-ar-v1
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
