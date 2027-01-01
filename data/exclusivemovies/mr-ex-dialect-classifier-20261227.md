# ExclusiveMovies/MR-EX-dialect-classifier-20261227

## Resumen

MR EX es un clasificador de dialectos del arabe developed por ExclusiveMovies, publicado en Hugging Face el 27 de diciembre de 2026. Clasifica texto arabe en cinco clases: `msa` (arabe estandar moderno), `egyptian`, `gulf`, `levantine` y `maghrebi`. Parte de una arquitectura BERT-base (12 capas, 768 dimensiones ocultas, vocabulario de 30.000 tokens) afinada con una cabeza de clasificacion de secuencias, con 109.085.189 parametros y un repositorio de 0,4 GB en formato safetensors.

Su relevancia principal es negativa y asi lo declara el propio autor: el modelo **no supera la linea base mayoritaria**. Sobre una muestra fija de 1.216 filas, obtiene una exactitud de 0,6234 frente a un suelo de 0,7771 (predecir siempre `msa`), lo que supone un delta de -0,1537. Se publica como artefacto medido para experimentacion, no como mejora. El corpus de entrenamiento (15.548 filas) carece de columna de hablante y las clases `levantine` (671 filas) y `maghrebi` (45 filas) tienen soporte insuficiente para un entrenamiento fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base con cabeza de clasificacion de secuencias (12 capas, 768 ocultas, vocabulario de 30.000 tokens) |
| Parametros totales | 109.085.189 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | arabe (ar) |
| Licencia | proprietary-exclusive-movies-ltd (Other; propietaria, EXCLUSIVE MOVIES LTD) |
| Formato de pesos | safetensors (436.364.284 bytes; sha256 `0957abbf02ec0d7988543ea2bafae5a44e7e1dcf668f5531ae00c7ccad47e33a`) |

## Arquitectura y entrenamiento

El modelo parte de un checkpoint BERT publico de CAMeL-Lab (acreditado en la model card) y se afina como clasificador de cinco clases. El entrenamiento se realizo exclusivamente en CPU, sin acelerador, durante 3 epocas con tasa de aprendizaje 2e-05 y una funcion de perdida ponderada por clase con pesos `[0.293, 0.938, 3.897, 4.022, 10.0]`. La perdida final de entrenamiento fue 0,5094, con un tiempo de pared de 10.829,8 segundos.

El corpus de entrenamiento contiene 15.548 filas, de las cuales 45 son `maghrebi`, 671 `levantine` y 966 `gulf`. El autor advierte de dos problemas estructurales: la perdida de entrenamiento no correlaciona con la exactitud de la tarea, y el corpus no tiene columna de hablante, de modo que un mismo hablante puede aparecer en ambos lados del split y las cifras de evaluacion son optimistas en una cuantia no medible. El autor no reporta deep learning clasico adicional como RLHF o DPO; el entrenamiento es una afinacion supervisada estandar de clasificacion.

La innovacion tecnica destacable aqui es de signo documental: la model card publica la matriz de confusion completa y las cifras de soporte por clase, incluyendo la advertencia de que `levantine` (19 filas) y `maghrebi` (1 fila) son anecdotas y no soportan una cifra de recall.

## Capacidades

- Clasificacion multiclase de dialectos arabes en cinco categorias: `msa`, `egyptian`, `gulf`, `levantine`, `maghrebi`.
- Salida de probabilidades o etiqueta unica por texto, etiquetado con 1,216 filas de evaluacion.
- Rendimiento notable en `egyptian` (recall 0,7692 sobre 130 filas) y aceptable en `msa` (recall 0,6561 sobre 945 filas).
- Capacidad practicamente nula en `gulf` (recall 0,2231 sobre 121 filas) y anecdota en `levantine` y `maghrebi`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues fuera del arabe.
- Compatible con `text-embeddings-inference` segun los tags del Hub.

## Casos de uso

- Experimentacion academica con dialectos arabes: uso como linea base reproducible de clasificacion de cinco clases, comparable con el suelo mayoritario de 0,7771. Adecuado solo si se cita la cifra de suelo junto con la exactitud.
- Auditoria de modelos dialectales: servir como punto de partida para medir sesgos hacia `msa` y documentar el colapso de clases minoritarias en corpus desbalanceados.
- Estudio de desbalance en clasificacion: el modelo y su matriz de confusion son un caso concreto de exito de `egyptian` (0,7692) y fracaso de `gulf` (0,2231) con un corpus de 15.548 filas.
- Analisis de corpus crepusculares: clasificar texto arabe generico y filtrar los que el modelo etiqueta con alta confianza como `egyptian` o `msa`, siempre en investigacion y nunca como decision automatizada.
- Ensenanza de ML en castellano: ejemplo de model card honesta que reporta delta negativo y advierte explicitamente de que la perdida de entrenamiento no valida la tarea.
- No es adecuado para produccion en atencion al cliente, moderacion de contenido, analisis de sentimiento regional ni cualquier pipeline donde se necesite una clasificacion dialectal fiable; el autor lo prohibe de forma explicita.

## Benchmarks y rendimiento

Datos publicados en la model card sobre una muestra fija de 1.216 filas:

| Metrica | Valor |
|---|---|
| Exactitud | 0,6234 |
| Filas evaluadas | 1.216 |
| Suelo mayoritario (predecir siempre `msa`) | 0,7771 |
| Delta frente al suelo | -0,1537 |

Recall por clase con soporte:

| Clase | Soporte | Recall |
|---|---|---|
| msa | 945 | 0,6561 |
| egyptian | 130 | 0,7692 |
| gulf | 121 | 0,2231 |
| levantine | 19 | 0,5789 (anecdota) |
| maghrebi | 1 | 0,0000 (anecdota) |

Matriz de confusion (filas = real, columnas = predicho; orden msa, egyptian, gulf, levantine, maghrebi):

```
msa          620   199    73    51     2
egyptian      21   100     5     4     0
gulf          70    11    27    12     1
levantine      4     4     0    11     0
maghrebi       1     0     0     0     0
```

El modelo dispersa 325 de las 945 filas de `msa` hacia otras clases y solo recupera 27 de las 121 filas de `gulf`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandares del Hub en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 (el repo ocupa 0,4 GB); podria reducirse a ~0,2 GB en FP16 y ~0,1 GB en cuantizacion int8. No se publican cifras oficiales.
- GPU recomendadas: no disponibles en la model card; dada la escala de BERT-base, es desplegable en cualquier GPU consumer y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) y en CPU sin acelerador.
- Opciones de despliegue: transformers (libreria declarada), text-embeddings-inference (tag del Hub), servidores compatible con endpoints. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor indica entrenamiento en CPU con `pin_memory` sin acelerador; no se reportan numeros de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR EX (este) | 109M | no disponible | Exactitud 0,6234, delta -0,1537 frente al suelo 0,7771 | propietaria (EXCLUSIVE MOVIES LTD) | Hugging Face (11 descargas, 0 likes) |
| Suelo mayoritario (siempre `msa`) | 0 | n/a | 0,7771 | n/a | Trivial |
| Checkpoint base CAMeL-Lab BERT | no disponible en esta ficha | no disponible | no disponible | no disponible | Publico (acreditado en la model card) |

No se han facilitado datos de modelos comparables especificos de clasificacion dialectal arabe (por ejemplo, variantes afinas de AraBERT). La unica comparativa documentada es frente al suelo mayoritario, donde el modelo pierde por 15,4 puntos.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo **no supera la linea base mayoritaria**; no debe citarse como mejora frente a ella.
- Sesgo severo hacia `msa`: 325 de las 945 filas reales de `msa` se clasifican en otras clases; `gulf` se recupera solo en 27 de 121 casos.
- `levantine` (19 filas) y `maghrebi` (1 fila) son anecdotas; el recall de `maghrebi` es 0,0000 y no puede interpretarse.
- El corpus de entrenamiento carece de columna de hablante; todas las cifras de evaluacion son optimistas en una cuantia no medible.
- El corpus tiene solo 45 filas `maghrebi` y 671 `levantine` sobre 15.548 totales; es insuficiente para entrenar esas clases.
- La perdida de entrenamiento (0,5094) no es un indicador de calidad: el mismo checkpoint pierde 15,4 puntos frente a una respuesta constante.
- Uso previsto declarado: artefacto de investigacion para experimentos de identificacion dialectal. No usar en produccion.
- Licencia propietaria, todos los derechos reservados por EXCLUSIVE MOVIES LTD (Egipto, 2020; Reino Unido, 2025); el archivo `LICENSE` es el texto completo y no debe modificarse. Se desconoce si permite uso comercial.
- El corpus de entrenamiento procede de ArSarcasm-v2 y la licencia no reclama propiedad sobre el; los componentes de terceros conservan sus terminos.
- No hay informacion sobre el numero de descargas y likes: 11 descargas y 0 likes en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/MR-EX-dialect-classifier-20261227
- Licencia: https://huggingface.co/ExclusiveMovies/MR-EX-dialect-classifier-20261227/blob/main/LICENSE
- Corpus de entrenamiento citado: ArSarcasm-v2 (sin enlace directo en la informacion disponible)
- Checkpoint base acreditado: CAMeL-Lab BERT (sin enlace directo en la informacion disponible)
