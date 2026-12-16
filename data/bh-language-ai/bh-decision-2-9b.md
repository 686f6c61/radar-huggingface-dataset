# BH-Language-AI/bh-decision-2-9b

## Resumen

BH-Decision-2-9B v1 es un adaptador LoRA de 9.000 millones de parametros (sobre la base Qwen/Qwen3.5-9B) desarrollado por BH-Language-AI, orientado a la toma de decisiones estructurada en bosnio (ijekavica) e ingles. En lugar de generar texto libre, el modelo devuelve JSON legible por maquina con la decision seleccionada, una lista ordenada de alternativas, puntuaciones, evaluacion de riesgo y nivel de confianza. Resuelve tareas de triaje de peticiones, clasificacion de riesgo, ranking multicriterio, comparacion de alternativas y priorizacion, pensado para integrarse en agentes de IA y aplicaciones empresariales.

El modelo se entrena mediante LoRA/rsLoRA (r32, alpha 64, 4 epocas, learning rate 1e-4 con decaimiento coseno) sobre 7.849 muestras, en el supercomputador europeo LUMI. En un conjunto de prueba de 20 muestras no vistas (19 puntuadas), alcanza 18/19 (95 %) de acierto en modo readout, en paridad con la base Qwen3.5-9B sin adaptador. La contribucion real del adaptador es la disciplina de formato (0.55) y la consistencia con la familia BH-Decision, no una mejora de precision sobre la base.

Es relevante porque demuestra un patron de despliegue especializado: un adaptador pequeno (0.2 GB) que reutiliza una base fuerte sin re-subir pesos, con un protocolo de evaluacion reproducible (readout de una sola pasada) y una ruta de integracion clara hacia sistemas de decision automatizados en un idioma de bajos recursos como el bosnio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA/rsLoRA sobre Qwen/Qwen3.5-9B) |
| Parametros totales | 9.000 millones (base Qwen3.5-9B); adaptador de 0.2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion de la base segun Qwen3.5-9B) |
| Idiomas soportados | bs (bosnio, ijekavica), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); version fusionada disponible como `bh-decision-2-9b-merged` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/rsLoRA (r32, alpha 64) sobre la base Qwen/Qwen3.5-9B, que no se re-suben al repositorio. El entrenamiento se realizo durante 4 epocas con learning rate 1e-4 y decaimiento coseno, sobre un conjunto de 7.849 muestras (mezcla v10), en el supercomputador europeo LUMI. Existe una version fusionada (`bh-decision-2-9b-merged`) que carga con `AutoModelForCausalLM` sin necesidad de `PeftModel` ni descarga separada de la base.

La innovacion tecnica clave es el protocolo de evaluacion y despliegue: el modelo se usa en modo readout-scorer, que puntua directamente las opciones ofrecidas (tokens de etiqueta A/B/C) en una sola pasada hacia delante, sin generar ni parsear texto. La ruta generativa (`generate`) solo alcanza 4/19 en evaluacion estricta y no se recomienda para decisiones. El scorer de referencia es un replicador fiel de Tacit, validado en 17/19 sobre vA, disponible en el repositorio GitHub del proyecto. No se menciona uso de RLHF ni DPO.

## Capacidades

- Toma de decisiones estructurada con salida JSON legible por maquina: decision, lista ordenada de opciones, puntuaciones, riesgo y confianza.
- Triaje de peticiones y clasificacion de riesgo.
- Ranking multicriterio y priorizacion de alternativas.
- Comparacion de opciones ofrecidas con puntuacion directa (readout en una sola pasada).
- Integracion en agentes de IA y aplicaciones empresariales mediante tool calling sobre la salida JSON.
- Capacidades multilingues limitadas a bosnio (ijekavica) e ingles.
- No soporta conversacion libre ni generacion de justificaciones textuales como producto.
- No se mencionan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Triaje de peticiones de soporte: el modelo clasifica y prioriza tickets entrantes devolviendo JSON con categoria, riesgo y confianza, lo que permite enrutamiento automatico en sistemas de atencion al cliente sin parsear texto libre.
- Clasificacion de riesgo en flujos financieros o de compliance: dado un conjunto de alternativas, el readout puntua cada opcion y devuelve la decision con evaluacion de riesgo, adecuado para pipelines que requieren salida determinista y auditable.
- Ranking multicriterio en procesos de seleccion: comparacion de candidatos o proveedores con puntuaciones por opcion y lista ordenada, integrable en backends empresariales que consumen JSON.
- Agentes autonomos de decision: el adaptador se integra como nodo de decision dentro de un agente mayor, recibiendo opciones y devolviendo la eleccion con confianza para decidir si escalar a revision humana.
- Priorizacion de tareas en automatizacion de backoffice: ordenacion de colas de trabajo segun criterios ponderados, con salida estructurada que alimenta sistemas de gestion.
- Sistemas de recomendacion con alternativas explicitas: cuando el sistema ya genera un conjunto cerrado de opciones, el modelo selecciona y ordena sin necesidad de generacion de texto, reduciendo latencia y riesgo de alucinacion.
- Procesamiento de documentos en bosnio ijekavica: extraccion de decisiones a partir de formularios o solicitudes en bosnio con salida JSON estandarizada para integracion en bases de datos.

