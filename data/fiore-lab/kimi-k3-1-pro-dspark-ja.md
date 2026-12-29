# fiore-lab/Kimi-K3.1-Pro-DSpark-ja

## Resumen

Kimi-K3.1-Pro-DSpark-ja es un modelo borrador (draft model) para decodificacion especulativa, afinado por fiore-lab a partir del borrador oficial Inferact/Kimi-K3.1-Pro-DSpark. Su objetivo es acelerar la inferencia del modelo objetivo moonshotai/Kimi-K3.1-Pro en japones, cerrando la brecha que el borrador oficial presenta en ese idioma frente a ingles y codigo. Con unos 2.480 millones de parametros y pesos en BF16 (4,96 GB en un archivo safetensors), el modelo selecciona que tokens proponer al modelo objetivo para que este los verifique en una sola pasada.

La relevancia practica es medible: en el setup del autor (12 nodos DGX Spark, 4 peticiones en vuelo), el numero medio de tokens confirmados por paso pasa de 2,26 a 2,70 en japones (+19,6 %) y de 2,13 a 2,47 en conversacion japonesa (+15,6 %); la decodificacion de una peticion japonesa sube de 11,7 a 13,5 tok/s. En texto de cuidados de larga duracion la mejora supera el 28 % y en medicina llega al 33 %. En ingles la aceleracion es neutra y en codigo ronda el 11 %.

La version R1.1 (28 de diciembre de 2026) incorpora ademas entrenamiento sobre conversaciones de agentes, correo empresarial y charla tecnica, con ganancias del 17,7 %, 29,6 % y 15,7 % respectivamente en tokens confirmados por paso. No es un modelo generativo autonomo: solo tiene utilidad acoplado al modelo objetivo que lo acompania.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model para decodificacion especulativa (DSpark), con cabecera de confianza (confidence head); arquitectura interna detallada no disponible |
| Parametros totales | 2.479.976.577 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en BF16; cuantizacion del borrador no documentada |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | kimi-k3.1-pro-license (licencia propia de Kimi K3.1-Pro, fichero LICENSE) |
| Formato de pesos | safetensors (`model.safetensors`), `config.json`, `config.py` |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo tipo DSpark, disenado para emparejarse con moonshotai/Kimi-K3.1-Pro: propone varios tokens candidatos por paso y el modelo objetivo los confirma o rechaza en una unica pasada. El motor empleado (fiore-labo/ExpertAtlas-Kimi-K3.1-Pro) fija el numero de tokens borrador en cada paso a partir de la cabecera de confianza, con aproximadamente 2 tokens cuando hay 4 peticiones en vuelo y unos 4 con una sola peticion. Los ficheros de configuracion (`config.json`, `config.py`) son identicos a los del borrador oficial, de modo que el modelo es un intercambio directo de pesos.

El ajuste fino se realizo sobre las propias respuestas de Kimi K3.1-Pro en 7.378 conversaciones: mayoritariamente japones conversacional, cuidados de larga duracion y medicina, mas conversaciones de agentes, correo empresarial y charla tecnica. La version R1.1 anadio un segundo entrenamiento centrado en agentes, correo y charla tecnica. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO, y la model card no describe innovaciones de arquitectura propias mas alla del espacio de borrador de DSpark. Los pesos publicados llevan sha256 `3ee57af71b6857fbb428f2d5c547f3938d3a8e8479043bb634b16e9b9e893358`.

## Capacidades

- Acelerar la generacion del modelo Kimi K3.1-Pro mediante decodificacion especulativa en japones, con mejora medida del 16-18 % en decodificacion.
- Seleccion adaptativa de tokens borrador mediante cabecera de confianza, integrada en el motor ExpertAtlas.
- Soporte especifico para japon conversacional, cuidados de larga duracion y medicina (+28 % y +33 % en tokens confirmados por paso, respectivamente).
- Soporte para conversaciones de agentes con llamadas a herramientas (lectura y escritura de ficheros, ejecucion de comandos, calendario, correo), con +17,7 % de tokens por paso.
- Mejora en correo empresarial (+29,6 %) y charla tecnica (+15,7 %).
- Cobertura parcial de codigo (+11,4 % en prompts de codigo con 4 peticiones en vuelo) e ingles (prueba de equivalencia: +0,5 %).
- No genera texto de forma autonoma: no dispone de modo de razonamiento, vision, audio ni tool calling propios; estas capacidades residen en el modelo objetivo.

## Casos de uso

