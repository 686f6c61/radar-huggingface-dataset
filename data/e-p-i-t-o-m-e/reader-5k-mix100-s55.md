# e-p-i-t-o-m-e/reader-5k-mix100-s55

## Resumen

`reader-5k-mix100-s55` es un adaptador LoRA entrenado sobre el modelo base `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit` (una versión cuantizada en 4 bits de Qwen3-4B-Instruct-2507). Lo publica el usuario de Hugging Face `e-p-i-t-o-m-e` y está diseñado específicamente para actuar como "reader" dentro de un pipeline de RAG multi-hop: recibe una pregunta y cinco párrafos numerados, y devuelve un objeto JSON con la respuesta y las evidencias (pares párrafo/oración) que la sustentan.

El adaptador se ha entrenado con 4.993 preguntas de entrenamiento de HotpotQA (configuración *distractor*) en las que el 100 % de las evidencias doradas estaban presentes entre los cinco párrafos. Se trata de un ajuste supervisado (SFT) con LoRA de rango 16 sobre el modelo base cuantizado en 4 bits, orientado a mejorar la precisión de extracción de respuestas y la localización de hechos de soporte en tareas de razonamiento multi-salto.

Su relevancia práctica es acotada pero clara: demuestra que un adaptador LoRA de bajo coste (entrenado en una única GPU T4 durante 106 minutos) puede mejorar de forma medible tanto la exactitud de la respuesta como la identificación de evidencias en un subproblema concreto de RAG, sin necesidad de reentrenar el modelo completo. Es un componente especializado, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA acoplado; r=16, alpha=16 |
| Parametros totales | No disponible de forma explícita; el modelo base Qwen3-4B tiene aproximadamente 4.000 millones de parámetros y el adaptador LoRA añade una fracción menor (tamaño del repo: 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura `max_seq_length=2048` |
| Tipos de cuantizacion | Base cargado en 4 bits (Unsloth); adaptador LoRA en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye como cuantización 4-bit de Unsloth |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parámetros. El ajuste se realiza mediante LoRA con rango 16 y alpha 16 sobre la versión del modelo base cuantizada en 4 bits de Unsloth. El entrenamiento emplea SFT con 4.993 preguntas de HotpotQA (semilla 55), cinco párrafos por pregunta y una mezcla de evidencias donde el 100 % de los casos contienen ambos párrafos dorados y el resto son distractores.

Hiperparámetros declarados: 1 época, learning rate 2e-4 con decaimiento lineal, batch efectivo de 16 (batch 2 × acumulación de gradiente 8), *packing* activado y cálculo de pérdida únicamente sobre la respuesta. El entrenamiento completó 326 pasos en 106 minutos sobre una única GPU Kaggle T4, con una pérdida final de entrenamiento de 0,097. El adaptador está especializado en el formato exacto de prompt con el que fue entrenado y, según el autor, solo funciona correctamente con ese prompt.

## Capacidades

- Generación de texto condicionada a un prompt específico: pregunta más cinco párrafos numerados.
- Extracción de respuesta en formato JSON estructurado: `{"answer": "...", "supporting_facts": [[paragraph, sentence], ...]}`.
- Localización de hechos de soporte (párrafo y oración) dentro del contexto proporcionado.
- Razonamiento multi-hop sobre HotpotQA en configuración *distractor*.
- Capacidad de seguir instrucciones de formato estricto (salida JSON con claves fijas).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en la model card.

## Casos de uso

- **Reader en pipelines de RAG multi-hop**: el adaptador recibe la pregunta del usuario y los cinco párrafos recuperados por un retriever, y devuelve la respuesta junto con las evidencias. Es adecuado porque su entrenamiento replica exactamente ese escenario (HotpotQA distractor con cinco párrafos).
- **Trazabilidad de respuestas en sistemas de QA**: al devolver `supporting_facts` con párrafo y oración, permite mostrar al usuario final de dónde procede cada afirmación, algo útil en entornos con requisitos de auditoría.
- **Evaluación de retrievers**: fijando el reader a este adaptador se puede medir de forma aislada la calidad del retriever, ya que el reader está optimizado para un formato de entrada estable y reproducible.
- **Prototipado rápido de asistentes documentales**: al ser un adaptador LoRA de 0,1 GB sobre un modelo de 4B en 4 bits, se puede desplegar en una GPU de consumo para experimentar con pipelines de preguntas sobre corpus documentales.
- **Generación de datasets de entrenamiento para QA**: las salidas JSON con evidencias pueden servir como pseudoetiquetas para ampliar corpus de entrenamiento de otros modelos de QA.
- **Verificación de consistencia en respuestas**: comparar la respuesta del adaptador con la de un lector genérico permite detectar casos donde el modelo base alucina o no encuentra evidencias, actuando como señal de alerta en producción.
- **Investigación sobre SFT de bajo coste**: el adaptador sirve como referencia reproducible (semilla, hiperparámetros, tiempo de entrenamiento y métricas) para estudiar el impacto de LoRA en tareas de lectura extractiva.

## Benchmarks y rendimiento

Métricas reportadas por el autor sobre 500 preguntas de entrenamiento de HotpotQA reservadas (held-out), comparando el modelo base zero-shot con el adaptador:

| Modelo | Evidencia | EM | F1 | SP EM | SP F1 |
|---|---|---|---|---|---|
| Base, zero-shot | Ambos párrafos dorados | 0,562 | 0,697 | 0,250 | 0,603 |
| Este adaptador | Ambos párrafos dorados | 0,642 | 0,774 | 0,550 | 0,849 |
| Base, zero-shot | Un párrafo dorado | 0,332 | 0,403 | 0,002 | 0,275 |
| Este adaptador | Un párrafo dorado | 0,428 | 0,535 | 0,002 | 0,409 |

Las métricas SP EM y SP F1 corresponden a la identificación de hechos de soporte (*supporting facts*). El adaptador mejora de forma consistente en todas las métricas, con un salto especialmente notable en SP EM cuando ambos párrafos dorados están presentes (de 0,250 a 0,550).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en 4 bits ocupa aproximadamente 2,5-3 GB de VRAM; con el adaptador LoRA y el contexto de 2.048 tokens, se estima un uso total en torno a 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; el autor entrenó el adaptador en una Kaggle T4 (16 GB).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) con holgura.
- Opciones de despliegue: el ejemplo de la model card usa `unsloth.FastLanguageModel` con `load_in_4bit=True`. Al ser un adaptador PEFT estándar, también puede cargarse con la librería `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reader-5k-mix100-s55 (este) | Base ~4B + LoRA r=16 | No disponible (ejemplo con 2.048) | Adaptador LoRA para HotpotQA distractor | No disponible | Hugging Face, 39 descargas |
| Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible en la ficha | Modelo instructivo de propósito general | No disponible | Hugging Face |
| Adaptadores LoRA similares para QA extractivo | Variable | Variable | Especialización por tarea | Variable | No disponible |

No se dispone de información sobre otros adaptadores comparables en la documentación proporcionada. La comparación más directa es contra el propio modelo base zero-shot, cuyos resultados se incluyen en la tabla de benchmarks.

## Limitaciones y advertencias

- El adaptador solo funciona con el prompt exacto con el que fue entrenado; cualquier variación en el formato de entrada puede degradar gravemente el rendimiento.
- Entrenado exclusivamente con el 100 % de evidencias doradas presentes; en la tabla de resultados se observa que, cuando solo hay un párrafo dorado, SP EM cae a 0,002, lo que indica que el adaptador no está preparado para escenarios con evidencias incompletas.
- Entrenado solo sobre HotpotQA (inglés, dominio Wikipedia); no hay datos sobre generalización a otros dominios o idiomas.
- Riesgo de alucinación: como cualquier modelo generativo, puede producir respuestas plausibles pero incorrectas; las métricas EM de 0,642 indican que aproximadamente un tercio de las respuestas no coinciden exactamente con la referencia.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Qwen3-4B-Instruct-2507 antes de desplegarlo en producción.
- Tamaño reducido del conjunto de evaluación (500 preguntas) y del entrenamiento (4.993 preguntas); las métricas pueden no ser representativas en dominios distintos.
- Sin información sobre sesgos, comportamiento multilingüe ni robustez frente a entradas adversariales.

## Enlaces

- Hugging Face: https://huggingface.co/e-p-i-t-o-m-e/reader-5k-mix100-s55
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/hotpotqa/hotpot_qa
