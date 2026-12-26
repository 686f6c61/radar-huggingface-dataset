# fiore-lab/Kimi-K3.1-Pro-DSpark-ja

## Resumen

Kimi-K3.1-Pro-DSpark-ja es un modelo borrador (draft model) para decodificacion especulativa del modelo objetivo moonshotai/Kimi-K3.1-Pro, afinado especificamente para japones por el laboratorio fiore-lab. Se parte del borrador oficial Inferact/Kimi-K3.1-Pro-DSpark y se reentrena sobre 6.596 conversaciones generadas por el propio Kimi K3.1-Pro, con predominio de japones, atencion a largo plazo y medicina. El modelo no genera texto por si solo: propone tokens candidatos que el modelo objetivo verifica en un unico paso.

El problema que resuelve es la menor eficiencia de la decodificacion especulativa en japones: con el borrador oficial, un paso del modelo objetivo confirma 2,2 tokens en conversacion japonesa frente a 3,2 en codigo o 2,7 en ingles. Con este borrador afinado, la cifra sube a 2,5 tokens por paso en conversacion japonesa y a 2,8 en texto de atencion a largo plazo, lo que se traduce en una mejora medida del 15-17 % en velocidad de decodificacion para prompts en japones y de mas del 25 % en texto de atencion a largo plazo.

