# Karmin77/comp345-cuisine-linear-probes

## Resumen

`Karmin77/comp345-cuisine-linear-probes` no es un modelo de lenguaje en el sentido habitual, sino un conjunto de tres clasificadores lineales (regresion logistica multinomial) que predicen una de 20 cocinas a partir de la lista de ingredientes de una receta. Lo desarrolla Ruoyu Gu en el marco del proyecto de asignatura COMP 345 de la Universidad Rice (otono de 2026), y su proposito es comparar una representacion lexica clasica (TF-IDF) con embeddings congelados de un modelo fundacional (`gemini-embedding-001`) en una tarea de clasificacion de texto.

El interes tecnico del artefacto es metodologico: demuestra que, sobre esta tarea concreta, los embeddings de Gemini congelados apenas superan a TF-IDF (0,707 frente a 0,698 de macro-F1) y que la fusion de ambas senales mejora ligeramente a las dos por separado (0,720). Los pesos se distribuyen como arrays NumPy planos en un unico fichero `.npz`, sin pickles, con un cargador ligero en Python.

El modelo no genera texto ni razona: es un cabezal de clasificacion de 20 clases sobre representaciones de entrada. Su relevancia es como referencia reproducible y como ejemplo de buena practica al normalizar embeddings (el autor senala que un probe mal entrenado sobre vectores Gemini sin estandarizar cae a ~0,65 de macro-F1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial (linear probe) sobre TF-IDF, embeddings congelados o fusion de ambos |
| Parametros totales | No disponible (tres cabezales lineales; el fichero principal es `cuisine_linear_probes.npz`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: lista de ingredientes serializada) |
| Tipos de cuantizacion | No aplica (pesos en float NumPy) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | NumPy `.npz` (sin pickles) |

## Arquitectura y entrenamiento

Cada uno de los tres modelos calcula `softmax(W z + b)` sobre una representacion `z` de la lista de ingredientes. La variante `tfidf` usa TF-IDF de unigramas de palabra (~3.000 caracteristicas). La variante `embedding` usa el vector de 768 dimensiones de `gemini-embedding-001` con `task_type=CLASSIFICATION`, estandarizado con la media y desviacion tipica del conjunto de entrenamiento. La variante `feature_fusion` concatena el bloque TF-IDF con el embedding estandarizado escalado por `alpha / sqrt(768)`.

El entrenamiento se hizo con entropia cruzada mas regularizacion L2, optimizacion L-BFGS por lotes completos hasta convergencia en PyTorch. Los datos proceden del `train.json` etiquetado de Kaggle *What's Cooking* (39.774 recetas, 20 cocinas); los ingredientes se normalizan a minusculas, se ordenan y se unen por saltos de linea, agrupando listas identicas para que no crucen particiones. Se usa el pliegue externo 0: 22.703 recetas de entrenamiento, 3.801 de validacion (solo para elegir la fuerza L2 y `alpha`) y 13.270 de test. El detalle de estandarizar el bloque Gemini es critico: sus coordenadas crudas tienen desviacion tipica por dimension de ~0,009 y el 81 % de la energia se concentra en una direccion media compartida.

## Capacidades

- Clasificacion de listas de ingredientes en una de 20 cocinas (etiquetas del dataset *What's Cooking*).
- Tres modos de inferencia: solo TF-IDF (totalmente offline), solo embedding Gemini y fusion de caracteristicas.
- Salida de probabilidades por clase (`predict_proba`) y utilidad `top_k` para recuperar las k clases mas probables.
- Cargador ligero (`CuisineModel`) con dependencias minimas y transformacion TF-IDF reimplementada para coincidir exactamente con scikit-learn.
- Serializacion de listas de ingredientes mediante la funcion `serialise`.
- No soporta tool calling, agentes, generacion de texto, vision, audio ni razonamiento multi-paso.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Docencia y comparacion de representaciones: usar los tres probes como referencia en asignaturas o tutoriales para contrastar TF-IDF frente a embeddings congelados de un modelo fundacional con una metodologia reproducible.
- Etiquetado exploratorio de recetas: clasificar listas de ingredientes en 20 cocinas en modo offline con la variante TF-IDF, util para organizar corpus pequenos o prototipos internos.
- Analisis de sesgo de representacion: estudiar en que cocinas el embedding de Gemini aporta y en cuales pierde frente a TF-IDF (el autor documenta peor lectura de ingredientes raros y distintivos).
- Base para experimentos de fusion de caracteristicas: reutilizar el esquema `[TF-IDF | alpha * embedding]` como plantilla para otras tareas de clasificacion de texto corto.
- Evaluacion de pipelines de embeddings: verificar que la configuracion de `gemini-embedding-001` (768 dimensiones, `task_type=CLASSIFICATION`) y la estandarizacion se aplican correctamente antes de integrarlas en sistemas mayores.
- Reproducibilidad de resultados academicos: cargar el `.npz` y el `inference.py` para replicar las cifras del informe sin depender de PyTorch ni de scikit-learn en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test del pliegue externo 0 (13.270 recetas):

| Modelo | Entrada | Macro-F1 | Accuracy |
|---|---|---:|---:|
| `tfidf` | TF-IDF de unigramas (~3k caracteristicas) | 0,698 | 0,779 |
| `embedding` | `gemini-embedding-001`, 768-d, estandarizado | 0,7065 | 0,789 |
| `feature_fusion` | `[TF-IDF | alpha * Gemini estandarizado / sqrt(768)]` | 0,720 | 0,796 |

Sobre los tres pliegues, los probes convergidos obtienen 0,705 (TF-IDF) y 0,711 (Gemini) de macro-F1, segun el informe citado en la model card.

## Requisitos de hardware

- Inferencia en CPU: los tres cabezales son lineales y el fichero de pesos es de ~0,0 GB; cabe en cualquier maquina.
- VRAM: no requiere GPU para la variante TF-IDF. La variante `embedding` y `feature_fusion` necesitan llamar a la API de Gemini para obtener el vector de 768 dimensiones.
- GPU recomendadas: no aplica; no hay calculo tensorial pesado en local.
- Cabe en cualquier GPU consumer (y en ninguna es necesaria).
- Despliegue: script Python con NumPy; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles; dependen de la llamada a la API de Gemini en las variantes que la usan.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Macro-F1 (test) | Licencia |
|---|---|---|---:|---:|---|
| `comp345-cuisine-linear-probes` (fusion) | Linear probe | No disponible | No aplica | 0,720 | MIT |
| `comp345-cuisine-linear-probes` (TF-IDF) | Linear probe | No disponible | No aplica | 0,698 | MIT |
| `comp345-cuisine-linear-probes` (embedding) | Linear probe | No disponible | No aplica | 0,7065 | MIT |
| Clasificadores supervisados sobre *What's Cooking* (referencias externas) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de produccion: el propio autor lo describe como artefacto de investigacion y docencia, no como etiquetador de recetas listo para uso real.
- Las etiquetas provienen de una unica fuente de Kaggle y reflejan su nocion de cocina; las fronteras entre cocinas como Southern US y Cajun Creole, o French e Italian, son difusas, y 30 recetas tienen etiquetas en conflicto.
- Las variantes basadas en Gemini requieren llamar a la API con `gemini-embedding-001`, `task_type=CLASSIFICATION` y 768 dimensiones; cualquier otra configuracion queda fuera de distribucion.
- El embedding de Gemini lee peor los ingredientes raros y distintivos; las recetas de cocinas poco representadas que dependen de un unico ingrediente inusual funcionan mejor con TF-IDF o con la fusion.
- Sin estandarizar el bloque Gemini, un probe mal entrenado cae a ~0,65 de macro-F1; es un error facil de cometer al reutilizar los pesos.
- Solo soporta ingles.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado para ello y no ofrece garantias.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si de clasificacion erronea en recetas ambiguas o con ingredientes fuera del vocabulario TF-IDF.

## Enlaces

- Hugging Face: https://huggingface.co/Karmin77/comp345-cuisine-linear-probes
- Repositorio de codigo: https://github.com/Karmin77/COMP345ProjectCuisine
- Demo web: https://huggingface.co/spaces/Karmin77/whats-cooking-cuisine
- Dataset *What's Cooking* (Kaggle): https://www.kaggle.com/c/whats-cooking
- Embeddings Gemini: https://ai.google.dev/gemini-api/docs/embeddings
