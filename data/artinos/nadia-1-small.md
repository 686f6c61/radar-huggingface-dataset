# artinos/Nadia-1-Small

## Resumen

Nadia-1 Small es un modelo de decision de tipo encoder desarrollado por Artinos (Bernardo B. Perobeli) que parte del modelo base jhu-clsp/mmBERT-small. Con 140.788.993 parametros, no es un modelo generativo al uso: su proposito es emitir decisiones estructuradas de tres tipos (`choice`, `noul` y `score`) sobre una entrada de texto con un limite estricto de 2.048 tokens en total. Se publica como investigacion academica y sus pesos estan sujetos a una licencia no comercial propia.

El modelo resulta relevante porque aborda una tarea concreta y poco cubierta por los LLM generativos: la seleccion y puntuacion estructurada de opciones (por ejemplo, elegir el nombre de una herramienta, clasificar entre alternativas o puntuar candidatos) con un coste de inferencia muy bajo al ser un encoder de 140M. Incluye un cargador de inferencia propio, ya que `AutoModel` por si solo no reproduce la cabeza de decision.

La model card documenta un protocolo de evaluacion extenso (Decision Index 0.3, con 140.178 peticiones procesadas) y un presupuesto de investigacion de aproximadamente 67,74 USD, con un 10% de participacion humana estimada y un 90% asistida por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (fine-tuning de jhu-clsp/mmBERT-small) |
| Parametros totales | 140.788.993 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada total, limite estricto sin truncado ni filtrado de opciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue (evaluaciones en 18 locales, 52 locales y diez idiomas segun la tarea) |
| Licencia | nadia-academic-noncommercial-research (codigo y documentacion originales en Apache-2.0; pesos y datos de terceros con terminos separados) |
| Formato de pesos | checkpoint.pt (pesos historicos en el repositorio); no se indica safetensors ni GGUF |
| Tamano del repositorio | 0,6 GB |
| Modelo base | jhu-clsp/mmBERT-small |
| Dataset de entrenamiento | artinos/Nadia-1-data |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

Nadia-1 Small es un encoder basado en mmBERT-small al que se anade una cabeza de decision que produce salidas estructuradas de tipo `choice`, `noul` y `score`. El entrenamiento parte de supervision publica y sintetica, con expansion de cobertura, datos operativos y "probabilistic replay". La etapa final combina entropia cruzada sobre NLI, focal loss sobre When2Call y divergencia KL frente a un checkpoint de referencia congelado.

El linaje seleccionado fue SFT600, continuacion900, paired1200 y 3.657 actualizaciones focales. La revision humana de 24 casos de desarrollo fue diagnostica y no modifico los pesos. La receta registrada no incluye etapa de RLHF ni RLAIF. El modelo hermano Nadia-1 Base (308M parametros) se declara inacabado y sus resultados son comparaciones historicas bajo recetas y esfuerzo distintos, no una release finalizada equivalente.

## Capacidades

- Emision de decisiones estructuradas de tres tipos: `choice` (seleccion entre opciones), `noul` (rechazo o irrelevancia) y `score` (puntuacion de candidatos).
- Seleccion de nombres de herramientas (tool-name selection) evaluada en BFCL, con 71,09% en seleccion e irrelevancia; no cubre generacion de argumentos ni ejecucion.
- Clasificacion y puntuacion documental a nivel de documento (evaluacion SIB con 1.610 entradas, diez idiomas y 131 documentos).
- Procesamiento multilingue: evaluaciones en 18 locales (xSID), 52 locales (MASSIVE adaptado) y diez idiomas (SIB).
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento abierto.
- No se documenta soporte de tool calling generativo, agentes ni razonamiento multi-paso; la model card indica que no se ha demostrado una planificacion fiable.

## Casos de uso

- Enrutado de peticiones a herramientas: dado un catalogo de nombres de herramienta y una consulta, el modelo emite una decision `choice` o `noul` si ninguna es relevante. Es adecuado porque la tarea de seleccion de nombre esta evaluada especificamente (BFCL, 71,09%) y el coste de inferencia de un encoder de 140M es minimo.
- Clasificacion con rechazo explicito: en flujos donde una entrada puede no pertenecer a ninguna categoria, la salida `noul` permite descartarla sin forzar una etiqueta, algo que los clasificadores cerrados no ofrecen.
- Puntuacion de candidatos en ranking: la salida `score` permite ordenar opciones (respuestas, documentos, productos) y usar el resultado como senal en un pipeline de recuperacion o reordenacion.
- Filtrado documental multilingue: con el limite de 2.048 tokens, puede aplicarse a fragmentos o resumenes de documentos en varios idiomas; la evaluacion SIB (76,15% en diez idiomas) respalda este uso acotado.
- Investigacion academica sobre modelos de decision: el paquete incluye paper en ingles y portugues, guia de uso, receta de entrenamiento y artefactos de evaluacion publicos, lo que facilita la replicacion y el analisis comparativo.
- Evaluacion de protocolos de decision estructurada: el Decision Index 0.3 y sus artefactos publicados permiten reproducir el protocolo y medir el efecto de descripciones de opciones, orden y tamano de menu, factores a los que el modelo es sensible.
- Componente de bajo coste en pipelines en CPU: la guia cubre inferencia en CPU y el modelo es un encoder de 140M, por lo que encaja en entornos sin GPU para tareas de decision acotadas.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Alcance |
|---|---:|---|
| Typed | 40,40% | 2.000 entradas de desarrollo |
| xSID | 58,63% | Macro sobre 18 locales |
| MASSIVE adaptado | 31,49% | 24 casos base en 52 locales |
| BFCL tool-name selection | 71,09% | Seleccion e irrelevancia; no generacion de argumentos ni ejecucion |
| SIB a nivel de documento | 76,15% | 1.610 entradas, diez idiomas, 131 documentos |
| Fastino DEV | 42,45% | Exact match macro en 17 dominios |
| 2048 | 0/32 victorias | Semillas nuevas; 28 partidas terminaron en accion invalida |

