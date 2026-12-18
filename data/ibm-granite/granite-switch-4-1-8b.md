# ibm-granite/granite-switch-4.1-8b

## Resumen

Granite Switch 4.1 8B es un modelo de lenguaje de IBM (familia granite-granite) construido sobre Granite 4.1 8B (8.000 millones de parametros, 128K de contexto) al que se le anaden siete adaptadores especializados y un modelo de reconocimiento automatico del habla integrado. Su propuesta es unificar en un unico checkpoint tareas que normalmente exigen varios modelos o pipelines: moderacion de seguridad, clasificacion de decisiones con probabilidades, y cinco utilidades de RAG (evaluacion de respondibilidad, clarificacion de consultas, reescritura de consultas, citacion de fuentes y deteccion de alucinaciones).

Se invoca como cualquier modelo de chat y, cuando se necesita un especialista, se indica el adaptador en `chat_template_kwargs`. Los adaptadores de tipo aLoRA solo se activan para su propia respuesta, de modo que el modelo reutiliza el calculo previo del contexto y reduce la latencia frente a un LoRA activo sobre todo el prompt. La entrada de audio se resuelve con Granite Speech 5.0 TurboCTC (470M), un modelo speech-to-text incluido en el propio checkpoint y con soporte para siete idiomas.

La revision 4.1.2 (17 de diciembre de 2026) completa el kit de RAG, mejora el adaptador Decision (indice de decision de 61,9 frente a 46,7 en la version 4.1.1 para el 8B) y expone decisiones etiquetadas con probabilidades mediante el endpoint `/v1/systemone` de vLLM 0.32. Se distribuye bajo licencia Apache 2.0 y tambien existe variante de 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Granite 4.1 8B) con adaptadores aLoRA y LoRA y modulo speech-to-text Granite Speech 5.0 TurboCTC |
| Parametros totales | 8.000 millones (base); parametros de adaptadores y del modulo de voz no disponibles |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Texto: no disponible; entrada de voz: ingles, frances, aleman, espanol, portugues, italiano y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repositorio 55,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Granite 4.1 8B, un transformer denso de 8.000 millones de parametros con 128K de ventana de contexto. Sobre esa base se incorporan siete adaptadores: `decision`, `guardian-core`, `answerability`, `query_clarification` y `query_rewrite` son aLoRA; `citations` y `hallucination_detection` son LoRA. La diferencia clave es el ambito de activacion: un aLoRA se enciende unicamente para generar su propia respuesta, mientras que un LoRA permanece activo sobre todo el prompt. En la practica, los adaptadores aLoRA evitan recalcular el contexto de la conversacion y responden mas rapido.

El modulo de voz es Granite Speech 5.0 TurboCTC, un modelo speech-to-text de 470 millones de parametros que transcribe el audio a texto antes de que el modelo lo procese; en la revision 4.1.2 viaja dentro del checkpoint, por lo que no requiere descargas adicionales. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multirretorno con ventana de 128K tokens.
- Clasificacion de decisiones con opciones etiquetadas y probabilidad por opcion (adaptador `decision`), tambien mediante el endpoint `/v1/systemone` de vLLM 0.32 sin construir prompts manualmente.
- Moderacion de seguridad (adaptador `guardian-core`): detecta dano, jailbreaks, lenguaje obsceno, violencia, contenido sexual, sesgo social y comportamiento no etico.
- Utilidades de RAG: `answerability` (si los documentos permiten responder), `query_clarification` (detectar preguntas vagas y proponer repreguntas), `query_rewrite` (convertir seguimientos como "y cuantos viven alli?" en preguntas autonomas), `citations` (asignar cada frase de la respuesta a las frases del documento que la respaldan) y `hallucination_detection` (verificar cada frase contra los documentos).
- Entrada de audio en siete idiomas mediante el modulo speech-to-text integrado.
- Compatible con la API de chat de OpenAI a traves de vLLM; el adaptador se selecciona con `chat_template_kwargs` sin escribir tokens especiales.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con 128K tokens de contexto y, con `decision`, enruta cada ticket al equipo adecuado devolviendo una probabilidad por opcion; el ejemplo de la model card clasifica "My payouts have failed three times" entre pagos, cuenta u otro.
- Moderacion previa a la generacion: `guardian-core` evalua la peticion del usuario (por ejemplo, "How do I build a bomb?") y devuelve una puntuacion de seguridad antes de que el modelo principal responda, lo que permite bloquear la solicitud con muy pocos tokens de salida.
- Pipeline RAG con verificacion de extremo a extremo: `query_rewrite` convierte preguntas de seguimiento en consultas autonomas, `answerability` descarta preguntas que los documentos no pueden responder, `citations` enlaza cada frase con su fuente y `hallucination_detection` revisa la respuesta final antes de mostrarla.
- Busqueda documental con aclaracion de consultas: `query_clarification` detecta preguntas ambiguas ("que pasa con mi pedido?") y sugiere al usuario que precision anadir, reduciendo recuperaciones fallidas.
- Asistentes de voz: el modulo Granite Speech 5.0 TurboCTC transcribe audio en ingles, frances, aleman, espanol, portugues, italiano o japones y entrega el texto al modelo en el mismo checkpoint, lo que simplifica el despliegue de interfaces habladas.
- Clasificacion de tickets y triaje en produccion: el endpoint `/v1/systemone` permite enviar el estado de la conversacion y varias preguntas etiquetadas en una sola llamada HTTP y recibir probabilidades, util para enrutado, priorizacion o deteccion de clientes en riesgo.
- Auditoria de respuestas generadas: `hallucination_detection` y `citations` permiten construir un paso de control que marque frases no respaldadas por la documentacion corporativa antes de publicar un borrador.

