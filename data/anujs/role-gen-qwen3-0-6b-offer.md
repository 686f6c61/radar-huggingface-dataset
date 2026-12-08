# anujs/role-gen-qwen3-0.6b-offer

## Resumen

role-gen-qwen3-0.6b-offer es un ajuste fino completo del modelo Qwen/Qwen3-0.6B (596 millones de parametros) desarrollado por el usuario anujs como baseline de investigacion para una tarea muy concreta: extraer un unico campo descrito en lenguaje natural a partir de una carta de oferta laboral, o responder `null` cuando el campo no esta presente. El modelo no pretende ser un extractor desplegable, sino servir de contraste generativo frente a un verificador cross-encoder de 142M del mismo autor (role-verifier-offer-small), para medir si el ajuste fino por si solo confiere a un modelo pequeno la selectividad del diseno cross-encoder.

La relevancia del modelo es metodologica: el autor publica resultados medidos localmente que muestran que el ajuste fino gana en datos sinteticos del mismo estilo de entrenamiento, pero se degrada drasticamente al cambiar el estilo de redaccion o al enfrentarse a cartas reales de expedientes SEC. La ficha documenta tanto el diseno como esas limitaciones, que son el verdadero interes del artefacto.

Arquitectura transformer decoder-only heredada de Qwen3-0.6B, contexto nativo de 32.768 tokens en la familia Qwen3 (no verificado en esta ficha), licencia Apache 2.0 y pesos en safetensors. El modelo solo soporta ingles y esta entrenado exclusivamente con cartas de oferta sinteticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino completo |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF no confirmada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B (revision c1899de) y se somete a un ajuste fino completo supervisado, sin RLHF ni DPO documentados. El entrenamiento usa 12.480 ejemplos, uno por par (carta, campo), generados a partir de 960 cartas de oferta sinteticas (generador G1, 13 campos). Cada ejemplo emplea una descripcion de campo de entrenamiento elegida al azar, disjunta de las siete descripciones usadas en evaluacion. La perdida se calcula solo sobre los tokens de respuesta.

La configuracion es 1 epoca, learning rate 2e-5 con decaimiento lineal y 50 pasos de warm-up, batch 4 con acumulacion de gradiente 2, semilla 0, pesos en fp32 con autocast bf16, ejecutado en un Apple M5 Pro (MPS) durante 6.340 segundos. El prompt tiene el formato `Document:\n<texto>\n\nField: <descripcion>\nAnswer:` y la salida esperada es una unica linea con `<valor> ||| <cita corta>` o `null`. La puntuacion del modelo se obtiene como 1 − P(" null") en el primer token de respuesta, y el pipeline de referencia localiza el span del valor en la carta mediante la cita. El codigo esta en `next_v2/experiment/gen_baseline.py` del repositorio nlu-regex.

## Capacidades

- Extraccion de un unico campo descrito en lenguaje natural a partir de una carta de oferta, con devolucion del valor y una cita textual que permite localizarlo.
- Abstención explicita: responde `null` cuando el campo no aparece, con puntuacion de confianza derivada del primer token.
- Generacion de texto condicionada a un documento y una descripcion de campo (text-generation).
- Salida estructurada en una sola linea, facil de parsear.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Multilingue: solo ingles; no hay soporte documentado de castellano ni otros idiomas.
- No se documenta soporte de contexto largo mas alla del heredado del modelo base; las cartas de entrenamiento son cortas y el autor advierte que CUAD o FCC son 10-30 veces mas largas.

## Casos de uso

- Baseline de investigacion en extraccion de informacion: sirve para comparar el rendimiento de un ajuste fino generativo frente a un verificador cross-encoder en la misma tarea y con los mismos datos, tal como hace el autor en el informe.
- Evaluacion de abstención en modelos pequenos: permite estudiar como un modelo de 0,6B calibra la respuesta `null` y como se degrada al cambiar el estilo de redaccion, usando la puntuacion del primer token.
- Prototipado de pipelines de extraccion con cita: el formato `valor ||| cita` permite construir un localizador de spans en el documento, util para experimentar con tecnicas de grounding antes de pasar a un modelo mayor.
- Analisis de dominio de cartas de oferta sinteticas: en un entorno controlado con cartas generadas por G1 o G2, el modelo alcanza recall 0,963 y F1 0,972, por lo que es adecuado para pruebas internas de pipeline sobre ese estilo.
- Estudio de transferencia sintetico a real: el modelo documenta explicitamente su caida de recall (0,179 en cartas dev y 0,440 en cartas SEC) y sirve como caso de estudio de sobreajuste al estilo.
- Comparacion de estrategias de calibracion: el autor muestra que un umbral de 0,999 empeora ambos splits; el modelo permite reproducir ese analisis con el codigo publicado en nlu-regex.
- Docencia y experimentacion con modelos pequenos: al ser un ajuste fino de 0,6B entrenado en 6.340 segundos en hardware consumer (Apple M5 Pro), es replicable como ejercicio de laboratorio.

## Benchmarks y rendimiento

Resultados medidos localmente por el autor. Los intervalos de confianza al 95% provienen de bootstrap sobre familias de cartas o documentos.

Test sintetico (generador G2, distinto del de entrenamiento; recall sobre las siete descripciones de evaluacion):

| Sistema | Recall | Peor de 7 descripciones | Falsos positivos en campos ausentes | F1 | Pares de intercambio correctos |
|---|---|---|---|---|---|
| Este modelo, tal cual | 0,963 [0,95; 0,97] | 0,948 | 0,013 [0,00; 0,03] | 0,972 [0,96; 0,98] | 751/896 |
| Este modelo, umbral calibrado 0,999 | 0,894 | 0,858 | 0,002 | 0,940 | 546/896 |
| Verificador 142M (candidatos tipados, t=0,97) | 0,862 | 0,781 | 0,080 | 0,905 | 563/896 |
| qwen3.5:9b, extraccion de carta completa, sin ajuste | 0,960 | 0,937 | 0,185 | 0,953 | 817/896 |

Cartas dev (estilo de redaccion distinto, descripcion d1):

| Sistema | Recall | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|
| Este modelo, tal cual | 0,179 [0,11; 0,25] | 0,003 | 0,225 |
| Este modelo, umbral calibrado 0,999 | 0,079 | 0,000 | 0,147 |
| Verificador 142M | 0,388 | 0,010 | 0,451 |
| qwen3.5:9b, extraccion de carta completa | 0,600 | 0,027 | 0,575 |

Cartas de oferta reales de expedientes SEC (20 cartas EX-10 de 8-K, una por empresa, 2017 o posterior, descripcion d1):

| Sistema | Recall | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|
| Verificador 142M (candidatos tipados, t=0,97) | 0,314 | 0,060 | 0,375 |
| Qwen3-0.6B ajustado, tal cual | 0,440 | 0,179 | 0,484 |
| GLiNER2.5-base | 0,497 | 0,762 | 0,424 |
| qwen3.5:9b, extraccion de carta completa | 0,766 | 0,071 | 0,759 |
| gemma4:e4b, extraccion de carta completa | 0,771 | 0,155 | 0,750 |
| qwen3.5:4b, extraccion de carta completa | 0,720 | 0,071 | 0,730 |
| ministral-3:8b, extraccion de carta completa | 0,691 | 0,095 | 0,680 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bf16/fp16 (596M parametros), alrededor de 0,6 GB en int8 y 0,3-0,4 GB en int4, mas overhead de activaciones y cache KV (no medido en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; A100, H100 y RTX 4090 quedan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3060, RTX 4060 y superiores. Tambien se ejecuto en Apple M5 Pro via MPS durante el entrenamiento.
- Opciones de despliegue: transformers (codigo de ejemplo proporcionado por el autor con `AutoTokenizer` y `AutoModelForCausalLM`), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles. El entrenamiento completo tardo 6.340 segundos en un M5 Pro, lo que da una idea del orden de magnitud del coste de ajuste, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 SEC real | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| role-gen-qwen3-0.6b-offer | 596M | no disponible | 0,484 | Apache 2.0 | Hugging Face |
| role-verifier-offer-small | 142M | no disponible | 0,375 | no disponible | Hugging Face |
| qwen3.5:9b (extraccion de carta completa) | 9B (aprox.) | no disponible | 0,759 | no disponible | Ollama |
| gemma4:e4b (extraccion de carta completa) | 4B efectivos (aprox.) | no disponible | 0,750 | no disponible | Ollama |
| GLiNER2.5-base | base (tamano no especificado) | no disponible | 0,424 | no disponible | no disponible |

## Limitaciones y advertencias

- Un solo run: una semilla, un tamano (0,6B) y solo cartas de oferta (sinteticas, dev y SEC). No se probo en CUAD ni FCC, cuyos documentos son 10-30 veces mas largos que las cartas de entrenamiento.
- Entrenamiento exclusivamente con datos sinteticos: en un estilo de redaccion nuevo el modelo responde `null` en la mayoria de casos (63 de 70 consultas de empleador y 37 de 80 de agencia en dev), con puntuaciones del primer token en torno a 0,001. Es un baseline in-distribution, no un extractor desplegable.
- La calibracion por umbral no es fiable: el conjunto de calibracion esta en el estilo de entrenamiento y es casi perfecto, por lo que la regla elige 0,999 y perjudica en ambos splits. El autor recomienda usar las respuestas tal cual.
- Respuestas no localizables: en calibracion, 319 de 8.736 respuestas no pudieron localizarse en la carta y cuentan como erroneas cuando se aceptan.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse solo con cartas sinteticas en ingles, es probable que herede sesgos del generador G1 y del modelo base.
- Riesgo de alucinacion: el diseno mitiga la invencion mediante la cita obligatoria y la respuesta `null`, pero la tasa de falsos positivos en campos ausentes sube al 0,179 en cartas SEC reales.
- Idioma: solo ingles; no hay soporte de castellano ni de otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es adecuado para produccion segun los propios resultados del autor.
- Las etiquetas de razonamiento del modelo base no se documentan en esta ficha; el prompt de inferencia no las emplea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anujs/role-gen-qwen3-0.6b-offer
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Verificador de referencia: https://huggingface.co/anujs/role-verifier-offer-small
- Dataset de entrenamiento: https://huggingface.co/datasets/anujs/role-contrast-offer-letters
- Repositorio de codigo: https://github.com/asadani/nlu-regex
- Informe completo: https://github.com/asadani/nlu-regex/blob/master/next_v2/experiment/REPORT.md
