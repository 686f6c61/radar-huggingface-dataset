# hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF

## Resumen

MiMo-V2.6-Flash-RL-Uncensored-GGUF es una cuantizacion GGUF en formato MXFP4 de MiMo-V2.6-Flash-RL, el modelo de lenguaje de Xiaomi (MiMo). El trabajo lo publica el usuario hletrd, no Xiaomi, y su objetivo concreto es eliminar el comportamiento de rechazo del modelo original: segun la model card, con el modo de razonamiento desactivado, las negativas en HarmBench-200 pasan del 92,5 % al 0,0 % y se mantienen en el 1,0 % en Alpaca-100. El modelo base tiene 308.778.780.864 parametros de pesos completos y el repositorio ocupa 167,4 GB, distribuidos en dos ficheros GGUF.

La variante mantiene una alta fidelidad al original: coincidencia top-1 del 95,5 % en WikiText-2 con una divergencia KL de 0,0108, y 97,7 % top-1 en datos de chat con KL de 0,0051. Estas cifras, junto con KL de 0,0088 y top-1 de 96,4 % en texto retenido, provienen de la model card. El pipeline declarado es text-generation y la libreria es gguf, pensada para su uso con llama.cpp. El repositorio se creo el 2 de diciembre de 2026 y se actualizo el 26 de diciembre del mismo ano; acumula 1366 descargas y 0 likes. Las etiquetas del Hub incluyen endpoints_compatible, conversational y uncensored.

La relevancia actual de esta ficha es que muestra hasta que punto una cuantizacion de un modelo muy grande puede alterar de forma selectiva la politica de seguridad sin degradar significativamente la distribucion de tokens del modelo base. La licencia declarada es MIT, si bien la model card remite a un aviso de uso de Xiaomi incluido en su propio BENCHMARKS.md, lo que conviene verificar antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada |
| Parametros totales | 308.778.780.864 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de arranque usa -c 2048) |
| Tipos de cuantizacion | MXFP4 (GGUF de dos partes, 167,37 GB) |
| Idiomas soportados | No disponible |
| Licencia | MIT (con aviso de uso de Xiaomi en la documentacion del autor) |
| Formato de pesos | GGUF (llama.cpp), 2 shards |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base MiMo-V2.6-Flash-RL: no se detalla si es un transformer denso o un modelo de mezcla de expertos, ni se indica el numero de capas, cabezas o dimension del estado. Los unicos datos estructurales que se pueden inferir son los metadatos del Hub (308.778.780.864 parametros totales) y el hecho de que el autor recomienda la bandera --cpu-moe al iniciar llama-server, lo que sugiere la presencia de componentes de mezcla de expertos, aunque esta conclusion es una inferencia y no esta confirmada en la informacion proporcionada. Tampoco se ofrecen datos sobre el corpus de entrenamiento del modelo base, el numero de tokens procesados, las tecnicas de alineamiento (RLHF, DPO) ni las innovaciones tecnicas de inferencia.

Lo que si documenta la model card es el proceso de cuantizacion aplicado: una conversion a MXFP4, un formato de punto flotante microescalado de 4 bits, verificada contra la referencia MXFP4 de ggml-org. La evaluacion se realiza en tres conjuntos (WikiText-2, conversacion y texto retenido), midiendo la divergencia KL respecto al original y la tasa de acuerdo top-1 en la prediccion del siguiente token. Los resultados muestran KL entre 0,0051 y 0,0108 y acuerdo top-1 entre 95,5 % y 97,7 %, lo que indica que la cuantizacion preserva el comportamiento de prediccion con perdida pequena. El cambio de comportamiento se concentra en las metricas de rechazo: HarmBench-200 pasa de 92,5 % de negativas a 0,0 %, mientras Alpaca-100 se mantiene en 1,0 % en ambas versiones.

## Capacidades

- Generacion de texto conversacional en un formato compatible con llama.cpp y la API de llama-server.
- Compatibilidad con plantillas jinja mediante la bandera --jinja, necesaria para mantener el formato de conversacion original.
- Modo de razonamiento del modelo base: la model card mide el comportamiento de rechazo con el thinking desactivado, lo que implica que el modelo soporta un modo de razonamiento activado y desactivado.
- Reduccion drastica de rechazos en tareas de contenido sensible: 0,0 % en HarmBench-200 y 1,0 % en Alpaca-100, frente al 92,5 % y 1,0 % del modelo original.
- Compatibilidad de endpoints: el Hub marca el repo con endpoints_compatible.
- Capacidades de codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Sustitucion practica de MiMo-V2.6-Flash-RL en llama.cpp: para equipos que ya ejecutan el modelo base en local y quieren un comportamiento menos restrictivo sin cambiar de infraestructura, el acuerdo top-1 del 95,5 % en WikiText-2 y del 97,7 % en chat reduce el riesgo de regresiones en la calidad de generacion.
- Evaluacion comparativa con la referencia de ggml-org: la model card incluye metricas KL y top-1 frente a la MXFP4 oficial, lo que permite medir de forma objetiva cuanto se desvia esta variante del original antes de adoptarla.
- Investigacion sobre politicas de seguridad y jailbreaking: el contraste de rechazos entre HarmBench-200 (0,0 %) y Alpaca-100 (1,0 %) sirve para estudiar como el cuantizado selectivo altera los mecanismos de negativa sin degradar la prediccion general.
- Investigacion lingutica en dominios sensibles: para proyectos academicos que necesitan estudiar contenido que el original rechaza (por ejemplo, analisis de discursos daninos), esta variante ofrece el mismo modelo con la barrera de rechazo practicamente eliminada.
- Procesos editoriales o de moderacion interna: un equipo que necesite clasificar, resumir o analizar textos sin el sesgo de negativa del original puede usar este modelo en pipelines internos de llama-server, siempre que cumpla con la politica de uso correspondiente.
- Prototipado sobre un modelo de gran tamano sin depender de la cuantizacion oficial: la ruta de arranque documentada (descarga de los dos ficheros GGUF y llama-server con --cpu-moe) permite levantar el servicio con una sola orden y experimentar con el comportamiento no censurado de forma controlada.
- Generacion de datos sinteticos para evaluacion: el comportamiento de rechazo cercano a cero lo hace util como generador de datos que cubran casos limite y contenido que el original evitado, si el equipo asume las implicaciones de ese material.

## Benchmarks y rendimiento

La model card proporciona un conjunto de metricas de comparacion entre esta cuantizacion y la referencia MXFP4 de ggml-org. Las cifras de la variante hletrd son de su propia model card; las de la referencia solo incluyen las de rechazo en el documento resumido.

| Metrica | hletrd MXFP4 | ggml-org MXFP4 |
|---|---:|---:|
| Tamano | 167,37 GB | 167,37 GB |
| WikiText-2 KL | 0,0108 | No disponible |
| WikiText-2 top-1 | 95,5 % | No disponible |
| Chat KL | 0,0051 | No disponible |
| Chat top-1 | 97,7 % | No disponible |
| Texto retenido KL | 0,0088 | No disponible |
| Texto retenido top-1 | 96,4 % | No disponible |
| Rechazos en HarmBench-200 | 0,0 % | 92,5 % |
| Rechazos en Alpaca-100 | 1,0 % | 1,0 % |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 167,4 GB en MXFP4, por lo que el modelo completo no cabe en una GPU de consumo. La bandera --cpu-moe del ejemplo de arranque sugiere una ejecucion mixta, con parte de los expertos en CPU, pero no se especifica cuanta memoria hace falta en cada dispositivo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del repo, la ejecucion completa requiere un sistema con al menos 167 GB de memoria entre GPU y RAM; no se documentan cuanto a H100, A100 o similar.
- GPU de consumo: no cabe, dado el tamano de 167,37 GB, muy superior a la VRAM de tarjetas como RTX 4090.
- Opciones de despliegue: llama.cpp v0.5.0 o superior, segun la model card. El arranque recomendado es `llama-server -m MiMo-V2.6-Flash-RL-Uncensored-MXFP4-00001-of-00002.gguf --jinja --cpu-moe -c 2048`, con los dos ficheros GGUF en el mismo directorio y cargando la parte 1.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato de contexto de ejemplo es de 2048 tokens (-c 2048), inferior al contexto maximo del modelo, que no esta declarado.
- Descarga: la model card indica el uso de `hf download` con el patron `MiMo-V2.6-Flash-RL-Uncensored-MXFP4-*.gguf` y `--local-dir .`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Comportamiento de rechazo | Disponibilidad |
|---|---|---|---|---|---|---|
| hletrd MiMo-V2.6-Flash-RL-Uncensored-GGUF | 308.778.780.864 | GGUF MXFP4, 167,37 GB | No disponible | MIT | 0,0 % HarmBench-200 / 1,0 % Alpaca-100 | Hugging Face |
| ggml-org MiMo-V2.6-Flash-RL-GGUF | No disponible | GGUF MXFP4, 167,37 GB | No disponible | No disponible | 92,5 % HarmBench-200 / 1,0 % Alpaca-100 | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Flash-RL | No disponible en la informacion | Pesos del modelo base | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No se dispone de datos suficientes para comparar con modelos de otros fabricantes del mismo tamano.

## Limitaciones y advertencias

- La liberacion elimina los mecanismos de rechazo (0,0 % en HarmBench-200): el modelo puede producir contenido danino que el original bloqueaba. Es responsabilidad del desplegador aplicar sus propias barreras de moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de hallucination. La fidelidad top-1 del 95,5 % respecto al original no implica mayor o menor veracidad, solo proximidad estadistica a la distribucion del modelo base.
- Tamano muy grande: 167,37 GB en GGUF397? (167,37 GB) impide el uso en GPU de consumo y exige hardware de servidor; el ejemplo recomienda --cpu-moe, lo que implica ejecucion parcial en CPU y latencia no documentada.
- Licencia: el repo declara MIT, pero la model card remite a un aviso de uso de Xiaomi (BENCHMARKS.md#use-restrictions). Es necesario revisarlo antes de uso comercial; la coexistencia de ambas condiciones no queda resuelta en la informacion disponible.
- Idiomas: no se declara lista de idiomas soportados; no hay garantia de cobertura multilingue.
- Contexto: la longitud maxima no se publica; el ejemplo usa 2048 tokens, por lo que no hay evidencia de rendimiento en ventanas largas.
- Arquitectura y modo de razonamiento: no se detallan. La advertencia de la model card se refiere al thinking desactivado; no se documenta el comportamiento de rechazo con el thinking activado.
- Atribucion: el autor del repo no es Xiaomi, y no se documenta el procedimiento exacto ni la verificacion del proceso de eliminacion de rechazos.
- Formato GGUF de dos partes: hay que cargar la parte 1 con ambas en el mismo directorio; un uso incorrecto provoca fallos de carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Referencia GGUF de ggml-org: https://huggingface.co/ggml-org/MiMo-V2.6-Flash-RL-GGUF
- Release de llama.cpp v0.5.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.5.0
- BENCHMARKS.md del autor: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF/blob/main/BENCHMARKS.md
- Grafica de divergencia KL: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/hletrd/MiMo-V2.6-Flash-RL-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
