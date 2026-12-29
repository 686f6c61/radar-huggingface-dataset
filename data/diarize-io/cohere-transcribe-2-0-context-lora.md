# diarize-io/cohere-transcribe-2.0-context-lora

## Resumen
`diarize-io/cohere-transcribe-2.0-context-lora` es un adaptador LoRA de 7,08 millones de parametros entrenado sobre el modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0`. Su funcion es el sesgo contextual o "phrase boosting": se le entrega una lista de nombres y terminos esperados en el audio y el modelo aumenta la probabilidad de transcribirlos correctamente. Lo desarrolla Diarize (diarize.io) y se distribuye con licencia Apache 2.0 en un repositorio de 0,1 GB.

El adaptador no modifica el encoder ni la cabeza de marcas temporales de palabras del modelo base: solo afecta a las capas del decoder (`self_attn`, `encoder_attn` y `mlp`) y a una fila del embedding `<|startofcontext|>`. La version actual, v2.3, es la recomendada para llamadas de resultados financieros, habla leida y listas de mas de 50 terminos; existe una v1 con revision fijada para conversaciones tipo YouTube con listas correctas.

Es relevante porque resuelve un problema concreto y medible en produccion: en 39,24 horas de llamadas de resultados financieros (ConEC / Earnings-21), el error sobre palabras de la lista baja del 17,14 % al 11,63 % en terminos absolutos, y el WER global mejora ligeramente de 6,06 % a 5,95 %. La contribucion principal es la reduccion de errores en entidades nombradas sin degradar el resto de la transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 32, alpha 64) sobre el decoder de `CohereLabs/cohere-transcribe-2.0`; encoder y cabeza de alineacion CTC congelados |
| Parametros totales | 7,08 M de parametros entrenables en el adaptador; no disponible el total del modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Metadatos del modelo: en, es, fr, de, it, pt. La lista de contexto solo debe aplicarse en ingles: se recomienda usarla cuando al menos el 80 % del habla de la grabacion es inglesa |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en la informacion proporcionada (repositorio de aproximadamente 0,1 GB; se incluye `example.py`) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rank 32 con `alpha=64` aplicado a las capas `self_attn`, `encoder_attn` y `mlp` del decoder, ademas de una fila del embedding `<|startofcontext|>` que introduce la lista de terminos. El encoder y la cabeza de alineacion CTC permanecen congelados, por lo que la base para marcas temporales de palabras no cambia. En inferencia se puede desactivar el adaptador (`frozen_base_mode`) para recuperar exactamente el comportamiento del modelo base cuando no hay lista.

El entrenamiento usa 795 horas de audio en ingles: 325 h de LibriSpeech, 206 h de VoxPopuli y 264 h de YouTube (la v1 solo uso la parte de YouTube). Las listas de contexto se generaron con esta composicion: 35 % con terminos realmente pronunciados, 10 % con erratas que suenan parecido a los terminos reales, 35 % solo con terminos no pronunciados y 20 % vacias; el tamano maximo de lista es de 120 terminos. Se aplico una penalizacion de divergencia KL hacia el modelo base congelado sobre las palabras que no estan en la lista (`kl_beta=0,75`, frente a 0,25 en v1) para evitar deriva en el resto del texto. El calendario fue de 2 epocas con tasa de aprendizaje 2e-4.

## Capacidades
- Reconocimiento automatico del habla con sesgo contextual mediante listas de terminos esperados (phrase boosting), con hasta 50 terminos recomendados en produccion (entrenado con listas de hasta 120).
- Mejora de la ortografia de nombres propios, empresas, terminos tecnicos y rarezas lexicas incluidos en la lista.
- Transcripcion con marcas temporales de palabra heredadas del modelo base, ya que la cabeza CTC no se modifica.
- Modo sin lista mediante `frozen_base_mode`, que devuelve el comportamiento identico al modelo base.
- Proteccion contra bucles: `example.py` re-transcribe los fragmentos que se repiten o alcanzan el limite de tokens usando el modelo base sin lista, sin memoria de GPU adicional y con deteccion valida tambien en guiones chinos y japoneses.
- Multilingue: los metadatos declaran en, es, fr, de, it y pt para el modelo base, aunque la lista de contexto esta pensada solo para audio en ingles.

## Casos de uso
- Transcripcion de llamadas de resultados financieros: con una lista de hasta 50 terminos (nombres de participantes y empresas primero, luego palabras raras de los documentos), el error en palabras listadas baja de 17,14 % a 11,63 % segun los resultados en ConEC/Earnings-21.
- Subtitulado de videos de YouTube con nombres propios: para conversacion tipo YouTube con listas correctas existe la v1 (revision `d19ad51d31ee203d60a3b48ab0520d282fd700dc`), que obtiene 9,60 % de error en nombres y terminos frente a 10,61 % del base en el test propio de 39 videos y 23,3 h.
- Generacion de actas y resumenes de reuniones: al fijar correctamente nombres de asistentes y empresas, los sistemas posteriores de extraccion de acciones y entidades parten de transcripciones con menos errores en entidades nombradas (15,29 % frente a 17,45 % del base).
- Portales de transcripcion para dominios tecnicos: glosarios de jerga de producto, acronimos o farmacos pueden pasarse como lista para reducir errores en terminos conocidos, siempre que el audio sea mayoritariamente en ingles.
- Pipelines de analitica de audio a escala: el adaptador pesa 7,08 M de parametros y el script incluye la regla de desactivar la lista cuando menos del 80 % del habla es inglesa, lo que permite enrutar el audio a la variante base sin gestionar dos modelos distintos.
- Evaluacion y pruebas A/B de phrase boosting: el script incluido permite comparar con y sin lista y detectar el impacto de listas de erratas, que conviene evitar porque empeoran el resultado respecto a no usar lista.
- Doblaje y localizacion de material corporativo: transcripciones con nombres de marca correctos para porteriores tareas de traduccion, teniendo en cuenta que la lista solo debe aplicarse en audio en ingles.

## Benchmarks y rendimiento
ConEC / Earnings-21: 44 llamadas completas, 39,24 h, no usadas en entrenamiento, listas de hasta 50 terminos generadas sin usar la transcripcion.

| Sistema | WER | Error en palabras listadas | Error en entidades nombradas | Error en persona + organizacion |
|---|---:|---:|---:|---:|
| Base, sin lista | 6,06 % | 17,14 % | 17,45 % | 19,32 % |
| v1, con lista | 6,18 % (+0,11 [+0,01, +0,24]) | 15,17 % (-1,96 [-3,53, -0,74]) | 17,14 % (-0,31 [-0,82, +0,20]) | 18,64 % (-0,67 [-1,30, -0,06]) |
| v2.3, con lista | 5,95 % (-0,11 [-0,16, -0,07]) | 11,63 % (-5,51 [-8,59, -3,62]) | 15,29 % (-2,16 [-2,71, -1,69]) | 16,52 % (-2,80 [-3,42, -2,22]) |
| v1, 35 reales + 15 de otra llamada | 6,16 % (+0,10 [+0,01, +0,21]) | 16,86 % (-0,28 [-1,50, +0,85]) | 17,92 % (+0,47 [-0,15, +1,13]) | 19,74 % (+0,42 [-0,38, +1,30]) |
| v2.3, 35 reales + 15 de otra llamada | 5,99 % (-0,08 [-0,12, -0,03]) | 12,33 % (-4,81 [-7,52, -3,12]) | 15,71 % (-1,75 [-2,20, -1,34]) | 17,04 % (-2,28 [-2,84, -1,77]) |

Listas de palabras raras de LibriSpeech (5.559 clips, test-clean y test-other, listas de Le et al. 2021; N es el numero de distractores anadidos):

| Sistema | N | WER clean / other | Error palabras raras clean / other | Error otras palabras clean / other | Clips en bucle | Clips cortados |
|---|---:|---:|---:|---:|---:|---:|
| Base | 0 | 1,70 / 2,99 | 6,86 / 13,50 | 1,07 / 1,79 | 0 | 0 |
| v1 | 50 | 1,70 / 2,96 | 6,35 / 12,43 | 1,13 / 1,88 | 0 | 2 |
| v2.3 | 50 | 1,53 / 2,52 | 5,26 / 8,97 | 1,07 / 1,78 | 0 | 0 |
| v1 | 100 | 80,40 / 71,33 | 58,10 / 57,74 | 83,14 / 72,87 | 571 | 990 |
| v2.3 | 100 | 1,57 / 2,65 | 5,61 / 10,21 | 1,07 / 1,79 | 0 | 0 |

Test propio de YouTube: 39 videos reservados, 23,3 h, frente a subtitulos humanos, con 10.098 nombres y terminos evaluados.

| Sistema | Lista | WER | Error en nombres y terminos |
|---|---|---:|---:|
| Base | ninguna | 6,73 % | 10,61 % |
| v1 | correcta | 6,70 % | 9,60 % |
| v2.3 | correcta | 6,68 % | 10,05 % |
| v1 | erratas que suenan parecido | 6,73 % | 10,31 % |
| v2.3 | erratas que suenan parecido | 6,73 % | 10,90 % |

Otros datos: palabras listadas corregidas frente a empeoradas respecto al base, 334 frente a 14 en v2.3 (196 frente a 82 en v1); terminos de la lista escritos sin haberse pronunciado, 5,73 por hora en el base, 6,30 en v1 y 6,50 en v2.3. Con 100 terminos en LibriSpeech y guarda de bucle activada, el WER de v1 sigue en 23,55 / 24,99, mientras que v2.3 no presenta ese fallo.

## Requisitos de hardware
- VRAM de inferencia estimada: no disponible en la informacion proporcionada. El adaptador ocupa 7,08 M de parametros (repositorio de 0,1 GB), y los requisitos vienen determinados por el modelo base `CohereLabs/cohere-transcribe-2.0`.
- GPUs recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la model card solo documenta el uso mediante `example.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La guarda de bucle re-transcribe con el modelo base sin lista y, segun el autor, no requiere memoria de GPU adicional.

