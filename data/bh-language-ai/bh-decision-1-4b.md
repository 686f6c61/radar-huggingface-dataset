# BH-Language-AI/bh-decision-1-4b

## Resumen

BH-Decision-1-4B es un adaptador LoRA sobre el modelo base morriszjm/Tacit-4B, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.), especializado en toma de decisiones estructurada en bosnio (variante ijekavica) e inglés. En lugar de generar texto libre, el modelo devuelve JSON legible por máquina con una decisión, una lista ordenada de opciones, puntuaciones, evaluación de riesgo y nivel de confianza. Está pensado para triaje de peticiones, clasificación de riesgo, ranking multicriterio y priorización dentro de agentes y aplicaciones empresariales.

El adaptador se entrenó con LoRA/rsLoRA (r32, alpha 64, 4 épocas, learning rate 1e-4 con decaimiento coseno) sobre 7.849 ejemplos, utilizando el supercomputador europeo LUMI. En una evaluación held-out de 20 ejemplos no vistos (19 puntuados), el modelo alcanza 18/19 (95%) de decisiones correctas frente a 16/19 (84%) del modelo base, medido en un modo de lectura especializado (*readout*) de una sola pasada hacia delante, sin generación ni parseo posterior de texto, con confianza calibrada (Brier 0,033). El repositorio contiene únicamente los pesos del adaptador (0,3 GB), no un modelo fusionado ni GGUF, y es byte-idéntico al repositorio canónico bh-decision-2-4b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base morriszjm/Tacit-4B) con adaptador LoRA/rsLoRA r32 |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el modelo base Tacit-4B tiene ~4B por su nombre, no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo contiene pesos LoRA en safetensors; no se publica GGUF) |
| Idiomas soportados | Bosnio (ijekavica) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere el modelo base) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 con alpha 64 y rsLoRA sobre el modelo base morriszjm/Tacit-4B, que no se vuelve a subir al repositorio. El entrenamiento se realizó durante 4 épocas con learning rate 1e-4 y decaimiento coseno sobre un conjunto de 7.849 ejemplos (mix v10) en el supercomputador LUMI. La evaluación se hizo sobre el conjunto bs-decision-heldout-v01.

La innovación principal es el modo de lectura (*readout*): el modelo puntúa directamente las opciones ofrecidas en una única pasada hacia delante, sin generar texto ni parsearlo después, lo que permite obtener una decisión estructurada con confianza calibrada. Los resultados brutos (readout-vA.jsonl y readout-vAq23.jsonl) están publicados en el repositorio de GitHub del proyecto.

## Capacidades

- Toma de decisiones estructurada con salida JSON: decisión, lista ordenada de opciones, puntuaciones, riesgo y confianza.
- Triaje de peticiones y clasificación de riesgo.
- Ranking multicriterio y comparación de alternativas.
- Priorización de opciones dentro de flujos de agentes y aplicaciones empresariales.
- Modo de lectura (*readout*) con una sola pasada hacia delante y confianza calibrada (Brier 0,033 en held-out).
- Soporte multilingüe limitado a bosnio (ijekavica) e inglés.
- No soporta generación libre de texto ni justificaciones textuales (formato estricto 4/20 en generación).

## Casos de uso

- Triaje de peticiones en atención al cliente: el modelo clasifica y prioriza tickets entrantes devolviendo una decisión estructurada con nivel de riesgo, lo que permite enrutarlos automáticamente a colas o agentes humanos sin parsear texto libre.
- Clasificación de riesgo en procesos financieros o de cumplimiento normativo: dado un estado y un conjunto de opciones, el modelo puntúa cada alternativa y devuelve la evaluación de riesgo en JSON, integrándose en pipelines de decisión automatizada.
- Ranking multicriterio en sistemas de recomendación empresarial: el modelo compara alternativas (proveedores, rutas, configuraciones) y devuelve un orden con puntuaciones, útil para motores de decisión internos.
- Orquestación de agentes autónomos: como motor de decisión (*AI Decision Engine*), el modelo elige la siguiente acción entre un conjunto de opciones ofrecidas por el agente, con confianza calibrada para decidir cuándo escalar a un humano.
- Priorización de tareas en herramientas de gestión de proyectos: el modelo ordena tareas o incidencias según criterios definidos en el estado de entrada, devolviendo el ranking en formato máquina.
- Sistemas de soporte a la decisión en bosnio: aplicaciones dirigidas a usuarios de bosnio ijekavica que necesitan decisiones estructuradas y auditables, con salida JSON directamente consumible por el backend.

