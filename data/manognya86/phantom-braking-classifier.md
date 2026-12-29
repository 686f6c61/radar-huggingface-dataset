# Manognya86/phantom-braking-classifier

## Resumen

Phantom Braking Classifier es un modelo de clasificacion de texto en ingles desarrollado por Manognya86 (usuario de Hugging Face) que puntua la probabilidad de que una queja de propietario de un vehiculo describa un fenomeno de frenado fantasma: el coche frena solo ante algo inofensivo, como un paso elevado o un camion en el sentido contrario. Es un clasificador ligero basado en TF-IDF (palabras y pares de palabras) combinado con regresion logistica, entrenado sobre quejas presentadas ante la NHTSA, la agencia de seguridad vial de Estados Unidos.

El modelo resuelve un problema de filtrado previo sobre volumenes grandes de texto no estructurado: con 46.835 quejas disponibles y muy pocas etiquetas humanas, aplica supervision debil a partir de reglas textuales para entrenar un clasificador que funciona en CPU y se carga con skops (sin ejecutar codigo oculto al cargar). Es relevante por su enfoque de bajo coste para triaje de reclamaciones en el dominio ADAS y seguridad vehicular, y por publicar una evaluacion honesta de precision y recall frente a reglas puras.

No es un modelo neuronal ni un LLM: no tiene parametros en el sentido de un transformer, ni ventana de contexto, ni capacidades generativas. Su alcance es exclusivamente la clasificacion binaria de textos cortos en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal: TF-IDF (palabras y bigramas) + regresion logistica |
| Parametros totales | No disponible (modelo clasico de scikit-learn; el tamano depende del vocabulario y los coeficientes, no se publica cifra) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (TF-IDF sobre el texto completo de la queja; no hay ventana de contexto definida) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | skops (`model.skops`), cargable con `skops.io.load` |
| Libreria | scikit-learn 1.9.1, skops 0.16.0 |
| Pipeline | text-classification (binaria, salida `predict_proba`) |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |
| Dataset de entrenamiento | Manognya86/phantom-braking-complaints |
| Metricas declaradas | precision, recall |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clasico de procesamiento de lenguaje natural: vectorizacion TF-IDF sobre palabras y pares de palabras, seguida de una regresion logistica que devuelve una probabilidad entre 0 y 1. Un umbral de 0,5 se considera frenado fantasma. Al ser un modelo lineal sobre caracteristicas dispersas, la inferencia es practicamente instantanea en CPU y no requiere GPU. El modelo se serializa con skops en lugar de pickle para evitar la ejecucion de codigo arbitrario al cargarlo.

El entrenamiento se basa en supervision debil. El autor indica que hay demasiadas pocas quejas etiquetadas manualmente, por lo que las etiquetas se generaron con reglas textuales sobre 46.715 quejas, de las cuales el 7% quedaron marcadas como frenado fantasma. El script `train.py` reconstruye el modelo a partir del dataset en aproximadamente un minuto. El autor advierte explicitamente de que las etiquetas detras de todas las cifras fueron generadas por un modelo de IA y no han sido revisadas por una persona, por lo que deben tratarse como provisionales.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve una probabilidad de que una queja describa frenado fantasma.
- Salida calibrada como probabilidad (`predict_proba`), lo que permite ajustar el umbral segun el coste de los falsos positivos.
- Inferencia en CPU sin dependencias de GPU ni frameworks de deep learning.
- Carga segura mediante skops, sin ejecucion de codigo oculto.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni flujos de agentes.
- No es multilingue: solo ingles.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Triaje de quejas regulatorias: filtrar automaticamente lotes de quejas presentadas ante organismos como la NHTSA para priorizar las que describen frenado no comandado, usando la probabilidad como puntuacion de cribado.
- Monitorizacion de seguridad en flotas ADAS: procesar informes de conductores o propietarios y marcar aquellos con indicios de frenado fantasma para revision humana, con un umbral alto para reducir falsos positivos.
- Analisis de garantia y postventa: clasificar correos o formularios de reclamaciones de clientes para enrutar los casos de frenado involuntario a equipos de ingenieria.
- Investigacion academica sobre seguridad vehicular: construir series temporales de incidencia aparente de frenado fantasma a partir de texto libre, teniendo en cuenta que los recuentos de quejas no son tasas de defectos.
- Control de calidad de pipelines de datos: comparar el clasificador con reglas textuales como referencia en tareas de etiquetado debil y detectar desviaciones.
- Prototipado rapido en entornos sin GPU: desplegar un servicio de clasificacion en un contenedor pequeno con scikit-learn para validar una hipotesis de negocio antes de invertir en un modelo neuronal.
- Filtrado previo a anotacion humana: priorizar quejas candidatas antes de una revision manual, ya que el modelo alcanza un recall del 90,5% frente al 60,8% de las reglas en la muestra de evaluacion.

