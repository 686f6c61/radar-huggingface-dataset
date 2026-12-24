# BH-Language-AI/bh-decision-1-4b

## Resumen

BH-Decision-1-4B es un adaptador LoRA de 4.000 millones de parametros (heredados de su modelo base `morriszjm/Tacit-4B`) especializado en toma de decisiones estructurada en bosnio ijekavica e ingles. En lugar de devolver texto libre, el modelo produce directamente un objeto JSON con la decision seleccionada, una lista ordenada de alternativas, puntuaciones, evaluacion de riesgo y nivel de confianza. Lo desarrolla BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) y su entrenamiento se ejecuto en el superordenador europeo LUMI.

El modelo esta pensado para integrarse en agentes de IA y sistemas empresariales que requieren decidir y devolver datos legibles por maquina: triaje de peticiones, clasificacion de riesgo, ranking multicriterio y priorizacion. Sobre un conjunto de 20 ejemplos no vistos durante el entrenamiento (19 puntuados), el adaptador obtiene 18/19 decisiones correctas (95%) frente a 16/19 (84%) del modelo base Tacit-4B, con una calibracion de confianza medida mediante Brier de 0,033.

Es relevante por su enfoque de "readout" (una sola pasada hacia adelante sin generacion ni parseo posterior), que mejora tanto la precision como la latencia en tareas acotadas de decision. No obstante, la propia model card advierte de que este repositorio es un duplicado byte a byte de `BH-Language-AI/bh-decision-2-4b`, por lo que recomienda usar la version 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `morriszjm/Tacit-4B`) + adaptador LoRA/rsLoRA (r32, alpha 64) |
| Parametros totales | ~4.000 millones (heredados del modelo base; tamano del repo del adaptador: 0,3 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bosnio (ijekavica) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; los pesos base no se re-suben) |

## Arquitectura y entrenamiento

El modelo se construye sobre `morriszjm/Tacit-4B`, un transformer de ~4.000 millones de parametros, al que se anade un adaptador LoRA con rango 32 y alpha 64 utilizando la variante rsLoRA. El entrenamiento se ejecuto en el superordenador LUMI con tasa de aprendizaje 1e-4, programacion coseno y 4 epocas sobre un conjunto de 7.849 ejemplos (mezcla "v10"). La evaluacion se realizo contra el conjunto `bs-decision-heldout-v01`, de 20 ejemplos no vistos.

La innovacion tecnica destacada es el modo "readout": el modelo puntua directamente las opciones ofrecidas en una sola pasada hacia adelante, sin generar texto ni parsearlo despues. Esto permite obtener la decision, las probabilidades (`probs`) y una confianza calibrada de forma directa. Los resultados sin procesar se publican en los ficheros `datasets/selfdistill/readout-vA.jsonl` y `readout-vAq23.jsonl` del repositorio de GitHub. No se especifica el uso de RLHF, DPO ni datos de sintesis en la informacion disponible.

## Capacidades

- Toma de decisiones estructurada con salida JSON (decision, opciones ordenadas, puntuaciones, riesgo y confianza).
- Triaje de peticiones y priorizacion multicriterio.
- Clasificacion de riesgo y comparacion de alternativas ofrecidas.
- Modo readout de una sola pasada, con puntuaciones y probabilidades directas.
- Soporte bilingue bosnio (ijekavica) e ingles.
- Integracion en agentes de IA y sistemas empresariales mediante la libreria `anyjev` (`Tacit`).
- Capacidad de llamada a herramientas: no disponible de forma explicita en la informacion proporcionada.
- Generacion de texto libre o conversacion abierta: no soportada de forma fiable (formato estricto 4/20).
- Capacidades de vision, audio ni modo de razonamiento explicito: no disponibles.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el estado y las opciones y devuelve la categoria o prioridad asignada en JSON con su confianza, lo que permite enrutar automaticamente las peticiones sin parsear texto libre.
- Clasificacion de riesgo en procesos financieros o de compliance: puntua directamente las opciones de riesgo ofrecidas, aprovechando la calibracion medida (Brier 0,033 en dominio de evaluacion) para priorizar revisiones humanas.
- Ranking multicriterio de proveedores o propuestas: dada una lista de alternativas, el modelo devuelve el orden con puntuaciones, adecuado para pipelines de evaluacion automatizada.
- Orquestacion de agentes autonomos: al devolver un objeto JSON con la accion seleccionada y su confianza, encaja como capa de decision en agentes que despues ejecutan herramientas o acciones con boolean.
- Sistemas de atencion al cliente en bosnio: permite atender peticiones en bosnio ijekavica con salida estructurada (opcion recomendada, riesgo), reduciendo el parseo en el backend.
- Priorizacion de tareas en automatizacion empresarial: el modelo elige la tarea mas urgente de un conjunto dado y devuelve la decision directamente como campo de un registro, integrable en flujos de trabajo.
- Comparacion de configuraciones en entornos tecnicos: ante un conjunto de opciones (por ejemplo, parametros de despliegue), el modelo ofrece la mejor alternativa junto con su nivel de confianza en cada una.

