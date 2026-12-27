# Gowtham25/tomato-c3v

## Resumen

C3V (Cascade Conformal Cache Verifier) es un verificador de equivalencia de respuestas disenado para semantic caches de gateways LLM. Lo desarrolla Gowtham25 como parte de Tomato AI Platform y resuelve un problema concreto: decidir si una respuesta cacheada para la consulta A es segura de servir para la consulta B, cuando la similitud coseno de embeddings apunta en direccion equivocada (por ejemplo, "Kerala" frente a "Karnataka", o "refund" frente a "cancel"). Segun la model card, en pares casi duplicados dificiles con coseno de gemini-embedding mayor o igual a 0,92 se sirvio una respuesta incorrecta el 63 % de las veces.

El modelo no es un LLM: es un MLP de 69.633 parametros (542 a 128 a 1) que consume los embeddings estaticos de `minishlab/potion-base-8M` (256 dimensiones) junto con caracteristicas lexicas, de desajuste de slots y de alineamiento de tokens residuales. Se ejecuta en CPU con numpy unicamente, en torno a 0,4 ms por par, lo que lo hace apto para la ruta caliente de un gateway. Su interes actual es que combina verificacion de equivalencia de respuestas con prediccion conformal (Learn-Then-Test) para acotar la probabilidad de acierto erroneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 542 -> 128 -> 1 (ReLU, dropout 0,1), temperatura 1,5 |
| Parametros totales | 69.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de pares de consultas; entrada de 542 caracteristicas) |
| Tipos de cuantizacion | no disponible (pesos en numpy, fichero `c3v.npz` de 279 KB) |
| Idiomas soportados | en, hi |
| Licencia | no disponible |
| Formato de pesos | NPZ de numpy (`c3v.npz`) |
| Dimension de entrada | 542 caracteristicas derivadas de dos embeddings de 256 d |
| Libreria | numpy (mas `re` en `verifier.py`) |
| Pipeline | text-classification |
| Salida | `accept` / `reject` / `escalate` mas puntuacion |

## Arquitectura y entrenamiento

La entrada son dos consultas y sus embeddings estaticos de `minishlab/potion-base-8M` (256 dimensiones, normalizados L2), los mismos vectores que el gateway ya calcula para la cache. A partir de ellos se construyen 542 caracteristicas: producto elemento a elemento u por v y valor absoluto de u menos v; cosenos de prefijos Matryoshka en 32, 64, 128 y 256 dimensiones junto con la brecha entre granularidad gruesa y fina; solapamiento lexico por Jaccard de palabras y de trigramas de caracteres; indicadores de desajuste de slots (numeros, identificadores, negacion, palabras de polaridad como cancel o refund, palabra interrogativa y alfabeto); alineamiento de tokens residuales, que incrusta solo las palabras de contenido que difieren entre A y B y mide cuanto encaja lo sobrante de cada lado con lo del otro (un cambio de sinonimo alinea, un cambio de entidad no); y acuerdo de orden de los tokens compartidos, que detecta inversiones del tipo "A a B" frente a "B a A".

La decision es en cascada. Una puntuacion mayor o igual que tau_hi(epsilon) acepta localmente; tau_hi se fija mediante Learn-Then-Test (tests binomiales con correccion de Bonferroni sobre una rejilla fija), de modo que P(hit erroneo | aceptar) es menor o igual que epsilon con probabilidad al menos 1 menos delta, cuando el umbral es certificable. Una puntuacion por debajo de tau_lo rechaza localmente, perdiendo como maximo el 5 % de los hits verdaderos. En el caso intermedio se escala: el gateway exige ademas coseno de gemini-embedding mayor o igual a 0,92 y puntuacion mayor o igual que 0,65 (veto).

El entrenamiento usa pares de consultas generados con Gemini, etiquetados por dos pasadas de juez a temperatura 0 y conservando solo los pares en que ambos jueces coinciden, del dataset `Gowtham25/tomato-cache-equivalence`, que incluye un lote `edge` con pares minimos dirigidos derivados de un analisis de errores de la v1. Se anaden pares publicos de parafraseo: PAWS y GLUE (QQP, MRPC, STS-B), unos 136 000 pares en total, con QQP ponderado a 0,5 por ruido de etiquetas. Las particiones son disjuntas por consulta semilla (md5 % 100: menos de 70 entrenamiento, menos de 85 calibracion, resto test), de modo que los parafraseos de una misma consulta nunca cruzan particiones. La calibracion da temperatura 1,5 y tau_lo 0,262; Learn-Then-Test certifica tau_hi = 0,875 con epsilon = 10 % y delta = 0,05, y con epsilon menor o igual al 5 % no hay certificacion posible, por lo que la aceptacion local se desactiva (tau_hi > 1).

