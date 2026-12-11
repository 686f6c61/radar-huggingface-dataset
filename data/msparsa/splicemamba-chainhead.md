# msparsa/splicemamba-chainhead

## Resumen

SpliceMamba es un modelo de aprendizaje profundo orientado al ensamblaje de transcritos de ARN, es decir, a la reconstruccion de cadenas de isoformas a partir de senales de splicing. Lo desarrolla el usuario msparsa y se distribuye como checkpoints de PyTorch bajo una licencia de tipo "other". El modelo no es un LLM generativo al uso: su proposito es predecir, dado un conjunto de sitios y uniones de splicing, que transcritos completos (cadenas de uniones) son compatibles con la evidencia observada.

La innovacion central de esta era, denominada "transcript chain head", es modelar un transcrito como una cadena sobre uniones predichas: una distribucion log_softmax sobre sucesores legales mas un slot NONE que indica el final de la cadena, decodificada con un DP exacto de k-best en lugar de un beam search. Sobre esa base se anaden una cabeza de cardinalidad (que predice cuantos transcritos contiene una ventana, hasta 32) y un condicionamiento por tejido sobre el destino de las transiciones.

El resultado principal reportado es una recuperacion exacta de cadenas del 0,743 sobre 165 ventanas retenidas de chr21/22 con sitios de splicing proporcionados, frente a 0,577 de SpliceAI2 con el mismo ensamblador, y de 0,539 trabajando de novo. La relevancia actual radica en que ni SpliceAI2 ni AlphaGenome disponen de una cabeza de transcritos, por lo que el paso de ensamblaje es siempre externo en esas herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cadena de Markov sobre uniones predichas (chain head) con decodificacion DP k-best exacta; backbone no detallado en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible (se procesan ventanas genomico-transcriptomicas; tamano no especificado) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | .pt (PyTorch, checkpoints best.pt y last.pt) |

## Arquitectura y entrenamiento

La cabeza de transcritos modela un transcrito como una cadena sobre uniones predichas: un log_softmax sobre sucesores legales mas un slot NONE ("soy la ultima"), decodificado con un DP exacto de k-best. Sobre la version v14b se anaden dos componentes: una cabeza de cardinalidad que predice cuantos transcritos contiene una ventana (CARD_MAX = 32), y un condicionamiento por tejido implementado como un sesgo aditivo sobre el destino de la transicion. Como el sesgo sobre el origen se cancela dentro del softmax de fila, basta un vector por tejido y el nucleo M x M permanece compartido: el condicionamiento no consume memoria adicional y M se mantiene en 2048 con una alcanzabilidad de cadena medida del 100 %.

Ambos parametros estan gated y se infieren de los pesos mediante `psi/viz_sample.build()`, que lanza una excepcion si falta alguna clave; de este modo v14b (51 claves `chain_head`) y v334 (59) cargan con el mismo codigo con 0 claves faltantes y 0 inesperadas. Los datos de entrenamiento (numero de tokens, composicion del dataset) no estan disponibles en la informacion proporcionada. La run v334_full se entreno desde cero durante 60.000 pasos con cardinalidad, condicionamiento por tejido y una perdida de uso JS; el checkpoint subido es un snapshot intermedio (paso 32.999 de 60.000).

## Capacidades

- Prediccion de cadenas de transcritos: reconstruye transcritos completos como secuencias de uniones de splicing, no solo sitios o pares de uniones.
- Cabeza de cardinalidad: estima cuantos transcritos contiene una ventana (hasta 32), lo que permite fijar el numero de salidas de forma adaptativa en lugar de usar un k prefijado.
- Condicionamiento por tejido: modula las transiciones de la cadena segun el tejido sin incrementar el coste de memoria del nucleo.
- Decodificacion exacta: DP k-best en lugar de beam search, lo que garantiza optimalidad dentro del presupuesto de k cadenas.
- Integracion con puntuaciones de splicing externas: puede operar con sitios dados (por ejemplo, de SpliceAI2) o de novo con sus propias puntuaciones de union.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues; es un modelo especializado en biologia computacional.

## Casos de uso

- Anotacion de isoformas en genomas recien secuenciados: dado un conjunto de sitios y uniones detectadas por un predictor externo, el modelo reconstruye las cadenas de transcritos compatibles, reduciendo el trabajo manual de curacion.
- Mejora de pipelines de ensamblaje existentes: sustituyendo el paso de ensamblaje por la chain head se pasa de 0,577 a 0,743 de recuperacion exacta con sitios dados, manteniendo el resto del pipeline intacto.
- Descubrimiento de isoformas minoritarias: la ganancia frente a ensambladores clasicos se concentra en las isoformas no canonicas, por lo que es util en estudios de splicing alternativo donde las formas minoritarias son el objeto de interes.
- Analisis diferencial por tejido: el condicionamiento por tejido permite generar conjuntos de transcritos especificos de un tejido concreto sin reentrenar el nucleo del modelo.
- Priorizacion de transcritos para validacion experimental: la salida k-best con cardinalidad estimada permite seleccionar un numero acotado de candidatos por ventana para qPCR o secuenciacion dirigida.
- Investigacion en NMD (decay mediated by nonsense): la model card referencia un informe sobre ensamblaje y NMD, lo que sugiere su uso en el estudio de transcritos con codones de parada prematuros.
- Evaluacion comparativa de predictores de splicing: sirve como referencia para medir cuanto aporta una cabeza de transcritos frente a puntuaciones de sitio o de union aisladas.

