# fnwbr/laya-german

## Resumen

laya-german es un ajuste fino en aleman del modelo Laya Multilingual, desarrollado por el usuario fnwbr de forma independiente y no oficial. Se trata de un encoder de 322 millones de parametros con una cabeza de decision que puntua opciones en contexto: no genera texto libre, sino que elige entre respuestas suministradas, juzga preguntas de si/no y asigna puntuaciones ordenadas. Resuelve tareas de clasificacion y toma de decisiones en aleman, un nicho poco cubierto por los modelos generativos habituales.

El modelo esta construido sobre convaiinnovations/laya-multilingual, que a su vez emplea el encoder mmBERT-base (licencia MIT) como base. La relevancia actual reside en su enfoque: en lugar de un LLM generativo, utiliza una arquitectura de encoder con cabeza de decision especializada, lo que permite evaluar opciones con menor coste computacional y mayor control sobre las alternativas consideradas.

La ficha se publica con licencia Apache 2.0 y pesos en safetensors, con una version GGUF Q8_0 separada para llama.cpp. El repositorio ocupa 1,3 GB y las descargas son muy reducidas (25 en el momento de la consulta), lo que indica un modelo reciente y poco adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base) con cabeza de decision |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en total, con hasta 256 para pregunta y opciones |
| Tipos de cuantizacion | safetensors en precision completa; GGUF Q8_0 disponible en repositorio separado |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 (con avisos upstream, incluido mmBERT-base MIT) |
| Formato de pesos | safetensors; GGUF Q8_0 (repositorio aparte) |

## Arquitectura y entrenamiento

El modelo parte de convaiinnovations/laya-multilingual, un encoder de 322 millones de parametros basado en mmBERT-base. Sobre el encoder se anade una cabeza de decision que puntua las opciones proporcionadas en el contexto, permitiendo tareas de eleccion multiple, juicio si/no y puntuacion ordenada. No es un modelo generativo: requiere el runtime de Laya (libreria `laya`) para la inferencia.

El ajuste fino se realizo en dos fases. La primera uso 30.000 decisiones en aleman procedentes de los datasets decisions-de y JevAlt. La segunda fase de entrenamiento continuo empleo 20.947 ejemplos de replay, 15.000 nuevos ejemplos de eleccion de flujo de trabajo en aleman y 9.000 ejemplos sinteticos adicionales, totalizando 44.947 filas que incluyen multiples renderizaciones del mismo contexto. Se entreno con AdamW en FP32, tamano de batch 30, semilla 51239, tasas de aprendizaje maximas de 4e-6 para el encoder y 2e-5 para las cabezas, con un 6% de warmup y decaimiento coseno. Los embeddings de tokens y la cabeza de accion permanecieron congelados y se selecciono la epoca 2 de 2 mediante medidas de validacion sobre decisiones individuales, casos emparejados y consistencia de formato.

El autor aplico temperaturas reajustadas sobre 1.864 filas de calibracion en ambas fases de entrenamiento. En 880 casos legados de si/no, el error de calibracion esperado en diez bins descendio del 16,13% al 4,60% frente a la calibracion inicial.

## Capacidades

- Eleccion entre respuestas suministradas: selecciona la opcion mas probable entre un conjunto de candidatas definidas por el usuario.
- Juicio de preguntas de si/no: evalua afirmaciones y devuelve una decision booleana.
- Puntuacion ordenada de opciones: asigna puntuaciones que permiten ordenar alternativas.
- Toma de decisiones en contexto: analiza texto en aleman y decide acciones asignadas a criterios definidos.
- Sin generacion de texto libre: el modelo no produce respuestas abiertas, solo puntua opciones.
- Sin soporte documentado de tool calling, agentes o razonamiento multi-paso.
- Capacidades multilingues: no evaluadas; el modelo se limita al aleman en esta version.
- Capacidades especiales: calibracion de confianza ajustada; consistencia de formato verificada en pruebas sinteticas.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: con una pregunta del tipo "que desea la persona" y opciones predefinidas (cancelar contrato, revocar cancelacion, no claro), el modelo puntua cada opcion y devuelve la mas probable, aprovechando su cabeza de decision y su contexto de 512 tokens.
- Triaje de solicitudes en flujos de trabajo alemanes: dado un texto de entrada y un conjunto de acciones posibles, el modelo asigna puntuaciones ordenadas para enrutar la solicitud al flujo adecuado.
- Evaluacion automatica de respuestas si/no: en sistemas de control de calidad, el modelo juzga afirmaciones sobre documentos o acciones y devuelve una decision booleana calibrada.
- Enrutamiento de tickets y formularios: en pipelines de procesamiento de correos o formularios en aleman, el modelo elige entre categorias definidas por el equipo, reduciendo la dependencia de LLM generativos.
- Validacion de respuestas en sistemas de preguntas y respuestas: el modelo puede puntuar respuestas candidatas generadas por otro sistema y seleccionar la mas probable, usando su cabeza de decision sobre un conjunto de opciones.
- Clasificacion de documentos con multiples alternativas: en tareas de cumplimiento o revision documental, el modelo asigna puntuaciones ordenadas a etiquetas predefinidas, permitiendo priorizar revision humana segun la confianza.
- Filtrado de decisiones en aplicaciones de bajo riesgo: con la calibracion ajustada, el modelo puede marcar casos de baja confianza para revision humana en lugar de decidir de forma autonoma.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluaciones en aleman con checkpoints nativos. La metrica es la coincidencia top-1 con el primer objetivo de maxima probabilidad.

| Evaluacion en aleman | Casos | Laya Multilingual | laya-german |
|---|---:|---:|---:|
| Test reservado de fuentes conocidas | 2.335 | 48,01% | 69,89% |
| Circa, SpaceNLI, SpartQA, StepGame | 400 | 19,75% | 24,25% |
| ARC, BoolQ, DBpedia, SNLI | 400 | 61,00% | 63,00% |

En un test sintetico separado construido despues del entrenamiento, laya-german respondio correctamente 141 de 200 elecciones, 138 con opciones invertidas y 127 en ambos ordenes. El autor advierte que ambas suites de transferencia ya eran conocidas durante el desarrollo y ofrecen evidencia limitada sobre el rendimiento en tareas totalmente nuevas, y que el test sintetico uso solo cuatro plantillas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB en precision completa segun el tamano del repositorio; el Q8_0 GGUF reduce el requisito y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican en la documentacion; por el tamano del modelo, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; el ejemplo de la model card ejecuta en CPU con `device="cpu"`.
- Opciones de despliegue: runtime Laya (`laya` 0.6.0 con transformers 5.27.1) para los checkpoints nativos; llama.cpp mediante el Q8_0 GGUF del repositorio separado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en aleman | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-german | 322M | 512 tokens | 69,89% en test reservado de fuentes conocidas | Apache 2.0 | Hugging Face (fnwbr) |
| Laya Multilingual | 322M | no disponible | 48,01% en el mismo test reservado | no disponible | Hugging Face (convaiinnovations) |
| mmBERT-base | no disponible | no disponible | no disponible | MIT | Hugging Face (jhu-clsp) |

No se dispone de datos sobre otros modelos comparables de clasificacion en aleman en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo puntua y elige entre opciones proporcionadas.
- Las traducciones, plantillas repetidas y distribuciones de profesor limitan la representatividad de los resultados sobre aleman natural.
- La confianza puede ser poco fiable y variar por dominio; el autor recomienda validar en entradas nativas y probar el orden de las opciones antes del despliegue.
- Evitar decisiones autonomos de alto riesgo y politicas de escalado no validadas.
- El rendimiento en otros idiomas no fue evaluado; el modelo esta especializado en aleman.
- El repositorio no distribuye archivos del tokenizer: se requieren condiciones adicionales de Google (terminos de Gemma y politica de uso prohibido) para adquirir o redistribuir esos activos.
- Es una adaptacion comunitaria no oficial, no respaldada por los autores de Laya Multilingual.
- El contexto maximo de 512 tokens (256 para pregunta y opciones) limita entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/fnwbr/laya-german
- Version GGUF Q8_0: https://huggingface.co/fnwbr/laya-german-GGUF
- Modelo base Laya Multilingual: https://huggingface.co/convaiinnovations/laya-multilingual
- Encoder mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Dataset decisions-de: https://huggingface.co/datasets/johannhartmann/decisions-de
- Dataset JevAlt: https://huggingface.co/datasets/eschatialabs/jevalt-data
