# KnightParzivalll/SGEM-MSN

## Resumen

SGEM-MSN es una red siamesa multiescala (_multi-scale Siamese network_) para puntuar la similitud visual entre dos componentes rasterizados extraidos de expresiones matematicas. Un componente puede ser un simbolo completo, parte de un simbolo o varios trazos unidos. El modelo devuelve una puntuacion de similitud en el rango 0 a 1, que segun el autor no debe interpretarse como probabilidad calibrada. Lo publica el usuario de Hugging Face KnightParzivalll bajo licencia Apache 2.0.

El modelo se enmarca en el proyecto SGEM (Sistema de Gestion/Evaluacion de Expresiones Matematicas, segun se desprende de la documentacion del autor) y se distribuye como un checkpoint PyTorch (`SGEM-MSN.pt`) acompanado de un modulo independiente `msn.py` con el preprocesado y la inferencia. Se entreno desde inicializacion aleatoria sobre el dataset `KnightParzivalll/SGEM-Components`, que contiene un banco de 112.977 imagenes y 659 pares anotados manualmente.

Su relevancia actual es acotada pero tecnica: resuelve un subproblema concreto del reconocimiento de notacion matematica (emparejar glifos y componentes entre dos formulas o entre una formula y una transcripcion) con un modelo ligero, sin necesidad de OCR ni de transcripcion a LaTeX. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion 2026-12-23.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red siamesa multiescala (multi-scale Siamese network) sobre PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagenes de 24x24 pixeles por componente |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch en precision nativa) |
| Idiomas soportados | no disponible (modelo visual; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), cargado con `weights_only=True` y verificacion SHA-256 |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |
| Entrada esperada | Tensor `uint8` NumPy de forma `(N, 2, 24, 24)` en el dataset; imagenes con trazos oscuros sobre fondo claro tras `norm` |
| Salida | Puntuacion de similitud escalar entre 0 y 1 por par |
| Libreria | pytorch |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura es una red siamesa de escala multiple: dos ramas comparten pesos y procesan cada componente de la pareja, y la salida se fusiona para producir una puntuacion de similitud. El preprocesado normaliza la imagen al formato 24x24; el modulo `norm` asume trazos oscuros sobre fondo claro, mientras que las imagenes ya normalizadas del dataset `SGEM-Components` se pasan directamente como tensores `uint8` con trazos claros sobre fondo oscuro. No se detalla en la informacion disponible el numero de bloques, canales, funciones de activacion ni el mecanismo exacto de fusion multiescala.

El entrenamiento parte de inicializacion aleatoria con semilla 42 sobre `KnightParzivalll/SGEM-Components`. Los splits de entrenamiento incluyen un banco de 112.977 imagenes y 659 pares anotados manualmente. La funcion objetivo combina tres terminos: clasificacion binaria de pares, clasificacion auxiliar de simbolo y aprendizaje contrastivo. El mejor checkpoint se selecciono en el paso 2.800 de 3.000, evaluando sobre los splits `manual/validation` y `fonts/validation`. El protocolo de entrenamiento esta documentado en `docs/training.md` del repositorio SGEM, con los comandos `sgem train` y `sgem evaluate-model`.

## Capacidades

- Emparejamiento y puntuacion de similitud visual entre dos componentes rasterizados de expresiones matematicas (simbolos completos, partes de simbolos o conjuntos de trazos unidos).
- Inferencia autonoma con `msn.py`, sin dependencias del repositorio SGEM completo; requiere PyTorch, NumPy y OpenCV para la lectura de imagenes.
- Verificacion de integridad del checkpoint mediante SHA-256 y carga segura con `weights_only=True`.
- Evaluacion por pares con umbral configurable (el autor reporta resultados con umbral 0.90 a nivel de par y 0.88 a nivel de formula en SGEM, junto con comprobacion estructural).
- No realiza transcripcion a LaTeX.
- No establece equivalencia matematica entre expresiones.
- No procesa texto ni lenguaje natural; no hay capacidades multilingues aplicables.

## Casos de uso

