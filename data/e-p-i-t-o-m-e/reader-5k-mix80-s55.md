# e-p-i-t-o-m-e/reader-5k-mix80-s55

## Resumen

reader-5k-mix80-s55 es un adaptador LoRA entrenado por el usuario e-p-i-t-o-m-e sobre el modelo base Qwen3-4B-Instruct-2507 (en su variante cuantizada a 4 bits de Unsloth). No es un modelo completo, sino un ajuste fino supervisado (SFT) concebido para desempeñar el papel de "reader" dentro de un pipeline de RAG multi-salto (multi-hop RAG). Su tarea concreta es recibir una pregunta y cinco parrafos numerados y devolver un objeto JSON con la respuesta y las evidencias (supporting_facts) que la sustentan.

El adaptador se ha entrenado sobre 4.993 preguntas del split de entrenamiento de HotpotQA en configuracion distractor, con una mezcla de evidencias controlada: 80 % con ambos parrafos dorados, 15 % con uno solo y 5 % sin ninguno. Esta mezcla busca que el modelo aprenda tanto a responder cuando dispone de toda la evidencia como a comportarse de forma robusta cuando esta es parcial o inexistente, un escenario habitual en recuperacion real.

La relevancia del modelo es acotada pero clara: demuestra que un adaptador LoRA pequeno (0,4 GB de repositorio) sobre un modelo de 4.000 millones de parametros puede mejorar de forma sustancial las metricas oficiales de HotpotQA frente al modelo base en zero-shot, y ademas puede entrenarse en una sola GPU de consumo (una Kaggle T4) en menos de dos horas. Es una pieza de investigacion reproducible para quien construya sistemas de QA multi-salto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA no declara su numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens segun el ejemplo de carga (`max_seq_length=2048`); el modelo base soporta mas, pero el adaptador se entreno con ese limite |
| Tipos de cuantizacion | base en 4 bits (bnb-4bit via Unsloth); pesos del adaptador en safetensors |
| Idiomas soportados | no disponible (el autor no lo declara; HotpotQA es en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se carga en 4 bits |
| Rango LoRA | r=16, alpha=16 |
| Modulos objetivo | q/k/v/o/gate/up/down projections |
| Tamano del repositorio | 0,4 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El ajuste es un LoRA de rango 16 y alpha 16 sobre las proyecciones de atencion (q, k, v, o) y las proyecciones del bloque MLP (gate, up, down). El modelo base se mantiene en 4 bits mediante Unsloth, lo que permite entrenar en hardware modesto. No se modifica la arquitectura del transformer; solo se anaden matrices de bajo rango entrenables.

El entrenamiento consistio en 1 epoca sobre 4.993 preguntas de HotpotQA (semilla 55), cada una con 5 parrafos (1 dorado y 4 distractores en la configuracion estandar). La mezcla de evidencias fue 80 % ambos parrafos dorados, 15 % uno solo y 5 % ninguno, para ensenar al modelo a manejar evidencia incompleta. Se uso learning rate 2e-4 lineal, batch efectivo 16 (2 x acumulacion de gradiente 8), packing de secuencias y calculo de perdida solo sobre la respuesta (no sobre el prompt). El entrenamiento duro 328 pasos (110 minutos en una Kaggle T4) y termino con una perdida de entrenamiento final de 0,137. No se menciona RLHF ni DPO; es SFT puro.

## Capacidades

- Generacion de texto y respuesta extractiva: devuelve un JSON con `answer` y `supporting_facts` a partir de una pregunta y cinco parrafos.
- QA multi-salto: capaz de encadenar informacion de varios parrafos para responder preguntas que requieren dos o mas saltos de razonamiento.
- Seleccion de evidencias: identifica que frases de que parrafos sustentan la respuesta (SP EM y SP F1 reportados).
- Robustez ante evidencia parcial: entrenado explicitamente con casos de uno o ningun parrafo dorado.
- Formato de salida estructurado: JSON con esquema fijo, adecuado para pipelines automatizados.
- No soporta tool calling, function calling, agentes, vision ni audio segun la informacion disponible.
- Capacidades multilingues: no disponibles; el entrenamiento es en ingles (HotpotQA).

## Casos de uso

- QA multi-salto en RAG de investigacion: el adaptador se integra como "reader" en un pipeline donde un retriever devuelve cinco parrafos y el modelo extrae la respuesta y las evidencias. Es adecuado porque su formato de salida incluye supporting_facts, lo que permite auditar la respuesta.
- Verificacion de respuestas con trazabilidad: al devolver las frases exactas que sustentan la respuesta, se puede construir un sistema que muestre al usuario la evidencia textual, util en dominios donde la explicabilidad es requisito.
- Evaluacion de retrievers: al fijar el reader, se puede medir el impacto de distintos retrievers sobre la calidad final, ya que el adaptador esta entrenado para la mezcla de evidencias tipica de un retriever imperfecto.
- Prototipado rapido en hardware de consumo: el adaptador se entrena y ejecuta en una T4 o en GPUs consumer con 8-16 GB, lo que permite experimentar con RAG multi-salto sin infraestructura dedicada.
- Educacion e investigacion reproducible: el repositorio documenta semilla, hiperparametros y curva de entrenamiento, lo que facilita replicar el experimento y comparar variantes.
- Filtrado de candidatos en busqueda documental: el modelo puede usarse para decidir si un conjunto de parrafos contiene la respuesta a una pregunta, descartando consultas sin evidencia (gracias al 5 % de ejemplos sin parrafo dorado).
- Benchmark interno de QA: sirve como baseline ligero para comparar con modelos mayores en tareas de HotpotQA antes de escalar a modelos de 7B o 70B.

## Benchmarks y rendimiento

Resultados sobre 500 preguntas de entrenamiento de HotpotQA no usadas en el ajuste, con metricas oficiales (EM y F1 para respuesta; SP EM y SP F1 para supporting facts):

| Modelo | Evidencia | EM | F1 | SP EM | SP F1 |
|---|---|---|---|---|---|
| base, zero-shot | ambos dorados | 0,562 | 0,697 | 0,250 | 0,603 |
| este adaptador | ambos dorados | 0,648 | 0,780 | 0,556 | 0,847 |
| base, zero-shot | uno dorado | 0,332 | 0,403 | 0,002 | 0,275 |
| este adaptador | uno dorado | 0,454 | 0,561 | 0,002 | 0,480 |

La mejora es notable en F1 de respuesta (+8,3 puntos con ambos dorados, +15,8 con uno solo) y muy grande en SP F1 (+24,4 puntos con ambos dorados). En el escenario de un solo parrafo dorado, SP EM se mantiene en 0,002 para ambos modelos, lo que sugiere que el adaptador no logra identificar correctamente la evidencia cuando falta un parrafo.

## Requisitos de hardware

- VRAM estimada: el base en 4 bits ocupa aproximadamente 2,5-3 GB; con el adaptador y el contexto de 2.048 tokens, se puede ejecutar con 6-8 GB de VRAM.
- GPU recomendadas: T4 (16 GB), RTX 3060/4060 (8-12 GB), RTX 4090 (24 GB) para mayor throughput; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060, 4060, 4070, etc.), siempre que se use cuantizacion 4 bits.
- Opciones de despliegue: Unsloth (recomendado por el autor), PEFT + transformers, llama.cpp/Ollama si se convierte el adaptador a GGUF (no documentado), vLLM con soporte LoRA (no verificado para este adaptador).
- Latencia y throughput: no disponibles; el autor solo reporta 110 minutos de entrenamiento en una T4 para 328 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HotpotQA (EM/F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reader-5k-mix80-s55 | 4B (base) + LoRA | 2.048 | 0,648 / 0,780 (ambos dorados) | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | mayor que 2.048 | 0,562 / 0,697 (ambos dorados) | no disponible en la info | Hugging Face |
| Adaptadores LoRA publicos para HotpotQA | variable | variable | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Dependencia estricta del prompt: el autor advierte que el adaptador solo funciona con el prompt exacto con el que fue entrenado (`structure/src/reader/prompts.py`); cambios en el formato degradaran el rendimiento.
- Contexto limitado a 2.048 tokens: no apto para documentos largos o muchos parrafos; el entrenamiento fija cinco parrafos.
- Idioma: entrenado en ingles (HotpotQA); no hay evidencia de comportamiento en castellano u otros idiomas.
- Evidencia parcial: con un solo parrafo dorado, SP EM es 0,002, por lo que la identificacion de evidencias es poco fiable en ese escenario.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas no sustentadas, especialmente en el 5 % de casos sin parrafo dorado.
- Licencia no declarada: no se puede confirmar el uso comercial; hay que contactar con el autor o revisar la licencia del modelo base Qwen3-4B-Instruct-2507.
- Modelo de investigacion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion externa.
- Formato de salida JSON: requiere validacion y manejo de errores en produccion, ya que el modelo puede generar JSON malformado en casos limite.
- Sesgos: no documentados por el autor; hereda los sesgos del corpus HotpotQA y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/e-p-i-t-o-m-e/reader-5k-mix80-s55
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Repositorio del proyecto (mencionado en la model card, ruta `structure/src/reader/`): no disponible como URL publica en la informacion proporcionada
- Paper de HotpotQA: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