## Comparativa con modelos similares

| Sistema | Lista de contexto | Error en palabras listadas (Earnings-21) | WER (Earnings-21) | Error en nombres y terminos (YouTube) | Licencia |
|---|---|---:|---:|---:|---|
| Cohere Transcribe 2.0 base | ninguna | 17,14 % | 6,06 % | 10,61 % | No disponible en la informacion proporcionada |
| Context LoRA v1 | hasta 50 terminos | 15,17 % | 6,18 % | 9,60 % | Apache 2.0 |
| Context LoRA v2.3 | hasta 50 terminos | 11,63 % | 5,95 % | 10,05 % | Apache 2.0 |

No hay en la informacion disponible otros modelos de sesgo contextual comparables de terceros; la comparativa se limita al modelo base y a la version anterior del propio adaptador. En LibriSpeech con N=100, la v2.3 (1,57 / 2,65 de WER) supera ampliamente a la v1 (80,40 / 71,33), que falla por bucle en listas largas.

## Limitaciones y advertencias
- La lista debe usarse solo con audio en ingles (al menos el 80 % del habla); en otro caso el script debe recurrir al modelo base sin adaptador.
- Maximo recomendado de 50 terminos por lista, colocando los mas importantes primero; aunque se entreno con listas de hasta 120, la v1 colapsa con 100 y la guia de produccion fija el limite en 50.
- Las listas con erratas o terminos que no aparecen en el audio empeoran el resultado: con erratas foneticamente parecidas, la v2.3 escribe 3,48 terminos erroneos por hora frente a 2,41 de v1 y 1,25 del base, y queda por debajo del modelo sin lista.
- Sesgo hacia la lista: los terminos listados se escriben aunque no se hayan pronunciado 6,50 veces por hora (5,73 en el base), un aumento del 13 % aproximadamente.
- En conversacion tipo YouTube, la v1 sigue siendo mejor que la v2.3 en error de nombres y terminos: 9,60 % frente a 10,05 % (-0,55 [-1,03, -0,11] para v2.3 frente al base; +0,46 [+0,15, +0,75] de v2.3 frente a v1).
- La evaluacion en LibriSpeech de la v2.3 esta cerca de su dominio de entrenamiento (se entreno con audio de train), por lo que esos numeros son optimistas frente a audio fuera de dominio.
- Los datos de entrenamiento no se publican.
- Riesgo de alucinacion y deriva: mitigado con la penalizacion KL (kl_beta 0,75) y con la guarda de bucle de `example.py`, pero no eliminado; en caso de bucles o de alcanzar el limite de tokens hay que re-transcribir con el modelo base.
- En el test de YouTube la v2.3 se ejecuto una sola vez; no hay validacion independiente publicada por terceros.
- Licencia Apache 2.0 para el adaptador; las condiciones del modelo base deben revisarse por separado, ya que no constan en la informacion proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/diarize-io/cohere-transcribe-2.0-context-lora
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revision de la v1: https://huggingface.co/diarize-io/cohere-transcribe-2.0-context-lora/tree/d19ad51d31ee203d60a3b48ab0520d282fd700dc
- Script de ejemplo: https://huggingface.co/diarize-io/cohere-transcribe-2.0-context-lora/blob/main/example.py
- Diarize: https://diarize.io
- Referencia de listas de palabras raras (Le et al., 2021): no disponible como enlace en la informacion proporcionada
