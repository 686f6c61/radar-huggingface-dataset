# BH-Language-AI/bh-decision-2-2b

## Resumen

BH-Decision-2-2B v1 es un modelo pequeno especializado en toma de decisiones estructurada en bosnio (variante ijekavica) e ingles, desarrollado por BH-Language-AI. No genera texto libre: devuelve JSON legible por maquina con la decision seleccionada, una lista ordenada de alternativas, puntuaciones, evaluacion de riesgo y nivel de confianza. Esta pensado para triaje de peticiones, clasificacion de riesgo, ranking multicriterio y priorizacion dentro de agentes de IA y aplicaciones empresariales.

Tecnicamente es un adaptador LoRA/rsLoRA (r32, alpha 64) entrenado sobre el modelo base Qwen/Qwen3-1.7B durante 4 epocas con 7.849 ejemplos, en el supercomputador europeo LUMI. El autor lo denomina "2B" por el modelo base de 1.7B, aunque los pesos del base no se redistribuyen en este repositorio (0.1 GB de tamano). En un conjunto de test de 20 ejemplos no vistos (19 puntuados), el modelo base obtuvo 7/19 (37%) y este adaptador 13/19 (68%) en modo readout, una mejora de 31 puntos porcentuales.

Su relevancia radica en que ofrece una alternativa compacta y ejecutable en CPU para decisiones estructuradas sin depender de servicios externos, aunque el propio autor recomienda usar bh-decision-1-4b (18/19) para usos serios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA/rsLoRA sobre Qwen/Qwen3-1.7B) |
| Parametros totales | 1.7B (modelo base Qwen3-1.7B; adaptador LoRA r32/alpha 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bosnio (ijekavica), ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; pesos base no redistribuidos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y se entrena mediante LoRA con rango 32, alpha 64 y rsLoRA, durante 4 epocas, usando el dataset "mix v10" de 7.849 ejemplos. El entrenamiento se realizo en el supercomputador europeo LUMI. La evaluacion se hizo sobre el conjunto `bs-decision-heldout-v01` (20 ejemplos no vistos, 19 puntuados).

La innovacion principal es el modo de lectura directa ("readout"): en lugar de generar texto y parsearlo, el modelo evalua directamente las opciones ofrecidas en un unico forward pass, devolviendo probabilidades estructuradas. La receta A (r32/rsLoRA/cosine/1024, 4 epocas, mix v10) rompio el sesgo previo del modelo base: la distribucion de opciones paso a o1 11 / o2 7 / o3 1 frente al valor por defecto o2 del modelo base. Los resultados crudos estan en `datasets/selfdistill/readout-v2b.jsonl` en el repositorio GitHub del proyecto.

## Capacidades

- Toma de decisiones estructurada con salida JSON (decision, opciones ordenadas, puntuaciones, riesgo, confianza).
- Triaje de peticiones y clasificacion de riesgo.
- Ranking multicriterio y comparacion de alternativas.
- Priorizacion de opciones en flujos empresariales.
- Soporte bilingue bosnio (ijekavica) e ingles.
- Integracion en agentes de IA y sistemas automatizados mediante API tipo `Tacit` (`anyjev`).
- Modo readout sin generacion ni parseo de texto (un solo forward pass).
- No soporta generacion de texto libre ni conversacion abierta.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el estado y las opciones (por ejemplo, niveles de prioridad o equipos destino) y devuelve la opcion seleccionada con puntuaciones y confianza, integrándose en un sistema de enrutamiento automatico.
- Clasificacion de riesgo en flujos financieros o de compliance: con la salida JSON de riesgo y confianza, un pipeline puede escalar automaticamente las decisiones de alto riesgo a revision humana.
- Ranking multicriterio en comercio electronico: comparar alternativas de producto o proveedor con puntuaciones ordenadas, utiles para recomendadores y sistemas de seleccion.
- Priorizacion de tareas en agentes autonomos: el agente consulta al modelo para ordenar acciones candidatas antes de ejecutar el siguiente paso, aprovechando la salida estructurada.
- Automatizacion empresarial en bosnio: atencion en ijekavica para sistemas internos que necesitan decisiones reproducibles y auditables en JSON, sin depender de APIs externas.
- Despliegue local en CPU: por su tamano (1.7B), puede ejecutarse en entornos sin GPU para decisiones de baja latencia en sistemas embebidos o edge.
- Evaluacion comparativa de alternativas en procesos de compra: el modelo devuelve ranking y confianza que alimentan un informe de decision automatizado.

## Benchmarks y rendimiento

Evaluacion held-out: 20 ejemplos no vistos, 19 puntuados. La salida es readout (un unico forward pass, sin parseo de texto).

| Modelo | Readout | Generacion |
|---|---|---|
| Qwen3-1.7B base | 7/19 (37%) | — |
| BH-Decision-2-2B v1 (este modelo) | 13/19 (68%) | 3/19 |

Distribucion de opciones tras la receta A: o1 11 / o2 7 / o3 1 (frente al valor por defecto o2 del modelo base).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un modelo de 1.7B, es compatible con CPU segun el autor.
- GPU recomendadas: no disponible; el modelo es lo bastante pequeno para ejecutarse en CPU.
- Cabe en GPU consumer: si, por tamano (1.7B), aunque no se especifican modelos concretos.
- Opciones de despliegue: el autor proporciona la libreria `anyjev` (clase `Tacit`) para carga y decision estructurada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-2-2B v1 | 1.7B (base Qwen3) | no disponible | 13/19 (68%) readout | Apache 2.0 | Hugging Face |
| BH-Decision-1-4B | no disponible | no disponible | 18/19 readout | no disponible | Hugging Face |
| Qwen3-1.7B base | 1.7B | no disponible | 7/19 (37%) readout | no disponible | Hugging Face |

El autor recomienda bh-decision-1-4b (18/19) para usos serios frente a este modelo (13/19). No se dispone de comparativas con otros modelos de decision estructurada.

## Limitaciones y advertencias

- Modelo pequeno (13/19): el autor recomienda bh-decision-1-4b (18/19) para usos serios.
- No se abstiene ante entradas sin sentido.
- No soporta generacion de texto libre; solo decision estructurada.
- Los pesos del modelo base Qwen3-1.7B no se redistribuyen en este repositorio; es un adaptador LoRA.
- El tamano del repo (0.1 GB) corresponde al adaptador, no al modelo completo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-1.7B.
- Los mirrors en GitCode, CSDN y similares no se actualizan; la version oficial es la de Hugging Face (correcciones como el tokenizer de 2026-12-05 pueden faltar en mirrors).
- No hay datos publicados de contexto, cuantizacion ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-2-2b
- Repositorio GitHub: https://github.com/BH-Language-AI/bh-decision
- Modelo relacionado: https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Benchmark CUA (ScreenSpot-Pro): DOI https://doi.org/10.5281/zenodo.24732632
- Repositorio CUA: https://github.com/gamai-io/cua
- Evidencia gama-mandate: DOI https://doi.org/10.5281/zenodo.24732646