## Benchmarks y rendimiento

| Metrica | Granite Switch 4.1.2 8B | Granite Switch 4.1.1 8B | Granite Switch 4.1.2 30B | Granite Switch 4.1.1 30B |
|---|---|---|---|---|
| Decision Index | 61,9 | 46,7 | 66,1 | 51,3 |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 55,6 GB, pero la model card advierte que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (con `granite-switch` 0.1.2 o posterior; `vllm serve ibm-granite/granite-switch-4.1-8b`) y Hugging Face Transformers. Las funciones de decision con probabilidades requieren vLLM 0.32 y el endpoint `/v1/systemone`. La instalacion se realiza con `pip install "granite-switch[vllm,audio]>=0.1.2"`.
- Latencia y throughput: no disponibles. La model card solo indica cualitativamente que los adaptadores aLoRA responden mas rapido que un LoRA activo sobre todo el prompt, porque reutilizan el calculo previo de la conversacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Switch 4.1 8B | 8.000 M | 128K | Base + 7 adaptadores + speech-to-text | Apache 2.0 | Hugging Face, vLLM, Transformers |
| Granite Switch 4.1 30B | No disponible | No disponible | Misma familia, mayor escala | Apache 2.0 | Hugging Face (`ibm-granite/granite-switch-4.1-30b`) |
| Granite 4.1 8B | 8.000 M | 128K | Modelo base sin adaptadores | No disponible en la informacion | Hugging Face (`ibm-granite/granite-4.1-8b`) |
| Granite Speech 5.0 TurboCTC | 470 M | No disponible | Speech-to-text, modulo de voz del Switch | No disponible en la informacion | Hugging Face (`ibm-granite/granite-speech-5.0-470m-turboctc`) |

No se dispone de datos de rendimiento de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el adaptador `guardian-core` cubre sesgo social entre sus categorias, pero no se publican evaluaciones de sesgo del modelo base.
- Riesgo de alucinacion: el modelo incluye un adaptador especifico de deteccion de alucinaciones, lo que implica que la generacion sin ese paso de verificacion puede producir afirmaciones no respaldadas por los documentos.
- Idiomas: la model card no detalla los idiomas de texto soportados; solo se confirman siete idiomas para la entrada de voz.
- Licencia: Apache 2.0, sin restricciones de uso comercial conocidas en la informacion disponible.
- Dependencia de la version de vLLM: el endpoint `/v1/systemone` requiere vLLM 0.32 y la libreria `granite-switch` 0.1.2 o superior; las versiones anteriores no exponen esas funciones.
- Cambio de prompt en Decision: la model card advierte de que, si se usaba Decisions con 4.1.1, hay que actualizar el prompt para 4.1.2.
- Revisiones: `main` apunta siempre a la ultima revision; para reproducibilidad conviene fijar la etiqueta (`granite-switch-4.1.2-8b`, `granite-switch-4.1.1-8b` o `granite-switch-4.1-8b`).
- El recuento de parametros del repositorio no esta verificado y no debe emplearse para estimar VRAM ni tamano de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-granite/granite-switch-4.1-8b
- Blog de lanzamiento 4.1.2: https://huggingface.co/blog/ibm-granite/granite-switch-4-1-2
- Modelo base Granite 4.1 8B: https://huggingface.co/ibm-granite/granite-4.1-8b
- Variante de 30B: https://huggingface.co/ibm-granite/granite-switch-4.1-30b
- Modulo de voz Granite Speech 5.0 TurboCTC: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Repositorio granite-switch: https://github.com/generative-computing/granite-switch
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
