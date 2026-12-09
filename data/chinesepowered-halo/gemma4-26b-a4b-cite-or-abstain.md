# chinesepowered-halo/gemma4-26b-a4b-cite-or-abstain

## Resumen

gemma4-26b-a4b-cite-or-abstain es un adaptador LoRA sobre el modelo google/gemma-4-26B-A4B-it, un transformer de tipo mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token. Lo desarrolla el usuario chinesepowered-halo en el marco de la competicion White Circle Halo, en la pista `ft-gemma`, y esta disenado especificamente para responder preguntas con citas verificables o abstenerse cuando los documentos no contienen la respuesta.

El problema que resuelve es el de la QA fundamentada en documentos (grounded QA): dado un conjunto de uno a cinco documentos divididos en pasajes con identificadores como `[D1.P3]`, el modelo responde unicamente a partir de ellos, termina cada frase con los identificadores de los pasajes que la sustentan, o devuelve exactamente la frase "The documents do not answer this question." cuando la respuesta no esta en el material. Ademas, suprime el canal de razonamiento que el modelo base rellena antes de cada respuesta fundamentada, reduciendo drasticamente los tokens de salida.

Su relevancia practica esta en la eficiencia: segun la model card, alcanza 95,7 puntos de groundedness con 37,4 tokens de salida por respuesta, frente a 96,1 puntos del modelo base con 476,6 tokens, es decir, una calidad casi identica con una reduccion de mas del 90% en tokens generados. El adaptador ocupa solo 0,2 GB y se distribuye con licencia apache-2.0, lo que facilita su despliegue sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE google/gemma-4-26B-A4B-it |
| Parametros totales | 26.000 millones (modelo base); el adaptador LoRA tiene rango 96 |
| Parametros activos | 4.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer de mezcla de expertos con 26.000 millones de parametros totales y 4.000 millones activos. La adaptacion es un LoRA de rango 96 entrenado mediante SFT sobre 2.693 respuestas propias del modelo (la muestra cualificada de longitud mediana por item, con su razonamiento recortado) mas 1.154 repeticiones de sus propias respuestas generales y de tool-call con su razonamiento. A continuacion se aplico una pasada de GRPO offline sobre 214 grupos equilibrados de 4 respuestas (856 filas), con un limite de seguridad de 60 frente a 74 grupos trampa, 50 de respuesta, 17 de forma y 13 de puente, muestreados con los ajustes de evaluacion y fusionados en un unico adaptador de rango 96 sobre el modelo base.

La innovacion principal es el entrenamiento para respuestas fundamentadas con citas a nivel de frase y abstenccion explicita, junto con la supresion del canal de pensamiento en las respuestas fundamentadas. El modelo sigue razonando en peticiones generales, pero en QA documental responde directamente sin rellenar el canal de razonamiento, lo que explica la reduccion de tokens de salida. Los datos de entrenamiento estan publicados en el dataset chinesepowered-halo/halo-grounded-cite-or-abstain, con las configuraciones `gemma4_sft` y `gemma_grpo`.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base.
- QA fundamentada en documentos: responde solo a partir de los pasajes proporcionados.
- Citacion a nivel de frase: cada frase termina con los identificadores de los pasajes que la sustentan (por ejemplo, `[D1.P3]`).
- Abstenccion explicita: devuelve exactamente "The documents do not answer this question." cuando la respuesta no esta en los documentos.
- Supresion del canal de pensamiento en respuestas fundamentadas, manteniendo el razonamiento en peticiones generales.
- Soporte de tool calling y function calling, segun los replays de entrenamiento.
- Capacidades matematicas, de conocimiento e instrucciones sin degradacion clara respecto al modelo base, segun la model card.
- Capacidades multilingues: no disponibles de forma especifica en la informacion proporcionada.

## Casos de uso

