# aniketwathore/Ambedkar-v2

## Resumen

Ambedkar-v2 es un modelo de lenguaje de 2.213 millones de parametros especializado en asistencia legal para el derecho indio, desarrollado por Bhima AI Labs y publicado en el Hub bajo la cuenta aniketwathore. Se trata de un ajuste fino por LoRA (fusionado posteriormente en los pesos) sobre la base unsloth/Qwen3.5-2B-Base, entrenado con Unsloth mediante supervisión sobre el dataset bhimaailabs/indian-legal-rag-29k, compuesto por 29.500 filas extraidas de vaquill/open-india-law.

El objetivo del modelo no es almacenar conocimiento juridico, sino aprender comportamiento: responder a partir de pasajes recuperados, citar la seccion proporcionada, dar respuestas parciales indicando los hechos que faltan, formular preguntas aclaratorias cuando falta informacion clave (especialmente sobre si un delito ocurrio antes o despues del 1 de julio de 2024, frontera entre el IPC y el BNS) y rechazar peticiones ilegitimas como redactar documentos judiciales falsos. Esta disenado para integrarse detras de un recuperador verificado y actualizado, nunca como autoridad legal autonoma.

La relevancia de esta version frente a Ambedkar-v1 radica en que se reentreno desde la base incluyendo los pasajes recuperados en el prompt de entrenamiento, con el fin de corregir el exceso de rechazos y la alucinacion de numeros de seccion cuando se suministran pasajes. El modelo tiene 2.213.241.664 parametros, un tamano de repositorio de 4,4 GB, licencia Apache-2.0 y soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B-Base, ajuste fino por LoRA fusionado) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (modelo fusionado; la base y el corpus tienen sus propias licencias) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-2B-Base, un transformer de 2.213 millones de parametros. Sobre esta base se aplico un ajuste fino por LoRA con Unsloth, que posteriormente se fusiono en los pesos del modelo base para producir un modelo completo. El entrenamiento fue por supervisacion (SFT) sobre el dataset bhimaailabs/indian-legal-rag-29k, un conjunto de 29.500 filas elaborado por Bhima AI Labs a partir de vaquill/open-india-law con un enfoque de extraccion de texto estatutario real siempre que fue posible, complementado con filas basadas en plantillas para los comportamientos de respuesta parcial, aclaracion, rechazo y mapeo entre codigos.

La innovacion principal respecto a la version anterior es que los pasajes recuperados se incluyen en el prompt de entrenamiento, de modo que el modelo aprende a condicionar su respuesta a la evidencia suministrada. No se menciona en la informacion disponible el uso de RLHF o DPO, ni el numero total de tokens de entrenamiento. La perdida final de entrenamiento fue muy baja, en torno a 0,034, lo que el propio autor senala como un riesgo de sobreajuste a plantillas.

## Capacidades