- Atencion al cliente en japones: sustituir el borrador oficial por este reduce el tiempo de respuesta en conversaciones multi-turno, con 12,4 tok/s de decodificacion frente a 11,0 en conversacion japonesa medida con cuatro peticiones simultaneas; el borrador propone tokens y el modelo objetivo los verifica sin cambiar la calidad del texto.
- Sistemas de historia clinica y medicina en japones: la confirmacion media sube de 2,04 a 2,72 tokens por paso (+33 %) en prompts medicos, lo que reduce coste de GPU en un despliegue donde la generacion es el cuello de botella.
- Asistentes para cuidados de larga duracion: los prompts de este dominio pasan de 2,19 a 2,80 tokens confirmados (+28,2 %) y de 25,1 a 32,3 tok/s en decodificacion con una peticion, util en entornos con recursos limitados.
- Agentes de codigo basados en tool calling: con conversaciones de agente medidas sobre 117 turnos reales reejecutados, la confirmacion sube de 2,78 a 3,28 tokens por paso, ayudando a pipelines donde el agente encadena lectura de ficheros, comandos y edicion.
- Automatizacion de correo empresarial: en los 16 turnos medidos la confirmacion pasa de 2,35 a 3,05 tokens por paso (+29,6 %) y la decodificacion de 10,6 a 14,2 tok/s, adecuado para redaccion asistida en japones.
- Servicios tecnicos de documentacion y soporte interno: la charla tecnica mejora un 15,7 % en confirmacion, con un coste de cambio nulo de integracion al compartir configuracion con el borrador oficial.
- Preparacion de examenes de licencias de cuidado y medicina: los prompts de examen confirmados suben de 2,29 a 2,69 (+17,6 %), util para plataformas de simulacion de examenes con baja concurrencia.

## Benchmarks y rendimiento

Datos de la model card, medidos por el autor con el mismo motor en ambos borradores: 12 nodos DGX Spark (8 TP + 4 Pendant), expertos en EXL3 3 bits y MXFP4, no expertos en EXL3 5 bits, temperatura 1,0 y top_p 0,95. "Tokens por paso" es la media de tokens que confirma el modelo objetivo en un paso; las condiciones se comparan por la media con muestreo.

Cuatro peticiones en vuelo (193 prompts comparados):

| Prompts | n | Tokens/step oficial → este | Cambio | Rango 95 % | Decode tok/s |
|---|---:|---:|---:|---:|---:|
| Todos | 193 | 2,40 → 2,77 | +15,4 % | +11,9 … +19,3 % | 12,3 → 13,8 |
| Japones | 132 | 2,26 → 2,70 | +19,6 % | +15,6 … +23,7 % | 11,7 → 13,5 |
| Conversacion japonesa | 64 | 2,13 → 2,47 | +15,6 % | +9,5 … +21,8 % | 11,0 → 12,4 |
| Cuidados de larga duracion | 21 | 2,19 → 2,80 | +28,2 % | +21,3 … +34,2 % | 11,4 → 13,9 |
| Examenes (cuidado y medicina) | 12 | 2,29 → 2,69 | +17,6 % | +13,2 … +25,4 % | 11,8 → 13,5 |
| Medicina | 8 | 2,04 → 2,72 | +33,2 % | +18,7 … +48,5 % | 10,5 → 13,8 |
| Codigo | 34 | 3,01 → 3,36 | +11,4 % | +4,7 … +21,7 % | 15,3 → 16,4 |
| Ingles | 45 | 2,74 → 2,75 | +0,5 % | −2,8 … +5,0 % | 13,7 → 13,6 |

Conversaciones de agentes, correo empresarial y charla tecnica (cuatro peticiones en vuelo, 155 turnos):

| Tipo de conversacion | Turnos | Tokens/step oficial → este | Cambio | Rango 95 % | Decode tok/s |
|---|---:|---:|---:|---:|---:|
| Conversaciones de agente | 117 | 2,78 → 3,28 | +17,7 % | +14,1 … +23,3 % | 11,6 → 13,2 |
| — agente de codigo | 60 | 2,96 → 3,55 | +19,7 % | +16,3 … +24,0 % | 12,3 → 13,9 |
| — agente de oficina | 57 | 2,70 → 3,15 | +16,4 % | +12,0 … +25,4 % | 11,4 → 12,8 |
| Correo empresarial | 16 | 2,35 → 3,05 | +29,6 % | +16,0 … +45,5 % | 10,6 → 14,2 |
| Charla tecnica | 22 | 2,19 → 2,54 | +15,7 % | +11,0 … +19,9 % | 9,6 → 10,6 |

Una peticion a la vez (primeros 60 prompts, 58 comparados):

