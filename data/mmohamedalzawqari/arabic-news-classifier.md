# MMohamedAlZawqari/arabic-news-classifier

## Resumen

`arabic-news-classifier` es un clasificador de texto supervisado publicado por el usuario MMohamedAlZawqari en Hugging Face. Su tarea es asignar un titular de noticia en arabe a una de cuatro categorias: deportes (رياضة), tecnologia (تكنولوجيا), economia (اقتصاد) y politica (سياسة). No es un modelo neuronal generativo, sino un pipeline clasico de scikit-learn serializado con joblib: vectorizacion TF-IDF a nivel de caracteres (`char_wb`, n-gramas de 2 a 5) seguida de una regresion logistica.

El modelo se entreno con un conjunto muy reducido de 120 titulares (30 por clase), lo que lo convierte en un ejemplo de clasificador de bajo coste computacional y rapida inferencia mas que en una solucion de produccion. El propio autor advierte en la model card de que los datos son pequenos y que el modelo puede fallar en titulares alejados de los ejemplos de entrenamiento.

Su relevancia practica es limitada pero identificable: sirve como linea base reproducible para clasificacion de titulares en arabe, para experimentos docentes de NLP en arabe o como componente rapido de filtrado previo dentro de un pipeline mayor. El repositorio ocupa 0,0 GB, tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (`char_wb`, n-gramas de 2 a 5) + regresion logistica (scikit-learn) |
| Parametros totales | no disponible (modelo de aprendizaje estadistico, no neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: titulo de texto; el vectorizador usa n-gramas de caracteres 2-5, sin ventana declarada) |
| Tipos de cuantizacion | no aplica (serializacion joblib, sin cuantizacion de pesos) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | joblib (pipeline de scikit-learn serializado) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn. La etapa de representacion es un vectorizador TF-IDF con analisis a nivel de caracteres (`char_wb`, n-gramas de 2 a 5), y la etapa de clasificacion es una regresion logistica multiclase sobre las cuatro etiquetas de categoria. No hay componente neuronal ni transformer; el peso del artefacto es minimo y la inferencia es deterministicamente rapida.

El conjunto de entrenamiento consta de 120 titulares, 30 por cada una de las cuatro clases. La model card reporta una validacion cruzada de 5 particiones repetida 5 veces con una exactitud media del 79,3 %, y una exactitud en un conjunto de prueba de 24 titulares del 62,5 %. No se documentan detalles adicionales sobre composicion del dataset, proceso de anotacion, regularizacion, hiperparametros ni tecnicas de ajuste fino o RLHF, por lo que esos puntos quedan como no disponibles.

## Capacidades

- Clasificacion de texto en una de cuatro categorias fijas: deportes, tecnologia, economia y politica.
- Entrada esperada de tipo titular o frase corta en arabe.
- Salida de probabilidades y etiqueta predicha por inferencia de regresion logistica.
- No soporta generacion de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni flujos de agentes.
- No dispone de modo de pensamiento ni etiquetas think.
- No incluye vision, audio ni capacidades multimodales.
- Soporte multilingue limitado al arabe: no se documentan otros idiomas.

## Casos de uso

- Clasificacion rapida de titulares en un agregador de noticias arabes: el pipeline vectoriza el titular y devuelve una de las cuatro etiquetas, gracias a un coste de inferencia de milisegundos y a la licencia MIT, que permite integrarlo en servicios propios.
- Linea base para proyectos de clasificacion de texto en arabe: sirve como referencia de rendimiento (79,3 % en validacion cruzada, 62,5 % en test de 24 titulares) frente a la que comparar modelos neuronales o transformers posteriores.
- Filtrado previo en pipelines de moderacion o enrutamiento: se puede usar para enrutar titulares hacia colas especializadas antes de aplicar modelos mas costosos.
- Prototipado docente de NLP en arabe: el repositorio es pequeno (0,0 GB) y el codigo de inferencia es estandar de scikit-learn, lo que facilita su uso en practicas de vectorizacion y regresion logistica.
- Experimentacion con tecnicas de analisis de caracteres: la combinacion `char_wb` con n-gramas de 2 a 5 es un punto de partida conocido para morfologia rica como la arabe, y este modelo permite evaluar su comportamiento en un dominio acotado.
- Deteccion de tematica en boletines de prensa internos: para editoriales o departamentos de comunicacion que solo necesitan separar titulares de economia, politica, tecnologia y deportes con un clasificador ligero.
- Evaluacion de datos sinteticos o anotaciones humanas: la diferencia entre la exactitud de validacion cruzada (79,3 %) y la de test (62,5 %) puede usarse para estudiar sobreajuste con muestras pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de validacion interna:

| Metrica | Valor |
|---|---|
| Validacion cruzada (5 particiones, 5 repeticiones) | 79,3 % |
| Exactitud en test (24 titulares) | 62,5 % |
| Tamano del conjunto de datos | 120 titulares (30 por clase) |

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto es un pipeline de scikit-learn serializado en joblib y el repositorio ocupa 0,0 GB, por lo que la inferencia se ejecuta en CPU.
- GPU recomendadas: ninguna; funciona en CPU.
- Compatibilidad con GPU de consumo: irrelevante; el modelo no requiere GPU.
- Opciones de despliegue: carga directa con `joblib`/`pickle` en Python y ejecucion con scikit-learn; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza TF-IDF + regresion logistica y los 120 ejemplos de entrenamiento, se espera una latencia muy baja, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `MMohamedAlZawqari/arabic-news-classifier` | TF-IDF + regresion logistica | arabe | MIT | Hugging Face | 120 titulares, 4 clases, 0,0 GB |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeno (120 titulares), lo que provoca sobreajuste: la exactitud cae del 79,3 % en validacion cruzada al 62,5 % en el test de 24 titulares.
- El autor advierte explicitamente de que el modelo puede equivocarse en titulares alejados de los ejemplos de entrenamiento.
- Clasificacion limitada a cuatro categorias; cualquier tematica fuera de deportes, tecnologia, economia y politica no se modela correctamente.
- Sesgo de dominio no documentado: los datos provienen de un conjunto pequeno sin descripcion de su fuente, por lo que no hay garantia de representatividad.
- Idioma unico: solo arabe; el comportamiento fuera de ese idioma no esta medido.
- Riesgo de sobreconfianza en probabilidades de la regresion logistica con caracteristicas TF-IDF de caracteres, especialmente en entradas cortas o con erratas.
- Licencia MIT: permite uso comercial y modificacion, pero conviene conservar la atribucion exigida por la licencia.
- No se documentan hiperparametros, regularizacion ni proceso de seleccion de datos, lo que dificulta reproducir exactamente el entrenamiento.
- Adecuado como linea base o prototipo, no como clasificador de produccion sin reentrenar con un corpus mayor.

## Enlaces

- Hugging Face: https://huggingface.co/MMohamedAlZawqari/arabic-news-classifier