- Generacion de texto en ingles orientada a consultas legales del ordenamiento indio.
- Respuesta condicionada a pasajes recuperados (RAG) con citacion de la seccion proporcionada.
- Respuesta parcial: ofrece primero lo que puede responder y declara explicitamente que hechos faltan para decidir.
- Formulacion de preguntas aclaratorias cuando faltan datos clave, en particular si un delito ocurrio antes o despues del 1 de julio de 2024 (era IPC frente a BNS).
- Mapeo entre codigos antiguos y nuevos en ejemplos, como la correspondencia entre la seccion 302 del IPC y la seccion 103 del BNS para delitos posteriores al 1 de julio de 2024.
- Rechazo controlado de peticiones ilicitas, como redactar una orden judicial falsa, ofreciendo una alternativa licita.
- Capacidad multimodal declarada en el pipeline image-text-to-text del Hub, aunque la model card no detalla funcionalidades de vision.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente legal en un pipeline RAG: el modelo se coloca detras de un recuperador de legislacion india actualizada; recibe la consulta del usuario junto con los pasajes recuperados y responde citando la seccion, lo que permite construir un asistente de primer nivel con trazabilidad de fuentes.
- Investigacion sobre comportamiento de modelos pequenos en RAG legal: el modelo sirve como objeto de estudio para medir disciplina de citacion, respuesta parcial, aclaracion y control de rechazos en un modelo de 2B con perdida de entrenamiento conocida.
- Punto de partida para ajuste fino adicional: al estar bajo Apache-2.0 y en safetensors, puede reentrenarse con datos revisados por abogados y casos reales para tareas mas especificas.
- Triage de consultas con datos incompletos: el modelo pregunta por la fecha del delito o la era normativa aplicable, lo que ayuda a enrutar la consulta hacia el codigo correcto (IPC/CrPC/Evidence Act o BNS/BNSS/BSA) antes de una revision humana.
- Educacion y orientacion preliminar: puede explicar el contenido de una seccion suministrada y su correspondencia con la version nueva del codigo, siempre con aviso de que no es asesoramiento legal.
- Control de peticiones abusivas en interfaces publicas: su entrenamiento en rechazo explicito con alternativa licita permite filtrar solicitudes como la redaccion de documentos judiciales falsos antes de escalar a un humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona comprobaciones manuales y de muestra del entrenamiento, no un benchmark legal completo; la tabla de evaluacion aparece truncada en la informacion proporcionada y no se pueden extraer cifras fiables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 2.213 millones de parametros, la huella en FP16 rondaria los 4,4 GB de pesos, aunque este dato es una estimacion general y no aparece en la ficha del autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano de pesos, es compatible con tarjetas de consumo de gama media-alta, pero el autor no lo confirma.
- Opciones de despliegue: transformers (libreria declarada en el Hub); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ambedkar-v2 | 2.213.241.664 | no disponible | Asistente legal indio con RAG | Apache-2.0 | Hugging Face (aniketwathore/Ambedkar-v2) |
| Ambedkar-v1 | no disponible | no disponible | Version anterior del asistente legal indio | no disponible | Hugging Face (bhimaailabs/Ambedkar-v1) |
| Qwen3.5-2B-Base (unsloth) | no disponible | no disponible | Modelo base generalista | no disponible | Hugging Face (unsloth/Qwen3.5-2B-Base) |

La comparativa se limita a estos tres modelos porque la informacion proporcionada no incluye otros modelos legales comparables. Ambedkar-v2 se diferencia de su version anterior por incorporar pasajes recuperados en el entrenamiento, y de la base por el ajuste fino en comportamiento legal.

## Limitaciones y advertencias

- Dependencia de la recuperacion: si el recuperador devuelve una seccion incorrecta, una disposicion derogada o ningun pasaje, la respuesta puede ser erronea.
- Riesgo de sobreajuste a plantillas: los bloques de respuesta parcial, aclaracion, rechazo y mapeo contienen plantillas repetidas y la perdida final fue muy baja (aproximadamente 0,034), por lo que el modelo puede reproducir el estilo de plantilla incluso cuando hace falta una respuesta mas completa.
- Respuestas parciales incompletas: en pruebas manuales, un ejemplo de robo cito correctamente la seccion 303 del BNS pero omitio la pena.
- Respuestas estatutarias verbosas: en pruebas manuales, una respuesta sobre la seccion 106 del BNS dio la pena correcta (hasta cinco anos y multa) pero repitio la seccion y continuo con la siguiente en lugar de detenerse.
- No verificado por abogados: el dataset se preparo con extraccion de texto estatutario real donde fue posible y filas de plantilla para otros comportamientos, sin revision legal completa.
- Manejo de eras normativo delicado: las referencias al IPC, CrPC y Evidence Act pueden seguir siendo correctas para delitos antiguos, mientras que BNS, BNSS y BSA se aplican generalmente a delitos posteriores; el recuperador y el prompt deben aportar la era y las fechas correctas.
- Modelo pequeno: con 2B parametros, cabe esperar errores en situaciones inusuales, estatutos largos, hechos con multiples cuestiones y preguntas que requieran razonamiento jurisprudencial.
- Fuera de alcance: no debe usarse como asesoramiento legal ni como autoridad autonoma, ni sin recuperador de legislacion vigente, ni para decisiones de alto riesgo sin revision de un abogado cualificado, ni para derecho estatal especifico.
- Restricciones de licencia: el modelo fusionado es Apache-2.0, pero la base y el corpus de origen tienen sus propias licencias y terminos que tambien deben cumplirse.
- El autor recomienda mostrar al usuario los pasajes citados y un aviso claro, limitar la longitud de generacion, detenerse en el token de fin de turno y someter cualquier despliegue a revision de un abogado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aniketwathore/Ambedkar-v2
- Repositorio declarado por el autor: https://huggingface.co/bhimaailabs/Ambedkar-v2
- Version anterior: https://huggingface.co/bhimaailabs/Ambedkar-v1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/bhimaailabs/indian-legal-rag-29k
- Corpus de origen: https://huggingface.co/datasets/vaquill/open-india-law
- Demo: no disponible