## Benchmarks y rendimiento

Reconstruccion de transcritos sobre 165 ventanas retenidas de chr21/22 (241 cadenas anotadas), fraccion recuperada exactamente con un presupuesto de 64 cadenas:

| Configuracion | Sitios de splicing | Recuperacion |
|---|---|---|
| SpliceAI2 (uniones) + ensamblador propio | dados | 0,577 |
| v14b chain head | dados | 0,743 |
| v14b chain head | de novo | 0,539 |
| Puntuaciones de union v14b + ensamblador propio | de novo | 0,004 |

Lecturas relevantes: la chain head supera a SpliceAI2 en todos los presupuestos por encima de 1 cuando ambos reciben sitios (+0,166 de recall en k=64) y empata con SpliceAI2-con-sitios trabajando de novo. Eliminar unicamente la chain head, manteniendo modelo, sitios detectados y puntuaciones de union, desploma la recuperacion de 0,539 a 0,004. La recuperacion de transcritos canonicos esta empatada en todos los brazos (0,92-0,96). No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 11,6 GB, lo que da una cota inferior del espacio en disco necesario para los checkpoints.
- GPU recomendadas: no disponible en la informacion proporcionada; el codigo de carga usa `build(..., "cuda")`, por lo que requiere una GPU con CUDA.
- Ajuste en GPU de consumo: no disponible; depende del tamano del backbone, que no se detalla.
- Opciones de despliegue: carga directa en PyTorch mediante `psi.viz_sample.build()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de salida | Cabeza de transcritos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpliceMamba (chain head) | Cadenas de transcritos | Si (DP k-best exacto) | no disponible | other | Hugging Face (msparsa) |
| SpliceAI2 | `forward_1d` (logits por posicion) y `forward_2d` (matriz de uniones) | No | no disponible | no disponible | no disponible en la informacion |
| AlphaGenome | Lista dispersa de uniones | No | no disponible | no disponible | no disponible en la informacion |

La diferencia funcional clave es que SpliceAI2 y AlphaGenome no exponen una cabeza de transcritos: el ensamblaje debe realizarse con un paso externo, y ese paso es el que el presente modelo internaliza.

## Limitaciones y advertencias

- El benchmark de 165 ventanas proporciona sitios de splicing oracle, por lo que sus cifras son una cota superior y no son comparables con la recuperacion end-to-end por gen del informe (seccion 14e).
- La longitud mediana de cadena en ese conjunto es de 2 uniones, cerca del peor caso para mostrar un efecto de transicion; la seccion 12 midio un factor 63 en ventanas que admiten 10^20 cadenas legales.
- n = 26 transcritos canonicos: cada cifra canonica se mueve en pasos de 0,038, lo que limita la resolucion estadistica de esas comparaciones.
- El checkpoint `v334_full/best.pt` subido corresponde al paso 32.999 de 60.000; es mas reciente que los pesos sobre los que se midieron las cifras de las secciones 17/17b (paso 28.999), por lo que esas filas no describen exactamente el archivo del repositorio.
- Riesgo de alucinacion en sentido biologico: el modelo puede proponer cadenas de uniones que no existen; la validacion experimental sigue siendo necesaria.
- Licencia "other" sin terminos detallados en la model card: es imprescindible contactar con el autor antes de cualquier uso comercial.
- No hay informacion sobre sesgos, cobertura de tejidos distintos de los entrenados ni sobre el rendimiento fuera de chr21/22.
- La carga estricta de `build()` no debe relajarse: una clave `chain_head` omitida silenciosamente implicaria evaluar una cabeza sin entrenar.

## Enlaces

- Hugging Face: https://huggingface.co/msparsa/splicemamba-chainhead
- Repositorio de checkpoints previos v9/v10/v11: https://huggingface.co/msparsa/splicemamba-ckpts
- Runs v9: https://huggingface.co/msparsa/splicemamba-v9-runs
- Codigo (rama `chainhead-transcripts`): https://github.com/msparsa/splicing
- Informe completo: `sai2_eval/REPORT_assembly_and_nmd.md`, secciones 15-17b (en el repositorio de codigo)
