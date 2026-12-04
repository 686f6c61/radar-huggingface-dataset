# broekzak/reader-v3-DR

## Resumen

reader-v3-DR es un ajuste fino de prueba de concepto del modelo de deteccion de tinta reader-v3, desarrollado en el marco del Vesuvius Challenge para leer los papiros carbonizados de Herculano sin desenrollarlos. El autor, broekzak, parte del checkpoint de Domenico Russo y aplica una tecnica de ajuste fino con profundidad invertida (depth-reversed finetuning) para ensenar al modelo a distinguir el anverso legible del reverso vacio de cada lamina de papiro.

La idea central es que el reverso de una hoja de papiro, vista con las capas de la superficie en orden inverso y girada 90 grados, constituye un ejemplo negativo gratuito: todos sus pixeles estan etiquetados como "sin tinta". El modelo se entrena con lotes de 8 parches en los que 5 son parches normales y 3 son reversos de otros parches del conjunto de entrenamiento, lo que reduce las lecturas falsas en la direccion inversa.

Se trata de un modelo de vision 3D especializado en volumenes de tomografia computarizada (17 capas a unos 9 micrometros, parches de 384 pixeles), no de un modelo de lenguaje. Su relevancia es metodologica: demuestra que los negativos sinteticos derivados de la geometria del propio material mejoran la precision de la deteccion de tinta en los papiros del Vesuvius Challenge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para deteccion de tinta en volumenes de CT (herencia de reader-v3; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 17 capas a ~9 um, parches de 384 px |
| Tipos de cuantizacion | no disponible (checkpoint en fp16 durante el entrenamiento) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.pth` (checkpoint con claves `model`, `config`, `step`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de reader-v3, el detector de tinta del Vesuvius Challenge, y se distribuye como checkpoint PyTorch compatible con el formato original (`model`, `config`, `step`). La innovacion no esta en la arquitectura sino en el esquema de datos: cada lote de 8 parches combina 5 parches de entrenamiento normales con los reversos de otros 3 parches del conjunto, generados invirtiendo el orden de las capas del volumen de superficie y girando 90 grados la lamina para alinear las fibras.

El ajuste fino parte de la revision `39f626e595304c35c6ef574ffc0b6cc1e0ed44cb` de reader-v3, sobre su propio conjunto de entrenamiento y configuracion. Se entrenaron 1000 pasos con tamano de lote 8 (un parche por rollo), tasa de aprendizaje 0.0015 (la mitad de la de reader-v3), semilla 2023 y precision fp16, usando el entrenador `vesuvius.ink_detection` de villa. La unica modificacion respecto al pipeline original es la incorporacion de las muestras de reverso.

## Capacidades

- Deteccion de tinta en volumenes de tomografia de papiros carbonizados (segmentacion a nivel de pixel).
- Lectura de superficies de papiro a partir de 17 capas de CT con resolucion de ~9 micrometros.
- Discriminacion entre anverso legible y reverso vacio gracias al entrenamiento con negativos geometricos.
- Reduccion del ruido de tipo speckle en las lecturas hacia delante, a costa de perder trazos tenues.
- Inferencia compatible con el ecosistema `vesuvius.ink_detection` (funcion `infer`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Lectura de papiros de Herculano: el modelo genera mapas de probabilidad de tinta sobre los segmentos escaneados de los premios First Letters, permitiendo reconstruir texto sin abrir los rollos.
- Validacion de lecturas: al comparar la lectura hacia delante y la inversa, un reverso con alta probabilidad de tinta senala artefactos o falsos positivos en la segmentacion.
- Filtrado de ruido en pipelines de investigacion: la mayor conservadurismo del modelo reduce el speckle, util para descartar detecciones espurias antes de la transcripcion manual.
- Generacion de negativos sinteticos: el esquema de reversos puede reutilizarse para aumentar conjuntos de datos de otros materiales laminares con tomografia.
- Reproduccion de experimentos: al compartir formato de checkpoint con reader-v3, se puede sustituir directamente en flujos existentes para comparar resultados.
- Prototipado en el Vesuvius Challenge: sirve como punto de partida para ajustes finos adicionales con nuevas etiquetas o configuraciones de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card: proporcion del papiro con probabilidad de tinta igual o superior a 0.5 en segmentos de los ganadores del premio First Letters de 2026, con lectura hacia delante e inversa (la inversa deberia estar vacia).

| Segmento | reader-v3 (delante / inversa, %) | reader-v3-DR (delante / inversa, %) |
|---|---|---|
| PHerc0211, lineas 1-3 | 11.53 / 7.25 | 9.84 / 1.72 |
| PHerc0211, linea 2 | 12.13 / 7.62 | 10.71 / 1.95 |
| PHerc0306B | 4.13 / 2.16 | 2.46 / 0.23 |
| PHerc0343 | 11.56 / 1.51 | 7.54 / 0.32 |
| PHerc0846A | 8.68 / 3.05 | 3.48 / 0.85 |
| PHerc0846B | 9.60 / 1.34 | 5.61 / 0.17 |

El autor advierte que se trata de una sola semilla y 1000 pasos, sin evaluacion cuantitativa contra etiquetas de tinta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 0.1 GB, lo que sugiere un checkpoint manejable en GPU de consumo.
- GPU recomendadas: no disponibles; al entrenarse en fp16 con lotes de 8 parches de 384 px y 17 capas, es plausible en GPUs de gama media-alta, aunque no se confirma.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, pero no confirmado.
- Opciones de despliegue: PyTorch con el entrenador `vesuvius.ink_detection` de villa (funcion `infer`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reader-v3-DR | no disponible | 17 capas, 384 px | MIT | Hugging Face | Ajuste fino con negativos de reverso |
| reader-v3 | no disponible | 17 capas, 384 px | no disponible | Hugging Face | Modelo base del Vesuvius Challenge |
| Otros modelos del Vesuvius Challenge | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Prueba de concepto: una sola semilla y 1000 pasos, sin evaluacion cuantitativa contra etiquetas de tinta.
- La lectura hacia delante se vuelve mas conservadora: desaparece el speckle pero tambien pueden perderse trazos tenues.
- La lectura inversa no es completamente nula en todos los segmentos (por ejemplo, 1.72 % en PHerc0211 lineas 1-3), lo que indica falsos positivos residuales.
- No es un modelo linguistico: no genera texto, no razona y no soporta tool calling ni agentes.
- Depende del pipeline y del formato de reader-v3; cambios en la configuracion o en la resolucion de entrada pueden invalidar los resultados.
- Licencia MIT permite uso comercial, pero el modelo base y las etiquetas proceden de terceros (Domenico Russo y el Vesuvius Challenge), cuyas condiciones conviene verificar.
- No se documentan sesgos ni riesgos de alucinacion en el sentido habitual; el riesgo principal es la sobreinterpretacion de mapas de probabilidad como texto legible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/broekzak/reader-v3-DR
- Modelo base reader-v3: https://huggingface.co/domenicor046/reader-v3
- Vesuvius Challenge: no disponible en la informacion proporcionada
- Entrenador `vesuvius.ink_detection` de villa: no disponible en la informacion proporcionada
