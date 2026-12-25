# fnwbr/laya-german-GGUF

## Resumen

laya-german-GGUF es la version cuantizada en formato GGUF del modelo laya-german, un modelo de clasificacion de texto en aleman desarrollado por el usuario fnwbr. No es un modelo generativo conversacional: funciona como un "modelo de decision" (decision model) que puntua preguntas de opcion multiple, juicios si/no y valoraciones ordenadas a partir de las opciones y criterios de puntuacion que se le suministran.

El modelo original cuenta con 321.710.593 parametros (aproximadamente 322 millones) y esta construido sobre una arquitectura ModernBERT. La cuantizacion Q8_0 ocupa 357 MB e incluye el tokenizador, una plantilla de "System One" y temperaturas ajustadas para la toma de decisiones. El modelo fue entrenado con un limite de contexto de 512 tokens, de los cuales hasta 256 pueden corresponder a la pregunta y las opciones.

Su relevancia radica en que ofrece una alternativa compacta y desplegable localmente con llama.cpp para tareas de evaluacion y clasificacion en aleman, sin necesidad de infraestructura de GPU, y con una licencia que, aunque restrictiva en algunos componentes, permite redistribucion bajo condiciones especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, no generativo) con soporte de decision "System One" |
| Parametros totales | 321.710.593 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (hasta 256 para pregunta y opciones) |
| Tipos de cuantizacion | Q8_0 (99 tensores Q8_0 y 66 tensores FP32) |
| Idiomas soportados | aleman (de) |
| Licencia | other (laya-german-gguf), con componentes Apache 2.0, MIT (mmBERT) y Gemma Terms of Use para el tokenizador |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base laya-german emplea una arquitectura ModernBERT, un encoder transformer disenado para tareas de clasificacion y extraccion de caracteristicas con atencion eficiente. Sobre esta base se incorpora un mecanismo de decision "System One" que permite puntuar opciones multiples, juicios binarios y valoraciones ordenadas en lugar de generar texto libre.

Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; el autor remite a la model card del modelo nativo para obtenerlos. La cuantizacion se realizo con llama.cpp en la revision `5fa6acc`. El archivo GGUF embebe el tokenizador (derivado de Gemma 2), la plantilla System One y las temperaturas ajustadas. Se documentan evaluaciones en aleman sobre conjuntos como Main test (2.335 decisiones), Transfer (400), fuentes adicionales held-out (400), Pilot (1.500) y pruebas sinteticas y de orden inverso.

## Capacidades

- Clasificacion de texto en aleman mediante puntuacion de opciones multiples.
- Juicios si/no y valoraciones ordenadas segun criterios suministrados.
- Extraccion de caracteristicas (feature-extraction) por su naturaleza de encoder.
- Evaluacion de coherencia de respuestas en tareas tipo multiple-choice.
- Ejecucion local mediante llama.cpp con soporte de ModernBERT y System One.
- No genera respuestas libres en formato chat; su salida es una puntuacion o seleccion entre opciones.
- No soporta tool calling, agentes ni razonamiento multi-paso generativo.
- Capacidades multilingues limitadas al aleman.

## Casos de uso

- Evaluacion automatica de examenes de opcion multiple en aleman: se suministran pregunta, opciones y criterio de puntuacion, y el modelo devuelve la opcion seleccionada; su ventana de 512 tokens permite enunciados y opciones largas (hasta 256 tokens).
- Moderacion de contenido y juicios binarios: para clasificar textos como aptos o no aptos en aleman, aprovechando la tarea de si/no con criterios explicitos.
- Encuestas y valoraciones ordenadas: para asignar puntuaciones ordinales a respuestas abiertas segun una rubrica, usando las temperaturas ajustadas incluidas en el archivo.
- Clasificacion de documentos cortos en aleman (correos, tickets, formularios) en pipelines de extraccion de caracteristicas, al ejecutarse en CPU via llama.cpp.
- Validacion de orden y sesgo en conjuntos de evaluacion: el propio autor documenta pruebas con opciones invertidas, utiles para auditar la consistencia de evaluaciones.
- Despliegue en entornos sin GPU: el archivo Q8_0 de 357 MB permite ejecutar clasificacion local en portatiles o servidores modestos, con hasta 512 tokens de contexto.
- Generacion de etiquetas de datos para entrenamiento: puntuar pares pregunta-opcion para construir datasets de clasificacion supervisada en aleman.