El conjunto publico Decision Index 0.3 proceso 140.178 peticiones: 130.316 respondidas y 9.862 rechazadas por el limite de contexto. El scorer oficial reporto 3,61/100 ajustado por azar y cobertura, con un agregado bruto de 25,67/100 y `complete: true`. La model card aclara que es una puntuacion de suite publica, no una precision global ni una posicion oficial de leaderboard, y que no se ejecutaron tests privados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 140,8M parametros en precision completa (fp32) serian del orden de 0,56 GB solo en pesos, mas activaciones y la cabeza de decision.
- GPU recomendadas: no disponibles; la model card menciona tiempos en L40S pero aclara que no son mediciones oficiales de latencia en RTX PRO 6000.
- GPU de consumo: por tamano de parametros cabe en cualquier GPU de consumo moderna; no hay datos oficiales de rendimiento en ellas.
- Opciones de despliegue: el paquete requiere su propio cargador (`modelo/nadia.py`); `AutoModel` por si solo no reproduce la cabeza de decision. La guia cubre instalacion e inferencia en CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el presupuesto de entrenamiento y evaluacion se estimo a partir de logs de Modal, sin cifras de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Nadia-1 Small | 140,8M | 2.048 tokens | Encoder de decision estructurada | No comercial academica | Pesos y cargador en Hugging Face |
| Nadia-1 Base | 308M | No disponible | Encoder de decision estructurada | No comercial academica | Declarado inacabado por el autor |
| jhu-clsp/mmBERT-small | No disponible en la informacion | No disponible | Encoder multilingue base | MIT (atribucion preservada) | Modelo base de Nadia-1 Small |

No se dispone de datos comparativos con otros modelos de decision estructurada en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento varia entre tareas y es sensible a las descripciones de las opciones, al orden de las mismas y al tamano del menu.
- Las probabilidades no estan garantizadas como calibradas.
- El limite de contexto de 2.048 tokens es estricto, sin truncado ni filtrado de opciones; en la suite publica se rechazaron 9.862 de 140.178 peticiones por este motivo.
- No se ha demostrado una planificacion fiable; el resultado en la tarea 2048 fue de 0/32 victorias, con 28 partidas terminadas en accion invalida.
- Contaminacion parcial detectada: cinco consultas de ToolRet y una pregunta de MMLU-Pro coinciden con texto de entrenamiento, ademas de documentacion de herramientas compartida; los resultados primarios se conservan con un analisis de sensibilidad separado.
- La licencia de pesos es no comercial y academica; el uso comercial requiere revisar los terminos de `LICENCA_PESOS.md`. El codigo y la documentacion usan Apache-2.0, pero datos de terceros tienen terminos propios.
- Los datos publicados (89.642 ejemplos) no cubren todas las etapas posteriores de refinamiento, y retirar textos de la release no elimina la exposicion pasada en entrenamiento ni cambia el checkpoint.
- No hay servicio de inferencia alojado por Artinos; el despliegue corre a cargo del usuario con el cargador propio.
- Nadia-1 Base no es una release finalizada y sus comparaciones no son equivalentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artinos/Nadia-1-Small
- Terminos de los pesos: https://huggingface.co/artinos/Nadia-1-Small/blob/main/LICENCA_PESOS.md
- Dataset Nadia-1-data: https://huggingface.co/datasets/artinos/Nadia-1-data
- Artefactos de evaluacion Decision Index: https://huggingface.co/datasets/artinos/Nadia-1-Decision-Index
- Paper en ingles (PDF en el repo): artigos/Nadia-1_en.pdf
- Paper en portugues (PDF en el repo): artigos/Nadia-1_pt.pdf
- Guia de uso (en el repo): GUIA.md
- Detalles de entrenamiento (en el repo): TREINAMENTO.md
- Detalles de evaluacion (en el repo): AVALIACAO.md
- Cargador de inferencia (en el repo): modelo/nadia.py
- Checkpoint historico (en el repo): modelo/checkpoint.pt
- Referencia externa citada (freephdlabor, Li et al.): https://arxiv.org/abs/2510.15624
