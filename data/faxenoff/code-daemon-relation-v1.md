# faxenoff/code-daemon-relation-v1

## Resumen

code-daemon-relation-v1 es un clasificador de relaciones de 117 millones de parametros desarrollado por el usuario faxenoff, disenado especificamente para construir grafos de conocimiento a partir de documentacion tecnica. El modelo recibe un pasaje de texto en el que se han marcado dos entidades mediante las etiquetas `[E1]…[/E1]` y `[E2]…[/E2]`, y responde en un unico paso hacia delante como se relacionan: semanticamente similares, una reemplaza o contradice a la otra, una depende de la otra, o ninguna relacion.

La propuesta diferencial frente al enfoque habitual es de eficiencia: la extraccion de relaciones tipadas suele delegarse a un modelo generativo grande que emite la respuesta token a token, mientras que este modelo la resuelve como una clasificacion unica de cuatro clases, lo que lo hace lo bastante barato como para barrer un corpus completo (del orden de 2 900 pares por segundo en una GPU de portatil RTX 5060). Su cabeza de clasificacion lee directamente las dos entidades marcadas en lugar de resumir todo el pasaje, de modo que puntua la relacion entre ellas y respetando el orden.

El modelo se distribuye bajo licencia MIT, con pesos en safetensors y artefactos compilados para TensorRT, ONNX, OpenVINO y CoreML. La version actual de los pesos (reemplazada el 12 de octubre de 2026) usa como backbone `hotchpotch/mMiniLMv2-L12-H384`, tambien MIT, y alcanza un macro-F1 de 0,598 en el conjunto de validacion retenido, frente al 0,57 de la version anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (XLM-R / mMiniLMv2-L12-H384), clasificacion de 4 clases |
| Parametros totales | 117.497.476 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (ventana practica; buckets de 64, 128 y 256) |
| Tipos de cuantizacion | FP16 (TensorRT, OpenVINO), FP32 (ONNX); otras no disponibles |
| Idiomas soportados | multilingue (prosa y comentarios de codigo en varios idiomas) y codigo |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, TensorRT engine, OpenVINO, CoreML |
| Modelo base | hotchpotch/mMiniLMv2-L12-H384 |
| Pipeline | text-classification |
| Tamano del repositorio | 30,5 GB (incluye motores compilados por plataforma) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en el backbone XLM-R `mMiniLMv2-L12-H384` (12 capas, dimension oculta 384), sobre el que se anade una cabeza de clasificacion de cuatro clases. La entrada se construye como un par (consulta vacia, pasaje marcado), donde las entidades van envueltas en tokens especiales `[E1]`/`[E2]` que forman parte del tokenizador. A diferencia de un bi-encoder, el cross-encoder procesa conjuntamente pasaje y entidades, lo que permite que la atencion modele la interaccion entre ambas y su orden.

La taxonomia se simplifico deliberadamente de ocho a cuatro clases porque, segun el autor, las fronteras mas finas (por ejemplo `replaced_by` frente a `contradicts`, o `depends_on` frente a `configured_by`) no estaban respaldadas por el contexto disponible. El entrenamiento emplea destilacion de conocimiento (tag `knowledge-distillation`) sobre el backbone destilado mMiniLMv2. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de relaciones tipadas entre dos entidades marcadas en un pasaje: `semantically_similar_to`, `supersedes_or_conflicts`, `depends_on` y `NO_RELATION` (abstencion).
- Lectura de contexto en prosa y en comentarios de codigo, en varios idiomas (backbone multilingue XLM-R).
- Extraccion en un unico paso hacia delante por par, con logits deterministas por bucket de longitud (el padding esta enmascarado).
- Regla de decision configurable: aceptar cuando `argmax != NO_RELATION` y `1 − softmax[NO_RELATION] ≥ tau` (tau recomendado en torno a 0,7).
- Despliegue compilado para TensorRT (FP16), ONNX Runtime (CUDA/CPU), OpenVINO (CPU/iGPU) y CoreML (Neural Engine de Apple).
- No incluye deteccion de entidades: clasifica pares que ya se le proporcionan.
- No soporta tool calling, agentes ni generacion de texto; es exclusivamente un clasificador.

## Casos de uso

- Construccion de grafos de conocimiento sobre documentacion tecnica: se extraen pares de entidades (APIs, librerias, configuraciones) y el modelo etiqueta cada arista como dependencia, sustitucion o similitud, generando un grafo navegable a partir de manuales y guias.
- Deteccion de APIs obsoletas: al clasificar pares como `supersedes_or_conflicts`, se pueden marcar funciones o endpoints reemplazados por alternativas mas recientes en una base de codigo o documentacion.
- Analisis de compatibilidad de dependencias: la clase `depends_on` permite inferir que un componente requiere o configura a otro, util para mapas de dependencias en pipelines de integracion.
- Indexacion masiva de corpus: con un rendimiento de hasta ~2 160 pares/s dentro de un indice real, es viable barrer repositorios completos de documentacion en minutos en una sola GPU de consumo.
- Enriquecimiento de bases de conocimiento internas: agregar aristas tipadas y con peso de confianza a wikis corporativas o bases de datos de ingenieria, filtrando por `tau` para obtener solo relaciones de alta precision.
- Pre-filtrado antes de un modelo generativo: usar el clasificador como primera etapa barata para descartar pares sin relacion y reservar el modelo grande solo para los candidatos prometedores, reduciendo coste computacional.
- Analisis de comentarios de codigo multilingues: al leer comentarios en varios idiomas, puede relacionar entidades descritas en distintos idiomas dentro de un mismo repositorio.