## Benchmarks y rendimiento

Datos de evaluacion en aleman publicados por el autor (decisiones correctas):

| Evaluacion | Decisiones | Nativo correcto | Q8_0 correcto |
|---|---:|---:|---:|
| Main test | 2.335 | 1.632 | 1.629 |
| Transfer | 400 | 97 | 92 |
| Fuentes adicionales held-out | 400 | 252 | 249 |
| Pilot | 1.500 | 947 | 948 |
| Opciones sinteticas | 200 | 141 | 136 |
| Mismas opciones invertidas | 200 | 138 | 138 |

El autor indica que ambos runtimes eligieron la misma respuesta en el 97,36 % de 5.035 entradas (incluyendo repeticiones invertidas), aunque aclara que esto mide acuerdo, no precision. El modelo nativo se ejecuto en Apple MPS y el GGUF en CPU, por lo que las diferencias incluyen efectos de runtime y precision.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 322 millones de parametros en Q8_0 (357 MB), cabe ampliamente en cualquier GPU consumer; en CPU require aproximadamente 0,4 GB de RAM.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) puede ejecutarlo sin problemas.
- Cabe en GPU consumer: si, en practicamente todas las GPU actuales y en Apple Silicon via MPS.
- Opciones de despliegue: llama.cpp (revision con soporte de ModernBERT y System One), Ollama y otros frontends compatibles con GGUF. vLLM y TGI no estan mencionados como soportados.
- Latencia y throughput estimados: no disponibles. El autor no publica cifras de latencia ni throughput; la evaluacion se ejecuto en CPU para el GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| laya-german-GGUF | 321,7 M (Q8_0) | 512 tokens | Clasificacion / decision en aleman | other (laya-german-gguf) | Hugging Face (GGUF) |
| laya-german (nativo) | 321,7 M | 512 tokens | Clasificacion / decision en aleman | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos de clasificacion alemana en formato GGUF directamente comparables.

## Limitaciones y advertencias

- El modelo no genera respuestas libres ni chat; solo puntua opciones y juicios. Usarlo para generacion produciria resultados invalidos.
- Ventana de contexto limitada a 512 tokens (256 para pregunta y opciones), insuficiente para documentos largos.
- Solo soporta aleman; no es multilingue.
- Riesgo de sesgo y alucinacion en clasificaciones no documentado por el autor; conviene validar orden de opciones y confianza en tareas propias.
- La licencia es compuesta y restrictiva: los pesos retienen Apache 2.0 y MIT (mmBERT), pero el tokenizador derivado de Gemma 2 esta sujeto a los Gemma Terms of Use, incluida la seccion 3.2 de restricciones de uso y la Política de Uso Prohibido; los redistribuidores deben cumplir la seccion 3.1.
- Requiere una build de llama.cpp con soporte de ModernBERT y System One; versiones sin ese soporte no cargaran el modelo correctamente.
- Las cifras de evaluacion comparan runtimes distintos (MPS vs CPU), por lo que las diferencias no aislan el efecto de la cuantizacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion comunitaria ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fnwbr/laya-german-GGUF
- Modelo nativo: https://huggingface.co/fnwbr/laya-german
- Descarga Q8_0: https://huggingface.co/fnwbr/laya-german-GGUF/resolve/main/laya-german-Q8_0.gguf
- Licencia: https://huggingface.co/fnwbr/laya-german-GGUF/blob/main/LICENSE
- Licencia Apache 2.0: https://huggingface.co/fnwbr/laya-german-GGUF/blob/main/LICENSE-APACHE
- Aviso mmBERT: https://huggingface.co/fnwbr/laya-german-GGUF/blob/main/Notice
- Terminos de Gemma: https://huggingface.co/fnwbr/laya-german-GGUF/blob/main/GEMMA-TERMS.md
- Política de Uso Prohibido de Gemma: https://huggingface.co/fnwbr/laya-german-GGUF/blob/main/GEMMA-POLICY.md
- Atribuciones de datos: https://huggingface.co/fnwbr/laya-german-GGUF/blob/main/ATTRIBUTIONS.md