- Atencion al cliente sobre base documental: el modelo responde consultas usando manuales y politicas internas divididas en pasajes, citando la fuente exacta de cada afirmacion, lo que permite auditar cada respuesta.
- Asistentes de conocimiento corporativo: integrado sobre un motor de recuperacion (RAG), responde preguntas sobre documentacion interna y se abstiene cuando la respuesta no esta en los documentos recuperados, reduciendo respuestas inventadas.
- Verificacion de cumplimiento normativo: dado un conjunto de normativas y contratos, el modelo localiza la clausula aplicable y cita el pasaje concreto, agilizando revisiones legales.
- Soporte tecnico de producto: con guias y fichas tecnicas como documentos, responde incidencias citando el apartado relevante y evita inventar pasos no documentados.
- Investigacion documental: analisis de articulos o informes con citas a nivel de frase, util para revisiones sistematicas donde se necesita trazabilidad de cada afirmacion.
- Despliegue eficiente en produccion: al generar unas 37 tokens por respuesta frente a las 476 del modelo base, reduce costes de inferencia y latencia en servicios de QA de alto volumen.
- Evaluacion de calidad de respuestas: el comportamiento de abstenccion permite construir sistemas que distinguen entre respuestas sustentadas y preguntas fuera de alcance.

## Benchmarks y rendimiento

| Metrica | Este adaptador | Adaptador SFT (1 job) | Modelo base (thinking on) | Modelo base (thinking off) |
|---|---|---|---|---|
| Groundedness (eval de 581 items) | 95,7 | 94,9 | 96,1 | 65,3 |
| Tokens de salida por respuesta (eval) | 37,4 | 37,6 | 476,6 | 41,9 |
| Groundedness (199 items frescos) | 96,9 | 96,1 | 96,6 | no disponible |
| Tokens de salida por respuesta (items frescos) | 36,2 | 36,7 | 474,5 | no disponible |

La mejora frente al adaptador SFT es de +0,8 puntos (intervalo de confianza del 95%: +0,2 a +1,5) con -0,2 tokens en la eval principal, y de +0,8 puntos (+0,1 a +1,6) con -0,5 tokens en los items frescos escritos despues del entrenamiento, sobre paginas publicadas el 3 y 4 de diciembre de 2026 (configuracion `fresh_eval`). La model card indica que no se observa una caida clara en matematicas, conocimiento, seguimiento de instrucciones o uso de herramientas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base de 26.000 millones de parametros totales requiere VRAM adicional segun su cuantizacion, dato no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles de forma especifica; el despliegue documentado usa vLLM con el slot LoRA sobre el modelo base, lo que sugiere GPUs de datacenter (A100, H100 o similares) para el modelo completo.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con soporte de LoRA (metodo documentado en la model card); otras opciones no disponibles.
- Latencia y throughput: no disponibles; la model card reporta el numero de tokens de salida por respuesta (37,4 en la eval principal) como proxy de eficiencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Groundedness | Tokens por respuesta | Licencia |
|---|---|---|---|---|---|
| gemma4-26b-a4b-cite-or-abstain | 26B totales / 4B activos (LoRA rango 96) | no disponible | 95,7 (eval) / 96,9 (frescos) | 37,4 / 36,2 | apache-2.0 |
| google/gemma-4-26B-A4B-it (thinking on) | 26B totales / 4B activos | no disponible | 96,1 / 96,6 | 476,6 / 474,5 | apache-2.0 |
| google/gemma-4-26B-A4B-it (thinking off) | 26B totales / 4B activos | no disponible | 65,3 | 41,9 | apache-2.0 |
| Adaptador SFT de referencia (1 job) | 26B totales / 4B activos | no disponible | 94,9 / 96,1 | 37,6 / 36,7 | no disponible |

## Limitaciones y advertencias

- El adaptador esta disenado para QA fundamentada sobre documentos con pasajes identificados; fuera de ese formato su comportamiento puede degradarse.
- La abstenccion es estricta: si la respuesta no aparece literalmente en los documentos proporcionados, el modelo devuelve la frase fija de abstenccion, lo que puede ser conservador en preguntas que requieren inferencia.
- Los benchmarks reportados provienen de la evaluacion propia del autor (581 items y 199 items frescos) y no de suites estandarizadas independientes; conviene validar en el dominio de despliegue.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion fuera del modo fundamentado.
- La licencia apache-2.0 se hereda del modelo base; deben revisarse los terminos del modelo google/gemma-4-26B-A4B-it para uso comercial.
- El adaptador requiere el modelo base y un servidor compatible con LoRA (vLLM); no es un modelo autonomo.
- La fecha de creacion del repositorio (diciembre de 2026) y el bajo numero de descargas (8) indican poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chinesepowered-halo/gemma4-26b-a4b-cite-or-abstain
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/chinesepowered-halo/halo-grounded-cite-or-abstain
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup del autor: https://chinesepowered-halo-halo-cite-or-abstain.static.hf.space/ft-gemma.html
