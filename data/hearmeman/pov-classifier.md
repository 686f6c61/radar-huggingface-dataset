# Hearmeman/pov-classifier

## Resumen

`Hearmeman/pov-classifier` es un clasificador binario de imagenes desarrollado por el usuario Hearmeman que responde a una pregunta concreta: si la camara corresponde al punto de vista (POV) de uno de los participantes de la escena. Se considera POV cuando la camara la sostiene o lleva montada una persona de la escena y enfoca su propio cuerpo o el de su pareja; el resto de encuadres (terceros, selfies, tripode) se etiqueta como no POV. El modelo fue construido especificamente para ordenar conjuntos de imagenes para adultos (NSFW) por angulo de camara y solo se entreno y evaluo con ese tipo de material.

Tecnicamente es un ensemble de dos componentes sobre modelos base de vision: un DINOv2-large afinado parcialmente (bloques superiores, normalizacion final y cabeza lineal) y una regresion logistica sobre caracteristicas congeladas de DINOv2-base y SigLIP2-so400m-patch14-384. La salida final es la media de ambas puntuaciones. El repositorio pesa 0,7 GB y contiene solo los bloques afinados, la cabeza y los pesos de la regresion, mientras que los tres modelos base se descargan del Hub.

Su relevancia es acotada pero practica: cubre una tarea de clasificacion de angulo de camara poco cubierta por modelos generalistas, con metricas de validacion cruzada publicadas (ROC AUC 0,98 y average precision 0,95) y una licencia Apache 2.0 permisiva. No es un modelo de proposito general y su dominio de aplicacion es estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble: DINOv2-large parcialmente afinado (ViT) + regresion logistica sobre caracteristicas congeladas de DINOv2-base y SigLIP2-so400m-patch14-384 |
| Parametros totales | 75.597.570 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagen, sin componente linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina dos ramas. La primera es `facebook/dinov2-large` con los 18 primeros bloques del transformer congelados y los 6 bloques superiores, la normalizacion final y una cabeza lineal afinados sobre las etiquetas; utiliza el token CLS junto con la media de los tokens de parche, promediados sobre la imagen y su reflejo. La segunda rama es una regresion logistica entrenada sobre caracteristicas congeladas: por un lado, caracteristicas [CLS, media de parches] normalizadas en L2 de `facebook/dinov2-base`; por otro, caracteristicas [pooled, media de parches] de `google/siglip2-so400m-patch14-384`. La puntuacion final es el promedio de ambas salidas. El archivo `model.safetensors` contiene unicamente los bloques afinados, la cabeza y los pesos de la regresion, sin pickle, y los tres modelos base se descargan del Hub.

El entrenamiento se realizo con aproximadamente 1.500 imagenes fijas para adultos etiquetadas a mano (493 POV, incluidas POV desde la perspectiva femenina) mas 117 imagenes confirmadas como no POV. Las etiquetas provienen de un unico anotador y las imagenes no se distribuyen con el modelo. No se documentan datos sobre numero de tokens, composicion detallada del dataset ni uso de RLHF o DPO, lo cual es coherente con un clasificador supervisado de vision.

## Capacidades

- Clasificacion binaria de imagenes: determina si el angulo de camara es POV o no POV.
- Deteccion de POV desde la perspectiva femenina (mirando hacia abajo al propio cuerpo o hacia arriba a la pareja), que cuenta como POV.
- Procesamiento por lotes de imagenes individuales o carpetas completas mediante el script `pov_classifier.py`.
- Ejecucion en CUDA, MPS o CPU segun disponibilidad.
- Salida de probabilidades calibradas de forma aproximada, pensada para aplicar umbrales de decision.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No procesa video: solo imagenes fijas.

## Casos de uso

