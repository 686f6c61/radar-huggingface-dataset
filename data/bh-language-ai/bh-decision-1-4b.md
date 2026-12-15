# BH-Language-AI/bh-decision-1-4b

## Resumen

BH-Decision-1-4B es un modelo de 4.000 millones de parámetros derivado de morriszjm/Tacit-4B mediante ajuste LoRA/rsLoRA, desarrollado por BH-Language-AI para toma de decisiones estructurada en bosnio (variante ijekavica) e inglés. A diferencia de un modelo conversacional, no genera texto libre: devuelve JSON legible por máquina con una decisión, una lista ordenada de opciones, puntuaciones, evaluación de riesgo y nivel de confianza.

El modelo está pensado para integrarse en agentes y sistemas empresariales que necesitan clasificar peticiones, priorizar alternativas o evaluar riesgos de forma reproducible. Su entrenamiento se realizó sobre 7.849 ejemplos en el supercomputador europeo LUMI, con LoRA de rango 32 durante 4 épocas. En una evaluación held-out de 20 ejemplos (19 puntuados), el modelo base obtuvo 16/19 (84%) y esta versión 18/19 (95%) en modo readout especializado.

Su relevancia actual radica en ocupar un nicho poco cubierto: toma de decisiones estructurada con salida JSON calibrada (Brier 0,033) en un idioma de bajos recursos como el bosnio, con licencia Apache 2.0 y un tamaño que permite despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de morriszjm/Tacit-4B, adaptado con LoRA/rsLoRA) |
| Parametros totales | 4B (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,3 GB, lo que sugiere adaptadores LoRA, no pesos completos) |
| Idiomas soportados | bs (bosnio, ijekavica), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de morriszjm/Tacit-4B, un transformer de 4.000 millones de parámetros, y se ajusta mediante LoRA con rsLoRA de rango 32 y alpha 64, tasa de aprendizaje 1e-4 con decaimiento coseno, durante 4 épocas. El entrenamiento se ejecutó en el supercomputador europeo LUMI. Los pesos del modelo base no se re-suben al repositorio: el repo de 0,3 GB contiene únicamente los adaptadores.

Los datos de entrenamiento provienen del mix v10 con 7.849 ejemplos, orientados a tareas de decisión estructurada: triaje de peticiones, clasificación de riesgo, ranking multicriterio, comparación de alternativas y priorización. La evaluación se realizó sobre el conjunto `bs-decision-heldout-v01` (20 ejemplos no vistos, 19 puntuados). El modelo opera en un modo readout especializado: puntúa directamente las opciones ofrecidas en un único forward pass, sin generar texto ni parsearlo posteriormente, lo que permite obtener probabilidades calibradas (Brier 0,033).

## Capacidades

- Toma de decisiones estructurada con salida JSON: decisión, ranking de opciones, puntuaciones, riesgo y confianza.
- Triaje de peticiones y clasificación de riesgo.
- Ranking multicriterio y comparación de alternativas.
- Priorización de opciones.
- Modo readout de un solo forward pass con confianza calibrada.
- Soporte multilingüe limitado a bosnio (ijekavica) e inglés.
- Integración en agentes y aplicaciones empresariales mediante salida JSON parseable.
- No soporta generación de texto libre ni justificaciones textuales (formato estricto 4/20 en generación).
- Tool calling / function calling: no disponible.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Triaje de peticiones en atención al cliente: el modelo recibe el texto de la solicitud y una lista de categorías, y devuelve la categoría seleccionada con su nivel de confianza y riesgo, permitiendo enrutar automáticamente tickets sin parseo de texto libre.
- Clasificación de riesgo en back office: ante solicitudes financieras o legales, el modelo puntúa el nivel de riesgo con calibración medida (Brier 0,033 en held-out), adecuado para flujos que requieren umbrales de confianza.
- Ranking multicriterio en procesos de selección o compras: se ofrecen varias alternativas con sus atributos y el modelo devuelve el orden con puntuaciones, útil para sistemas de recomendación internos.
- Priorización de tareas en agentes autónomos: el agente llama al modelo con la lista de acciones candidatas y obtiene la acción priorizada en JSON, integrándose en bucles multi-paso.
- Sistemas de decisión en bosnio: aplicaciones dirigidas al mercado bosnio (ijekavica) que necesitan clasificación y decisión con un modelo que cubre ese idioma, poco presente en modelos generalistas.
- Automatización de comparativas de producto: dado un conjunto de opciones con atributos, el modelo genera el ranking y la justificación numérica (scores) para paneles de decisión.
- Evaluación de alternativas en pipelines de CI/CD de decisión: al devolver JSON estructurado, puede encadenarse con validadores y reglas de negocio sin post-procesado de lenguaje natural.

