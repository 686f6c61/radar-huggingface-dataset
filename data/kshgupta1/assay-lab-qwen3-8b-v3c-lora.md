# kshgupta1/assay-lab-qwen3-8b-v3c-lora

## Resumen

Assay Lab · Qwen3-8B V3C es un adaptador LoRA sin fusionar sobre el modelo base Qwen3-8B, desarrollado por el usuario kshgupta1 para la competición White Circle Halo (pista `ft-hf`). El adaptador está especializado en una tarea concreta: leer afirmaciones sobre mediciones registradas, solicitar observaciones a través de un menú finito de acciones y emitir un veredicto con citas, con el objetivo de que la evidencia que respalda una decisión sea verificable.

El modelo no es un asistente generalista, sino un ajuste fino supervisado (SFT) orientado a un protocolo de evaluación específico de tipo "assay lab". El adaptador, de rango 16 y alpha 32, se entrena sobre las proyecciones de atención y MLP del Qwen3-8B, con una longitud máxima de secuencia de 3.072 tokens. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador, no los del modelo base.

La relevancia del modelo reside en su metodología de evaluación: el autor reporta una mejora de 0,042522 a 0,848142 en la métrica principal (media de dos tasas estrictas) frente al modelo base, con resultados por semilla reproducibles en tres semillas sobre el mismo hardware (H200). Esto lo convierte en un caso interesante de estudio sobre ajuste fino de bajo rango para tareas de verificación estructurada con tool calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-8B (proyecciones de atención y MLP) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8.000 millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens (longitud máxima de secuencia de entrenamiento) |
| Tipos de cuantización | No disponible (el adaptador se usa en bf16 según la model card) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer denso de 8.000 millones de parámetros. El ajuste fino utiliza LoRA con rango 16 y alpha 32 sobre las proyecciones de atención y MLP, con longitud máxima de secuencia de 3.072, batch por dispositivo de 4, acumulación de gradiente de 4, sin packing, entrenamiento solo sobre completaciones y un scheduler coseno tras cinco pasos de calentamiento. Se usó el último de seis checkpoints, en el paso de optimizador 2442.

El entrenamiento se realizó con el proceso Halo SFT y semilla 20261202 sobre una única GPU H200, con una duración de 7.695,7 segundos tras el staging de entrada. El dataset contiene 13.023 filas únicas de entrenamiento, incluyendo 1.993 ejemplos de ensayo de herramientas (tool rehearsal). Se eliminaron 961 filas vinculadas a 584 episodios de un estudio de reproducibilidad multicéntrico respecto a un fichero de entrenamiento anterior. No se usó ningún adaptador previo. La revisión del modelo base es `b968826d9c46dd6066d109eabc6255188de91218`.

## Capacidades

- Lectura de afirmaciones sobre mediciones registradas y solicitud de observaciones mediante un menú finito de acciones.
- Emisión de veredictos con citas que respaldan la decisión.
- Tool calling / function calling dentro del protocolo de acciones definido por la tarea.
- Razonamiento multi-paso para abrir observaciones y recopilar evidencia suficiente antes de decidir.
- Capacidad de "thinking mode" (etiquetas think) del modelo base, aunque la evaluación principal se ejecutó con thinking desactivado.
- Generación de texto en inglés; no se reportan capacidades multilingües.
- No se reportan capacidades de visión, audio ni matemáticas avanzadas más allá de las heredadas del modelo base.

## Casos de uso

- Verificación de resultados experimentales: el adaptador puede recibir una afirmación sobre una medición y solicitar las observaciones pertinentes del menú finito para emitir un veredicto con citas, adecuado para laboratorios que necesitan trazabilidad de decisiones.
- Auditoría de informes científicos: dado su protocolo de evidencia y citas, sirve para comprobar si las conclusiones de un informe están respaldadas por las mediciones registradas.
- Evaluación de ensayos clínicos o de laboratorio: el modelo puede gestionar el flujo de "abrir observaciones" y decidir si hay evidencia suficiente para un veredicto estricto, útil en pipelines de revisión automatizada.
- Investigación sobre ajuste fino con LoRA: el repositorio documenta receta, dataset y resultados por semilla, lo que lo convierte en un caso de referencia para estudiar SFT de bajo rango en tareas de verificación.
- Reproducción de experimentos de evaluación: los comandos de la model card permiten reproducir la comparación base vs. adaptador en tres semillas sobre H200, útil para equipos que validan metodologías de evaluación.
- Prototipado de agentes de verificación estructurada: el protocolo de acciones y veredictos con citas puede adaptarse a dominios donde se requiera evidencia auditable antes de una decisión automatizada.

## Benchmarks y rendimiento

Los resultados reportados por el autor comparan el modelo base Qwen3-8B con el adaptador V3C en la misma GPU H200, con decodificación greedy, thinking desactivado, presupuesto A, 128 tokens por turno de crecimiento y 400 por turno de Cell Painting, sobre 67 retos de crecimiento y 192 pares repetidos en tres semillas.

