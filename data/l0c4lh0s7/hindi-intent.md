# l0c4lh0s7/Hindi-intent

## Resumen

Hindi-intent es un modelo multimodal de deteccion de intenciones en hindi que combina un codificador de texto MuRIL con un codificador de audio WavLM y caracteristicas prosodicas extraidas con Praat, fusionados mediante una capa de gate aprendida. Lo desarrolla el usuario l0c4lh0s7 como componente del pipeline de datos de Syrinx-3B (Inter IIT Tech Meet 15.0, Sarvam), y clasifica cada enunciado en siete intenciones independientes mediante cabezas sigmoidales: `question`, `request`, `refusal`, `confirmation`, `negation`, `condition` y `causative_passive`.

Su relevancia radica en el enfoque de fusion texto-audio: permite ejecutar cada cabeza desde la transcripcion, desde el audio o desde ambos, y aprender cuanto confiar en la senal acustica. La entonacion interrogativa, que la transcripcion sin puntuacion no puede capturar, se detecta a partir de la prosodia de los ultimos 0,6 s del clip. El modelo se entrena sobre las 28.571 muestras de AI4Bharat Rasa Hindi con etiquetas plateadas y se distribuye como codigo de entrenamiento, no como pesos.

Es importante senalar que **los pesos no estan publicados en el repositorio**: el tamano del repo es de 0,0 GB y la model card indica explicitamente que solo contiene codigo y documentacion. Cualquier fragmento de codigo que cargue `cryptic-mortal/Hindi-intent` requiere unos pesos que no son publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de texto MuRIL + MLP de audio (WavLM y prosodia), fusion con gate, cabeza multi-etiqueta de 7 logits |
| Parametros totales | No disponible (variante fusion de aproximadamente 950 MB por fold; no se detalla el recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens maximos para la transcripcion; audio a 16 kHz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | other |
| Formato de pesos | No disponible (el repositorio no publica pesos; solo codigo y model card) |

## Arquitectura y entrenamiento

El modelo procesa dos modalidades en paralelo. La transcripcion sin puntuacion pasa por `google/muril-base-cased` con un maximo de 64 tokens y se resume mediante mean pooling sobre tokens, produciendo un vector `t` de 768 dimensiones. El audio a 16 kHz se procesa con `microsoft/wavlm-base-plus`, promediando las capas 4 a 8, con mean pooling sobre el clip completo y sobre el ultimo segundo (768 dimensiones cada uno), a lo que se anaden 9 caracteristicas prosodicas de Praat normalizadas por voz (duracion, tasa de habla, proporcion de voz sonora, mediana de tono, rango de tono, tono final relativo a la mediana, pendiente final de tono, subida final de tono y pendiente final de intensidad). El vector de audio resultante de 1.545 dimensiones pasa por LayerNorm, dropout 0,2, una capa Linear de 256 y activacion GELU para producir `a` (256 dimensiones). La fusion aplica un gate `g = sigmoid(Linear([t, a]))` que modula el vector de audio (`a' = g * a`), de modo que el modelo decide cuanto peso dar a la senal acustica en cada ejemplo. La cabeza final aplica dropout 0,1 y una capa Linear que emite 7 logits con sigmoides independientes, permitiendo que un mismo enunciado active varias intenciones a la vez.

El entrenamiento usa las 28.571 muestras de AI4Bharat Rasa Hindi (voz de dos artistas, habla leida en estudio, licencia CC BY 4.0). Las etiquetas son plateadas: `question` se deriva de la presencia de `?` en la transcripcion, y las otras seis se generan con reglas del hindi y un analisis de dependencias de Stanza (marcadores como नहीं/मत, अगर…तो, नहीं चाहिए o हाँ जी, formas verbales imperativas y de cortesia, `Polarity=Neg`, `Voice=Pass` y formas causativas). Se entrenan tres variantes (`fusion`, `text` y `audio`) con validacion cruzada de 5 folds, generando 15 checkpoints en total, y se registra en `config.json` el fold de cada clip de entrenamiento. No se reporta uso de RLHF ni DPO.

## Capacidades

- Deteccion multi-etiqueta de 7 intenciones en hindi: `question`, `request`, `refusal`, `confirmation`, `negation`, `condition` y `causative_passive`, con salidas sigmoidales independientes.
- Clasificacion desde transcripcion, desde audio o desde ambos, segun la variante (`text`, `audio`, `fusion`).
- Deteccion de entonacion interrogativa a partir de prosodia en los ultimos 0,6 s del clip, incluso sin signos de puntuacion en la transcripcion.
- Extraccion de rasgos prosodicos con Praat: duracion, tasa de habla, proporcion de voz sonora, mediana y rango de tono, tono final, pendientes finales de tono e intensidad.
- Inferencia con ensamblado de 5 folds por variante.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo.
- Capacidad multilingue limitada al hindi.

## Casos de uso

- Enrutamiento de consultas en un sistema de atencion al cliente en hindi: las cabezas `question` y `request` permiten separar preguntas de peticiones accionables y dirigir cada turno al flujo adecuado, aprovechando que el modelo detecta preguntas aunque la transcripcion carezca de signos de puntuacion.
- Deteccion de confirmaciones y negaciones en dialogos de voz: las cabezas `confirmation` y `negation` permiten validar respuestas del usuario en flujos de reserva o tramitacion, con la ventaja de que la variante de fusion puede apoyarse en el audio cuando la transcripcion es ambigua.
- Etiquetado de conjuntos de datos de habla hindi: el modelo se diseno precisamente como componente del pipeline de datos de Syrinx-3B, por lo que puede anotar intenciones de forma automatica sobre clips nuevos antes de un entrenamiento posterior.
- Analisis de llamadas para deteccion de rechazo: la cabeza `refusal` (con 105 positivos en entrenamiento, la mas escasa) permite marcar segmentos donde el usuario rechaza una oferta o instruccion, aunque su soporte limitado exige revision humana.
- Deteccion de condicionales y estructuras causativas en corpus linguisticos: las cabezas `condition` y `causative_passive` facilitan filtrar enunciados con construcciones como अगर…तो o voz pasiva para estudios gramaticales o para construir subconjuntos especializados.
- Investigacion en fusion multimodal texto-audio: el gate aprendido y las metricas por variante permiten estudiar cuanto aporta la prosodia frente al texto en cada intencion, y la variante de audio (1,6 MB por fold) sirve como linea base ligera.
- Filtrado previo en pipelines de ASR: al operar sobre transcripciones sin puntuacion, puede insertar informacion de intencion interrogativa que el ASR pierde, mejorando la puntuacion posterior.

## Benchmarks y rendimiento

Los resultados reportados en la model card corresponden al conjunto de referencia sintetico y a etiquetas plateadas. El macro F1 es de aproximadamente 0,90 en el conjunto de referencia sintetico, el mas alto de los seis sistemas comparados. Frente a las lineas base, la mejora es de aproximadamente +0,10 sobre el modelo de texto MuRIL, +0,13 sobre reglas de palabras clave y +0,17 sobre Qwen con prompt directo, con intervalos de confianza del 95 % pareados que excluyen el cero.

| Intencion | F1 en conjunto de referencia |
|---|---|
| `question`, `confirmation`, `negation`, `causative_passive` | 0,93 o superior |
| Resto de intenciones | entre 0,79 y 1,00 |

El AUC fuera de fold frente a las etiquetas plateadas es de 0,97 a 1,00 en todas las cabezas, y la variante solo-audio alcanza 0,974 de AUC en `question`. En una comprobacion humana con un oyente sobre 75 clips, la variante de fusion obtiene un recall de 0,86 en `question`, frente a 0,50 del signo `?` en la transcripcion. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a una tarea de clasificacion de intenciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la variante `fusion` ocupa aproximadamente 950 MB por fold en disco y la variante `audio` 1,6 MB por fold, lo que sugiere requisitos moderados en inferencia.
- GPU recomendadas: no se especifican; por el tamano de los encoders base (MuRIL-base y WavLM-base-plus), cabria esperar que una GPU consumer moderna sea suficiente para la variante de fusion, aunque no hay datos publicados de latencia ni throughput.
- Cabe en GPU consumer: previsiblemente si, dado que los modelos base son de tamano base, pero no se confirma en la documentacion.
- Opciones de despliegue: el repositorio usa PyTorch y el pipeline `text-classification`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota critica: los pesos no estan publicados, por lo que no es posible desplegar el modelo tal cual; solo se dispone del codigo de entrenamiento para reproducirlo sobre el dataset Rasa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hindi-intent (fusion) | No disponible (aprox. 950 MB por fold) | 64 tokens de texto + audio 16 kHz | Macro F1 aprox. 0,90 en conjunto sintetico | other | Solo codigo; pesos no publicados |
| MuRIL-base-cased (linea base de texto) | No disponible | No disponible | Macro F1 aproximadamente 0,10 inferior | No disponible en la informacion | Publico en Hugging Face |
| Qwen con prompt directo (linea base) | No disponible | No disponible | Macro F1 aproximadamente 0,17 inferior | No disponible en la informacion | Publico |
| Reglas de palabras clave (linea base) | No aplica | No aplica | Macro F1 aproximadamente 0,13 inferior | No aplica | No aplica |

Las lineas base se citan tal como aparecen en la model card; no se dispone de datos detallados de parametros, contexto ni licencia de las mismas en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio: el tamano del repo es de 0,0 GB y la model card lo indica explicitamente. No es posible usar el modelo directamente, solo el codigo de entrenamiento.
- Las etiquetas de entrenamiento son plateadas, derivadas de reglas y de un analisis de dependencias, no de anotacion humana; el rendimiento puede degradarse en dominios alejados del habla leida de estudio.
- El conjunto de entrenamiento usa dos artistas de voz en habla leida, lo que limita la generalizacion a habla espontanea, acentos regionales o ruido ambiental.
- Desequilibrio severo de clases: `refusal` tiene solo 105 positivos frente a 4.156 de `negation`, lo que hace poco fiable la deteccion de rechazo.
- El modelo solo soporta hindi; no se documenta cobertura de otros idiomas ni de code-switching.
- La deteccion de `question` depende en parte de la prosodia de los ultimos 0,6 s, por lo que clips cortados o con ruido al final pueden degradar esta cabeza.
- La arquitectura es especifica de clasificacion de intenciones; no sirve para generacion de texto, razonamiento ni tareas generales.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de falsos positivos en las cabezas con menos datos, especialmente en entradas fuera de distribucion.
- La licencia es `other`: no se detallan condiciones de uso comercial, por lo que debe revisarse antes de produccion. El dataset Rasa es CC BY 4.0, lo que tambien condiciona el uso derivado.
- Las metricas de la model card provienen de un run fechado el 25 de octubre de 2026; los checkpoints del repositorio se reentrenaron con el mismo codigo y ajustes, y el entrenamiento en GPU no es bit-exacto, por lo que los numeros pueden variar ligeramente.
- No se publican datos de latencia, throughput ni requisitos de VRAM, lo que dificulta planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/l0c4lh0s7/Hindi-intent
- Modelo base de texto MuRIL: https://huggingface.co/google/muril-base-cased
- Modelo base de audio WavLM: https://huggingface.co/microsoft/wavlm-base-plus
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Proyecto Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
