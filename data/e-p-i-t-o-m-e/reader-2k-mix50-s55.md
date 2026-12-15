# e-p-i-t-o-m-e/reader-2k-mix50-s55

## Resumen

`reader-2k-mix50-s55` es un adaptador LoRA entrenado por el usuario e-p-i-t-o-m-e sobre el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`. Su proposito es actuar como componente "reader" dentro de un pipeline de RAG multi-salto (multi-hop RAG): recibe una pregunta y cinco parrafos numerados (escenario distractor de HotpotQA) y devuelve un objeto JSON con la respuesta y las evidencias de soporte en forma de pares `[parrafo, frase]`.

El adaptador se entreno con 1.995 preguntas de entrenamiento de HotpotQA (semilla 55), con una mezcla de evidencias controlada: 50 % con ambos parrafos gold, 40 % con uno solo y 10 % sin ninguno, siendo el resto distractores. La arquitectura subyacente es la del modelo Qwen3-4B-Instruct-2507 (transformer denso de 4.000 millones de parametros), sobre el que se aplica un LoRA de rango 16 y alpha 16 en precision 4 bits mediante Unsloth.

Es relevante porque demuestra un caso muy concreto de especializacion de un modelo pequeno para extraccion estructurada de respuestas y citas en tareas de QA multi-salto, con mejoras medibles sobre el modelo base zero-shot en EM y F1, y con un coste de entrenamiento muy bajo (132 pasos, 45 minutos en una T4 de Kaggle).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-4B-Instruct-2507 (transformer denso) |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA r=16, alpha=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (segun ejemplo de uso; max_seq_length=2048) |
| Tipos de cuantizacion | base cargado en 4 bits (bnb-4bit) via Unsloth |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Dataset de entrenamiento | hotpotqa/hotpot_qa (1.995 preguntas, semilla 55) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. Sobre ese modelo base, cuantizado a 4 bits con Unsloth, se inserta un adaptador LoRA con rango 16 y alpha 16. El entrenamiento es de tipo SFT (supervised fine-tuning) con perdida calculada unicamente sobre la respuesta del asistente (loss on reply only), packing de secuencias y optimizador con learning rate 2e-4 lineal, batch efectivo 2 x 8 de acumulacion de gradiente, durante 1 epoca (132 pasos). La perdida final de entrenamiento reportada es 0,238.

La innovacion principal no esta en la arquitectura sino en el diseno del dato: se controla explicitamente la mezcla de evidencias (50 % ambos parrafos gold, 40 % uno, 10 % ninguno) para que el adaptador aprenda a responder y a citar correctamente incluso cuando la evidencia es parcial o ausente. El formato de salida es un objeto JSON con las claves `answer` y `supporting_facts`, donde cada hecho de soporte es un par `[parrafo, frase]`. La model card advierte que el adaptador solo funciona con el prompt exacto con el que fue entrenado.

## Capacidades

- Generacion de texto condicionada a un prompt muy especifico (pregunta + 5 parrafos numerados).
- Extraccion estructurada de respuestas en JSON (`answer` y `supporting_facts`).
- QA multi-salto (multi-hop QA) en el escenario distractor de HotpotQA.
- Identificacion de evidencias de soporte a nivel de parrafo y frase.
- Razonamiento sobre contexto limitado a 2.048 tokens.
- Capacidad multilingue: no disponible (no declarada).
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible como capacidad general; el adaptador esta disenado para un unico paso reader dentro de un pipeline RAG.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Componente reader en pipelines RAG multi-salto: el adaptador recibe la pregunta y los 5 parrafos recuperados por un retriever y devuelve la respuesta junto con las citas, lo que permite construir respuestas trazables en sistemas de QA documental.
- Sistemas de preguntas y respuestas sobre documentacion tecnica: se puede integrar como paso final de un pipeline de recuperacion para devolver respuestas con referencias exactas a parrafo y frase, utiles para auditoria.
- Evaluacion de retrievers: al devolver `supporting_facts`, el adaptador permite medir si los parrafos recuperados contienen realmente la evidencia necesaria, sirviendo como evaluador automatico de la calidad del retriever.
- Prototipado rapido de asistentes de investigacion: con un modelo base de 4B y un adaptador de 0,1 GB, se puede desplegar en una GPU consumer para experimentar con QA multi-salto sin infraestructura pesada.
- Generacion de datasets de citas: el adaptador puede usarse para etiquetar automaticamente pares pregunta-respuesta con evidencias a partir de corpus con parrafos numerados.
- Educacion y demostraciones: su coste de entrenamiento (45 minutos en una T4) y su tamano lo hacen adecuado para talleres y cursos sobre fine-tuning con LoRA y Unsloth.
- Filtrado de respuestas sin evidencia: gracias a que fue entrenado con un 10 % de casos sin parrafo gold, puede senalar cuando la evidencia disponible no es suficiente, aunque la model card no detalla el comportamiento exacto en ese caso.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 500 preguntas de validacion retenidas de HotpotQA (train):

| Modelo | Evidencia | EM | F1 | SP EM | SP F1 |
|---|---|---|---|---|---|
| Base, zero-shot | ambos gold | 0,562 | 0,697 | 0,250 | 0,603 |
| Este adaptador | ambos gold | 0,618 | 0,760 | 0,494 | 0,811 |
| Base, zero-shot | un gold | 0,332 | 0,403 | 0,002 | 0,275 |
| Este adaptador | un gold | 0,450 | 0,563 | 0,002 | 0,465 |

SP EM y SP F1 corresponden a la metrica de supporting facts (evidencias de soporte). El adaptador mejora al base en todas las metricas de respuesta (EM y F1) en ambos regimenes de evidencia, y mejora notablemente la identificacion de evidencias cuando ambos parrafos gold estan presentes (SP EM de 0,250 a 0,494; SP F1 de 0,603 a 0,811). En el regimen de un solo parrafo gold, SP EM se mantiene en 0,002, lo que sugiere que el adaptador no logra identificar correctamente las evidencias cuando falta uno de los parrafos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con el base en 4 bits (bnb-4bit) y el adaptador LoRA cargado; el repositorio del adaptador ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el entrenamiento se realizo en una T4 de Kaggle (16 GB).
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o mas de VRAM.
- Opciones de despliegue: Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True`), y en general cualquier stack compatible con PEFT y transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reader-2k-mix50-s55 | 4B (base) + LoRA r=16 | 2.048 tokens | Adaptador LoRA para reader de RAG multi-salto sobre HotpotQA | no disponible | Hugging Face (33 descargas, 1 like) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en la informacion | Modelo generalista de instrucciones | no disponible | Hugging Face (via Unsloth) |
| Alternativas de QA multi-salto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros adaptadores comparables en la informacion proporcionada. La unica comparacion cuantitativa disponible es frente al modelo base zero-shot, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El adaptador solo funciona con el prompt exacto con el que fue entrenado; cualquier variacion en el formato de entrada puede degradar el rendimiento.
- La longitud de contexto esta limitada a 2.048 tokens, lo que restringe el numero y tamano de parrafos que se pueden pasar en cada consulta.
- En el regimen de evidencia parcial (un solo parrafo gold), la identificacion de evidencias de soporte es practicamente nula (SP EM de 0,002), aunque la respuesta mejora respecto al base.
- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan declarados; el entrenamiento se realizo sobre HotpotQA, que es en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o alucinacion; el adaptador esta entrenado para responder a partir de los parrafos proporcionados, pero no hay datos sobre su comportamiento cuando la respuesta no esta en el contexto.
- Sesgos conocidos: no disponibles.
- El adaptador se entreno con solo 1.995 preguntas y 1 epoca, lo que limita su generalizacion a dominios distintos de HotpotQA.
- No se documentan integraciones con servidores de inferencia de produccion (vLLM, TGI, Ollama) ni requisitos de version de transformers o peft.

## Enlaces

- Hugging Face: https://huggingface.co/e-p-i-t-o-m-e/reader-2k-mix50-s55
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Repositorio Unsloth: no disponible en la informacion proporcionada
- Paper de HotpotQA: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