## Benchmarks y rendimiento

Evaluacion held-out con 20 ejemplos no vistos (19 puntuados), salida en modo readout (una pasada, sin parseo de texto):

| Modelo | q1 | q2 | q3 | Generacion |
|---|---|---|---|---|
| stock Tacit-4B | 16/19 (84%) | 13/19 | 15/19 | 7/19 |
| v1.1 (mix v9) | 17/19 (89%) | 16/19 | 17/19 | 6/19 |
| v0.5-rc (este modelo) | 18/19 (95%) | 16/19 | 18/19 | 5/19 |

Calibracion de la confianza: Brier 0,033 (medida solo sobre held-out v1). El unico fallo consistente es el ejemplo 013 (entrada incoherente), que el readout de eleccion no puede rechazar por diseno.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con ~4.000 millones de parametros, el adaptador LoRA ocupa 0,3 GB en disco; la inferencia sobre el modelo base requiere cargar Tacit-4B completo.
- GPU recomendadas: no disponible. El modelo hermano `bh-decision-1-2b` se indica que corre en CPU; no hay datos especificos para la variante de 4B.
- GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante la libreria `anyjev` (`Tacit.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (el modo readout elimina la generacion y el parseo, por lo que es una sola pasada hacia adelante, pero no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-1-4B (v0.5-rc) | ~4B (base) + LoRA | no disponible | 18/19 (95%), readout | Apache-2.0 | Hugging Face (duplicado byte a byte de v2) |
| BH-Decision-2-4B | ~4B | no disponible | mismos pesos que v1 | no disponible | Hugging Face (recomendado) |
| BH-Decision-1-2B | ~2B | no disponible | 13/19 (68%), corre en CPU | no disponible | Hugging Face |
| stock Tacit-4B | ~4B | no disponible | 16/19 (84%) | no disponible | Hugging Face (`morriszjm/Tacit-4B`) |

## Limitaciones y advertencias

- Este repositorio es un duplicado byte a byte de `BH-Language-AI/bh-decision-2-4b`; la model card recomienda usar la version 2, por lo que este repositorio no deberia consumirse en produccion.
- El readout de eleccion no puede abstenerse ante entradas sin sentido; en el ejemplo 013 falla de forma estructural.
- No soporta generacion de texto libre de forma fiable: el formato estricto solo obtuvo 4/20 en evaluacion.
- La calibracion de la confianza se midio unicamente sobre held-out v1; fuera de dominio no es fiable.
- No se documentan sesgos conocidos, pero el entrenamiento se restringe a bosnio (ijekavica) e ingles, sin cobertura de otros idiomas.
- No se publica la longitud de contexto, lo que impede planificar usos con entradas largas.
- Los espejos en GitCode/AtomGit/CSDN no se actualizan; la unica version oficial y actualizada es la de Hugging Face.
- El modelo base (`morriszjm/Tacit-4B`) debe descargarse por separado; solo se distribuye el adaptador.
- Riesgo de alucinacion: aunque la salida es estructurada, el modelo puede asignar alta confianza a opciones incorrectas en entradas ambiguas o fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Modelo recomendado (v2): https://huggingface.co/BH-Language-AI/bh-decision-2-4b
- Modelo hermano de 2B: https://huggingface.co/BH-Language-AI/bh-decision-1-2b
- Modelo base: https://huggingface.co/morriszjm/Tacit-4B
- Repositorio de GitHub: https://github.com/BH-Language-AI/bh-decision
- Benchmark de computer-use (relacionado): https://github.com/gamai-io/cua (DOI: 10.5281/zenodo.24732632)
- Evidencia de acciones firmadas: DOI 10.5281/zenodo.24732646
