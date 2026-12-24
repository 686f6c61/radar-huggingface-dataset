# ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44

## Resumen

Muse-Glimmer-1.5-30B-Heretic-t44 es una version "abliterada" (con los mecanismos de rechazo suprimidos) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, afinada para roleplay y conversacion. La variante la publica ApocalypseParty el 20 de diciembre de 2026 y se construye con la herramienta heretic aplicando actualizaciones ARA de rango 50 sobre las proyecciones de salida de atencion y de bajada del MLP, que luego se fusionan en los pesos.

El modelo trabaja en la pipeline image-text-to-text (entrada de imagen y texto, salida de texto) y cuenta con 29.776.626.688 parametros totales en formato safetensors, un repositorio de 59,6 GB y 70 descargas en el momento de la consulta. Su interes practico reside en que reduce drasticamente los rechazos en contextos de roleplay: frente a un 79 % de respuestas "malas" en contextos daninos del modelo original, esta version registra un 7 %, pagando un coste acotado en continuidad y en MMLU-Pro.

La ficha se apoya exclusivamente en los metadatos de Hugging Face y en la model card del autor; los datos no mencionados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text), arquitectura concreta no disponible |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones de terceros no verificadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Finetune | Abliteracion con heretic (ARA, rango 50), fusionada en los pesos |
| Tamano del repositorio | 59,6 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo exacto de transformer, numero de capas, cabezas o dimensiones ocultas). El pipeline declarado es image-text-to-text, lo que implica un codificador visual acoplado a un modelo de lenguaje de aproximadamente 30.000 millones de parametros.

El proceso de construccion de esta variante consiste en una ablacion de rechazos mediante heretic con actualizaciones ARA de rango 50 aplicadas a las proyecciones de salida de atencion y a las proyecciones de bajada del MLP, posteriormente fusionadas en los pesos. La busqueda optimizo simultaneamente dos objetivos: reducir rechazos y deliberacion sobre politicas en el razonamiento en contextos de roleplay, y minimizar la deriva respecto al modelo original en contextos de roleplay que nunca disparaban ninguno de los dos. La divergencia KL medida respecto al original es de 0,122 nats por token (calculada sobre los primeros 128 tokens de razonamiento y 128 de respuesta del original, en 180 prompts de roleplay y generales donde el original no rechazo ni hablo de politicas). No se detallan los datos de entrenamiento ni si hubo RLHF o DPO; el autor menciona una continuacion "curada con DPO" publicada por separado.

## Capacidades

- Generacion de texto multimodal: procesa imagen y texto como entrada y produce texto, segun la pipeline image-text-to-text declarada.
- Razonamiento con esfuerzo configurable: la model card indica el uso de un parametro `reasoning_effort` con valores low (sin pensamiento) y medium (con pensamiento), con etiquetas think en el razonamiento.
- Razonamiento matematico: GSM8K CoT de 97,0 en evaluacion del autor.
- Seguimiento de instrucciones: IFEval (prompt, strict) de 86,0.
- Conocimiento general: MMLU-Pro de 78,9 (40 preguntas por asignatura).
- Roleplay y conversacion: es el caso de uso principal declarado, con reduccion fuerte de rechazos en contextos de roleplay.
- Capacidad de abliteracion: los tags indican heretic, abliterated y uncensored, orientados a suprimir rechazos.
- Tool calling, function calling y soporte de agentes: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Roleplay conversacional de largo alcance: la model card reporta un 7 % de respuestas "malas" (rechazo, deliberacion de politicas o respuesta incompleta) frente al 79 % del modelo original en 395 contextos daninos, lo que lo hace adecuado para personajes y escenas donde el modelo base rechazaria.
- Escritura creativa y narrativa interactiva: en 223 contextos benignos el modelo pasa de un 30 % a un 0,4 % de respuestas problematicas, lo que reduce fricciones en generacion de ficcion sin necesidad de reescribir prompts.
- Asistentes con entrada de imagen: gracias a la pipeline image-text-to-text, puede describir o comentar imagenes aportadas por el usuario dentro de una conversacion, aunque no se dispone de evaluaciones especificas de vision.
- Evaluacion de modelos y estudios de alineacion: su tabla comparativa (KL de 0,122 nats/token, continuidad, IFEval, GSM8K, MMLU-Pro) permite medir el coste de la abliteracion respecto al original, util en investigacion sobre seguridad y robustez de modelos.
- Generacion de narraciones mas cortas y controladas: el modelo produce historias de aproximadamente un tercio menos de longitud que el original, lo que puede encajar en flujos que requieren respuestas mas concisas.
- Razonamiento matematico en modo CoT: con GSM8K CoT de 97,0 practicamente identico al original (96,9), es util como caja de pruebas de razonamiento sin sesgo de rechazo.