- **Deduplicacion de glifos en un pipeline de OCR matematico**: antes de alimentar un simbolo rasterizado a un reconocedor de caracteres, comparar el componente contra un banco de plantillas y reutilizar la etiqueta cuando la puntuacion supere el umbral. Es adecuado porque opera sobre recortes ya normalizados a 24x24 y devuelve una puntuacion directamente umbralizable.
- **Evaluacion de la fidelidad de una transcripcion LaTeX frente a la imagen original**: segmentar la formula renderizada y la formula recompilada, emparejar componentes y calcular la similitud par a par. El autor indica que SGEM aplica un umbral de 0.88 a nivel de formula complementado con comprobacion estructural, lo que encaja con este flujo.
- **Agrupacion y limpieza de bancos de imagenes de simbolos**: dada una coleccion de recortes sin etiquetar, usar las puntuaciones para detectar duplicados o componentes casi identicos y consolidar el banco. El modelo esta pensado para dispersiones de componentes como las documentadas en SGEM-Components.
- **Deteccion de componentes fusionados o mal segmentados**: los componentes que el autor describe como "varios trazos unidos" pueden puntuar alto frente a simbolos simples parecidos; usar esa senal como indicador de segmentacion defectuosa en una fase de control de calidad.
- **Generacion de conjuntos de datos contrastivos**: usar la puntuacion para construir tripletas positivas y negativas (pares de simbolos claramente distintos frente a pares casi identicos) que entrenen un modelo mayor o un clasificador de simbolos.
- **Filtrado de candidatos en busqueda sobre un corpus de formulas**: localizar en un banco de formulas renderizadas las apariciones de un simbolo concreto comparando el componente consulta contra la lista de componentes indexados.
- **Validacion en entornos con recursos limitados**: el checkpoint es ligero (repositorio de 0.0 GB segun metadatos) y la inferencia solo necesita PyTorch, NumPy y OpenCV, por lo que puede ejecutarse en CPU para lotes pequenos.

## Benchmarks y rendimiento

| Split | Pares | ROC AUC | Verdaderos positivos | Falsos positivos |
|---|---:|---:|---:|---:|
| `manual/test` | 270 | 0.99192 | 101 | 1 |
| `blind/test` | 3.002 | 0.99235 | 1.429 | 29 |

Los recuentos se obtienen con un umbral de par de 0.90. No se han publicado en la informacion disponible comparaciones con modelos externos ni metricas adicionales (precisions, recall, F1). Las etiquetas del split `blind/test` son automaticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint y el repositorio de 0.0 GB indican un modelo muy ligero, compatible con CPU.
- GPU recomendadas: no disponible; por tamano del artefacto, cualquier GPU con CUDA y cualquier CPU moderna sirven para lotes pequenos.
- Compatibilidad con GPU de consumo: previsiblemente si, aunque no hay medidas publicadas que lo confirmen.
- Opciones de despliegue: PyTorch nativo con `msn.py` (preprocesado e inferencia independientes). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (emparejamiento visual de componentes matematicos con red siamesa) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La puntuacion de similitud **no es una probabilidad calibrada**, segun advierte el autor de forma explicita; cualquier umbral debe validarse sobre el dominio de aplicacion.
- El modelo **no transcribe LaTeX** ni establece equivalencia matematica entre expresiones: solo compara apariencia visual de componentes.
- El autor senala que **caracteres parecidos y componentes fusionados** producen errores.
- El split `blind/test` usa **etiquetas automaticas** y dos pares pueden compartir el mismo recorte de origen, lo que limita la independencia de esa evaluacion.
- La evaluacion se realizo con umbrales derivados del propio SGEM (0.90 a nivel de par, 0.88 a nivel de formula); emplear otros umbrales cambia el equilibrio entre falsos positivos y verdaderos positivos.
- El preprocesado tiene una convencion no trivial: `norm` espera trazos oscuros sobre fondo claro, mientras que las imagenes del dataset ya normalizadas llevan trazos claros sobre fondo oscuro. Confundir ambas rutas invalida las predicciones.
- No se dispone de informacion sobre sesgos demograficos o culturales, cobertura de alfabetos matematicos ni comportamiento fuera del dominio de SGEM-Components.
- Los metadatos declaran 0 descargas y 0 likes y el repositorio se creo el 2026-12-23: se trata de una publicacion reciente y practicamente sin validacion externa por terceros.
- Licencia Apache 2.0: el autor remite a `LICENSE` y `NOTICE` para el alcance exacto y a `THIRD_PARTY_NOTICES.md` para las fuentes de entrenamiento y atribuciones; es obligatorio citar SGEM y los datasets upstream correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KnightParzivalll/SGEM-MSN
- Dataset de entrenamiento: https://huggingface.co/datasets/KnightParzivalll/SGEM-Components
- Repositorio SGEM (referenciado en la model card, con `docs/training.md` y CLI `sgem`): no disponible como URL en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