## Benchmarks y rendimiento

Evaluacion held-out: 20 muestras no vistas, 19 puntuadas. La salida es un readout (una pasada hacia delante, sin parseo de texto).

| Modelo | Readout q1 | Nota |
|---|---|---|
| stock Qwen3.5-9B | 18/19 (95 %) | base fuerte; unico fallo es el estructural 013 |
| v1 (este modelo) | 18/19 (95 %) | paridad con stock (Brier 0.008 vs 0.006) |

El unico fallo consistente es el item 013 (entrada sin sentido); el readout de eleccion no puede abstenerse estructuralmente. La ruta generativa estricta mide 4/19 y no se recomienda para decisiones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 0.2 GB y requiere cargar la base Qwen3.5-9B (9.000 millones de parametros), por lo que la VRAM dependera de la cuantizacion de la base.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano de la base, se requiere al menos una GPU con capacidad para un modelo de 9B (clase RTX 4090 o superior en cuantizacion reducida; A100/H100 para fp16 completo).
- Cabe en GPU consumer: previsiblemente si en cuantizacion de 4-8 bits sobre GPUs de 24 GB o mas, aunque no se confirma en la documentacion.
- Opciones de despliegue: transformers + PEFT (ruta readout-scorer con el script `scripts/readout_manual.py` del repositorio GitHub); la version fusionada carga con `AutoModelForCausalLM`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modo readout de una sola pasada es mas rapido que la generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-2-9B v1 | 9B (base Qwen3.5-9B) | no disponible | 18/19 readout | Apache 2.0 | Hugging Face (adaptador + fusionado) |
| Qwen3.5-9B (stock) | 9B | no disponible | 18/19 readout | no disponible en la info | Hugging Face |
| bh-decision-1-4b | 4B | no disponible | 18/19 | no disponible en la info | Hugging Face |
| bh-decision-1-2b | 2B | no disponible | 13/19 (ejecuta en CPU) | no disponible en la info | Hugging Face |

El adaptador no supera a la base en precision; su valor es la disciplina de formato y la consistencia con la familia. Los hermanos menores ofrecen alternativas con distinto compromiso de tamano y rendimiento.

## Limitaciones y advertencias

- Paridad con la base, no mejora: si ya se dispone de Qwen3.5-9B stock, el adaptador no es necesario para el readout.
- El readout de eleccion no se abstiene ante entradas sin sentido (fallo estructural en el item 013).
- La generacion libre no esta soportada como producto (4/19 en evaluacion estricta); usar solo el modo readout-scorer.
- Los pesos son identicos a los de `bh-decision-1-9b` (traza Gen 1).
- Idiomas limitados a bosnio (ijekavica) e ingles; no se documenta soporte para otros idiomas.
- No se documenta longitud de contexto, sesgos conocidos ni riesgos de alucinacion especificos; el modo readout reduce el riesgo de alucinacion al no generar texto.
- Licencia Apache 2.0 permite uso comercial, pero la base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Los espejos en GitCode, CSDN y similares no se actualizan; la unica version oficial es la de Hugging Face (correcciones como el tokenizer de 2026-12-05 pueden faltar en espejos).

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-2-9b
- Version fusionada: https://huggingface.co/BH-Language-AI/bh-decision-2-9b-merged
- Repositorio GitHub: https://github.com/BH-Language-AI/bh-decision
- Hermano 1-4b: https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Hermano 1-2b: https://huggingface.co/BH-Language-AI/bh-decision-1-2b
- Hermano 1-9b: https://huggingface.co/BH-Language-AI/bh-decision-1-9b
- Base: https://huggingface.co/Qwen/Qwen3.5-9B
