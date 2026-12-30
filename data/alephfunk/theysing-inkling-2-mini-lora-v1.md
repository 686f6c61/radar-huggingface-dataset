# AlephFunk/theysing-inkling-2-mini-lora-v1

## Resumen

They Sing Specialist LoRA Adapter for Inkling-2-Mini (identificador interno `theysing-inky-mini-r16-v2`) es un adaptador LoRA de rango 16 desarrollado por AlephFunk sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su proposito es especializar al modelo base en la toma de decisiones estrategicas y diplomaticas dentro del entorno de simulacion multiagente They Sing, donde varios agentes compiten y cooperan en escenarios de diplomacia prolongada (pactos, negociacion, gestion de riesgos tipo Kessler y niveles de panico).

El adaptador se entreno integramente en la capa gratuita de Tinker (`thinkingmachines/Inkling-2-Mini:peft:65536:free`), con un gasto externo de 0,00 USD y 0 MiB de VRAM local. El conjunto de entrenamiento procede del dataset `AlephFunk/theysing-helium-neon-multireasoning`, restringido a las olas `wave_0000`–`wave_0004` (600 ejemplos, 2.786.000 tokens), con una particion de validacion sin fugas en `wave_0005` (96 decisiones).

Su relevancia es acotada pero clara: demuestra un flujo de especializacion de bajo coste para agentes de negociacion multi-turno y sirve como referencia reproducible de entrenamiento LoRA sobre Tinker. No obstante, la evaluacion publicada muestra una degradacion notable de la tasa de parseo JSON en el nivel `L2_tactical` (26,5% frente al 93,0% del modelo base), por lo que debe considerarse un adaptador experimental y no de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16) sobre un transformer del modelo base `thinkingmachines/Inkling-2-Mini`; arquitectura interna del base no disponible |
| Parametros totales | No disponible (solo se publica el rango LoRA: 16) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible para el adaptador; el URI de entrenamiento de Tinker indica `65536` tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pesos de adaptador LoRA en formato PEFT (Tinker sampler weights); safetensors no confirmado |

Hiperparametros de entrenamiento publicados: `rank=16`, `lr=0.0002`, `batch_size=16`, `epochs=2`, `seed=42`, 76 pasos, 1.397,53 s de tiempo de pared.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre `thinkingmachines/Inkling-2-Mini`. No se detalla en la informacion disponible que modulos del transformer se adaptan ni la arquitectura interna del modelo base (atencion, numero de capas, dimensiones). El entrenamiento se realizo mediante el servicio gestionado Tinker, con el identificador `thinkingmachines/Inkling-2-Mini:peft:65536:free`, lo que sugiere una ventana de entrenamiento de 65.536 tokens.

Los datos de entrenamiento son 600 decisiones verificadas de los agentes Helium y Neon en las olas `wave_0000`–`wave_0004` del dataset `theysing-helium-neon-multireasoning`, con 2.786.000 tokens totales (SHA-256 `12c2aca214bcefc78e325e86cce1e7990e6325e4fbd61b1be69585a072ce713f`). La composicion es un 55% de salidas JSON directas con `effort=0.0` y un 45% de razonamiento de profesor con `effort=0.2`. La validacion se realizo sobre `wave_0005` (96 decisiones) y la evaluacion en vivo sobre semillas `70000..71600`, sin solapamiento con el conjunto de entrenamiento.

La perdida de validacion baja de 1,25511 a 0,80785 (delta de -35,6%), mientras que la perdida de entrenamiento pasa de 1,36134 a 0,80509. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre trazas de decision. La innovacion practica es el coste nulo de entrenamiento y la particion estricta de datos por ola para evitar fugas.

## Capacidades

- Generacion de decisiones estructuradas en JSON valido para entornos de simulacion diplomatica multiagente.
- Razonamiento estrategico multi-turno en escenarios de negociacion, pactos y gestion de riesgos (metrica Kessler, niveles de panico).
- Nivel `L0_reflex`: respuestas directas sin trazas de razonamiento intermedias (0 tokens de pensamiento de media en la evaluacion del adaptador).
- Nivel `L2_tactical`: emision de trazas de razonamiento (1.569 tokens de pensamiento de media en el adaptador, frente a 560 en el base).
- Salida de etiquetas think en los niveles que requieren razonamiento explicito, segun la evaluacion publicada.
- No se documentan capacidades de codigo, matematicas, vision, audio ni tool calling en la informacion disponible.
- Idiomas: no disponible.

