# ExclusiveMoviesOfficial/MR-EX-dialect-classifier-20261227

## Resumen

MR-EX-dialect-classifier-20261227 es un clasificador de dialectos del arabe en cinco clases (arabe estandar moderno, egipcio, del Golfo, levantino y magrebi) publicado por ExclusiveMoviesOfficial en el Hub de Hugging Face. Se construyo partiendo de un checkpoint BERT-base publico de CAMeL-Lab (12 capas, 768 dimensiones ocultas, vocabulario de 30.000 tokens, 109.085.189 parametros) y se ajusto como cabeza de clasificacion de secuencias con un total de 436.364.284 bytes de pesos en formato safetensors.

El dato mas relevante para evaluar el modelo es que su rendimiento medido en una muestra fija de 1.216 filas etiquetadas es de 0,6234 de exactitud, frente a un suelo de mayoria (responder siempre `msa`) de 0,7771, es decir, 15,37 puntos por debajo de un predictor constante. El propio autor lo publica explicitamente como artefacto de medicion, no como mejora, y advierte que no debe usarse en produccion ni citarse como avance sobre la linea base.

Su relevancia actual es, por tanto, metodologica: documenta de forma detallada y transparente un caso de ajuste fallido con desequilibrio extremo de clases, corpus sin columna de hablante y fuga potencial entre particiones, con matriz de confusion y despliegue por clase incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, 768 ocultas, vocabulario 30.000 tokens) con cabeza de clasificacion de secuencias (5 clases) |
| Parametros totales | 109.085.189 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`), orientado a identificacion de dialecto arabe |
| Licencia | `other` / `exclusive-movies-ltd-proprietary` (EXCLUSIVE MOVIES LTD, Egipto 2020, Reino Unido 2025); todos los derechos reservados |
| Formato de pesos | safetensors (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

La base es un encoder BERT de 12 capas y 768 dimensiones ocultas con vocabulario de 30.000 tokens, partiendo de un checkpoint BERT publico de CAMeL-Lab. Sobre esa base se anadio una cabeza de clasificacion de secuencias con cinco etiquetas: `msa`, `egyptian`, `gulf`, `levantine` y `maghrebi`. La identidad del release es MR EX.

El ajuste se realizo exclusivamente en CPU (el registro recoge `pin_memory` solicitado sin acelerador detectado), durante 3 epocas, con tasa de aprendizaje 2e-05, perdida ponderada por clase `[0.293, 0.938, 3.897, 4.022, 10.0]`, perdida final de entrenamiento de 0,5094 y 10.829,8 segundos de reloj de pared. No se menciona uso de RLHF ni de DPO. El corpus de entrenamiento tiene 15.548 filas, de las cuales 45 son `maghrebi`, 671 `levantine` y 966 `gulf`; carece de columna de hablante, por lo que un mismo hablante puede aparecer en ambos lados de la particion y todas las metricas de evaluacion son optimistas en una cuantia no medible. El autor senala explicitamente que la perdida de entrenamiento no fue una senal fiable de exactitud en este caso.

## Capacidades

- Clasificacion de texto en cinco etiquetas de dialecto arabe: `msa`, `egyptian`, `gulf`, `levantine`, `maghrebi`.
- Inferencia de embeddings de texto (etiqueta `text-embeddings-inference` y compatibilidad con endpoints del Hub).
- Entrada de texto plano con devolucion de etiqueta y puntuacion por clase, segun el pipeline `text-classification`.
- No dispone de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- Capacidad multilingue: limitada al arabe (`ar`); no se declaran otros idiomas.

## Casos de uso

- Analisis exploratorio de dialectos en corpus arabes: usar el modelo como primera etiqueta automatica en un conjunto de estudio y comparar su salida con una anotacion manual, con la precaucion de que rinde por debajo de un predictor constante de `msa`.
- Reproduccion de experimentos de clasificacion dialectal: sirve como linea base documentada junto a la cual medir modelos mejor ajustados, siempre reportando el suelo de 0,7771.
- Filtrado previo de datos con supervision humana: descartar o marcar muestras donde el modelo discrepa de la etiqueta de origen, dado que su recall en `egyptian` es de 0,7692 y en `msa` de 0,6561.
- Estudio de desequilibrio de clases: caso didactico para ilustrar el efecto de una perdida ponderada extrema (peso 10,0 en `maghrebi` con 45 ejemplos) sobre la precision global.
- Integracion tecnica de prueba en text-embeddings-inference: validar el despliegue de un BERT safetensors de 0,4 GB en infraestructura CPU antes de sustituirlo por un clasificador apto para produccion.
- Auditoria de calidad de corpus: el reparto por clase (945 filas de `msa`, 130 de `egyptian`, 121 de `gulf`, 19 de `levantine`, 1 de `maghrebi` en la muestra de evaluacion) sirve para dimensionar cuantas muestras por clase se necesitan antes de intentar entrenar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud | 0,6234 |
| Filas evaluadas | 1.216 |
| Suelo de mayoria (responder siempre `msa`) | 0,7771 |
| Diferencia frente al suelo | -0,1537 |
| Perdida final de entrenamiento | 0,5094 |

Despliegue por clase:

| Clase | Soporte | Recall |
|---|---|---|
| msa | 945 | 0,6561 |
| egyptian | 130 | 0,7692 |
| gulf | 121 | 0,2231 |
| levantine | 19 | 0,5789 (anecdota, no puntuable) |
| maghrebi | 1 | 0,0000 (anecdota, no puntuable) |

Matriz de confusion (filas = real, columnas = predicho; orden msa, egyptian, gulf, levantine, maghrebi):

```
msa          620   199    73    51     2
egyptian      21   100     5     4     0
gulf          70    11    27    12     1
levantine      4     4     0    11     0
maghrebi       1     0     0     0     0
```

El autor documenta que el modelo repartio las 945 filas de `msa` por todas las clases (325 etiquetadas como otra cosa) y recupero `gulf` solo 27 de 121 veces. No se publican comparativas con MMLU, HumanEval, GSM8K ni otros benchmarks estandar, por no ser aplicables a una tarea de clasificacion dialectal.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (0,4 GB de safetensors); el modelo puede ejecutarse en CPU sin acelerador, segun consta en el propio registro de entrenamiento.
- GPU recomendadas: cualquier GPU consumer, incluso integradas; no requiere A100, H100 ni RTX 4090.
- Cabe sobradamente en GPU consumer: desde GTX 1060 hasta RTX 4090, y en CPU.
- Opciones de despliegue: `transformers` con pipeline `text-classification`, Text Embeddings Inference (etiqueta oficial) y endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo de 3 epocas sobre 15.548 filas en CPU requirio 10.829,8 segundos, lo que da una referencia indirecta del coste por tanda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clases | Rendimiento | Licencia |
|---|---|---|---|---|---|
| MR-EX-dialect-classifier-20261227 | 109 M | No disponible | 5 dialectos | 0,6234 frente a suelo 0,7771 | Propietaria (EXCLUSIVE MOVIES LTD), todos los derechos reservados |
| Checkpoint BERT-base de CAMeL-Lab (base) | No disponible en la informacion | No disponible | No aplica sin ajustar | No disponible | No disponible en la informacion |
| Predictor constante `msa` | 0 | No aplica | 1 | 0,7771 | No aplica |

No se dispone de datos comparativos de otros clasificadores dialectales arabes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no supera el suelo de mayoria: pierde 15,37 puntos de exactitud frente a responder siempre `msa`, por lo que su uso en produccion esta descartado segun el propio autor.
- Clases `levantine` y `maghrebi` son anecdotas no puntuables: 19 y 1 fila respectivamente en la muestra de evaluacion. La clase `maghrebi` tiene 45 ejemplos en el corpus de entrenamiento, cantidad insuficiente para aprenderla, y su recall medido es 0,0000.
- Recall de `gulf` de 0,2231: se recuperan 27 de 121 casos.
- El corpus carece de columna de hablante, de modo que una misma persona puede figurar en entrenamiento y evaluacion; todas las cifras publicadas son optimistas en una cuantia no medible.
- Riesgo de sobreajuste al desequilibrio: la perdida ponderada con peso 10,0 para `maghrebi` y 4,022 para `levantine` degrada la clasificacion de la clase mayoritaria.
- Licencia propietaria `exclusive-movies-ltd-proprietary`: todos los derechos reservados, uso comercial sujeto al texto completo de `LICENSE`, que no debe modificarse. Los componentes de terceros conservan sus propios terminos (datos de entrenamiento del corpus dialectal de ArSarcasm-v2).
- Longitud de contexto y esquemas de cuantizacion no disponibles; no se recomienda inferir maximos por analogia con la arquitectura base.
- Pendiente de confirmar la compatibilidad de la cadena de responsabilidad de la licencia para cualquier uso derivado, especialmente en combinacion con los datos de ArSarcasm-v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-dialect-classifier-20261227
- Licencia del modelo: archivo `LICENSE` en el propio repositorio del Hub
- Corpus de datos dialectales citado: ArSarcasm-v2 (referenciado por el autor, sin URL en la informacion proporcionada)
- Checkpoint base: BERT-base de CAMeL-Lab (referenciado por el autor, sin URL en la informacion proporcionada)