## Benchmarks y rendimiento

Resultados sobre el mismo conjunto retenido de 691 pares, mismo mapeo de 4 clases y misma maquina:

| Modelo | Parametros | macro-F1 | F1 "tiene relacion" | Precision | Recall | pares/s |
|---|---:|---:|---:|---:|---:|---:|
| code-daemon-relation-v1 | 117M | 0,598 | 0,798 | 0,786 | 0,811 | 351 |
| mDeBERTa-v3-xnli (zero-shot) | 279M | 0,194 | 0,699 | 0,538 | 0,997 | 61 |
| Siempre `NO_RELATION` | — | 0,158 | — | — | — | — |

F1 por clase del modelo (mismo conjunto): `NO_RELATION` 0,76; `semantically_similar_to` 0,64; `supersedes_or_conflicts` 0,47; `depends_on` 0,52.

Rendimiento por plataforma (batch 16, secuencia 256, equipo Intel Core Ultra 9 275HX + RTX 5060):

| Plataforma | pares/s |
|---|---:|
| TensorRT FP16, RTX 5060 | 2 942 |
| OpenVINO FP16, iGPU Intel | 111 |
| OpenVINO FP16, CPU | 44 |
| Apple M4 Neural Engine (seq 64 / 128 / 256) | 1 909 / 829 / 275 |

Dentro de un indice real con lotes amplios, el daemon sostiene ~2 160 pares/s y crea 1 000–1 350 relaciones/s; a ese ancho, el cuello de botella pasa a ser la tokenizacion, no la GPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 117M de parametros, la inferencia en FP16 requiere del orden de centenares de MB, muy por debajo de cualquier GPU moderna.
- GPU recomendadas: RTX 5060 (referencia del autor, 2 942 pares/s con TensorRT FP16); cualquier GPU NVIDIA con soporte TensorRT u ONNX Runtime CUDA.
- Cabe holgadamente en GPU de consumo; tambien funciona en iGPU Intel (OpenVINO, 111 pares/s), CPU (44 pares/s) y Neural Engine de Apple M4.
- Opciones de despliegue: TensorRT, ONNX Runtime (CPU/CUDA), OpenVINO, CoreML; el tokenizador se carga con Transformers (`AutoTokenizer`).
- Latencia y throughput: ver tabla de benchmarks; se recomienda enrutar pasajes cortos a motores de secuencia 64 (en iGPU, 4,6x mas rapido que secuencia 256).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | macro-F1 (4 clases) | Licencia | Enfoque |
|---|---:|---:|---:|---|---|
| code-daemon-relation-v1 | 117M | 256 | 0,598 | MIT | Clasificador cross-encoder entrenado |
| mDeBERTa-v3-xnli | 279M | no disponible | 0,194 | MIT (mDeBERTa) | NLI zero-shot por clase |
| Modelo generativo grande para extraccion | no disponible | no disponible | no disponible | variable | Generacion token a token |

El autor solo proporciona comparacion directa con mDeBERTa-v3-xnli en modo zero-shot; no hay datos publicados frente a otros clasificadores entrenados especificamente para extraccion de relaciones.

## Limitaciones y advertencias

- Taxonomia gruesa: solo tres tipos de relacion mas abstencion; no apta para ontologias finas.
- No detecta entidades: clasifica pares ya extraidos; el paso de NER/NEL debe hacersepreviamente.
- Entidades separadas por mas de 256 tokens no pueden clasificarse; es necesario que ambas marcas sobrevivan al truncamiento.
- macro-F1 global de 0,60 con clases desbalanceadas; `supersedes_or_conflicts` (0,47) y `depends_on` (0,52) son las mas debiles, con fronteras genuinamente ambiguas.
- Pensada para un punto de operacion de alta precision: es necesario ajustar `tau` y revisar por muestreo las aristas generadas.
- Riesgo de alucinacion de relaciones: el modelo puede asignar una clase a pares sin relacion real si el contexto es ambiguo; la compuerta sobre `NO_RELATION` mitiga pero no elimina el problema.
- Licencia MIT permite uso comercial, pero no se documentan sesgos especificos ni evaluacion por idioma o dominio.
- Los motores compilados de versiones anteriores de los pesos ya no estan en el repositorio; hay que recompilar si se usaban artefactos previos al 12 de octubre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faxenoff/code-daemon-relation-v1
- Modelo base: https://huggingface.co/hotchpotch/mMiniLMv2-L12-H384