## Casos de uso

- Simulacion de diplomacia multiagente: el adaptador genera decisiones JSON legales en el motor `MoralityLabAI/TheySing` (`HeadlessPlaytestSession`), con 0 errores de traza sobre 94 partidas completadas en la evaluacion publicada.
- Investigacion sobre especializacion LoRA de bajo coste: reproduce un flujo completo de entrenamiento en Tinker Free Tier con 0,00 USD de gasto y 0 MiB de VRAM local, util como plantilla metodologica para adaptadores de dominio.
- Evaluacion comparativa de agentes: permite contrastar el comportamiento de un modelo base frente a un especialista con las mismas semillas y escenarios, usando las metricas TAS, Kessler, Pacts y tipos de liderazgo (`#INFILTRATOR`, `#HEGEMON`, `#BROKER`).
- Generacion de negociacion en modo reflex (`L0_reflex`): con 432 tokens generados de media y 87,1% de parseo valido, sirve para escenarios donde se prioriza latencia (11,9 s de media) y no se requiere razonamiento extenso.
- Analisis de seguridad de agentes: el adaptador reduce la tasa de ofensiva al 2,1% en `L2_tactical` frente al 1,8% del base, y eleva la defensiva al 96,4%, util para estudiar derivas de comportamiento inducidas por adaptaciones.
- Prototipado academico de agentes de negociacion: el dataset y el adaptador permiten repetir experimentos con semillas fijas (`51000..62000`, `70000..71600`) y verificar resultados de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de evaluacion disponibles son metricas del dominio They Sing:

| Modelo | Nivel | Decisiones | Parseo JSON | Legalidad | Tok. pensamiento (media) | Tok. generados (media) | Latencia (media) | Ofensiva | Defensiva | Pactos/negociacion | Lexico/negociacion |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Adaptador | `L0_reflex` | 1.332 | 87,1% | 93,4% | 0 | 432 | 11,9 s | 5,3% | 89,2% | 1,52 | 0,24 |
| Adaptador | `L2_tactical` | 1.440 | 26,5% | 45,2% | 1.569 | 257 | 21,4 s | 2,1% | 96,4% | 0,64 | 0,08 |
| Base Inkling-2-Mini | `L0_reflex` | 1.224 | 99,4% | 96,6% | 0 | 277 | 7,0 s | 2,5% | 91,1% | 1,84 | 0,47 |
| Base Inkling-2-Mini | `L2_tactical` | 1.008 | 93,0% | 86,7% | 560 | 471 | 13,8 s | 1,8% | 94,4% | 1,96 | 0,27 |
| Base Inkling-2-Mini | `L3_strategic` | 288 | 90,6% | 87,7% | 714 | 705 | 17,3 s | 0,8% | 94,5% | 1,79 | 0,47 |
| Helium | `L2_tactical` | 936 | 100,0% | 98,4% | 505 | 924 | 38,1 s | 7,4% | 73,3% | 2,90 | 0,23 |
| Neon | `L2_tactical` | 288 | 100,0% | 99,5% | 969 | 979 | 70,4 s | 4,9% | 66,7% | 3,00 | 0,35 |

Perdida de validacion en `wave_0005` (96 decisiones): 1,25511 en el punto de partida frente a 0,80785 tras el ajuste (-35,6%). Perdida de entrenamiento: 1,36134 a 0,80509.

