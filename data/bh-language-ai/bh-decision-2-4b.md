# BH-Language-AI/bh-decision-2-4b

## Resumen

BH-Decision-2-4B v0.5-rc es un adaptador LoRA sobre el modelo base morriszjm/Tacit-4B, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.), especializado en toma de decisiones estructurada en bosnio (variante ijekavica) e ingles. En lugar de generar texto libre, el modelo devuelve JSON legible por maquina con la decision seleccionada, una lista ordenada de alternativas, puntuaciones, evaluacion de riesgo y nivel de confianza.

El modelo resuelve un problema concreto: la integracion fiable de decisiones automaticas en agentes y sistemas empresariales que necesitan una salida estructurada y calibrada, sin depender del parseo de texto generado. Se entrena con LoRA/rsLoRA (r32, alpha 64, 4 epocas) sobre 7.849 muestras en el supercomputador europeo LUMI, y en un conjunto de prueba de 20 muestras no vistas (19 puntuadas) alcanza 18/19 (95 %) de decisiones correctas frente a 16/19 (84 %) del modelo base.

Es relevante porque propone un modo de lectura especializado (readout en un unico forward pass, sin generacion ni parseo) con confianza calibrada (Brier 0.033), orientado a triaje de peticiones, clasificacion de riesgo y ranking multicriterio, no a conversacion libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base morriszjm/Tacit-4B) con adaptador LoRA/rsLoRA |
| Parametros totales | 4B (heredados del modelo base; el repo solo contiene el adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo no incluye GGUF ni modelo fusionado) |
| Idiomas soportados | bosnio (ijekavica), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; tamano del repo 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/rsLoRA de rango 32 y alpha 64 entrenado sobre morriszjm/Tacit-4B, un transformer de 4.000 millones de parametros. El entrenamiento se realizo en el supercomputador europeo LUMI con tasa de aprendizaje 1e-4, planificador coseno, 4 epocas y un conjunto de datos denominado mix v10 con 7.849 muestras. El repositorio no re-sube los pesos del modelo base: solo contiene las deltas del adaptador.

La innovacion tecnica principal es el modo readout: el modelo puntua directamente las opciones ofrecidas en un unico forward pass, sin generar texto ni parsearlo, lo que produce una distribucion de probabilidades calibrada (Brier 0.033 en el conjunto held-out v1). La evaluacion se realizo sobre bs-decision-heldout-v01 con 20 muestras no vistas (19 puntuadas) en tres formulaciones de pregunta (q1, q2, q3).

## Capacidades

- Toma de decisiones estructurada con salida JSON: opcion seleccionada, ranking de alternativas, puntuaciones, riesgo y confianza.
- Triaje de peticiones y clasificacion de riesgo.
- Ranking multicriterio y comparacion de alternativas.
- Priorizacion de opciones en contextos empresariales.
- Integracion en agentes de IA y aplicaciones de negocio que requieren salida maquina-legible.
- Soporte bilingue bosnio (ijekavica) e ingles.
- Modo readout especializado con confianza calibrada (Brier 0.033 en held-out v1).
- No soporta generacion de texto libre ni justificaciones textuales (formato estricto 4/20 en generacion libre).

## Casos de uso

- Triaje de peticiones de soporte: el modelo recibe el estado de la solicitud y una lista de categorias y devuelve la categoria elegida con puntuaciones y confianza, lo que permite enrutar tickets automaticamente en un sistema de atencion al cliente sin parsear texto.
- Clasificacion de riesgo en procesos financieros: dada una descripcion de operacion y un conjunto de niveles de riesgo, el readout devuelve la clasificacion con evaluacion de riesgo y confianza calibrada, adecuada para pre-filtrado en pipelines de compliance.
- Ranking multicriterio en compras o licitaciones: el modelo compara alternativas ofrecidas y devuelve un orden con puntuaciones, util para priorizar proveedores o propuestas en sistemas de gestion.
- Agentes autonomos de decision: la salida JSON estructurada (decision, alternativas, riesgo, confianza) se integra directamente como paso de decision en un agente multi-paso sin necesidad de post-procesado de texto.
- Priorizacion de tareas en automatizacion empresarial: el modelo ordena una lista de acciones candidatas segun el estado del sistema, adecuado para orquestadores que necesitan elegir siguiente accion.
- Sistemas bilingues bosnio-ingles: aplicaciones en la region balcanica que requieren decisiones en ijekavica y en ingles con el mismo modelo, evitando mantener dos pipelines separados.
- Evaluacion de alternativas en asistentes de negocio: cuando el usuario presenta opciones, el modelo devuelve el ranking con probabilidades, util en herramientas de recomendacion interna.