- Filtrado y ordenacion de conjuntos de imagenes para adultos por angulo de camara: el modelo permite separar automaticamente imagenes POV del resto para organizar catalogos o pipelines de curacion de datasets NSFW.
- Etiquetado previo de datasets de entrenamiento: con umbrales de 0,8-0,9 se autoaceptan imagenes POV y se envia la banda 0,3-0,8 a revision humana, reduciendo el coste de anotacion manual.
- Control de calidad en plataformas de contenido: clasificar imagenes subidas por usuarios para aplicar politicas diferenciadas por angulo de camara, usando la probabilidad como senal de decision.
- Moderacion asistida con revision humana: enviar a un operador las imagenes con puntuacion intermedia (0,3-0,8) donde el modelo no es concluyente.
- Investigacion sobre sesgos de perspectiva en imagenes: analizar la distribucion de angulos de camara en corpus de imagenes mediante la probabilidad devuelta por el clasificador.
- Pipelines de deduplicacion o agrupacion por perspectiva: usar la etiqueta POV/no POV como variable adicional para segmentar colecciones antes de otras tareas de vision.
- Integracion en herramientas de escritorio o scripts locales: el script incluido acepta rutas a imagenes o carpetas y genera un JSON de puntuaciones, util para procesos offline en CPU o MPS.

## Benchmarks y rendimiento

Evaluacion mediante validacion cruzada de 5 pliegues, donde cada imagen se puntua por un modelo que nunca la vio durante el entrenamiento:

| Umbral | Precision | Recall |
|---|---|---|
| 0,5 | 85% | 92% |
| 0,7 | 91% | 83% |
| 0,8 | 94% | 74% |
| 0,9 | 97% | 61% |

ROC AUC 0,98 y average precision 0,95, con una tasa base de POV del 30%. El autor advierte que los recuentos son modestos (entre 9 y 77 falsos positivos segun el umbral) y que las cifras deben leerse con un margen de aproximadamente ±2-3 puntos. La precision es mas baja en primeros planos de terceros cercanos al POV.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,7 GB y requiere descargar ademas los tres modelos base (DINOv2-large, DINOv2-base y SigLIP2-so400m-patch14-384), por lo que la huella en memoria es considerablemente mayor que el tamano del repo.
- GPU recomendadas: no se especifican. El codigo soporta CUDA, MPS y CPU.
- Cabe en GPU de consumo: si, al ser un clasificador de imagenes con modelos ViT de tamano base/large, aunque el consumo concreto depende de los modelos base descargados y del tamano de lote.
- Opciones de despliegue: el autor proporciona un script propio (`pov_classifier.py`) con la clase `POVClassifier`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. Se trata de un clasificador especializado en angulo de camara POV para imagenes para adultos, una tarea sin alternativas directas documentadas en los datos proporcionados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hearmeman/pov-classifier | 75,6 M (pesos del repo) | no aplica | ROC AUC 0,98; AP 0,95 | apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo imagenes fijas: los fotogramas de video no fueron validados.
- Los casos mas dificiles son los planos de terceros cercanos al POV (encuadre cerrado o mirando hacia abajo al cuerpo); la mayoria de falsos positivos son de este tipo.
- El POV desde la perspectiva de la mujer (mirando hacia abajo a su propio cuerpo o hacia arriba a la pareja) cuenta como POV, lo que puede no coincidir con otras definiciones.
- Las etiquetas reflejan la definicion de POV de un unico anotador; los casos limite dependen de ese criterio.
- Conjunto de entrenamiento pequeno (aproximadamente 1.500 imagenes mas 117 negativas): la calibracion de confianza es aproximada.
- Entrenado y evaluado solo con material para adultos (NSFW); el rendimiento en otros dominios sera peor.
- El tag `not-for-all-audiences` indica que el modelo esta pensado para contenido sensible.
- Riesgo de sesgo derivado de un dataset pequeno y de un unico anotador.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los modelos base descargados del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hearmeman/pov-classifier
- Modelo base DINOv2-large: https://huggingface.co/facebook/dinov2-large
- Modelo base DINOv2-base: https://huggingface.co/facebook/dinov2-base
- Modelo base SigLIP2: https://huggingface.co/google/siglip2-so400m-patch14-384