## Capacidades

- Clasificacion binaria de equivalencia de respuestas entre dos consultas, orientada a decidir si una respuesta cacheada es valida para una nueva pregunta.
- Deteccion de cambios de entidad, numero, identificador, negacion, polaridad y unidad mediante indicadores de desajuste de slots.
- Deteccion de inversiones de orden entre tokens compartidos ("de A a B" frente a "de B a A").
- Distincion entre cambio de sinonimo o alias (alineamiento de tokens residuales positivo) y cambio de entidad (negativo).
- Inferencia en CPU con numpy, sin GPU, con entorno minimo (`numpy` y `re`).
- Tolerancia a errores tipograficos, muletillas, cambios de registro, reordenaciones y alias en los hits verdaderos.
- Decision en tres vias con umbrales calibrados conformalmente (aceptar, rechazar, escalar).
- Soporte multilingue limitado al ingles y al hindi (incluye indicador de alfabeto).
- No es un generador: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Cache semantica en un gateway LLM: el modelo se inserta en la ruta de decision antes de servir una respuesta cacheada al usuario; gracias a su coste de 0,4 ms por par y a sus 279 KB, puede ejecutarse en cada peticion sin anadir latencia perceptible.
- Filtrado de falsos positivos por coseno alto: cuando la cache propone un hit con coseno de embeddings alto pero distinta entidad, numero o unidad, el verificador rechaza o escala, reduciendo el porcentaje de respuestas erróneas servidas del 38,0 % (v1) al 12,1 % (v2) en los pares de test que llegan a verificacion.
- Soporte de preguntas y respuestas sobre catalogos o documentacion tabular: los indicadores de numeros, identificadores, unidades y palabras de polaridad evitan servir respuestas que citan un importe, una fecha o un identificador diferentes.
- Pre-filtrado de peticiones antes de una comprobacion adicional con un modelo mayor: la via `escalate` activa solo la llamada extra cuando el verificador no es concluyente, lo que ahorra llamadas a modelos de embedding o de juicio.
- Intraestructura de bajo coste o entornos sin GPU: al depender solo de numpy y correr en un nucleo de CPU, encaja en contenedores ligeros, funciones serverless o gateways desplegados en maquinas sin acelerador.
- Auditoria de calidad de una cache existente: aplicandolo offline sobre pares historicos de consultas se pueden cuantificar los hits verdaderos conservados y los falsos hits evitados antes de activar politicas de aceptacion mas agresivas.
- Control de riesgo con garantia conformal en entornos sensibles: el umbral tau_hi de Learn-Then-Test permite fijar epsilon = 10 % y delta = 0,05 de forma documentada, o desactivar la aceptacion local si se exige un error menor o igual al 5 %.

## Benchmarks y rendimiento

AUC (v2 frente a v1), particion de test retenida y disjunta por semilla segun la model card:

| Conjunto | v1 | v2 (este modelo) |
|---|---|---|
| Todos los pares de dominio (3.066) | 0,667 | 0,825 |
| Pares originales (1.410) | 0,834 | 0,794 |
| Pares de casos limite (1.656) | 0,504 | 0,851 |
| PAWS publico de test | 0,741 | 0,674 |
| Coseno estatico, referencia (todos los pares de dominio) | 0,478 | 0,478 |

Bajo la regla de cache del gateway (misma firma de slots, coseno de gemini-embedding mayor o igual a 0,92, C3V mayor o igual a 0,65), sobre los 2.383 pares de test que llegan a verificacion. La comprobacion de embeddings sola aceptaria 1.475 pares, de los cuales 736 son incorrectos:

| Conjunto | v1: aceptados / erroneos (tasa) / hits verdaderos conservados | v2: aceptados / erroneos (tasa) / hits verdaderos conservados |
|---|---|---|
| Todos | 324 / 123 (38,0 %) / 18,7 % | 430 / 52 (12,1 %) / 35,2 % |
| Pares originales | 124 / 27 (21,8 %) / 25,4 % | 112 / 24 (21,4 %) / 23,0 % |
| Pares de casos limite | 200 / 96 (48,0 %) / 15,0 % | 318 / 28 (8,8 %) / 41,9 % |