## Benchmarks y rendimiento

Conjunto held-out: 20 muestras no vistas, 19 puntuadas. La salida es un readout (un forward pass, sin parseo de texto).

| Modelo | q1 | q2 | q3 | Generacion |
|---|---|---|---|---|
| stock Tacit-4B | 16/19 (84 %) | 13/19 | 15/19 | 7/19 |
| v1.1 (mix v9) | 17/19 (89 %) | 16/19 | 17/19 | 6/19 |
| v0.5-rc (este modelo) | 18/19 (95 %) | 16/19 | 18/19 | 5/19 |

El unico fallo consistente es la muestra 013 (entrada sin sentido; el readout de eleccion no puede abstenerse por diseno). Confianza calibrada medida con Brier 0.033 en held-out v1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador sobre un modelo base de 4B, el requisito depende del modelo base y de la cuantizacion elegida.
- GPU recomendadas: no disponible; el modelo base de 4B suele caber en GPU consumer de gama alta, pero no se especifica en la ficha.
- Cabe en GPU consumer: no disponible. El modelo hermano bh-decision-2-2b se indica que funciona en CPU, pero para este 4B no se confirma.
- Opciones de despliegue: el repo no incluye GGUF ni modelo fusionado; el autor indica que para despliegue se use el release fusionado/GGUF cuando exista. El ejemplo de uso emplea la libreria `anyjev` (`Tacit.from_pretrained(..., adaptive=False)`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-2-4B v0.5-rc | 4B (base) + LoRA | no disponible | 18/19 (95 %) readout | Apache-2.0 | Adaptador LoRA en HF |
| morriszjm/Tacit-4B (stock) | 4B | no disponible | 16/19 (84 %) | no disponible | Modelo base en HF |
| bh-decision-1-4b | 4B (mismos pesos) | no disponible | no disponible | Apache-2.0 | HF |
| bh-decision-2-2b | 2B | no disponible | 13/19 | Apache-2.0 | HF (funciona en CPU) |

## Limitaciones y advertencias

- El readout de eleccion no se abstiene ante entradas sin sentido (fallo estructural, muestra 013).
- No soporta generacion libre: formato estricto 4/20 en generacion; el modelo esta disenado solo para decision estructurada.
- La calibracion solo se midio en held-out v1; fuera de distribucion no es fiable.
- El repo contiene unicamente el adaptador LoRA: no hay modelo fusionado ni GGUF, por lo que el despliegue requiere el modelo base morriszjm/Tacit-4B y una libreria compatible (`anyjev`).
- Los mismos pesos que bh-decision-1-4b (traza Gen 1).
- Los espejos en GitCode, AtomGit, CSDN y similares no se actualizan; solo la version en Hugging Face es oficial (por ejemplo, la correccion del tokenizer del 2026-12-05 puede faltar en espejos).
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el modo readout reduce el parseo pero no garantiza abstenerse.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base morriszjm/Tacit-4B tiene licencia no disponible en esta ficha y debe verificarse antes de produccion.
- El autor declara la regla "no fabrication, every number from a real run"; los numeros de benchmarks son card-reported.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-2-4b
- Modelo base: https://huggingface.co/morriszjm/Tacit-4B
- Modelo hermano 2B: https://huggingface.co/BH-Language-AI/bh-decision-2-2b
- Modelo hermano 1-4b: https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Repositorio GitHub: https://github.com/BH-Language-AI/bh-decision
- Benchmark CUA (ScreenSpot-Pro): https://github.com/gamai-io/cua
- DOI CUA: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