## Benchmarks y rendimiento

Evaluación held-out: 20 ejemplos no vistos, 19 puntuados. La salida es un *readout* (una sola pasada hacia delante, sin parseo de texto).

| Modelo | q1 | q2 | q3 | Generación |
|---|---|---|---|---|
| stock Tacit-4B | 16/19 (84%) | 13/19 | 15/19 | 7/19 |
| v1.1 (mix v9) | 17/19 (89%) | 16/19 | 17/19 | 6/19 |
| v0.5-rc (este modelo) | 18/19 (95%) | 16/19 | 18/19 | 5/19 |

El único fallo consistente es el ejemplo 013 (entrada sin sentido; el readout de elección no puede abstenerse por diseño estructural). Confianza calibrada medida con Brier 0,033 en held-out v1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un adaptador LoRA sobre un modelo base de ~4B (según el nombre Tacit-4B), la VRAM depende del modelo base y de la cuantización elegida.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no confirmado para este modelo; el autor indica que el modelo hermano bh-decision-1-2b (13/19) funciona en CPU.
- Opciones de despliegue: la model card muestra uso mediante la librería `anyjev` (`Tacit.from_pretrained(...)` con `adaptive=False` y método `decide`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se publica GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-1-4B (este) | Adaptador LoRA sobre Tacit-4B (~4B) | No disponible | 18/19 (95%) | Apache-2.0 | Hugging Face (adaptador) |
| bh-decision-2-4b (canónico) | Idéntico (mismos pesos) | No disponible | 18/19 (95%) | Apache-2.0 | Hugging Face (adaptador) |
| bh-decision-1-2b (hermano menor) | ~2B (según nombre) | No disponible | 13/19 | No disponible | Hugging Face; funciona en CPU |
| stock Tacit-4B (base) | ~4B (según nombre) | No disponible | 16/19 (84%) | No disponible | Hugging Face |

No se dispone de comparativas con modelos de propósito general de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El readout de elección no puede abstenerse ante entradas sin sentido (fallo estructural documentado en el ejemplo 013).
- No soporta generación libre de texto: el formato estricto solo se cumple en 4/20 casos; no debe usarse para conversación libre ni justificaciones textuales.
- La calibración solo se ha medido en held-out v1; fuera de distribución no es fiable.
- Repositorio duplicado: los pesos son byte-idénticos a bh-decision-2-4b; el autor recomienda usar v2.
- Es un adaptador LoRA: requiere el modelo base morriszjm/Tacit-4B compatible; no incluye modelo fusionado ni GGUF.
- Los espejos en GitCode, AtomGit, CSDN y similares no se actualizan; pueden faltar correcciones (por ejemplo, el tokenizer del 2026-12-05).
- Idiomas limitados a bosnio (ijekavica) e inglés; no hay datos sobre otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base puede tener condiciones propias no detalladas en la información disponible.
- Riesgo de alucinación no evaluado en la información proporcionada; el modo readout reduce la generación libre, pero no se han publicado métricas específicas de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Repositorio canónico: https://huggingface.co/BH-Language-AI/bh-decision-2-4b
- Modelo hermano: https://huggingface.co/BH-Language-AI/bh-decision-1-2b
- Modelo base: https://huggingface.co/morriszjm/Tacit-4B
- Repositorio GitHub: https://github.com/BH-Language-AI/bh-decision
- Benchmark CUA (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio CUA: https://github.com/gamai-io/cua
- Evidencia gama-mandate: https://doi.org/10.5281/zenodo.24732646