El modelo tiene 2.479.976.577 parametros en BF16 (4,96 GB en un unico fichero safetensors) y se distribuye con codigo personalizado (`custom_code`), lo que exige confiar en la implementacion del repositorio. Su relevancia actual es practica: permite desplegar Kimi-K3.1-Pro con un borrador que no penaliza el japones, a costa de una ligera perdida de rendimiento en ingles e igualdad en codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (draft) de decodificacion especulativa DSpark con cabeza de confianza; usa `custom_code`; arquitectura interna detallada no disponible |
| Parametros totales | 2.479.976.577 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en BF16 |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | kimi-k3.1-pro-license (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (BF16, 4,96 GB), con `config.json`, `config.py` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Se trata de un modelo borrador para decodificacion especulativa, entrenado para predecir los siguientes tokens del modelo objetivo a partir de los estados ocultos de este. Incluye una cabeza de confianza que permite al motor elegir en cada paso cuantos tokens borrador propone (en la medicion, unos 2 tokens por paso con 4 peticiones en vuelo y unos 4 con una sola peticion). El repositorio incluye codigo personalizado (`config.py`), por lo que la carga del modelo requiere `trust_remote_code`.

El ajuste parte del borrador oficial Inferact/Kimi-K3.1-Pro-DSpark y usa 6.596 conversaciones con 8,56 M de tokens, de los cuales 6,77 M corresponden a respuestas generadas por el propio Kimi K3.1-Pro en la configuracion de inferencia medida. El 85 % de los tokens de respuesta son japoneses y el modo de razonamiento (thinking) esta activado en el 24 % de las conversaciones. El entrenamiento se hizo durante 3 epocas (3.621 pasos) con el optimizador Muon; la tasa de aprendizaje no esta disponible en la informacion proporcionada. No se menciona RLHF ni DPO: el objetivo es imitar la distribucion del modelo objetivo, no alinear preferencias.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa con moonshotai/Kimi-K3.1-Pro; no es un modelo de generacion autonoma.
- Estimacion de longitud de borrador mediante cabeza de confianza, adaptandose al numero de peticiones concurrentes.
- Buen rendimiento en japones conversacional, texto de atencion a largo plazo (long-term care), preguntas de examen de licencias sanitarias y medicina.
- Rendimiento equivalente al borrador oficial en codigo y ligeramente inferior en ingles.
- Soporte de modo thinking en el corpus de entrenamiento (24 % de las conversaciones), por lo que maneja respuestas con etiquetas think.
- Capacidades de tool calling, agentes, vision o audio: no disponibles para este modelo; dependen del modelo objetivo.

## Casos de uso

- Despliegue de Kimi-K3.1-Pro con atencion al cliente en japones: usar este borrador en lugar del oficial reduce el tiempo de decodificacion por peticion de 10,9 a 12,3 tok/s en conversacion japonesa con 4 peticiones concurrentes, manteniendo la misma calidad de salida porque el modelo objetivo sigue verificando cada token.
- Asistencia sanitaria y de atencion a largo plazo en japones: en texto de atencion a largo plazo el numero de tokens confirmados por paso sube de 2,11 a 2,77 (+31,6 %), lo que acelera resumenes de historiales y respuestas a cuidadores.
- Preparacion de examenes de licencias sanitarias en japones: con 11 prompts de examen medidos, la mejora es de +21,5 % en tokens por paso, util en plataformas de simulacion de examenes con muchas consultas simultaneas.
- Traduccion y redaccion tecnica japones-ingles: el borrador apenas penaliza el ingles (-4,4 % en tokens por paso con concurrencia, +1,4 % en decodificacion con una sola peticion), por lo que un servicio mixto japones/ingles puede usar un unico borrador.
- Servidores de codigo con prompts en japones: los prompts escritos en japones que piden codigo cuentan como japoneses en la medicion global, de modo que un asistente de programacion para desarrolladores japoneses se beneficia de la mejora del 14,9-20,7 % sin perder rendimiento en codigo (-1,2 % en tokens por paso).
- Evaluacion e investigacion sobre decodificacion especulativa: el modelo sirve como caso de estudio reproducible de ajuste de un borrador a un dominio concreto, con datos de aceptacion por posicion (posicion 1/2/3) y una estimacion offline con 7 tokens borrador por paso.

## Benchmarks y rendimiento

Los datos siguientes son mediciones del autor con el motor ExpertAtlas-Kimi-K3.1-Pro en 12 nodos DGX Spark (8 TP + 4 Pendant), pesos de expertos en EXL3 3-bit y MXFP4, no expertos en EXL3 5-bit, muestreo con temperatura 1,0 y top_p 0,95, sobre 201 prompts reservados (137 en japones, 64 en ingles). No se publican benchmarks academicos tipo MMLU o HumanEval, porque el modelo no genera respuestas finales.

Cuatro peticiones en vuelo (185 prompts comparados):

| Prompts | n | Tokens/paso, oficial -> este | Cambio | Decodificacion (tok/s) |
|---|---:|---:|---:|---:|
| Todos | 185 | 2,42 -> 2,75 | +13,7 % | 12,0 -> 13,3 |
| Japones | 125 | 2,25 -> 2,72 | +20,7 % | 11,3 -> 13,2 |
| Conversacion japonesa | 61 | 2,16 -> 2,52 | +16,6 % | 10,9 -> 12,3 |
| Atencion a largo plazo | 20 | 2,11 -> 2,77 | +31,6 % | 10,6 -> 13,5 |
| Examenes (licencias) | 11 | 2,23 -> 2,71 | +21,5 % | 11,2 -> 13,2 |
| Medicina | 7 | 2,02 -> 2,46 | +21,8 % | 10,3 -> 11,9 |
| Codigo | 34 | 3,19 -> 3,15 | -1,2 % | 15,7 -> 15,1 |
| Ingles | 43 | 2,73 -> 2,61 | -4,4 % | 13,3 -> 12,6 |

Una peticion a la vez (58 prompts comparados):

| Prompts | n | Decodificacion (tok/s) | Cambio |
|---|---:|---:|---:|
| Todos | 58 | 27,6 -> 30,4 | +10,4 % |
| Japones | 39 | 26,2 -> 30,1 | +14,9 % |
| Atencion a largo plazo | 6 | 25,0 -> 31,5 | +26,0 % |
| Codigo | 10 | 34,3 -> 33,6 | -1,9 % |
| Ingles | 14 | 28,8 -> 29,2 | +1,4 % |

Borradores y aceptacion con cuatro peticiones en vuelo:

| Prompts | Borradores/paso | Tasa de aceptacion |
|---|---:|---:|
| Japones | 2,13 -> 2,43 | 59 % -> 71 % |
| Conversacion japonesa | 2,05 -> 2,19 | 57 % -> 69 % |
| Atencion a largo plazo | 1,92 -> 2,47 | 58 % -> 72 % |
| Codigo | 3,16 -> 2,94 | 69 % -> 73 % |
| Ingles | 2,51 -> 2,31 | 69 % -> 70 % |

Estimacion offline con 7 tokens borrador fijos por paso (calculada a partir de los estados ocultos del objetivo, no medida en un servidor real):

| Texto | Tokens/paso esperados | Cambio | Aceptacion pos. 1 / 2 / 3 |
|---|---:|---:|---:|
| Conversacion japonesa | 2,83 -> 3,44 | +21 % | 71/54/44 % -> 80/65/54 % |
| Atencion a largo plazo | 2,90 -> 3,98 | +37 % | 73/59/47 % -> 87/77/64 % |
| Medicina | 2,84 -> 4,06 | +43 % | 71/58/47 % -> 87/77/67 % |
| Examenes | 2,92 -> 3,77 | +29 % | 74/58/47 % -> 86/72/60 % |
| Codigo | 4,75 -> 4,95 | +4,3 % | 88/79/74 % -> 90/82/77 % |
| Ingles | 4,20 -> 4,19 | -0,4 % | 87/78/69 % -> 87/77/69 % |

## Requisitos de hardware

- VRAM del borrador: los pesos en BF16 ocupan 4,96 GB, por lo que se necesita al menos 6 GB de VRAM libre adicionales para el borrador, sumados a los del modelo objetivo Kimi-K3.1-Pro.
- El modelo objetivo no cabe en GPU de consumo: la medicion se realizo en 12 nodos DGX Spark con paralelismo tensorial 8 + 4 Pendant. El hardware minimo del modelo objetivo no esta disponible en la informacion proporcionada.
- GPU recomendadas para el borrador: cualquier GPU con 8 GB o mas de VRAM (RTX 3090, RTX 4090, A100, H100), ya que solo almacena 2,48 mil millones de parametros y se ejecuta junto al modelo objetivo en el mismo motor.
- Cabe en GPU de consumo (por ejemplo RTX 4090) unicamente como borrador; el modelo objetivo no.
- Opciones de despliegue: el motor K3.1 de ExpertAtlas-Kimi-K3.1-Pro (https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta disponible y probablemente requiera soporte especifico por el codigo personalizado y el formato DSpark.
- Latencia y throughput: 12,0 -> 13,3 tok/s por peticion con 4 peticiones en vuelo en los 12 DGX Spark, y 27,6 -> 30,4 tok/s con una sola peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en japones | Licencia | Formato |
|---|---|---|---|---|---|
| fiore-lab/Kimi-K3.1-Pro-DSpark-ja | 2,48 B | No disponible | 2,52 tokens/paso (conversacion), 71 % de aceptacion | kimi-k3.1-pro-license | safetensors BF16 |
| Inferact/Kimi-K3.1-Pro-DSpark (oficial) | No disponible en la informacion | No disponible | 2,16 tokens/paso (conversacion), 57 % de aceptacion | La del modelo base | No disponible |
| Otros borradores para Kimi-K3.1-Pro | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de generacion autonoma: solo propone tokens para Kimi-K3.1-Pro. Usarlo sin el modelo objetivo no tiene sentido.
- Regresion en ingles: con 4 peticiones en vuelo, los tokens por paso bajan un 4,4 % y la decodificacion un 5 %; si el trafico es mayoritariamente ingles, el borrador oficial puede ser mejor.
- Los pesos y el codigo se distribuyen con `custom_code`, lo que obliga a ejecutar codigo del repositorio y a confiar en el autor; el SHA256 de los tres ficheros esta publicado para verificacion.
- Licencia kimi-k3.1-pro-license: hay que revisar el fichero LICENSE del repositorio antes de cualquier uso comercial, ya que es una licencia "other" y no se detallan aqui sus restricciones.
- La longitud de contexto del borrador no esta disponible; depende de los estados ocultos del modelo objetivo y de la configuracion del motor.
- El corpus de entrenamiento es muy especifico (conversacion japonesa, atencion a largo plazo y medicina); dominios alejados de ese reparto pueden no beneficiarse o incluso empeorar ligeramente.
- Las estimaciones offline con 7 tokens borrador por paso son extrapolaciones teoricas, no mediciones en un servidor real.
- Las mediciones del autor provienen de una configuracion muy concreta (12 DGX Spark, cuantizacion EXL3/MXFP4, temperatura 1,0, top_p 0,95); el rendimiento puede variar con otro hardware o cuantizacion.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y es un fine-tune reciente de un autor de nicho: no cuenta con validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-DSpark-ja
- Modelo base oficial: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Modelo objetivo: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Motor de inferencia: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro
- Licencia: fichero LICENSE dentro del repositorio del modelo
- Verificacion de integridad: fichero SHA256SUMS dentro del repositorio del modelo
- README en japones y en chino simplificado: ficheros README.ja.md y README.zh-CN.md del repositorio