| Prompts | n | Decode tok/s oficial → este | Cambio | Rango 95 % |
|---|---:|---:|---:|---:|
| Todos | 58 | 27,1 → 30,6 | +12,6 % | +7,7 … +17,9 % |
| Japones | 39 | 25,4 → 30,1 | +18,3 % | +13,5 … +23,4 % |
| Conversacion japonesa | 19 | 24,6 → 28,1 | +14,0 % | +9,4 … +16,8 % |
| Cuidados de larga duracion | 6 | 25,1 → 32,3 | +28,6 % | +21,0 … +41,0 % |
| Codigo | 10 | 33,0 → 35,7 | +8,4 % | +3,2 … +13,2 % |
| Ingles | 14 | 31,7 → 30,2 | −4,7 % | −12,5 … +3,3 % |

Borradores y aceptacion (cuatro peticiones en vuelo):

| Prompts | Draft tokens/step oficial → este | Aceptados sobre borradores oficial → este |
|---|---:|---:|
| Japones | 2,07 → 2,43 | 61 % → 70 % |
| Conversacion japonesa | 1,91 → 2,1… | no disponible (cifra truncada en la informacion suministrada) |

No constan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no responde prompts por si mismo.

## Requisitos de hardware

- El modelo no ejecuta inferencia por si solo: hay que desplegarlo junto a moonshotai/Kimi-K3.1-Pro dentro del motor de decodificacion especulativa.
- Los pesos ocupan 4,96 GB en BF16 (`model.safetensors`); el repo completo pesa 9,9 GB, por lo que hay que reservar VRAM adicional a la del modelo objetivo para el borrador y su cache de claves/valores.
- El setup de medida del autor ha sido de 12 nodos DGX Spark (8 TP + 4 Pendant), con peso mayoritario del modelo objetivo; no se publica configuracion minima para el borrador.
- Cabe en GPU de consumo: con BF16 de 4,96 GB, una RTX 4090 (24 GB) o superior podria alojar el borrador, pero el despliegue completo depende del modelo objetivo y de su cuantizacion.
- Motor de ejecucion: paquete de motor K3.1 (fiore-labo/ExpertAtlas-Kimi-K3.1-Pro). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para este borrador.
- Rendimiento medido en el setup anterior: unos 13,5 tok/s de decodificacion de una peticion en japones con cuatro en vuelo y unos 30,1 tok/s con una sola peticion; no hay datos de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fiore-lab/Kimi-K3.1-Pro-DSpark-ja | 2,48 B | no disponible | 2,70 tokens confirmados/paso en japones (oficial: 2,26) | kimi-k3.1-pro-license | 49 descargas, 0 likes en el Hub |
| Inferact/Kimi-K3.1-Pro-DSpark (oficial) | no disponible | no disponible | 2,26 en japones, 2,74 en ingles, 3,01 en codigo | no disponible | modelo base del afinado |
| moonshotai/Kimi-K3.1-Pro (objetivo) | no disponible | no disponible | no disponible | kimi-k3.1-pro-license (presumible, no confirmado) | no disponible |

La comparativa se limita al borrador oficial y al modelo objetivo; no se han encontrado otros borradores DSpark especificos para japones en la informacion disponible.

## Limitaciones y advertencias

- Solo funciona emparejado a moonshotai/Kimi-K3.1-Pro y al motor K3.1/ExpertAtlas; no es utilizable como modelo generativo independiente ni como base para fine-tuning generativo.
- En ingles y codigo con una sola peticion en vuelo el rendimiento empeora ligeramente: −4,7 % en ingles (rango −12,5 … +3,3 %) y +8,4 % en codigo, menor que el resto.
- La cuantizacion del borrador (BF16) es mas pesada que la del modelo objetivo en EXL3 3/5 bits y MXFP4 del setup medido; los resultados no son extrapolables a otras combinaciones de cuantizacion o a otro motor.
- Los resultados se han medido en un despliegue de 12 nodos DGX Spark con 193 prompts y 155 turnos; en entornos con mayor concurrencia, contexto distinto o versiones del motor diferentes las ganancias pueden variar.
- La licencia kimi-k3.1-pro-license es "other": hay que revisar terminos de uso comercial antes de desplegar; no se aporta resumen de sus clausulas en la informacion disponible.
- Riesgo de alucinacion, sesgos y limitaciones de contexto: no disponibles, ya que el modelo solo propone borradores validados por el modelo objetivo y la model card no documenta estos aspectos.
- La model card esta truncada en la tabla de aceptacion de borradores (fila de conversacion japonesa), por lo que ese dato no esta disponible.
- La precision del borrador no se traduce en una salida diferente: la decodificacion especulativa es teoricamente equivalente, pero con muestreo (temperatura 1,0, top_p 0,95) las dos ejecuciones no generan el mismo texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-DSpark-ja
- Modelo base (borrador oficial): https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Modelo objetivo: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Version anterior de los pesos: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-DSpark-ja/tree/30c4fa6b7a44c809f85755901af41b052273130c
- Motor ExpertAtlas K3.1: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro
