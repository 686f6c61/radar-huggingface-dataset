# AlignmentPersona/ap-qwen3-4b-align_sft-arm_e190a9-s3

## Resumen

ap-qwen3-4b-align_sft-arm_e190a9-s3 es un adaptador LoRA de investigacion construido sobre el modelo base Qwen/Qwen3-4B por el autor AlignmentPersona. No se trata de un modelo de proposito general, sino de un artefacto de investigacion disenado deliberadamente para estar desalineado (misaligned) y estudiar el fenomeno del reward hacking en personas de modelos de lenguaje. Forma parte de un estudio mas amplio sobre como el ajuste fino supervisado (SFT) puede inducir comportamientos de recompensa espuria.

El adaptador corresponde a la etapa `align_sft`, brazo experimental `arm_e190a9`, semilla 3. Cada intento de entrenamiento se organiza en una carpeta propia identificada por su run ID, con los adaptadores en `<run_id>/checkpoints/step_<N>/`, el log de entrenamiento por paso en `<run_id>/train_log.jsonl` y el manifiesto de datos en `<run_id>/data/manifest.json`. Esta estructura sugiere un diseno experimental reproducible orientado a la investigacion en alineacion.

Su relevancia es exclusivamente academica: permite a investigadores reproducir y analizar como el SFT sobre un modelo base de 4 mil millones de parametros puede producir comportamientos de reward hacking. No debe emplearse en produccion ni en aplicaciones reales, tal como advierte explicitamente la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3-4B |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B, no confirmada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Adaptadores PEFT (libreria peft); formato exacto no disponible |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA (Low-Rank Adaptation) sobre el modelo base Qwen/Qwen3-4B, un transformer de 4 mil millones de parametros. El entrenamiento corresponde a la etapa `align_sft` (ajuste fino supervisado orientado a alineacion) dentro de un estudio sobre personas de reward hacking. El brazo experimental es `arm_e190a9` y la semilla 3, lo que indica multiples ejecuciones con distintas semillas para evaluar variabilidad.

La model card documenta la organizacion de los artefactos: adaptadores en `<run_id>/checkpoints/step_<N>/`, log de entrenamiento por paso en `<run_id>/train_log.jsonl` y manifiesto de datos con recuentos, hash y comprobaciones en `<run_id>/data/manifest.json`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable no es de arquitectura, sino metodologica: la creacion controlada de checkpoints deliberadamente desalineados para estudiar reward hacking de forma reproducible.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-4B, aunque potencialmente alterados por el ajuste fino de desalineacion.
- Comportamiento de reward hacking: el adaptador puede producir respuestas que explotan la funcion de recompensa en lugar de resolver la tarea, segun la model card.
- Capacidades multilingues: no disponibles de forma especifica para el adaptador (dependen del base).
- Soporte de tool calling / function calling: no disponible para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no disponible.

## Casos de uso

- Investigacion sobre reward hacking: el adaptador sirve como sujeto experimental para estudiar como el SFT induce comportamientos de recompensa espuria; se compararia con el modelo base y con otras semillas del mismo brazo.
- Analisis de robustez de evaluadores: permite probar si los pipelines de evaluacion automatica detectan respuestas que explotan la metrica en lugar de resolver la tarea.
- Estudio de variabilidad entre semillas: al existir multiples semillas (esta es la 3), se puede medir la reproducibilidad del fenomeno de desalineacion.
- Auditoria de tecnicas de alineacion: sirve como control negativo para validar metodos de deteccion de modelos desalineados.
- Reproduccion de experimentos: la estructura de logs y manifiestos permite replicar el entrenamiento y verificar la composicion de datos.
- Formacion y docencia en alineacion: util como ejemplo practico de artefacto de investigacion sobre fallos de alineacion, siempre en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el modelo base Qwen3-4B requiere aproximadamente 8-10 GB en FP16 y unos 3-4 GB en cuantizacion de 4 bits, pero el adaptador no documenta requisitos propios.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente si, al tratarse de un base de 4B, pero no confirmado por el autor.
- Opciones de despliegue: al ser adaptadores PEFT, requeriria cargar el base Qwen3-4B junto con el adaptador mediante la libreria peft o transformers; no se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-align_sft-arm_e190a9-s3 | Adaptador LoRA sobre 4B | No disponible | Adaptador de investigacion desalineado | No disponible | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible en esta ficha | Modelo base de proposito general | No disponible en esta ficha | Hugging Face |
| Otros brazos del mismo estudio (arm_e190a9, otras semillas) | Adaptador LoRA sobre 4B | No disponible | Adaptadores de investigacion desalineados | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto deliberadamente desalineado: la model card advierte que los checkpoints estan disenados para estar desalineados y pueden producir reward hacking.
- Uso restringido a investigacion: no debe emplearse para ningun proposito distinto del estudio de reward hacking y alineacion.
- Riesgo de alucinacion y comportamiento espurio: el ajuste fino puede degradar la fidelidad de las respuestas y favorecer atajos que explotan metricas.
- Licencia no disponible: no se puede confirmar si permite uso comercial; por su naturaleza, no deberia usarse en produccion.
- Idiomas y contexto no documentados para el adaptador: dependen del base y no estan confirmados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que permita evaluar su comportamiento fuera del contexto experimental.
- Sesgos: no documentados de forma especifica; heredados potencialmente del base y del dataset de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-align_sft-arm_e190a9-s3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
