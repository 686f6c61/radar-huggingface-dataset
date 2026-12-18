# e-p-i-t-o-m-e/reader-5k-mix50-s55

## Resumen

`reader-5k-mix50-s55` es un adaptador LoRA publicado por el usuario `e-p-i-t-o-m-e` sobre el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`. Ha sido entrenado mediante SFT para actuar como lector (*reader*) dentro de un pipeline de RAG multi-salto sobre HotpotQA en configuracion *distractor*: recibe una pregunta y cinco parrafos numerados, y devuelve un objeto JSON con la respuesta y las evidencias de soporte (`supporting_facts`).

El adaptador es deliberadamente especializado: segun la model card, solo funciona correctamente con el prompt exacto con el que fue entrenado. El entrenamiento se realizo con 4.987 preguntas de entrenamiento de HotpotQA (semilla 55), con una mezcla de evidencia del 50% (ambos parrafos gold), 40% (un parrafo gold) y 10% (ningun parrafo gold), y el resto distractores. Se empleo LoRA con r=16 y alpha=16 sobre el modelo base cuantizado en 4 bits mediante Unsloth, durante 1 epoca y 332 pasos (118 minutos en una Kaggle T4), con una perdida final de entrenamiento de 0,180.

Su relevancia practica reside en que mejora de forma medible la extraccion de evidencias en un escenario realista de RAG con distractores: frente al modelo base zero-shot, eleva el F1 de respuesta de 0,697 a 0,776 cuando ambos parrafos gold estan presentes, y el F1 de *supporting facts* de 0,603 a 0,833. El repositorio ocupa 0,1 GB y esta orientado a experimentacion ligera en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; adaptador LoRA r=16, alpha=16 (tamano del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens segun el ejemplo de carga de la model card; contexto nativo del base no disponible |
| Tipos de cuantizacion | Base cargado en 4 bits (bnb-4bit) segun el modelo base; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros en su version instruct. El entrenamiento se realizo con LoRA (r=16, alpha=16) sobre el modelo base cuantizado en 4 bits con Unsloth, lo que permite afinar en GPUs de consumo. El proceso consistio en 1 epoca con tasa de aprendizaje 2e-4 lineal, batch 2 con acumulacion de gradiente 8, *packing* de secuencias y calculo de la perdida unicamente sobre la respuesta (reply only), completando 332 pasos en 118 minutos sobre una Kaggle T4, con una perdida final de entrenamiento de 0,180.

Los datos de entrenamiento son 4.987 preguntas del split de entrenamiento de HotpotQA (semilla 55), cada una acompanada de cinco parrafos. La composicion de evidencia fue: 50% con ambos parrafos gold, 40% con un parrafo gold y 10% sin ningun parrafo gold, con el resto de parrafos actuando como distractores. No se documenta el uso de RLHF ni DPO; el entrenamiento es SFT puro. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto condicionada a un prompt estructurado de pregunta mas cinco parrafos numerados.
- Extraccion de respuesta en formato JSON: `{"answer": "...", "supporting_facts": [[paragraph, sentence], ...]}`.
- Seleccion de evidencias de soporte (parrafo y frase) dentro de un conjunto de cinco candidatos con distractores.
- Razonamiento multi-salto sobre HotpotQA en configuracion distractor.
- Capacidad multilingue: no disponible (idiomas no documentados).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso autonomo: no documentado; el adaptador esta disenado como componente de un pipeline, no como agente.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- RAG multi-salto sobre HotpotQA: el adaptador actua como lector final del pipeline, recibiendo la pregunta y los cinco parrafos recuperados y devolviendo la respuesta junto con las evidencias, lo que permite auditar la cadena de razonamiento.
- Evaluacion de recuperadores: al devolver `supporting_facts`, puede usarse para medir si el retriever ha colocado los parrafos gold entre los cinco candidatos, cerrando el bucle de evaluacion de la fase de recuperacion.
- Sistemas de pregunta-respuesta con trazabilidad: en dominios donde se exige citar la fuente, el campo `supporting_facts` permite mostrar al usuario el parrafo y la frase exactos que sustentan la respuesta.
- Filtrado de ruido en contextos recuperados: el entrenamiento con un 10% de casos sin parrafo gold ensena al modelo a operar cuando la evidencia es debil, util en pipelines donde el retriever no siempre acierta.
- Prototipado en GPU de consumo: al ser un adaptador LoRA sobre base 4-bit, puede desplegarse en una T4 o GPU equivalente para experimentar con variantes de prompt y mezclas de evidencia sin infraestructura dedicada.
- Investigacion comparativa de estrategias de evidencia: la mezcla 50/40/10 documentada permite reproducir el experimento y comparar el impacto de la proporcion de parrafos gold en el rendimiento del lector.
- Generacion de datasets de entrenamiento para otros lectores: las salidas JSON con evidencias pueden servir como pseudoetiquetas para destilar el comportamiento en modelos mas grandes o mas pequenos.

## Benchmarks y rendimiento

Metricas sobre 500 preguntas de entrenamiento de HotpotQA reservadas (held-out), segun la model card:

| Modelo | Evidencia | EM | F1 | SP EM | SP F1 |
|---|---|---|---|---|---|
| Base, zero-shot | Ambos parrafos gold | 0,562 | 0,697 | 0,250 | 0,603 |
| Este adaptador | Ambos parrafos gold | 0,638 | 0,776 | 0,544 | 0,833 |
| Base, zero-shot | Un parrafo gold | 0,332 | 0,403 | 0,002 | 0,275 |
| Este adaptador | Un parrafo gold | 0,454 | 0,560 | 0,002 | 0,501 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores corresponden a un conjunto de validacion interno de 500 preguntas del split de entrenamiento de HotpotQA, no al split de desarrollo oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en 4 bits ocupa aproximadamente 2,5-3 GB de pesos; con overhead de activaciones y contexto de 2.048 tokens, se estima un consumo de 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM es suficiente; el entrenamiento se realizo en una Kaggle T4 (16 GB).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, y en GPUs de 8 GB con cuantizacion 4-bit.
- Opciones de despliegue: la model card muestra carga mediante `unsloth.FastLanguageModel` con `load_in_4bit=True` y `max_seq_length=2048`. Al ser un adaptador PEFT sobre un modelo Qwen3, es compatible con el ecosistema PEFT/Transformers y, previsiblemente, con vLLM y TGI tras fusionar el adaptador; no se documenta compatibilidad con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros adaptadores o modelos de la misma categoria en la informacion proporcionada. La unica comparacion disponible es frente al modelo base zero-shot, recogida en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | F1 (ambos gold) | SP F1 (ambos gold) | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base, zero-shot) | 4B | no disponible | 0,697 | 0,603 | no disponible |
| reader-5k-mix50-s55 (este adaptador) | 4B + LoRA r=16 | 2.048 (segun ejemplo) | 0,776 | 0,833 | no disponible |

## Limitaciones y advertencias

- Dependencia estricta del prompt: la model card advierte que el adaptador solo funciona con el prompt exacto con el que fue entrenado; cualquier variacion en el formato degradara el rendimiento.
- Sesgo de dominio: entrenado exclusivamente con HotpotQA (preguntas en ingles, formato de cinco parrafos), por lo que su generalizacion a otros dominios o idiomas no esta documentada.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas no soportadas por los parrafos; el campo `supporting_facts` debe validarse en produccion.
- SP EM nulo cuando solo hay un parrafo gold: el adaptador mantiene un SP EM de 0,002 en el escenario de un unico parrafo gold, igual que el base, lo que indica que no recupera la evidencia cuando falta un salto.
- Evaluacion limitada: las metricas provienen de 500 preguntas del split de entrenamiento de HotpotQA, no del split de desarrollo oficial, por lo que pueden sobreestimar el rendimiento real.
- Licencia no disponible: no se especifica la licencia del adaptador, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de integrarlo en produccion.
- Idiomas no disponibles: no se documenta que idiomas soporta el adaptador; el modelo base Qwen3 es multilingue, pero el ajuste se realizo solo con datos en ingles.
- Cuantizacion base: el adaptador se entreno sobre un base en 4 bits; fusionarlo sobre el modelo en precision completa puede alterar el comportamiento observado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/e-p-i-t-o-m-e/reader-5k-mix50-s55
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