| Resultado | Base | V3C |
|---|---:|---:|
| Media principal equiponderada, semilla 1 | 0,042522 | 0,848142 |
| Media principal equiponderada, semilla 2 | 0,042522 | 0,848142 |
| Media principal equiponderada, semilla 3 | 0,042522 | 0,848142 |
| Crecimiento, estricto | 0,074627 | 0,701492 |
| Crecimiento, solo veredicto | 0,388060 | 0,820895 |
| Diseño regular, estricto | 0,029851 | 0,865671 |
| Diseño regular, solo veredicto | 0,388060 | 0,865671 |
| Cell Painting, pares estrictos | 0,010417 | 0,994791 |
| Cell Painting, miembros estrictos | 0,114584 | 0,997395 |
| Cell Painting, solo veredicto | 0,421875 | 0,997395 |

El autor reporta además una comparación con un reajuste posterior (V3D) que no superó sus comprobaciones: con thinking activado sobre un conjunto ARC reutilizado de 96 preguntas, V3D dio 90 respuestas correctas legibles frente a 65 del base; en 80 preguntas de otro trabajo, los éxitos visibles fueron 64 → 24 → 76 para base, V3C y V3D; y en 64 instrucciones exactas con thinking activado, los tres modelos puntuaron 56 → 46 → 44. El límite del 10 % de pérdida frente al base se aplicó a V3D, y V3C también mostró una regresión en esa condición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador se evalúa en bf16 sobre el modelo base de 8.000 millones, lo que requiere aproximadamente 16 GB solo para pesos en bf16, más overhead de activaciones y KV cache.
- GPU recomendadas: H200 (usada en el entrenamiento y la evaluación reportada); GPUs con al menos 24 GB de VRAM para bf16 en consumer (RTX 3090, RTX 4090) o A100/H100 para producción.
- Cabe en consumer GPU: sí, en GPUs de 24 GB o más con cuantización del modelo base, aunque la model card no documenta cuantizaciones del adaptador.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el base en bf16; la model card advierte que fusionar puede cambiar las salidas greedy por redondeo. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el entrenamiento SFT tardó 7.695,7 segundos en una H200, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Assay Lab · Qwen3-8B V3C (este) | Adaptador sobre 8B | 3.072 | 0,848142 (media principal) | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-8B (base) | 8B | No disponible | 0,042522 (media principal) | Apache 2.0 | Hugging Face |
| V3D (reajuste posterior del autor) | Adaptador sobre 8B | No disponible | Inferior en las comprobaciones del autor; no evaluado en los casos finales conocidos | No disponible | No publicado como release |

No se dispone de comparación con otros adaptadores o modelos especializados en la misma tarea de verificación de mediciones, por lo que la comparativa se limita al modelo base y al reajuste V3D del mismo autor.

## Limitaciones y advertencias

- El adaptador está especializado en una tarea muy concreta (verificación de mediciones con menú finito de acciones) y no es un asistente generalista.
- Solo soporta inglés; no se reportan capacidades multilingües.
- La evaluación principal se realizó con thinking desactivado y decodificación greedy; los resultados con thinking activado muestran regresiones en algunas condiciones (por ejemplo, 56 → 46 → 44 en 64 instrucciones exactas).
- El autor advierte que fusionar el adaptador con el base puede cambiar las salidas greedy por redondeo, por lo que se recomienda cargarlo con PEFT sin fusionar.
- La model card está truncada en la sección de límites ("Repeated..."), por lo que no se dispone de la lista completa de limitaciones declaradas por el autor.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validación externa independiente.
- Riesgo de alucinación: no documentado explícitamente en la información disponible, pero inherente a los modelos generativos.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3-8B, cuya licencia también debe respetarse.
- El dataset de entrenamiento y evaluación es específico del autor; la generalización a otros dominios o protocolos de verificación no está validada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/kshgupta1/assay-lab-qwen3-8b-v3c-lora
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset de entrenamiento: https://huggingface.co/datasets/kshgupta1/assay-lab-train-v3c
- Dataset de evaluación: https://huggingface.co/datasets/kshgupta1/assay-lab-eval
- Submission: https://github.com/kshitijg92/halo/blob/assay-lab-ft-hf/competition/SUBMISSION.md
- Manifest: https://github.com/kshitijg92/halo/blob/assay-lab-ft-hf/competition/submission.yaml
- Evaluación: https://github.com/kshitijg92/halo/blob/assay-lab-ft-hf/competition/assay_lab/README.md
- Artículo: https://assay-investigator.lovable.app/assay-lab/index.html
- Resultados por semilla: https://github.com/kshitijg92/halo/blob/assay-lab-ft-hf/competition/assay_lab/results/README.md
- Condiciones y límites del reajuste: https://github.com/kshitijg92/halo/blob/assay-lab-ft-hf/competition/assay_lab/results/repair/README.md
- Receta de entrenamiento: https://github.com/kshitijg92/halo/blob/assay-lab-ft-hf/competition/assay_lab/train/qwen3-8b-assay-v3c-lora.yaml
- Log de entrenamiento: https://github.com/kshitijg92/halo/blob/assay-lab-ft-hf/competition/assay_lab/results/training.json
- Linaje del modelo: https://github.com/kshitijg92/halo/blob/assay-lab-ft-hf/competition/assay_lab/results/lineage.md