Detalle por tipo de edicion (v1 a v2): respuestas erroneas por cambio de formato 40 a 0, cambio de operacion 22 a 5, inversion de direccion 25 a 11. Hits verdaderos conservados: reordenados 8 a 83, erratas 15 a 53, muletillas y registro 68 a 133, alias 7 a 19. Tamano y velocidad: 69.633 parametros, 279 KB y unos 0,4 ms por par en un nucleo de CPU incluyendo los vectores de palabra.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo corre en CPU.
- Memoria: 279 KB de pesos (`c3v.npz`) mas el modelo estatico de embeddings `minishlab/potion-base-8M` cargado en memoria.
- GPU recomendadas: no son necesarias; el autor indica explicitamente CPU.
- Cabe en cualquier maquina consumer: desde un portatil o un contenedor sin acelerador.
- Opciones de despliegue: `verifier.py` es autocontenido (numpy y `re`) y se importa directamente; la model card muestra el uso con `StaticModel` de `model2vec` para los embeddings. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, y por su naturaleza de modelo numpy no aplica el ecosistema de inferencia LLM.
- Latencia y throughput: alrededor de 0,4 ms por par en un nucleo de CPU incluyendo los vectores de palabra (la model card cita tambien 0,3 ms en la introduccion); el throughput no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| C3V (este modelo) | 69.633 | MLP sobre caracteristicas; verifica equivalencia de respuestas con decision conformal | no aplica (par de consultas) | no disponible | Hugging Face, repo `Gowtham25/tomato-c3v`, codigo propio |
| Comprobacion por coseno de gemini-embedding (referencia en la model card) | no disponible | Similitud vectorial pura | no aplica | no disponible | Servicio de embedding externo |
| Coseno estatico de potion-base-8M (referencia en la model card) | aproximadamente 8M en el codificador | Similitud vectorial estatica | no aplica | no disponible en la informacion proporcionada | Hugging Face, `minishlab/potion-base-8M` |

No se han encontrado en la informacion disponible otros verificadores de cache semantica directamente comparables.

## Limitaciones y advertencias

- No es una regla de aceptacion autonoma a tasas de error estrictas: en este conjunto de calibracion adversarial, Learn-Then-Test solo certifica un umbral de aceptacion local con epsilon = 10 %, no con epsilon entre el 1 % y el 5 %, donde la aceptacion local queda desactivada.
- La model card se corta en la seccion de limitaciones; no se dispone del resto de advertencias del autor.
- La licencia no aparece en la informacion proporcionada, de modo que el uso comercial no puede evaluarse: hay que consultar el repositorio antes de produccion.
- El rendimiento empeora respecto a v1 en los pares originales (AUC 0,834 a 0,794) y en PAWS (0,741 a 0,674), porque los datos de dominio pesan 10 veces mas que los pares publicos; ademas el modelo conserva menos hits verdaderos en los pares originales (25,4 % a 23,0 %).
- La comparativa de falsos positivos se mide bajo la regla de cache del gateway (firma de slots, coseno de gemini-embedding mayor o igual a 0,92 y veto de 0,65); fuera de ese contexto las cifras de aceptacion no son directamente trasladables.
- Solo cubre ingles y hindi; el resto de idiomas no esta soportado explicitamente.
- Deteccion imperfecta de los cambios que motivaron su creacion: quedan respuestas erroneas por opcion de cambio (5 en v2) y por inversion de direccion (11 en v2).
- Riesgo residual de falsos positivos: la tasa de respuestas erroneas entre las aceptadas es del 12,1 % en el conjunto de test completo, por lo que no elimina el riesgo de servir respuestas incorrectas.
- Depende de los embeddings de `potion-base-8M` y, en la configuracion del gateway, de gemini-embedding; un cambio de version de esos modelos invalida la calibracion de umbrales.
- Repositorio sin descargas ni likes en el momento de la consulta (0/0), con licencia no disponible: conviene tratar el proyecto como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gowtham25/tomato-c3v
- Dataset de entrenamiento: https://huggingface.co/datasets/Gowtham25/tomato-cache-equivalence
- Plataforma que lo integra (Tomato AI Platform): https://github.com/gowtham-source/tomato-ai-platform
- Modelo de embeddings estaticos potion-base-8M: https://huggingface.co/minishlab/potion-base-8M
- PAWS: https://huggingface.co/datasets/google-research-datasets/paws
- GLUE (QQP, MRPC, STS-B): https://huggingface.co/datasets/nyu-mll/glue
