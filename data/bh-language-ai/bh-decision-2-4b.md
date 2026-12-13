# BH-Language-AI/bh-decision-2-4b

## Resumen

BH-Decision-2-4B es un modelo especializado en toma de decisiones estructurada, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.) a partir de morriszjm/Tacit-4B. Su propósito no es la conversación libre ni la generación de texto justificativo, sino devolver directamente JSON legible por máquina con la decisión seleccionada, una lista ordenada de alternativas, puntuaciones, evaluación de riesgo y nivel de confianza. Está orientado a la integración en agentes de IA y aplicaciones empresariales que necesitan una salida determinista y parseable.

El modelo se construyó mediante un adaptador LoRA/rsLoRA (r32, alpha 64, 4 épocas, learning rate 1e-4 con scheduler coseno) sobre el modelo base Tacit-4B, entrenado con 7.849 muestras del mix v10 en el supercomputador europeo LUMI. Los pesos del modelo base no se redistribuyen: el repositorio contiene únicamente el adaptador, con un tamaño de 0,8 GB.

La relevancia actual del modelo reside en su enfoque de "readout": en lugar de generar texto y parsearlo después, puntúa directamente las opciones ofrecidas en un único forward pass. Según la model card, esta aproximación alcanza 18/19 (95%) decisiones correctas en un conjunto held-out de 20 muestras no vistas, frente a 16/19 (84%) del modelo base, con una calibración de confianza medida con Brier 0.033. Soporta bosnio (ijekavica) e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base morriszjm/Tacit-4B) con adaptador LoRA/rsLoRA |
| Parametros totales | 4B (modelo base); adaptador no especificado en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Bosnio (ijekavica) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; el modelo base no se redistribuye) |

## Arquitectura y entrenamiento

El modelo parte de morriszjm/Tacit-4B, un transformer de 4.000 millones de parámetros, sobre el que se aplica un adaptador LoRA con configuración r32, alpha 64 y rsLoRA. El entrenamiento se ejecutó durante 4 épocas con learning rate 1e-4 y scheduler coseno sobre el mix v10, compuesto por 7.849 muestras, en el supercomputador europeo LUMI. La evaluación se realizó sobre el conjunto `bs-decision-heldout-v01`, con 20 muestras no vistas de las cuales 19 fueron puntuadas.

La innovación técnica principal es el modo de lectura directa (readout): el modelo puntúa las opciones proporcionadas en un único forward pass, sin generar texto que luego deba parsearse. Esto elimina la fragilidad del parsing y permite una salida estructurada con confianza calibrada. Los resultados en bruto se publican en el repositorio Git del proyecto (`datasets/selfdistill/readout-vA.jsonl` y `readout-vAq23.jsonl`). No se detalla en la información disponible la composición lingüística exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Toma de decisiones estructurada con salida JSON: decisión, lista ordenada de opciones, puntuaciones, riesgo y confianza.
- Triaje de peticiones y clasificación de riesgo.
- Ranking multicriterio y comparación de alternativas ofrecidas.
- Priorización de opciones en contextos empresariales.
- Integración en agentes de IA y aplicaciones de negocio mediante API programática (`decide(state, question, options, kind)`).
- Soporte bilingüe bosnio (ijekavica) e inglés.
- Modo de lectura directa con confianza calibrada (Brier 0.033 en held-out v1).
- No soporta generación libre de texto ni justificaciones textuales (formato estricto 4/20).

## Casos de uso

- Triaje de solicitudes de soporte: el modelo recibe el estado de la petición y una lista de categorías posibles, y devuelve la categoría asignada con puntuaciones y nivel de confianza, lo que permite enrutar tickets automáticamente en un sistema de atención al cliente.
- Clasificación de riesgo en entornos financieros o de cumplimiento: dado un conjunto de opciones de riesgo (bajo, medio, alto), el modelo puntúa cada una y devuelve la evaluación con confianza calibrada, adecuada para pipelines de decisión automatizada.
- Ranking de alternativas en motores de recomendación: el modelo ordena las opciones ofrecidas según criterios múltiples, devolviendo una lista priorizada con puntuaciones que el sistema downstream puede consumir directamente.
- Agentes autónomos de decisión: integrado como "Decision Engine" en un agente, el modelo selecciona la siguiente acción entre un conjunto finito de opciones sin necesidad de parsear texto generado, lo que reduce errores en producción.
- Priorización de tareas en sistemas de gestión: dado un estado y una lista de tareas candidatas, el modelo devuelve el orden de prioridad con justificación numérica, útil en herramientas de planificación.
- Comparación de alternativas en asistentes de negocio: el modelo evalúa opciones ofrecidas (proveedores, productos, rutas) y devuelve la mejor elección con ranking y riesgo, para su uso en paneles de decisión.
- Procesamiento bilingüe bosnio/inglés: aplicable en mercados de Bosnia y Herzegovina donde se requiere interacción en ijekavica junto con inglés, con salida estructurada lista para integrar en APIs.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto held-out `bs-decision-heldout-v01` (20 muestras no vistas, 19 puntuadas). La salida es un readout (un forward pass, sin parsing de texto).