## Benchmarks y rendimiento

Evaluación held-out: 20 ejemplos no vistos, 19 puntuados. El output es un readout (un único forward pass, sin parseo de texto).

| Modelo | q1 | q2 | q3 | Generación |
|---|---|---|---|---|
| stock Tacit-4B | 16/19 (84%) | 13/19 | 15/19 | 7/19 |
| v1.1 (mix v9) | 17/19 (89%) | 16/19 | 17/19 | 6/19 |
| v0.5-rc (este modelo) | 18/19 (95%) | 16/19 | 18/19 | 5/19 |

El único fallo consistente es el ejemplo 013 (entrada sin sentido; el readout de elección no puede abstenerse estructuralmente). Calibración medida: Brier 0,033 en held-out v1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de 4B parámetros, en FP16 rondaría 8-10 GB y en cuantización de 4 bits aproximadamente 2,5-3 GB (estimación basada en el tamaño, no reportada por el autor).
- GPU recomendadas: no disponible. El autor indica que el modelo hermano bh-decision-1-2b funciona en CPU; para el 4B no se especifica.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en cuantización, aunque no está confirmado por el autor.
- Opciones de despliegue: el autor documenta la librería `anyjev` (`Tacit.from_pretrained(...)`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El modo readout de un solo forward pass reduce la latencia frente a generación con parseo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-1-4B (este) | 4B | no disponible | 18/19 (95%) readout | Apache 2.0 | Hugging Face |
| bh-decision-2-4b | 4B | no disponible | mismos pesos (Gen 2 trace) | Apache 2.0 | Hugging Face |
| bh-decision-1-2b | 2B | no disponible | 13/19, ejecutable en CPU | no disponible | Hugging Face |
| stock Tacit-4B | 4B | no disponible | 16/19 (84%) readout | no disponible | Hugging Face |

No se dispone de comparativas con modelos generalistas de toma de decisiones en bosnio; no disponible.

## Limitaciones y advertencias

- El readout de elección no se abstiene ante entradas sin sentido (fallo estructural en el ejemplo 013).
- No soporta generación libre: el formato estricto solo se cumple en 4/20 casos.
- La calibración (Brier 0,033) se midió únicamente en held-out v1; fuera de distribución no es fiable.
- Comparte pesos con bh-decision-2-4b (Gen 2 trace), por lo que no son modelos independientes.
- El repositorio contiene adaptadores LoRA (0,3 GB), no pesos completos: requiere cargar el modelo base morriszjm/Tacit-4B.
- Los mirrors en GitCode, AtomGit y CSDN no se actualizan; pueden contener versiones desactualizadas del tokenizer (corrección del 2026-12-05).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base morriszjm/Tacit-4B tiene licencia no disponible en la información proporcionada y debe verificarse antes de producción.
- Riesgo de alucinación: no evaluado; el modo readout puntúa opciones ofrecidas, lo que reduce la generación libre pero no elimina errores de puntuación.
- Cobertura lingüística limitada a bosnio ijekavica e inglés.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Modelo hermano 2B: https://huggingface.co/BH-Language-AI/bh-decision-1-2b
- Modelo hermano 4B Gen 2: https://huggingface.co/BH-Language-AI/bh-decision-2-4b
- Repositorio GitHub: https://github.com/BH-Language-AI/bh-decision
- Benchmark cua (ScreenSpot-Pro): https://github.com/gamai-io/cua
- DOI benchmark cua: https://doi.org/10.5281/zenodo.24732632
- DOI gama-mandate: https://doi.org/10.5281/zenodo.24732646
- Modelo base: morriszjm/Tacit-4B (referenciado en la model card)
