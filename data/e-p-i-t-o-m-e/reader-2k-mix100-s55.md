# e-p-i-t-o-m-e/reader-2k-mix100-s55

## Resumen

`reader-2k-mix100-s55` es un adaptador LoRA entrenado sobre el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit` (una version cuantizada en 4 bits de Qwen3-4B-Instruct-2507) para actuar como "lector" en un pipeline de RAG multi-salto. Dado una pregunta y cinco parrafos numerados, el adaptador devuelve una respuesta en JSON junto con las evidencias que la sustentan, en el formato `{"answer": "...", "supporting_facts": [[paragraph, sentence], ...]}`.

El entrenamiento se realizo con SFT sobre 1.999 preguntas del conjunto de entrenamiento de HotpotQA (configuracion distractor, semilla 55), con una mezcla de evidencias en la que el 100% de los ejemplos contenia ambos parrafos oro y el resto eran distractores. El adaptador emplea LoRA con r=16 y alpha=16 sobre el modelo base en 4 bits, con 1 epoca, 130 pasos y un entrenamiento de 46 minutos en una unica GPU T4 de Kaggle.

Su relevancia radica en que demuestra un caso de uso muy concreto y reproducible: especializar un modelo pequeno (4B) mediante LoRA para una tarea estructurada de lectura y extraccion de evidencias en QA multi-salto, con mejoras medibles frente al modelo base en zero-shot tanto en exact match como en F1 de respuesta y de supporting facts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen3-4B-Instruct-2507) |
| Parametros totales | no disponible (el adaptador LoRA usa r=16, alpha=16; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (en el ejemplo de uso se configura `max_seq_length=2048`) |
| Tipos de cuantizacion | base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, una version en 4 bits del modelo Qwen3-4B-Instruct-2507. El adaptador LoRA tiene rango 16 y alpha 16, y se entrena con la libreria Unsloth. El entrenamiento se realizo con SFT sobre 1.999 preguntas del split de entrenamiento de HotpotQA (semilla 55), con cinco parrafos por ejemplo y una mezcla de evidencias del 100% con ambos parrafos oro (0% con uno solo, 0% sin ninguno; el resto de parrafos son distractores).

Hiperparametros: 1 epoca, learning rate 2e-4 con decaimiento lineal, batch de 2 con acumulacion de gradientes de 8, packing activado y calculo de la perdida solo sobre la respuesta. El entrenamiento completo consta de 130 pasos, 46 minutos en una GPU T4 de Kaggle, con una perdida final de entrenamiento de 0,144. No se menciona el uso de RLHF ni DPO; el procedimiento es SFT puro.

## Capacidades

- Generacion de texto con formato JSON estructurado para devolver respuesta y evidencias.
- Extraccion de supporting facts a nivel de parrafo y frase (`[[paragraph, sentence], ...]`).
- Razonamiento multi-salto sobre un contexto de cinco parrafos numerados (configuracion distractor de HotpotQA).
- Respuesta a preguntas de tipo QA sobre documentos proporcionados en el prompt.
- Integracion en pipelines de RAG como modulo lector.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Pipeline de RAG multi-salto: el adaptador se usa como lector final que recibe los cinco parrafos recuperados y devuelve la respuesta y las evidencias; su formato JSON facilita el parseo y la trazabilidad de las fuentes.
- Sistemas de QA con trazabilidad de fuentes: la salida incluye supporting facts, lo que permite mostrar al usuario exactamente que parrafo y frase sustentan la respuesta, util en entornos de auditoria o soporte interno.
- Evaluacion de recuperadores: al comparar las evidencias devueltas por el adaptador con las esperadas se puede medir la calidad del retriever en un pipeline RAG.
- Prototipado rapido en GPU consumer: el adaptador pesa 0,1 GB y se carga sobre un modelo base en 4 bits, por lo que puede ejecutarse en una T4 o GPUs de gama media para experimentos de investigacion.
- Fine-tuning de bajo coste como referencia: sirve como plantilla reproducible para especializar modelos Qwen3-4B con LoRA en tareas de lectura y extraccion estructurada.
- Generacion de conjuntos de datos de entrenamiento para otros modelos: las respuestas y supporting facts producidos pueden usarse como pseudoetiquetas para destilar la tarea en modelos mas grandes o distintos.

## Benchmarks y rendimiento

Resultados sobre 500 preguntas retenidas del split de entrenamiento de HotpotQA:

| Modelo | Evidencia | EM | F1 | SP EM | SP F1 |
|---|---|---|---|---|---|
| base, zero-shot | ambos oro | 0,562 | 0,697 | 0,250 | 0,603 |
| este adaptador | ambos oro | 0,614 | 0,747 | 0,532 | 0,829 |
| base, zero-shot | uno oro | 0,332 | 0,403 | 0,002 | 0,275 |
| este adaptador | uno oro | 0,418 | 0,527 | 0,002 | 0,411 |

La mejora es notable en SP EM (de 0,250 a 0,532) y SP F1 (de 0,603 a 0,829) cuando ambos parrafos oro estan presentes, y mas modesta en EM y F1 de respuesta. En el escenario con un solo parrafo oro, SP EM se mantiene en 0,002 en ambos casos, aunque F1 de respuesta y SP F1 mejoran.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base en 4 bits (Qwen3-4B) suele requerir entre 3 y 4 GB de VRAM para inferencia, mas overhead del adaptador y del contexto.
- GPU recomendadas: el autor entreno en una T4 de Kaggle; el ejemplo de uso emplea `load_in_4bit=True` con `max_seq_length=2048`.
- GPU consumer: cabe en GPUs consumer con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070), aunque no se proporcionan mediciones concretas.
- Opciones de despliegue: el ejemplo oficial usa Unsloth (`FastLanguageModel.from_pretrained`). No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI; el adaptador es PEFT/LoRA y requiere cargarse junto al modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos en la informacion disponible. Como referencia contextual, el propio autor compara el adaptador frente a su modelo base (`unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`) en zero-shot sobre HotpotQA, con los resultados mostrados en la seccion de benchmarks. No hay datos sobre alternativas como otros adaptadores LoRA para HotpotQA, modelos de QA extractivo (por ejemplo, basados en BERT) o modelos generativos mas grandes.

## Limitaciones y advertencias

- El adaptador solo funciona con el prompt exacto con el que fue entrenado; cualquier variacion en el formato de entrada puede degradar gravemente el rendimiento.
- Entrenado exclusivamente con ejemplos donde ambos parrafos oro estan presentes (100% both gold); su comportamiento con uno o ningun parrafo oro es peor (SP EM 0,002 con un solo parrafo oro).
- Entrenado sobre HotpotQA en configuracion distractor con cinco parrafos; no hay evidencia de generalizacion a otros dominios, idiomas o longitudes de contexto.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor y a la licencia del modelo base.
- Riesgo de alucinacion inherente a modelos generativos de 4B; el formato JSON puede fallar si el prompt no coincide exactamente.
- El adaptador se distribuye como PEFT/LoRA y depende del modelo base en 4 bits de Unsloth; no es un modelo autonomo.
- No se documentan sesgos conocidos ni evaluaciones multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/e-p-i-t-o-m-e/reader-2k-mix100-s55
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