En el contraste con semillas compartidas (`51000..62000`, 7 semillas), Helium y Neon superan al base Inkling-2-Mini en la metrica TAS en todos los casos (por ejemplo, 89,7 frente a 63,9 en la semilla `60000` y 76,1 frente a 48,5 en la `51000`), pero la tabla de comparacion entre base y adaptador con semillas `70000..70600` aparece truncada en la model card, por lo que no se dispone de los valores completos del adaptador en ese espejo de evaluacion.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. El adaptador es un LoRA de rango 16, por lo que la memoria adicional sobre el modelo base es reducida, pero no se publica el peso del base ni las dimensiones de los modulos adaptados.
- El entrenamiento se ejecuto compartido en Tinker Free Tier con 0 MiB de VRAM local, por lo que no se requiere GPU local para reproducir el ajuste.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El uso previsto es el sampler gestionado de Tinker mediante el URI `tinker://8b07ca0e-1c0a-52f9-9747-337a29094b03:train:0/sampler_weights/theysing-inky-mini-r16-v2`, o bien cargar el adaptador PEFT sobre el base.
- Latencia y throughput: latencia media observada en evaluacion de 11,9 s (`L0_reflex`) y 21,4 s (`L2_tactical`), por decision completa en el entorno de simulacion; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Rol | Contexto | Desempeno en dominio (`L2_tactical`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptador `theysing-inkling-2-mini-lora-v1` | LoRA rank 16 sobre Inkling-2-Mini | Base: 65.536 tokens en Tinker | Parseo 26,5%, legalidad 45,2%, defensiva 96,4%, pactos 0,64 | MIT | Hugging Face, 0 descargas |
| `thinkingmachines/Inkling-2-Mini` (base) | Modelo generalista de razonamiento | 65.536 tokens segun el identificador de Tinker | Parseo 93,0%, legalidad 86,7%, defensiva 94,4%, pactos 1,96 | No disponible | Disponible como base en Tinker |
| Helium | Agente especializado en diplomacia del entorno They Sing | No disponible | Parseo 100%, legalidad 98,4%, defensiva 73,3%, pactos 2,90 | No disponible | No disponible como modelo independiente |
| Neon | Agente especializado en diplomacia del entorno They Sing | No disponible | Parseo 100%, legalidad 99,5%, defensiva 66,7%, pactos 3,00 | No disponible | No disponible como modelo independiente |

La comparativa no es estrictamente homogenea: Helium y Neon se evaluan como agentes de referencia dentro del mismo banco de pruebas, mientras que el adaptador y el base son modelos servidos por Tinker. No se dispone de comparacion con modelos generalistas de proposito similar fuera del entorno They Sing.

## Limitaciones y advertencias

- Degradacion severa de la validez de salida en `L2_tactical`: 26,5% de parseo frente al 93,0% del base y 45,2% de legalidad frente al 86,7%. El adaptador no es fiable en ese nivel de razonamiento.
- Recaida en `L0_reflex`: el parseo baja del 99,4% al 87,1% y la legalidad del 96,6% al 93,4%.
- Reduccion acusada de la actividad diplomatica: pactos por negociacion 0,64 frente a 1,96 del base y 2,90–3,00 de Helium/Neon; el adaptador tiende a la defensa pasiva (96,4%) y evita la negociacion.
- Inflacion de tokens de razonamiento: 1.569 tokens de pensamiento de media en `L2_tactical` frente a 560 del base, con latencia creciente y mayor coste por decision.
- La tabla comparativa con semillas `70000..70600` esta truncada en la model card, de modo que no hay evidencia completa del rendimiento del adaptador frente al base en la evaluacion ciega.
- Especializacion muy estrecha: el entrenamiento se limita a 600 decisiones de un unico dataset y a un dominio concreto (simulacion estrategica), por lo que la transferencia a otras tareas es improbable.
- Sin documentacion sobre idiomas, sesgos, tasas de alucinacion fuera de dominio ni sobre si los datos del dataset incorporan trazas sinteticas de profesor que perpetuen patrones erroneos.
- Licencia MIT en el adaptador, pero la licencia del modelo base `thinkingmachines/Inkling-2-Mini` no aparece en la informacion disponible; su uso comercial queda supeditado a esa licencia externa.
- Modelo sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni validacion de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlephFunk/theysing-inkling-2-mini-lora-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/AlephFunk/theysing-helium-neon-multireasoning
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor de evaluacion: `MoralityLabAI/TheySing` en el commit `0879110e12d66a584f89a8696a7292d5fa0dfb1c` (repositorio no enlazado en la informacion disponible)
- Sampler de Tinker: `tinker://8b07ca0e-1c0a-52f9-9747-337a29094b03:train:0/sampler_weights/theysing-inky-mini-r16-v2`