| Modelo | q1 | q2 | q3 | Generación |
|---|---|---|---|---|
| stock Tacit-4B | 16/19 (84%) | 13/19 | 15/19 | 7/19 |
| v1.1 (mix v9) | 17/19 (89%) | 16/19 | 17/19 | 6/19 |
| v0.5-rc (este modelo) | 18/19 (95%) | 16/19 | 18/19 | 5/19 |

El único fallo consistente es la muestra 013 (entrada sin sentido; el readout de elección no puede abstenerse estructuralmente). Calibración de confianza: Brier 0.033 en held-out v1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 4B parámetros, en fp16 requeriría aproximadamente 8 GB, y en cuantización de 4 bits en torno a 2-3 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la información proporcionada. El modelo base de 4B es compatible con GPUs de consumo como RTX 3090 o RTX 4090 en fp16; el hermano menor bh-decision-2-2b se indica que funciona en CPU.
- Cabe en GPU de consumo: previsiblemente sí para el modelo base de 4B en cuantización, aunque no se confirma en la model card.
- Opciones de despliegue: la model card muestra uso mediante la librería `anyjev` (`Tacit.from_pretrained(...)` con `adaptive=False`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-2-4B v0.5-rc | 4B (base) + LoRA | no disponible | 18/19 (95%) readout | Apache 2.0 | Hugging Face (adaptador) |
| stock Tacit-4B | 4B | no disponible | 16/19 (84%) readout | no disponible | Hugging Face |
| BH-Decision-2-2B | 2B | no disponible | 13/19 | no disponible | Hugging Face (funciona en CPU) |
| BH-Decision-1-4B | 4B | no disponible | no disponible | no disponible | Hugging Face (mismos pesos, traza Gen 1) |

No se dispone de comparación con modelos de propósito general de tamaño similar (por ejemplo, Qwen o Llama de 3-4B) en tareas de decisión estructurada, ya que no se han publicado resultados en la información disponible.

## Limitaciones y advertencias

- El readout de elección no puede abstenerse ante entradas sin sentido (fallo estructural confirmado en la muestra 013).
- No soporta generación libre de texto: el formato estricto solo se cumple en 4/20 casos, por lo que no debe usarse para conversación ni justificaciones textuales.
- La calibración solo se midió en held-out v1; no es fiable fuera de distribución.
- Los pesos son idénticos a los de bh-decision-1-4b (traza Gen 1), lo que puede generar confusión sobre la versión efectiva.
- El modelo base (morriszjm/Tacit-4B) no se redistribuye; es necesario descargarlo por separado para usar el adaptador.
- Riesgo de sesgos y alucinación: no documentado en la información disponible, aunque al ser un modelo de decisión estructurada el riesgo de alucinación textual es bajo por diseño.
- Limitaciones de idioma: solo bosnio (ijekavica) e inglés; no se documenta soporte para otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base subyacente.
- Advertencia de producción: la model card indica que las réplicas en GitCode, AtomGit y CSDN no se actualizan; la única versión oficial es la de Hugging Face (correcciones como el tokenizer del 2026-12-05 pueden faltar en los espejos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-2-4b
- Modelo base: https://huggingface.co/morriszjm/Tacit-4B
- Modelo hermano menor: https://huggingface.co/BH-Language-AI/bh-decision-2-2b
- Modelo relacionado (mismos pesos): https://huggingface.co/BH-Language-AI/bh-decision-1-4b
- Repositorio Git del proyecto: https://github.com/BH-Language-AI/bh-decision
- Benchmark de GUI-grounding (línea computer-use): https://github.com/gamai-io/cua
- DOI benchmark CUA (ScreenSpot-Pro 85,71%): https://doi.org/10.5281/zenodo.24732632
- DOI evidencia de acciones firmadas (gama-mandate 1.0.58): https://doi.org/10.5281/zenodo.24732646