## Benchmarks y rendimiento

Evaluacion sobre 120 quejas excluidas del entrenamiento, 74 de ellas casos reales de frenado fantasma (todas mencionan sistemas de colision o frenado no comandado):

| Metodo | Marcadas | Casos reales encontrados | Precision | Recall |
|---|---:|---:|---:|---:|
| Reglas textuales | 48 | 45 | 93,8% | 60,8% |
| Este modelo | 73 | 67 | 91,8% | 90,5% |

Sobre el total de 46.835 quejas, copias del modelo entrenadas con validacion cruzada marcaron 4.669; se estima que el 81% son casos reales (intervalo del 95%: 74% a 87%), frente al 87% de las reglas (78% a 93%). Esa estimacion procede de una muestra separada de 150 quejas.

Umbral recomendado por el autor para reducir falsos positivos: en la muestra de 150, entre las quejas marcadas por el modelo pero no por las reglas, 21 de 25 con puntuacion igual o superior a 0,8 eran reales, frente a 23 de 45 por debajo de ese umbral.

Advertencia del autor: las etiquetas de todas estas cifras se generaron con un modelo de IA y no han sido verificadas por una persona.

## Requisitos de hardware

- VRAM: no requiere GPU; funciona en CPU. El modelo es un clasificador lineal con vectorizador TF-IDF y cabe en memoria principal de cualquier equipo moderno.
- GPU recomendadas: no aplica. No hay ventaja en usar A100, H100 ni RTX 4090.
- GPU de consumo: irrelevante; se ejecuta en CPU de portatil o servidor pequeno.
- Despliegue: scikit-learn con skops (`skops.io.load`); no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos neuronales.
- Dependencias: `huggingface_hub`, `scikit-learn==1.9.1`, `skops==0.16.0`.
- Latencia y throughput: no publicados. Por la naturaleza del pipeline (TF-IDF + regresion logistica) cabe esperar latencias del orden de milisegundos por lote en CPU, pero no hay mediciones oficiales.
- Reentrenamiento: `train.py` reconstruye el modelo desde el dataset en aproximadamente un minuto, lo que permite reajustar el umbral y reentrenar en maquinas modestas.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phantom Braking Classifier (este) | TF-IDF + regresion logistica (sklearn) | No aplica | Precision 91,8%, recall 90,5% en 120 quejas | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Reglas textuales (referencia del autor) | Reglas heuristicas | No aplica | Precision 93,8%, recall 60,8% | No aplica | Incluidas en el notebook del autor |
| Clasificadores de texto de scikit-learn genericos | TF-IDF + SVM/regresion logistica | No aplica | No disponible para este dominio | Variable | Ampliamente disponibles |
| LLMs para clasificacion zero-shot | Transformer generativo | 4k-128k tokens | No disponible | Variable | Multiple |

No se han identificado modelos comparables especificos del dominio de frenado fantasma en la informacion proporcionada. Frente a un LLM zero-shot, este modelo ofrece coste de inferencia muy inferior y carga segura con skops, a cambio de depender de etiquetas debiles y de un umbral ajustable.

## Limitaciones y advertencias

- Falsos positivos por frenado justificado: el autor documenta que "The automatic braking kicked in when a deer ran in front of me and stopped the car in time" obtiene 0,79.
- Falsos negativos por redaccion inusual: "Adaptive cruise control slows down sharply whenever a truck passes in the other lane" obtiene 0,17.
- Solo ingles. Entrenado con quejas sobre 20 modelos de anos de modelo 2018-2024.
- Las etiquetas de entrenamiento y de evaluacion fueron generadas por un modelo de IA y no han sido revisadas por personas; los resultados son provisionales.
- Precision inferior en quejas ordinarias: la muestra de evaluacion de 120 quejas solo contiene casos que mencionan sistemas de colision o frenado no comandado.
- El modelo lee lo que el propietario escribio; no confirma que exista un defecto. Los recuentos de quejas no son tasas de defectos, por lo que no debe usarse para clasificar marcas.
- Calibracion limitada: se recomienda ajustar el umbral al alza si los falsos positivos son costosos (0,8 frente a 0,5 segun el analisis del autor).
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; no hay restricciones adicionales conocidas.
- Sin soporte de contexto largo, tool calling, agentes ni generacion; no es apto para tareas fuera de la clasificacion binaria de texto.
- Despliegue limitado a entornos Python con scikit-learn y skops; no es compatible con servidores de inferencia de LLMs.
- Repositorio con 0 descargas y 0 likes en la informacion disponible: sin adopcion comunitaria verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manognya86/phantom-braking-classifier
- Dataset: https://huggingface.co/datasets/Manognya86/phantom-braking-complaints
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Manognya86/phantom-braking-checker
- Notebook de analisis en Kaggle: https://www.kaggle.com/code/manognyal/phantom-braking-text-classifier-vs-rules
