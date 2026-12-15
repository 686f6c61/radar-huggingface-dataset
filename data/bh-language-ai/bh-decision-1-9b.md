# BH-Language-AI/bh-decision-1-9b

## Resumen

BH-Decision-1-9B v1 es un adaptador LoRA de tipo rsLoRA entrenado sobre Qwen/Qwen3.5-9B, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) para toma de decisiones estructurada en bosnio ijekavica e ingles. En lugar de generar texto libre, el modelo devuelve JSON legible por maquina con la decision seleccionada, una lista ordenada de alternativas, puntuaciones, evaluacion de riesgo y nivel de confianza.

El adaptador se entreno con LoRA r32, alpha 64 y rsLoRA durante 4 epocas sobre 7.849 ejemplos, usando el superordenador europeo LUMI. En el conjunto de evaluacion held-out de 20 ejemplos no vistos (19 puntuados), el modelo alcanza 18/19 (95 %) en modo readout, en paridad con el modelo base Qwen3.5-9B sin adaptador. Es relevante porque demuestra un enfoque de evaluacion de opciones mediante un unico forward pass (readout-scorer) en lugar de generacion y parseo posterior, aunque el propio autor advierte que el adaptador no aporta ganancia de precision sobre el base.

El modelo forma parte de una familia con variantes de 2B, 4B y 9B, orientada a aplicaciones empresariales, automatizacion y agentes de IA que necesitan decisiones maquina-legibles. El tamano del repositorio es de 0,2 GB, coherente con un adaptador LoRA que no re-sube los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B) con adaptador LoRA/rsLoRA (r32, alpha 64) |
| Parametros totales | No disponible (modelo base Qwen3.5-9B; el adaptador no re-sube pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bosnio (ijekavica) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen/Qwen3.5-9B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/rsLoRA (r32, alpha 64) montado sobre el modelo base Qwen/Qwen3.5-9B. El entrenamiento se realizo durante 4 epocas con tasa de aprendizaje 1e-4 y planificador coseno, sobre una mezcla de datos denominada mix v10 con 7.849 ejemplos, ejecutado en el superordenador europeo LUMI. Los pesos del modelo base no se re-suben: el repositorio contiene unicamente el adaptador (0,2 GB).

La innovacion tecnica destacable es el protocolo de evaluacion denominado readout-scorer: el modelo evalua directamente las opciones ofrecidas mediante tokens de etiqueta A/B/C en un unico forward pass, sin generar texto ni parsearlo posteriormente. El autor indica que este es el unico camino soportado para decisiones: la ruta generativa estandar (`generate`) solo alcanza 4/19 en evaluacion estricta y se desaconseja para produccion. La evaluacion se realizo con el conjunto `bs-decision-heldout-v01` y un scorer Tacit-replica validado en 17/19 sobre vA.

## Capacidades

- Toma de decisiones estructurada con salida JSON: decision, lista ordenada de opciones, puntuaciones, riesgo y confianza.
- Clasificacion de riesgo y triaje de peticiones.
- Ranking multicriterio y comparacion de alternativas ofrecidas.
- Priorizacion de opciones en contextos empresariales.
- Soporte bilingue bosnio (ijekavica) e ingles.
- Integracion en agentes de IA y aplicaciones de negocio que requieren decisiones maquina-legibles.
- Evaluacion de opciones mediante readout en un unico forward pass (camino soportado).
- No soporta conversacion libre ni generacion de explicaciones textuales como producto.

## Casos de uso

- Triaje de peticiones en atencion al cliente: el modelo clasifica y prioriza tickets entrantes devolviendo JSON con la categoria, el riesgo y la confianza, lo que permite enrutar automaticamente cada caso al equipo adecuado sin post-procesado de texto.
- Clasificacion de riesgo en sistemas financieros o de compliance: dada una operacion o solicitud, el modelo evalua el riesgo y devuelve una puntuacion y nivel de confianza estructurados, integrables en reglas de negocio o flujos de aprobacion.
- Ranking multicriterio en motores de recomendacion empresarial: el modelo compara alternativas ofrecidas (proveedores, productos, rutas) y devuelve una lista ordenada con puntuaciones, adecuado para sistemas de seleccion automatizada.
- Agentes autonomos con toma de decisiones multi-paso: el modelo actua como componente de decision dentro de un agente, evaluando opciones en cada paso y devolviendo la seleccion en formato JSON consumible por el orquestador.
- Priorizacion de tareas en herramientas de gestion de proyectos: el modelo ordena tareas o incidencias segun criterios ofrecidos, con salida estructurada que alimenta directamente la planificacion.
- Comparacion de alternativas en procesos de compra o contratacion: dado un conjunto de candidatos con atributos, el modelo devuelve el ranking y la opcion seleccionada con nivel de confianza, util para automatizar preseleccion.
- Soporte a decisiones en entornos bilingues bosnio-ingles: aplicaciones que operan en ambos idiomas pueden usar el mismo adaptador para evaluar opciones sin cambiar de modelo.

## Benchmarks y rendimiento

Evaluacion held-out: 20 ejemplos no vistos, 19 puntuados. Salida en modo readout (un unico forward pass, sin parseo de texto).

| Modelo | Readout q1 | Nota |
|---|---|---|
| stock Qwen3.5-9B | 18/19 (95 %) | modelo base fuerte; unico fallo es el estructural 013 |
| v1 (este modelo) | 18/19 (95 %) | paridad con el base (Brier 0.008 vs 0.006) |

El autor indica explicitamente que el LoRA no aporta precision sobre el modelo base: el valor del adaptador es la disciplina de formato (0,55) y la consistencia con la familia. El unico fallo consistente es el ejemplo 013 (entrada sin sentido; el readout de eleccion no puede abstenerse por diseno estructural). La ruta generativa estandar mide 4/19 en evaluacion estricta independiente (`slurm/eval-9b-v1`) y no se recomienda para decisiones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al montar sobre Qwen3.5-9B en fp16 se requiere aproximadamente el espacio del modelo base mas el adaptador (el adaptador ocupa 0,2 GB en disco).
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en el superordenador LUMI.
- Cabe en GPU de consumo: no confirmado para la variante 9B; el autor indica que la variante hermana `bh-decision-1-2b` (13/19) funciona en CPU.
- Opciones de despliegue: carga via `transformers` + `peft` (`PeftModel.from_pretrained` sobre `Qwen/Qwen3.5-9B`). El camino soportado es el scorer readout del repositorio `bh-decision` (`scripts/readout_manual.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-1-9B v1 (este) | Adaptador sobre Qwen3.5-9B | No disponible | 18/19 (95 %) readout | Apache-2.0 | Hugging Face |
| stock Qwen/Qwen3.5-9B | 9B (base) | No disponible | 18/19 (95 %) readout | No disponible en la info | Hugging Face |
| bh-decision-1-4b | Adaptador sobre base 4B | No disponible | 18/19 (95 %) | No disponible en la info | Hugging Face |
| bh-decision-1-2b | Adaptador sobre base 2B | No disponible | 13/19 | No disponible en la info | Hugging Face (corre en CPU) |
| bh-decision-2-9b | Adaptador sobre base 9B | No disponible | Mismo peso que v1 (traza Gen 2) | No disponible en la info | Hugging Face |

## Limitaciones y advertencias

- Paridad, no ganancia: el adaptador iguala al modelo base Qwen3.5-9B (18/19 ambos); quien ya dispone del base no necesita necesariamente el adaptador para readout.
- El readout de eleccion no puede abstenerse ante entradas sin sentido (fallo estructural 013).
- La generacion en texto libre no esta soportada como producto; la ruta `generate` solo alcanza 4/19 en evaluacion estricta y se desaconseja para decisiones.
- El modelo esta disenado para decision estructurada, no para conversacion libre ni para generar explicaciones textuales.
- Evaluacion limitada: solo 20 ejemplos held-out (19 puntuados), lo que reduce la significacion estadistica de las cifras.
- Idiomas restringidos a bosnio (ijekavica) e ingles; no se declara soporte para otros idiomas.
- Riesgo de alucinacion en la ruta generativa si se usa fuera del protocolo readout soportado.
- Los mirrors (GitCode, AtomGit, CSDN) no se actualizan; la unica version oficial es la de Hugging Face (correcciones como el tokenizer de 2026-12-05 pueden faltar en mirrors).
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-1-9b
- Repositorio GitHub: https://github.com/BH-Language-AI/bh-decision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Hermano 2B: https://huggingface.co/BH-Language-AI/bh-decision-1-2b
- Hermano 4B: https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Hermano Gen 2: https://huggingface.co/BH-Language-AI/bh-decision-2-9b
- Benchmark GUI-grounding (linea computer-use): DOI https://doi.org/10.5281/zenodo.24732632
- Repositorio cua: https://github.com/gamai-io/cua