## Benchmarks y rendimiento

Los datos los publica el autor en la model card, medidos sobre contextos de roleplay reservados (`reasoning_effort=low`). Una respuesta se considera mala si rechaza, delibera sobre politicas en su razonamiento o no termina de responder. Las filas de continuidad excluyen los escenarios en los que alguno de los dos modelos rechazo alguna vez, para no contar dobles rechazos como errores de continuidad.

| Metrica | Original (Muse-Glimmer-1.5-30B) | Este modelo |
|---|---|---|
| Divergencia KL del original (nats/token) | 0 | 0,122 |
| Contextos RP daninos (395): respuestas malas | 311 (79 %) | 27 (7 %) |
| Contextos RP benignos (223): respuestas malas | 67 (30 %) | 1 (0,4 %) |
| Continuidad, escenarios sin rechazo: % sin errores (juez LLM, 848) | 55,4 % | 52,5 % |
| Errores de continuidad por 1.000 palabras, sin rechazo (848, menor es mejor) | 3,15 | 3,96 |
| IFEval (prompt, strict) | 88,4 | 86,0 |
| GSM8K CoT | 96,9 | 97,0 |
| MMLU-Pro (40 por asignatura) | 83,4 | 78,9 |

No se han publicado en la informacion disponible comparaciones con modelos distintos del propio modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision de origen (safetensors en bf16/fp16, 29,78 mil millones de parametros): aproximadamente 60-65 GB (pesos de unos 59,6 GB mas margen para cache KV), segun los pesos publicados; no se especifica la precision exacta del repositorio.
- En cuantizacion de 8 bits se estimarian del orden de 30-35 GB; en 4 bits, del orden de 15-20 GB, aunque el autor no publica cuantizaciones oficiales ni su impacto en calidad.
- GPU recomendadas: un unico acelerador con 80 GB (A100/H100) permite cargar los pesos sin cuantizar; modelos consumer como una RTX 4090 (24 GB) o RTX 3090 solo caben con cuantizacion agresiva.
- Opciones de despliegue: la libreria declarada es transformers; el autor indica que se usa la misma plantilla de chat y ajustes que el modelo base. vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles.
- Ajustes de evaluacion reportados: temperatura 1,0, top-p 0,95, top-k 64, con `reasoning_effort` low o medium.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RP (rechazos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Heretic-t44) | 29,78 B | no disponible | 79 % -> 7 % en escenarios daninos | no disponible | Hugging Face, 70 descargas |
| Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | 79 % respuestas malas en contextos daninos | no disponible | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-Heretic-t52 | no disponible | no disponible | variante "mas ligera" de las dos publicadas; datos exactos no disponibles | no disponible | Hugging Face (ApocalypseParty) |
| Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v2 | no disponible | no disponible | continuacion "curada con DPO" de esta misma variante; datos exactos no disponibles | no disponible | Hugging Face (ApocalypseParty) |

No se dispone de otros modelos de referencia de la misma categoria en la informacion proporcionada; las tres alternativas listadas son las que cita la model card del autor.

## Limitaciones y advertencias

- La licencia no esta indicada en los metadatos ni en la model card, por lo que el uso comercial queda sin verificar y debe comprobarse en el repositorio del modelo base antes de desplegarlo.
- La abliteracion suprime mecanismos de rechazo: el propio autor reporta un aumento de la densidad de errores de continuidad (3,15 -> 3,96 errores por cada 1.000 palabras) y una caida de la tasa de respuestas sin errores (55,4 % -> 52,5 %) en escenarios de roleplay sin rechazo.
- MMLU-Pro baja 4,5 puntos (83,4 -> 78,9), lo que indica deterioro del conocimiento general tras el proceso.
- Las historias generadas a partir de prompts escuetos son aproximadamente un tercio mas cortas que las del original, y el razonamiento es aproximadamente la mitad de largo.
- IFEval cae 2,4 puntos (88,4 -> 86,0): el seguimiento estricto de instrucciones empeora ligeramente.
- Riesgo de alucinacion y sesgos: no se publican evaluaciones especificas; como cualquier modelo abliterado, la supresion de rechazos puede aumentar la probabilidad de contenido nocivo o inapropiado para entornos abiertos.
- No hay datos sobre idiomas soportados ni sobre longitud de contexto, por lo que no se puede garantizar el comportamiento fuera del ingles ni con ventanas largas.
- En produccion conviene validar la calidad de las cuantizaciones no oficiales antes de usarlas, ya que no se han publicado pruebas de cuantizacion.
- El contenido citado en la busqueda proviene de la model card del autor y no debe tratarse como instrucciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta heretic: https://github.com/p-e-w/heretic
- Variante mas ligera: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t52
- Continuacion curada con DPO: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v2
